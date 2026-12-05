"""Shared helpers for the course pipeline scripts.

Every script imports from this module so behavior stays consistent:
  - resolving the corpus root, the course config, and the manifest
  - parsing the common CLI contract (--only / --force / --dry-run / --verbose)
  - the host-agnostic Lesson model and the slug -> directory resolver
  - structured logging that prints what happened, what was skipped, what failed

DESIGN RULE — course identity is a value, never structure.
No script in this directory may hardcode a course title, publisher, instructor, platform,
vendor hostname, env-var name, section list, or domain vocabulary. All of it comes from
`course.config.json` at the corpus root. `_framework/guards/check-no-course-identity.sh`
enforces this against the skeleton; if you find yourself wanting to type a course's name
into a script, add a config key instead.
"""
from __future__ import annotations

import argparse
import json
import logging
import os
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterator


# Corpus root is two levels above this file: <corpus>/_system/scripts/_common.py
CORPUS_ROOT = Path(__file__).resolve().parent.parent.parent

# NOTE — why the manifest and config paths are NOT module-level constants any more.
#
# They used to be `CORPUS_ROOT / ...`, evaluated at import time from the SCRIPT's own location.
# That made `--corpus-root <other>` a trap: the walk honored it, but the manifest and the config
# silently resolved back beside the script. Running the framework skeleton's copy of a phase
# against a real corpus therefore validated the SKELETON's manifest and config while reporting a
# plausible-looking result for the corpus you named. Measured on a real run: a 29-lesson corpus
# reported the skeleton's checks, three of which "failed", none of which were its own.
#
# The fix is that `--manifest` / `--config` default to None and are derived from the FINAL
# `--corpus-root` after parsing, by `resolve_paths()`. Every phase script calls it immediately
# after `parse_args()`.
def default_manifest(corpus_root: Path) -> Path:
    return corpus_root / "_system" / "manifest.json"


def default_config(corpus_root: Path) -> Path:
    return corpus_root / "course.config.json"


# ---------------------------------------------------------------------------
# Logging + CLI contract
# ---------------------------------------------------------------------------

def configure_logging(verbose: bool = False) -> None:
    """One-line, timestamped logging for pipeline runs."""
    logging.basicConfig(
        level=logging.DEBUG if verbose else logging.INFO,
        format="%(asctime)s %(levelname)-7s %(message)s",
        datefmt="%H:%M:%S",
        stream=sys.stderr,
    )


def add_common_args(parser: argparse.ArgumentParser) -> None:
    """The CLI contract every phase script honors. Do not diverge from it."""
    parser.add_argument("--manifest", type=Path, default=None,
                        help="Path to manifest.json (default: <corpus-root>/_system/manifest.json)")
    parser.add_argument("--config", type=Path, default=None,
                        help="Path to course.config.json (default: <corpus-root>/course.config.json)")
    parser.add_argument("--corpus-root", type=Path, default=CORPUS_ROOT,
                        help=f"Root of the OCP corpus (default: {CORPUS_ROOT})")
    parser.add_argument("--only", type=str, default=None,
                        help="Operate on one or more comma-separated lesson slugs "
                             "(e.g. '01 - Introduction'). Used by the Phase 3 pilot.")
    parser.add_argument("--limit", type=int, default=None,
                        help="Process at most N lessons, in course order. A canary for proving the "
                             "whole path before committing to the full course.")
    parser.add_argument("--force", action="store_true",
                        help="Overwrite existing outputs (default: skip-if-exists).")
    parser.add_argument("--dry-run", action="store_true",
                        help="Print what would happen without doing it.")
    parser.add_argument("--list-todo", action="store_true",
                        help="Print the slugs this phase would still act on, one per line, and "
                             "exit. Derived from the filesystem, stored nowhere — pipe it into a "
                             "fan-out instead of assembling a worklist by hand.")
    parser.add_argument("--verbose", "-v", action="store_true",
                        help="Enable DEBUG-level logging.")


def resolve_paths(args: argparse.Namespace) -> argparse.Namespace:
    """Derive --manifest / --config from the FINAL --corpus-root. Call right after parse_args().

    See the note beside `default_manifest` for why this cannot be done with argparse defaults.
    """
    if getattr(args, "manifest", None) is None:
        args.manifest = default_manifest(args.corpus_root)
    if getattr(args, "config", None) is None:
        args.config = default_config(args.corpus_root)
    return args


# ---------------------------------------------------------------------------
# Config
# ---------------------------------------------------------------------------

class Config:
    """Thin accessor over course.config.json with dotted-path lookup.

    Missing config is a hard error, not a default — a script that silently falls back to
    built-in course assumptions is exactly the drift this file exists to prevent.
    """

    def __init__(self, data: dict):
        self._d = data

    @classmethod
    def load(cls, path: Path) -> "Config":
        if not path.exists():
            logging.error(
                "course.config.json not found at %s.\n"
                "  Phase 2 (Scaffold) creates it. Copy it from the framework skeleton:\n"
                "    _framework/skeleton/course.config.json\n"
                "  then fill it in from the Phase 0 report and the Phase 1 manifest.",
                path,
            )
            sys.exit(2)
        with path.open() as f:
            raw = json.load(f)
        # Strip the $comment keys used for in-file documentation.
        return cls(_strip_comments(raw))

    def get(self, dotted: str, default: Any = None) -> Any:
        cur: Any = self._d
        for part in dotted.split("."):
            if not isinstance(cur, dict) or part not in cur:
                return default
            cur = cur[part]
        return cur

    def require(self, dotted: str) -> Any:
        val = self.get(dotted)
        if val is None:
            logging.error(
                "Required config key '%s' is null in course.config.json. "
                "Fill it in before running this phase.", dotted
            )
            sys.exit(2)
        return val

    @property
    def tenant(self) -> str:
        # The fallback is a NON-PERSONAL tenant id by design. It used to be a literal first name,
        # which is wrong twice: a tenant id is an org identifier under ADR-010, not a person, and
        # this value is stamped into the frontmatter of every artifact the pipeline writes — 1,487
        # files in one real corpus. A default that names a human propagates that name into every
        # file and every archive or public repository made from them.
        return self.get("corpus.tenant", "personal")

    @property
    def base_tags(self) -> list[str]:
        return list(self.get("corpus.base_tags", []) or [])

    def cookie_header(self) -> str | None:
        """Session cookie from the configured env var, or None."""
        var = self.get("auth.cookie_env_var", "COURSE_COOKIE")
        return os.environ.get(var) or None

    def module_tag(self, module_title: str | None) -> str | None:
        """Map a module title to a tag slug, falling back to kebab-case."""
        if not module_title:
            return None
        mapped = (self.get("structure.module_tag_map", {}) or {}).get(module_title)
        return mapped or kebab(module_title)

    def as_dict(self) -> dict:
        return self._d


def _strip_comments(obj: Any) -> Any:
    """Remove $comment / $comment_* documentation keys recursively."""
    if isinstance(obj, dict):
        return {k: _strip_comments(v) for k, v in obj.items() if not k.startswith("$comment")}
    if isinstance(obj, list):
        return [_strip_comments(v) for v in obj]
    return obj


# ---------------------------------------------------------------------------
# Slugs
# ---------------------------------------------------------------------------

# Characters that break filesystems, wikilinks, or both. '#' and '&' are deliberately kept —
# they are legal on macOS/Linux and appear in real lesson titles.
_SLUG_STRIP = re.compile(r"[/\\:?*<>|\"]")
_WS = re.compile(r"\s+")


def clean_title(title: str) -> str:
    """Make a lesson title safe to use as a directory name and wikilink target."""
    return _WS.sub(" ", _SLUG_STRIP.sub("", title or "")).strip().rstrip(".")


def make_slug(ordinal: int, title: str, width: int = 2) -> str:
    """'NN - Title' with a zero-padded GLOBAL ordinal. The directory name and the wikilink
    target are the same string, so this must be stable across re-runs."""
    return f"{ordinal:0{width}d} - {clean_title(title)}"


def kebab(s: str) -> str:
    return _WS.sub("-", re.sub(r"[^\w\s-]", "", (s or "").lower())).strip("-")


# ---------------------------------------------------------------------------
# Lesson model — host-agnostic
# ---------------------------------------------------------------------------

@dataclass
class VideoRef:
    """Which video, where, and whether the host already has a transcript.

    Host-agnostic by construction. There is no `vimeo_id` / `wistia_id` field — the host is a
    value in `host` and the id is a value in `media_id`. A new platform needs no schema change.
    """
    host: str | None = None
    media_id: str | None = None
    page_url: str | None = None
    direct_url: str | None = None
    hls_master_url: str | None = None
    renditions: list[dict] = field(default_factory=list)
    captions_available: bool = False
    captions_source: str | None = None
    captions_language: str | None = None
    member_download_enabled: bool | None = None

    @staticmethod
    def _normalize_renditions(rends: list | None) -> list[dict]:
        """Accept a rendition's size under either `size_bytes` (this schema's name) or `size`
        (what several video hosts call it natively), and normalize to `size_bytes`.

        This is not pedantry. Phase 4's disk forecast and its guard both key on `size_bytes`; a
        manifest that spells the field `size` produces a forecast of 0 GB across every lesson and
        the guard reports "no size info" instead of a number. That is a silent blindness on the
        one check standing between the operator and a multi-hundred-gigabyte surprise — and it
        passes schema validation, because `size_bytes` is not required and unknown keys are
        allowed. Normalizing at the boundary is cheaper and safer than requiring every extraction
        agent to remember one field name.
        """
        out: list[dict] = []
        for r in (rends or []):
            if not isinstance(r, dict):
                continue
            r = dict(r)
            if r.get("size_bytes") is None and r.get("size") is not None:
                r["size_bytes"] = r["size"]
            out.append(r)
        return out

    @classmethod
    def from_entry(cls, v: dict | None) -> "VideoRef":
        v = v or {}
        caps = v.get("captions") or {}
        return cls(
            host=v.get("host"),
            media_id=v.get("media_id"),
            page_url=v.get("page_url"),
            direct_url=v.get("direct_url"),
            hls_master_url=v.get("hls_master_url"),
            renditions=cls._normalize_renditions(v.get("renditions")),
            captions_available=bool(caps.get("available")),
            captions_source=caps.get("source"),
            captions_language=caps.get("language"),
            member_download_enabled=v.get("member_download_enabled"),
        )

    @property
    def has_media(self) -> bool:
        return bool(self.media_id or self.direct_url or self.hls_master_url)


@dataclass
class Lesson:
    lesson_number: int
    slug: str
    title: str
    source_url: str
    content_type: str = "video"          # video | video-silent | text | mixed | link-out
    module_number: int | None = None
    module_title: str | None = None
    position_in_module: int | None = None
    duration: str | None = None
    duration_seconds: int | None = None
    video: VideoRef = field(default_factory=VideoRef)
    body_markdown: str | None = None
    assets: list[dict] = field(default_factory=list)
    external_links: list[dict] = field(default_factory=list)
    epigraph: dict | None = None
    locked: bool = False
    notes: str | None = None
    raw: dict = field(default_factory=dict)

    @classmethod
    def from_entry(cls, e: dict) -> "Lesson":
        return cls(
            lesson_number=e["lesson_number"],
            slug=e["slug"],
            title=e.get("title") or e["slug"],
            source_url=e.get("source_url") or "",
            content_type=e.get("content_type") or "video",
            module_number=e.get("module_number"),
            module_title=e.get("module_title"),
            position_in_module=e.get("position_in_module"),
            duration=e.get("duration"),
            duration_seconds=e.get("duration_seconds"),
            video=VideoRef.from_entry(e.get("video")),
            body_markdown=e.get("body_markdown"),
            assets=e.get("assets") or [],
            external_links=e.get("external_links") or [],
            epigraph=e.get("epigraph"),
            locked=bool(e.get("locked")),
            notes=e.get("notes"),
            raw=e,
        )

    @property
    def expects_media(self) -> bool:
        """True when this lesson should yield a media file. Text and link-out lessons do not."""
        return (self.content_type in ("video", "video-silent", "mixed")
                and self.video.has_media and not self.locked)

    @property
    def expects_transcript(self) -> bool:
        """True when this lesson should yield a transcript — NOT the same as expecting media.

        A wordless screen recording has a video file and no speech. Before this distinction
        existed, `expects_media` was the only question asked, so P11 demanded a transcript for
        every video and a course containing one silent screencast could never exit 0: the operator
        was left choosing between a fabricated transcript and a permanently red gate. Both choices
        are worse than modelling the case. Four such lessons were measured in one real course at
        -82 dB mean volume against -27 dB for a narrated lesson, and speech-to-text on them
        returned only the filler tokens these models emit over silence.

        `content_type: video-silent` is how a lesson declares it. P6 also DETECTS it (see the
        silence probe there) rather than relying on Phase 1 to have noticed.
        """
        return self.expects_media and self.content_type != "video-silent"


# ---------------------------------------------------------------------------
# Manifest loading + legacy normalization
# ---------------------------------------------------------------------------

def load_manifest(path: Path) -> dict:
    if not path.exists():
        logging.error(
            "Manifest not found at %s.\n"
            "  It is produced by Phase 1 in a logged-in browser session. Open\n"
            "  _system/PHASE-1-BROWSER-PROMPT.md, paste it into the browser agent, and save\n"
            "  the returned JSON here. If that prompt is still a placeholder, run Phase 0 first\n"
            "  (_system/PHASE-0-BROWSER-PROMPT.md).",
            path,
        )
        sys.exit(2)
    with path.open() as f:
        return normalize_manifest(json.load(f))


def normalize_manifest(m: dict) -> dict:
    """Accept both the current schema (`lessons[]`) and the legacy one (`videos[]`).

    The first corpus built with this framework used `videos[]` entries keyed on `page` with a
    host-specific `vimeo_id`. Rather than strand that corpus on old scripts, normalize it here
    so one set of scripts serves every corpus. New manifests should use `lessons[]`.
    """
    if "lessons" in m:
        return m

    legacy = m.get("videos")
    if legacy is None:
        return m

    logging.info("Legacy manifest detected (videos[]/page). Normalizing to lessons[].")
    lessons = []
    for e in legacy:
        ordinal = e.get("lesson_number") or e.get("page")
        media_id = e.get("media_id") or e.get("vimeo_id")
        host = e.get("video_host") or ("vimeo" if e.get("vimeo_id") else None)
        lessons.append({
            "lesson_number": ordinal,
            "slug": e["slug"],
            "title": e.get("title") or e["slug"],
            "module_number": None,
            "module_title": e.get("section"),
            "position_in_module": None,
            "source_url": e.get("source_url"),
            "content_type": "video" if media_id else "text",
            "duration": e.get("duration"),
            "duration_seconds": e.get("duration_seconds"),
            "video": {
                "host": host,
                "media_id": media_id,
                "page_url": e.get("source_url"),
                "renditions": [],
                "captions": {"available": False, "source": None, "language": None},
            },
            "body_markdown": None,
            "assets": e.get("assets") or [],
            "external_links": e.get("external_links") or [],
            "epigraph": e.get("epigraph"),
            "locked": False,
            "notes": e.get("notes"),
        })

    out = dict(m)
    out["lessons"] = lessons
    out.setdefault("modules", [])
    out["_normalized_from"] = "videos[]"
    return out


def in_scope(lesson_number: int | None, config: "Config | None") -> bool:
    """Whether a lesson is part of what this corpus CLAIMS to cover.

    A corpus may legitimately hold part of a course — extraction stopped, or only one module was
    ever wanted. Before `course.scope.lesson_numbers` existed there was no way to say so, and the
    consequence was not cosmetic: Phase 11 counted every unbuilt lesson as a missing synthesis, so a
    partial corpus could never pass its gate and was indistinguishable from a broken one. A gate
    that can never go green on a legitimate state is a gate people stop reading.

    Absent or empty means "everything in the manifest", which is the normal case.
    """
    if config is None:
        return True
    scope = config.get("course.scope.lesson_numbers")
    if not scope:
        return True
    return lesson_number in set(scope)


def iter_lessons(manifest: dict, only: str | None = None,
                 limit: int | None = None, config: "Config | None" = None) -> Iterator[Lesson]:
    """Lessons in manifest order, narrowed by --only and capped by --limit.

    `only` accepts a comma-separated list. The Phase 3 pilot is supposed to cover the content-type
    x caption-state matrix, which a single slug cannot do — and a pilot that exercises one code
    path licenses the other paths without testing them. One real consequence: a `--captions-only`
    fall-through was never exercised by a one-lesson pilot and went on to write 29 page blurbs over
    8.1 hours of video.
    """
    slugs = [s.strip() for s in only.split(",")] if only else []
    slugs = [s for s in slugs if s]
    n = 0
    for entry in manifest.get("lessons", []):
        if slugs and entry.get("slug") not in slugs:
            continue
        if not in_scope(entry.get("lesson_number"), config):
            continue
        if limit is not None and n >= limit:
            return
        n += 1
        yield Lesson.from_entry(entry)


def lesson_neighbors(manifest: dict, slug: str) -> tuple[str | None, str | None]:
    """(previous_slug, next_slug) in course order — for prev/next wikilinks in a synthesis."""
    slugs = [e["slug"] for e in sorted(manifest.get("lessons", []),
                                       key=lambda e: e.get("lesson_number") or 0)]
    try:
        i = slugs.index(slug)
    except ValueError:
        return None, None
    return (slugs[i - 1] if i > 0 else None,
            slugs[i + 1] if i < len(slugs) - 1 else None)


def module_order(manifest: dict, config: "Config") -> list[str]:
    """Authoritative module ordering: config first, then manifest order, then first-seen."""
    configured = config.get("structure.module_order") or []
    if configured:
        return list(configured)
    mods = [m.get("title") for m in manifest.get("modules", []) if m.get("title")]
    if mods:
        return mods
    seen: list[str] = []
    for e in sorted(manifest.get("lessons", []), key=lambda e: e.get("lesson_number") or 0):
        t = e.get("module_title")
        if t and t not in seen:
            seen.append(t)
    return seen


# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------

def raw_dir(corpus_root: Path, slug: str) -> Path:
    """Immutable ingest for one lesson: media, captions, raw STT output, page snapshot.

    Deliberately FLAT and deliberately not configurable. `_sources/` is machine-only: no human
    browses it, `.gitignore` matches it with one-level globs, and every phase reaches it through
    this function. Nesting it would add risk and buy nothing.
    """
    return corpus_root / "_sources" / slug


class NoteLayout:
    """Resolves a lesson slug to its note directory, per `structure.*` in course.config.json.

    Built once per run and threaded through, rather than each caller deriving the path itself.
    `note_dir()` below is the same thing for callers that have no layout in hand.

    Two rules worth stating, because both were nearly got wrong:

    1. The module ordinal comes from `lesson.module_number`, NEVER from the index of a title in
       `structure.module_order`. Those two agree in every corpus today and nothing enforces it, so
       deriving directory names from a config list's position would silently renumber every module
       directory the first time someone reorders that list without touching the manifest.

    2. The lesson directory's own NAME is identical under both layouts. The module goes in the
       PARENT path, never in the leaf. That is what preserves the invariant the corpus documents —
       bare `[[NNN - Title]]` links resolve by basename at any depth, so grouping lessons under
       modules rewrites no links and survives modules being reordered upstream.
    """

    def __init__(self, corpus_root: Path, config: "Config", manifest: dict | None = None):
        self.corpus_root = corpus_root
        self.notes_dir = str(config.get("structure.notes_dir") or "sources")
        self.nest = bool(config.get("structure.nest_by_module")
                         and config.get("structure.is_modular"))
        self._dir_map = dict(config.get("structure.module_dir_map") or {})
        self._by_slug: dict[str, tuple[int | None, str | None]] = {}
        for e in (manifest or {}).get("lessons", []) or []:
            if isinstance(e, dict) and e.get("slug"):
                self._by_slug[e["slug"]] = (e.get("module_number"), e.get("module_title"))

    @property
    def base(self) -> Path:
        return self.corpus_root / "notes" / self.notes_dir

    def module_dir_name(self, module_number: int | None, module_title: str | None) -> str | None:
        """'NN - Module Title', or None when the lesson has no module."""
        if not self.nest or module_number is None or not module_title:
            return None
        name = self._dir_map.get(module_title)
        if not name:
            # Replace '/' rather than delete it. clean_title() deletes, which is right for a wikilink
            # target but wrong for a display name: it turns 'Ads/Funnels/Copywriting' into
            # 'AdsFunnelsCopywriting'. clean_title itself is left alone — its only live consumer is
            # concept-page filenames, and changing it there would rename pages and orphan links.
            name = clean_title(module_title.replace("/", " ").replace("\\", " "))
        return f"{module_number:02d} - {name}"

    def module_dir(self, module_number: int | None, module_title: str | None) -> Path:
        name = self.module_dir_name(module_number, module_title)
        return self.base / name if name else self.base

    def note_dir(self, slug: str, module_number: int | None = None,
                 module_title: str | None = None) -> Path:
        if module_number is None and module_title is None:
            module_number, module_title = self._by_slug.get(slug, (None, None))
        return self.module_dir(module_number, module_title) / slug

    def for_lesson(self, lesson: "Lesson") -> Path:
        return self.note_dir(lesson.slug, lesson.module_number, lesson.module_title)

    def ensure(self, lesson: "Lesson") -> tuple[Path, Path]:
        r, n = raw_dir(self.corpus_root, lesson.slug), self.for_lesson(lesson)
        r.mkdir(parents=True, exist_ok=True)
        n.mkdir(parents=True, exist_ok=True)
        return r, n


def note_dir(corpus_root: Path, slug: str, layout: "NoteLayout | None" = None) -> Path:
    """Derived notes for one lesson: README.md (synthesis), transcript.md, assets.

    Kept at this arity so no existing call site changes shape. Pass `layout` when you have one;
    without it the flat legacy path is returned, which is correct for a corpus that never migrated.
    """
    if layout is not None:
        return layout.note_dir(slug)
    return corpus_root / "notes" / "sources" / slug


def ensure_dirs(corpus_root: Path, slug: str, layout: "NoteLayout | None" = None) -> tuple[Path, Path]:
    r, n = raw_dir(corpus_root, slug), note_dir(corpus_root, slug, layout)
    r.mkdir(parents=True, exist_ok=True)
    n.mkdir(parents=True, exist_ok=True)
    return r, n


def should_skip(target: Path, force: bool) -> bool:
    """Resumability is the default: a 14-hour run that dies at hour 12 must not lose work."""
    return target.exists() and not force


class PhaseLock:
    """A whole-corpus advisory lock, so two phases cannot write the same tree at once.

    "One lesson in, one file out" was prose. Nothing stopped concurrent execution, and during one
    real build a fan-out subagent ran a pipeline script while the orchestrator was mid-run on the
    same phase. Both wrote; neither knew. P8/P9/P10 are wholesale rewrites and P4/P5/P6 are
    skip-if-exists over shared directories, so overlapping runs range from wasted work to a
    half-written index.

    This is PROCESS state, not corpus state, which is why it does not breach the filesystem-as-state
    invariant — that rule is about what the corpus records, and the lock is gitignored, holds only a
    pid, and is meaningless once the process exits. The tension is worth naming rather than
    pretending it is absent.

    Stale locks self-heal: a lock whose pid is gone is taken over rather than blocking forever, so a
    killed run never requires manual cleanup.
    """

    def __init__(self, corpus_root: Path, phase: str):
        self.path = corpus_root / "_system" / ".phase.lock"
        self.phase = phase
        self.held = False

    def __enter__(self) -> "PhaseLock":
        if self.path.exists():
            try:
                pid_s, other = self.path.read_text().split("\n", 1)
                pid = int(pid_s.strip())
            except (ValueError, OSError):
                pid, other = -1, "(unreadable)"
            alive = False
            if pid > 0:
                try:
                    os.kill(pid, 0)
                    alive = True
                except (OSError, ProcessLookupError):
                    alive = False
            if alive:
                logging.error(
                    "Another phase is already running against this corpus: %s (pid %d).\n"
                    "  Wait for it to finish, or kill it if it is dead weight. Two phases writing\n"
                    "  the same tree produce a half-written corpus that still looks complete.",
                    other.strip(), pid)
                sys.exit(2)
            logging.info("Clearing a stale lock from %s (pid %d is gone).", other.strip(), pid)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(f"{os.getpid()}\n{self.phase}\n")
        self.held = True
        return self

    def __exit__(self, *exc) -> None:
        if self.held:
            try:
                self.path.unlink()
            except OSError:
                pass


def print_todo(lessons: list["Lesson"], target_of, *, phase: str,
               applies=lambda ls: True) -> int:
    """Print the slugs this phase would still act on, one per line, and return an exit code.

    DERIVED ON DEMAND, STORED NOWHERE. This exists because the alternative kept failing: a fan-out
    worklist assembled by an orchestrating agent from memory, or copied out of a code fence buried
    in a thousand-line runbook. Both happened. Twice, subagents were dispatched against a list that
    had gone stale between being built and being used, and two of them improvised rather than stop.

    The runbook's own version of this query was:

        todo = [e["slug"] for e in L
                if (path/e["slug"]/"transcript.md").exists()
                and not (path/e["slug"]/"README.md").exists()]

    which is correct until the layout moves, at which point BOTH paths miss, the `and`
    short-circuits, and it prints '0 lesson(s) still need a synthesis' — indistinguishable from
    finished. A derivation living as prose is prose. Making it a command is the fix.

    Pipe it into a fan-out instead of writing one down:
        python 06_transcribe.py --list-todo | while read -r s; do ...; done
    """
    todo = [ls for ls in lessons if applies(ls) and not target_of(ls).exists()]
    for ls in todo:
        print(ls.slug)
    logging.info("%s: %d of %d lesson(s) still need work.", phase, len(todo), len(lessons))
    return 0


# ---------------------------------------------------------------------------
# Frontmatter
# ---------------------------------------------------------------------------

def frontmatter(role: str, config: "Config", *, artifact_type: str = "note",
                type_: str | None = None, extra: dict | None = None,
                tags: list[str] | None = None, today: str | None = None) -> str:
    """Render OCP-conformant YAML frontmatter.

    `artifact_type` must stay within the OCP closed five (note, adr, prompt, template,
    report) — express anything new as `role:`/`type:` metadata instead of a new type.
    """
    from datetime import date
    d = today or date.today().isoformat()
    lines = ["---", f"artifact_type: {artifact_type}"]
    if type_:
        lines.append(f"type: {type_}")
    lines += [
        f"role: {role}",
        "status: active",
        "version: 1.0",
        f"tenant: {config.tenant}",
        f"created: {d}",
        f"updated: {d}",
    ]
    for k, v in (extra or {}).items():
        lines.append(_yaml_line(k, v, indent=0))

    # Provenance and rights travel WITH the artifact, on every generated note.
    #
    # `course.copyright_notice` and `course.access_basis` existed only in course.config.json — one
    # file out of 1,478 in a real corpus. But the unit a reader or an agent actually handles is a
    # single lesson directory, a `zipwiki` extract, or one README pasted into a context window, and
    # none of those carry the config. For material extracted from a paid third-party course this is
    # the one rule whose absence has consequences OUTSIDE the corpus, so it is emitted here — the
    # single chokepoint every generated note's frontmatter passes through — rather than asked for.
    for key, field_name in (("course.copyright_notice", "copyright"),
                            ("course.access_basis", "access_basis")):
        value = config.get(key)
        if value:
            lines.append(_yaml_line(field_name, value, indent=0))
    all_tags = config.base_tags + [t for t in (tags or []) if t]
    deduped = list(dict.fromkeys([t for t in all_tags if t]))
    lines.append("tags: [" + ", ".join(deduped) + "]")
    lines.append("---")
    return "\n".join(lines)


def _yaml_line(key: str, val: Any, indent: int = 0) -> str:
    pad = " " * indent
    if isinstance(val, dict):
        out = [f"{pad}{key}:"]
        for k, v in val.items():
            out.append(_yaml_line(k, v, indent + 2))
        return "\n".join(out)
    if isinstance(val, list):
        return f"{pad}{key}: [" + ", ".join(_scalar(v) for v in val) + "]"
    return f"{pad}{key}: {_scalar(val)}"


def _scalar(v: Any) -> str:
    if v is None:
        return "null"
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return str(v)
    s = str(v)
    # Collapse newlines and whitespace runs. A YAML double-quoted scalar MAY span lines, but every
    # frontmatter reader in this pipeline is line-based (deliberately — see read_frontmatter), so a
    # value containing a newline is written correctly and then misread on the next update: the
    # continuation line has no `key:` and gets treated as a separate entry. Measured: 10 lesson
    # notes ended up with a duplicated fragment of their own summary and unloadable YAML.
    s = _WS.sub(" ", s).strip()
    if s.startswith("[[") or any(c in s for c in ':#"\'{}[]') or s.strip() != s:
        return '"' + s.replace('"', '\\"') + '"'
    return s


# ---------------------------------------------------------------------------
# The synthesis template as a REGISTRY
# ---------------------------------------------------------------------------

_SECTION_BEGIN = "<!-- BEGIN:SECTIONS -->"
_SECTION_END = "<!-- END:SECTIONS -->"


def template_sections(template_path: Path) -> list[str]:
    """The body-section headings the active synthesis template requires, in order.

    The template is the contract for what a synthesis contains, and until now that contract was
    readable only by a human. Three separate things had hand-maintained copies of information that
    lives here already:

      * Phase 9 grepped for a literal '## TL;DR' to build the index, while the template invites an
        operator to write a fourth variant. A variant without that exact heading yields
        '_no TL;DR found_' on every row of the index and Phase 9 still exits 0.
      * `concepts.stopwords` had to be hand-filled with the template's own section names, because
        otherwise every section label is harvested as a course concept from all 470 lessons.
      * Nothing checked a synthesis against the section list at all.

    Reading them from the template makes the configuration BE the template. It cannot drift from
    itself. The region is delimited by explicit markers rather than inferred from heading text —
    the same reason Phase 9 marks the TOC that way, having previously located it by matching two
    exact heading strings that stopped matching the moment anyone retitled a heading.
    """
    if not template_path.exists():
        return []
    text = template_path.read_text()
    if _SECTION_BEGIN not in text or _SECTION_END not in text:
        logging.warning(
            "%s has no %s / %s markers, so its section contract cannot be read. "
            "Add them around the body-section headings.",
            template_path, _SECTION_BEGIN, _SECTION_END)
        return []
    block = text.split(_SECTION_BEGIN, 1)[1].split(_SECTION_END, 1)[0]
    return [m.group(1).strip() for m in re.finditer(r"^##\s+(.+?)\s*$", block, re.M)]


def template_path(corpus_root: Path, config: "Config") -> Path:
    return corpus_root / str(config.get("synthesis.template") or "_system/synthesis-template.md")


_URL_IN_TEXT = re.compile(r"https?://\S+")


def prose_word_count(text: str) -> int:
    """Words in a note's BODY, excluding frontmatter and URLs.

    URLs are excluded because a link-heavy lesson is not a long lesson. An early version of the
    length measure counted them and duly reported that lessons consisting mostly of resource links
    were over budget, which was a fact about the URLs and not about the writing.
    """
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            text = text[end + 4:]
    return len(_URL_IN_TEXT.sub(" ", text).split())


def word_budget_for(source_words: int, config: "Config") -> tuple[int, int]:
    """(min, max) words for a synthesis, scaled to how much source material the lesson has.

    Replaces a single flat pair that applied to every lesson in a course. Measured on a real
    470-lesson corpus spanning 0.5 to 167 minutes, that flat 400-900 produced a median synthesis of
    roughly 800 words in EVERY duration band — 460 words for a 483-word source (no compression at
    all, just a rewrite) and 820 words for an 11,232-word source (13x). One number cannot serve
    both ends, and the one chosen was over-writing short lessons while starving long ones.

    Keyed on SOURCE words rather than duration so video, text and mixed lessons use one rule.
    Treat the result as PERMISSION rather than a target, and note that Phase 11 only ever warns on
    it: length is a weak proxy for quality, and the checks that actually bite are section coverage
    against the template and verbatim reproduction against the transcript.
    """
    bands = config.get("synthesis.word_budget_bands") or []
    for band in bands:
        cap = band.get("max_source_words")
        if cap is None or source_words <= cap:
            return int(band.get("min", 0)), int(band.get("max", 10 ** 6))
    # No bands configured: fall back to the legacy flat keys, then to something permissive.
    return (int(config.get("synthesis.word_budget_min", 250) or 250),
            int(config.get("synthesis.word_budget_max", 1200) or 1200))


def update_frontmatter(path: Path, updates: dict[str, Any]) -> bool:
    """Set top-level frontmatter keys on an existing note, leaving its body untouched.

    FRONTMATTER IS MACHINE-OWNED; THE BODY IS THE AGENT'S. That split is what makes it safe for a
    derive phase to enrich a note an agent wrote: a `summary:` or a `concepts:` list can be
    regenerated on every run without any risk of trampling prose, and the alternative — editing
    bodies to inject a backlinks section — would make every run a merge conflict with the writer.

    Returns True when the file changed. Values are rendered through `_scalar`, which is the one
    function here that knows how to emit a YAML scalar safely — worth saying because 14 notes in a
    live corpus had unloadable frontmatter written by hand, with this function sitting unused.
    """
    if not path.exists():
        return False
    text = path.read_text()
    lines = text.splitlines(keepends=True)
    if not lines or lines[0].strip() != "---":
        return False
    close = next((i for i, l in enumerate(lines[1:], start=1) if l.strip() in ("---", "...")), None)
    if close is None:
        return False

    block, rest = lines[1:close], lines[close:]
    out: list[str] = []
    seen: set[str] = set()
    skipping = False
    for line in block:
        m = re.match(r"^([A-Za-z_][\w.\-]*)\s*:", line)
        if m:
            skipping = m.group(1) in updates
            if skipping:
                seen.add(m.group(1))
                val = updates[m.group(1)]
                if val is not None:
                    out.append(_yaml_line(m.group(1), val) + "\n")
                continue
        elif skipping and (line[:1] in (" ", "\t") or line.lstrip().startswith("- ")):
            continue          # drop the old key's nested/list continuation lines
        skipping = False
        out.append(line)

    # Insert anything new just before `tags:` when present, else at the end of the block.
    new_keys = [k for k in updates if k not in seen and updates[k] is not None]
    if new_keys:
        rendered = [_yaml_line(k, updates[k]) + "\n" for k in new_keys]
        idx = next((i for i, l in enumerate(out) if l.startswith("tags:")), len(out))
        out[idx:idx] = rendered

    new_text = lines[0] + "".join(out) + "".join(rest)
    if new_text == text:
        return False
    path.write_text(new_text)
    return True


def format_timestamp(seconds: float) -> str:
    """1394.5 -> '23:14'; over an hour -> 'H:MM:SS'."""
    seconds = int(seconds or 0)
    h, rem = divmod(seconds, 3600)
    m, s = divmod(rem, 60)
    return f"{h:d}:{m:02d}:{s:02d}" if h else f"{m:d}:{s:02d}"


def parse_duration(text: str | None) -> int | None:
    """'23:13' or '1:02:03' -> seconds."""
    if not text:
        return None
    parts = [p for p in str(text).strip().split(":") if p != ""]
    try:
        nums = [int(p) for p in parts]
    except ValueError:
        return None
    total = 0
    for n in nums:
        total = total * 60 + n
    return total
