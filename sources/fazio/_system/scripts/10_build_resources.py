#!/usr/bin/env python3
"""Phase 10 — Resources. Derive the two corpus-wide resource pages.

A resource-heavy course keeps much of its value in what it links OUT to: shared drive folders,
documents, spreadsheets, templates, swipe files. Those links are first-class content, not
decoration, so this phase gives them two dedicated pages:

  resources/link-appendix.md
      EXHAUSTIVE and UNOPINIONATED. Every external link anywhere in the course, one row per
      unique URL, grouped by module in course order. URLs verbatim. Anchor text verbatim.

  resources/core-resources-to-localize.md
      A WORK ORDER for a later agent: the candidates worth pulling to local disk, each with a
      HEURISTIC priority, the lessons that depend on it, a suggested local path and a fetch
      method. This script cannot judge what is genuinely crucial, so it does not pretend to —
      it emits every candidate, states the heuristics it used inline, and marks the page as
      requiring review before anyone acts on it.

This script DOWNLOADS NOTHING. It reads the manifest and the finished syntheses and writes two
markdown files. Fetching is a separate, later, explicitly-requested job.

Inputs
  _system/manifest.json     lessons[].external_links, modules[].external_links,
                            course_level_links, non_lesson_pages[].external_links
  notes/**/README.md the finished syntheses (Phase 7) — used only to score candidates

Config (course.config.json)
  resources.capture_external_links   false  -> this phase is a no-op
  resources.build_link_appendix      false  -> skip output A
  resources.build_localization_index false  -> skip output B
  resources.localized_dir                   -> suggested path for multi-lesson resources
  resources.exercise_keywords        optional override of the built-in pedagogy word list

Idempotence
  Both outputs are full rewrites of everything below a `<!-- BEGIN:GENERATED -->` marker.
  Content ABOVE the marker (frontmatter + the schema/rules preamble + any operator notes) is
  preserved across runs. `--force` discards the preserved preamble and re-emits the built-in one.

Usage
  python 10_build_resources.py
  python 10_build_resources.py --dry-run --verbose
  python 10_build_resources.py --force          # also refresh the preamble from this script
"""
from __future__ import annotations

import argparse
import atexit
import hashlib
import logging
import re
import sys
from collections import OrderedDict
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

from _common import (
    Config,
    Lesson,
    NoteLayout,
    PhaseLock,
    add_common_args,
    configure_logging,
    frontmatter,
    iter_lessons,
    kebab,
    load_manifest,
    module_order,
    note_dir,
    resolve_paths,
)


# Everything below this marker in either output file is owned by this script and rewritten on
# every run. Everything above it belongs to the operator and survives regeneration.
GENERATED_MARKER = "<!-- BEGIN:GENERATED -->"
# Prose in the preambles refers to the marker by this name instead of writing it literally. The
# literal string must occur EXACTLY ONCE per file, because the split that preserves the preamble
# cuts at its first occurrence — a mention inside the preamble would silently truncate the
# preamble on the next run. (It did, once. Hence this comment.)
MARKER_LABEL = "`BEGIN:GENERATED`"

APPENDIX_REL = Path("resources") / "link-appendix.md"
LOCALIZE_REL = Path("resources") / "core-resources-to-localize.md"


# ---------------------------------------------------------------------------
# Heuristics — all three are stated in the generated output so a reviewer can audit them.
# ---------------------------------------------------------------------------

# H1 — type weight. A container or an editable document is something you can actually pull to
# disk and keep working with. An article, a book, a community invite or a signup page is not:
# there is no file to localize, only a URL to keep.
TYPE_WEIGHT: dict[str, int] = {
    "gdrive-folder": 3,
    "gdrive-file": 3,
    "gdoc": 3,
    "gsheet": 3,
    "gslides": 3,
    "notion": 3,
    "airtable": 3,
    "template": 3,
    "loom": 1,          # recordable, but not something a lesson asks you to fill in
    "youtube": 1,
    "docs": 0,
    "article": 0,
    "book": 0,
    "community": 0,
    "tool-signup": 0,
    "other": 0,
}

# H2 — exercise proximity. Pedagogy vocabulary, deliberately NOT course vocabulary: these words
# describe how teaching material is used, not what any particular course is about. Override with
# `resources.exercise_keywords` in course.config.json if a course phrases its work differently.
DEFAULT_EXERCISE_KEYWORDS: list[str] = [
    "exercise", "worksheet", "workbook", "template", "fill in", "fill out",
    "complete the", "assignment", "homework", "checklist", "make a copy",
    "duplicate", "swipe", "walk through", "step by step", "step-by-step",
    "follow along", "your own copy", "action step", "practice", "fill it",
]

# How far either side of a mention we look for that vocabulary. Roughly a paragraph.
PROXIMITY_WINDOW_CHARS = 500

# H1 + H2 + H3 sum to a score; the score maps to a priority band.
PRIORITY_BANDS = [(5, "P0"), (3, "P1"), (0, "P2")]

# Extension to suggest for a localized copy, by link type. "" means the script genuinely does not
# know — the fetching agent sets it from the real file rather than us guessing wrong.
TYPE_EXTENSION: dict[str, str] = {
    "gdoc": "docx",
    "gsheet": "xlsx",
    "gslides": "pptx",
    "notion": "md",
    "airtable": "csv",
    "loom": "mp4",
    "youtube": "mp4",
    "docs": "md",
    "article": "md",
}

# Link types that localize to a DIRECTORY rather than a single file.
FOLDER_TYPES = {"gdrive-folder"}

# Concrete fetch instructions so the later agent does not have to work them out. Phrased against
# the link-type vocabulary in _system/manifest.schema.json, which is shared contract.
TYPE_FETCH_METHOD: dict[str, str] = {
    "gdoc": "open while logged in, File > Download > .docx; if view-only, print to PDF instead",
    "gsheet": "open while logged in, File > Download > .xlsx",
    "gslides": "open while logged in, File > Download > .pptx",
    "gdrive-file": "download from the file's own page; if view-only, print to PDF",
    "gdrive-folder": "enumerate children and confirm total size with the operator BEFORE "
                     "recursing; preserve folder structure",
    "notion": "duplicate into your own workspace, then Export > Markdown & CSV",
    "airtable": "open the view, Download CSV (one file per view)",
    "loom": "download the original if the owner enabled it; otherwise capture the transcript only",
    "youtube": "yt-dlp, same toolchain as Phase 4",
    "template": "copy or duplicate into your own account first, then export",
    "docs": "usually NOT worth localizing (stable public URL); capture as PDF only if load-bearing",
    "article": "capture as markdown or PDF only if load-bearing; otherwise leave as a link",
    "book": "not fetchable - acquire separately",
    "community": "not fetchable - join and keep the invite link",
    "tool-signup": "not fetchable - this is an account to create, not a file to download",
}
DEFAULT_FETCH_METHOD = "inspect the URL and decide; report back rather than guessing"


# ---------------------------------------------------------------------------
# Link model
# ---------------------------------------------------------------------------

@dataclass
class LinkRecord:
    """One unique URL, plus every place in the course that pointed at it.

    The dedupe key is the URL *verbatim*. `http://x` and `https://x` are deliberately NOT merged,
    and no query parameter is dropped: on a resource-heavy course the id inside a URL is the only
    thing that makes the resource resolvable, so "tidying" a URL is data loss, not cleanup.
    """
    url: str
    anchor_texts: list[str] = field(default_factory=list)
    declared_types: list[str] = field(default_factory=list)
    accesses: list[str] = field(default_factory=list)
    found_in: list[str] = field(default_factory=list)
    manifest_notes: list[str] = field(default_factory=list)
    # Lessons that declared the link themselves.
    direct_lessons: list[str] = field(default_factory=list)
    # Lessons that inherit the link from their module's description.
    inherited_lessons: list[str] = field(default_factory=list)
    module_titles: list[str] = field(default_factory=list)
    page_titles: list[str] = field(default_factory=list)
    course_level: bool = False
    occurrences: int = 0
    _lesson_numbers: dict[str, int] = field(default_factory=dict)

    # -- ingest ------------------------------------------------------------
    def absorb(self, link: dict, default_found_in: str) -> None:
        self.occurrences += 1
        _push(self.anchor_texts, (link.get("anchor_text") or "").strip())
        _push(self.declared_types, link.get("type"))
        _push(self.accesses, link.get("access"))
        _push(self.found_in, link.get("found_in") or default_found_in)
        _push(self.manifest_notes, (link.get("notes") or "").strip())
    same_platform: bool = False
    """True when this URL points back into the course platform — see is_same_platform()."""


    def attach_lesson(self, lesson: Lesson, *, direct: bool) -> None:
        self._lesson_numbers[lesson.slug] = lesson.lesson_number or 0
        target = self.direct_lessons if direct else self.inherited_lessons
        _push(target, lesson.slug)
        if lesson.module_title:
            _push(self.module_titles, lesson.module_title)

    # -- derived -----------------------------------------------------------
    @property
    def link_type(self) -> str:
        """First declared type wins; `other` when the manifest did not classify it."""
        return self.declared_types[0] if self.declared_types else "other"

    @property
    def access(self) -> str:
        """Worst-known access wins — a gated or dead row is the one worth surfacing."""
        for level in ("dead", "gated", "public"):
            if level in self.accesses:
                return level
        return "unknown"

    @property
    def anchor_display(self) -> str:
        """Every distinct anchor text the course used for this URL, verbatim, joined."""
        texts = [t for t in self.anchor_texts if t]
        return " / ".join(texts) if texts else ""

    @property
    def all_lessons(self) -> list[str]:
        """Direct first, then inherited, each in course order."""
        direct = sorted(self.direct_lessons, key=lambda s: self._lesson_numbers.get(s, 0))
        inherited = [s for s in self.inherited_lessons if s not in self.direct_lessons]
        inherited.sort(key=lambda s: self._lesson_numbers.get(s, 0))
        return direct + inherited

    @property
    def first_lesson_number(self) -> int:
        nums = [n for n in self._lesson_numbers.values() if n]
        return min(nums) if nums else 10**6  # unattributed links sort last

    def lesson_number_of(self, slug: str) -> int:
        return self._lesson_numbers.get(slug, 0)


def _push(seq: list, value) -> None:
    """Append if truthy and not already present. Order is first-seen, which keeps output stable."""
    if value and value not in seq:
        seq.append(value)


def _lessons_in_order(manifest: dict) -> list[Lesson]:
    return sorted(iter_lessons(manifest), key=lambda ls: ls.lesson_number or 0)


def collect_links(manifest: dict, config: Config) -> tuple[OrderedDict[str, LinkRecord], dict]:
    """Harvest every external link from all four manifest sources.

    Returns (records keyed by verbatim URL, stats).
    """
    records: OrderedDict[str, LinkRecord] = OrderedDict()
    stats = {"empty_url": 0, "lesson_links": 0, "module_links": 0,
             "course_links": 0, "page_links": 0}

    def record_for(url: str) -> LinkRecord:
        if url not in records:
            rec = LinkRecord(url=url)
            rec.same_platform = is_same_platform(url)
            records[url] = rec
        return records[url]

    # A link back into the course platform itself is not an EXTERNAL resource, and treating it as
    # one has real consequences: measured on a real course, 45 of 437 harvested links pointed at the
    # course's own domain, and every one of them flowed into the localization work order as a
    # third-party file for a later agent to download to disk. Some were the course's own in-app
    # tooling. The field is defined as "links OUT of the course platform"; nothing enforced it.
    course_host = (urlparse(str(config.get("course.source_url") or "")).netloc or "").lower()
    course_host = course_host[4:] if course_host.startswith("www.") else course_host
    base_domain = ".".join(course_host.split(".")[-2:]) if course_host else ""

    def is_same_platform(url: str) -> bool:
        host = (urlparse(url).netloc or "").lower()
        host = host[4:] if host.startswith("www.") else host
        return bool(base_domain) and (host == course_host or host.endswith("." + base_domain)
                                      or host == base_domain)

    def url_of(link: dict) -> str | None:
        # .strip() removes accidental surrounding whitespace from extraction. That is not
        # normalization — no character inside the URL is touched.
        url = (link.get("url") or "").strip()
        if not url:
            stats["empty_url"] += 1
            return None
        return url

    lessons = _lessons_in_order(manifest)
    by_module: dict[str, list[Lesson]] = {}
    for ls in lessons:
        if ls.module_title:
            by_module.setdefault(ls.module_title, []).append(ls)

    # 1. Links declared on the lesson itself.
    for ls in lessons:
        for link in ls.external_links or []:
            url = url_of(link)
            if not url:
                continue
            rec = record_for(url)
            rec.absorb(link, default_found_in="lesson_body")
            rec.attach_lesson(ls, direct=True)
            stats["lesson_links"] += 1

    # 2. Links in a module description. A module-level link applies to every lesson in that
    #    module, so it is attributed to all of them — otherwise a link that governs twelve
    #    lessons would look like it belongs to none.
    for mod in manifest.get("modules") or []:
        title = mod.get("title")
        for link in mod.get("external_links") or []:
            url = url_of(link)
            if not url:
                continue
            rec = record_for(url)
            rec.absorb(link, default_found_in="module_description")
            if title:
                _push(rec.module_titles, title)
            for ls in by_module.get(title or "", []):
                rec.attach_lesson(ls, direct=False)
            stats["module_links"] += 1

    # 3. Course-level links — no lesson owns them.
    for link in manifest.get("course_level_links") or []:
        url = url_of(link)
        if not url:
            continue
        rec = record_for(url)
        rec.absorb(link, default_found_in="course_level")
        rec.course_level = True
        stats["course_links"] += 1

    # 4. Links on pages that are part of the product but are not lessons.
    for page in manifest.get("non_lesson_pages") or []:
        label = page.get("title") or page.get("source_url") or "untitled page"
        for link in page.get("external_links") or []:
            url = url_of(link)
            if not url:
                continue
            rec = record_for(url)
            rec.absorb(link, default_found_in="non_lesson_page")
            _push(rec.page_titles, label)
            stats["page_links"] += 1

    return records, stats


# ---------------------------------------------------------------------------
# Markdown helpers
# ---------------------------------------------------------------------------

def _cell(value: str | None, *, empty: str = "—") -> str:
    """Make a value safe inside a markdown table cell.

    A literal `|` would end the cell, so it is backslash-escaped. This is a DISPLAY escape only:
    `\\|` renders as `|`, so what the reader sees is byte-identical to the source, and the
    manifest stays the authoritative copy either way.
    """
    s = "" if value is None else str(value)
    s = re.sub(r"\s+", " ", s).strip()
    if not s:
        return empty
    return s.replace("|", "\\|")


def _wikilinks(slugs: list[str]) -> str:
    """Lesson slugs as Obsidian wikilinks. Bare slug resolves to that lesson directory's README."""
    return ", ".join(f"[[{s}]]" for s in slugs) if slugs else "—"


def _table(header: list[str], rows: list[list[str]]) -> list[str]:
    out = ["| " + " | ".join(header) + " |",
           "|" + "|".join("---" for _ in header) + "|"]
    out.extend("| " + " | ".join(r) + " |" for r in rows)
    return out


def _provenance_note(rec: LinkRecord) -> str:
    """Where the link was found plus anything the manifest said about it."""
    bits: list[str] = []
    if rec.found_in:
        bits.append("found in: " + ", ".join(rec.found_in))
    if rec.course_level:
        bits.append("course-level link")
    if rec.page_titles:
        bits.append("on non-lesson page: " + "; ".join(rec.page_titles))
    if rec.occurrences > 1:
        bits.append(f"{rec.occurrences} occurrences")
    if len(rec.declared_types) > 1:
        bits.append("conflicting types in manifest: " + ", ".join(rec.declared_types))
    bits.extend(rec.manifest_notes)
    return ". ".join(b for b in bits if b)


# ---------------------------------------------------------------------------
# Output A — the link appendix
# ---------------------------------------------------------------------------

def group_by_module(records: OrderedDict[str, LinkRecord],
                    ordered_modules: list[str]) -> OrderedDict[str, list[LinkRecord]]:
    """Assign each unique URL to exactly ONE group, keyed by module title.

    A URL linked from several modules would otherwise produce duplicate rows, which breaks the
    "one row per unique URL" rule. It is filed under the EARLIEST module in course order; the
    others show up in its Lessons column, so no provenance is lost.
    """
    groups: OrderedDict[str, list[LinkRecord]] = OrderedDict()
    for title in ordered_modules:
        groups[title] = []
    groups["__flat__"] = []    # lesson-attributed links on a course with no modules at all
    groups["__uncat__"] = []   # course-level, non-lesson-page, or module-less links

    for rec in records.values():
        owning = None
        for title in ordered_modules:
            if title in rec.module_titles:
                owning = title
                break
        if owning:
            groups[owning].append(rec)
        elif rec.all_lessons and not ordered_modules:
            groups["__flat__"].append(rec)
        else:
            groups["__uncat__"].append(rec)

    # Stable row order within a group: first depending lesson, then URL.
    for title, recs in groups.items():
        recs.sort(key=lambda r: (r.first_lesson_number, r.url))

    # Drop empty groups so a course with fewer modules than configured does not emit stubs.
    return OrderedDict((k, v) for k, v in groups.items() if v)


def render_appendix(records: OrderedDict[str, LinkRecord],
                    ordered_modules: list[str],
                    module_numbers: dict[str, int],
                    today: str) -> str:
    groups = group_by_module(records, ordered_modules)
    header = ["Anchor text", "URL", "Type", "Lessons", "Access", "Notes"]

    out: list[str] = [
        "## Links by module",
        "",
        f"_{len(records)} unique URL(s) across {sum(r.occurrences for r in records.values())} "
        f"occurrence(s). Generated {today} by `_system/scripts/10_build_resources.py` from "
        "`_system/manifest.json`. Everything below the marker is rewritten on every run — "
        "put your own notes above it._",
        "",
    ]

    if not records:
        out += ["_No external links recorded in the manifest. Either this course is genuinely "
                "self-contained, or Phase 1 did not capture links — check a lesson page by hand "
                "before believing the former._", ""]
        return "\n".join(out)

    for title, recs in groups.items():
        count = f"{len(recs)} link" + ("s" if len(recs) != 1 else "")
        if title == "__flat__":
            heading = f"### All lessons ({count})"
        elif title == "__uncat__":
            heading = f"### Uncategorized ({count})"
        else:
            num = module_numbers.get(title)
            label = f"Module {num:02d} — {title}" if num else title
            heading = f"### {label} ({count})"
        out += [heading, ""]
        rows = [[
            _cell(rec.anchor_display, empty="_(no anchor text)_"),
            _cell(rec.url),
            _cell(rec.link_type),
            _wikilinks(rec.all_lessons),
            _cell(rec.access),
            _cell(_provenance_note(rec)),
        ] for rec in recs]
        out += _table(header, rows)
        out.append("")

    return "\n".join(out)


def appendix_preamble(config: Config, today: str, link_count: int) -> str:
    """Built-in preamble: frontmatter + the contract this page keeps. Written once, then preserved."""
    fm = frontmatter(
        "link_appendix", config,
        type_="resource_index",
        extra={
            "derived_from": ["_system/manifest.json"],
            "generated_by": "_system/scripts/10_build_resources.py",
            "link_count": link_count,
        },
        tags=["resources", "links", "appendix", "derived"],
        today=today,
    )
    body = f"""
# External Link Appendix

> **Derived page — regenerate, do not hand-maintain.** Everything below the
> {MARKER_LABEL} comment is rewritten by Phase 10 on every run. Notes you add above the marker
> survive. The authoritative per-lesson record is the `external_links` array in
> `_system/manifest.json`; the authoritative in-context record is each lesson's own resources
> section. This page is the corpus-wide aggregate view of both.

## What belongs here

Every external link that appears anywhere in the course: in a lesson body, under a video, in a
module description, in a downloads block, on a course-level page, or on a non-lesson page. This
page is **exhaustive and unopinionated**. Selection happens in
[[core-resources-to-localize]], not here.

Links to pages *inside* the course platform (lesson-to-lesson navigation) do not belong here —
those are expressed as Obsidian wikilinks between lesson pages.

## Rules this page keeps

1. **URLs verbatim.** Never shortened, normalized, redirect-expanded, or stripped of query
   parameters. The id inside a URL is usually the only thing that makes the resource resolvable.
2. **Anchor text verbatim**, even when useless ("click here"). Commentary goes in Notes.
3. **One row per unique URL, provenance not collapsed.** When several lessons link the same URL,
   the Lessons column lists all of them rather than the row being duplicated. Distinct anchor
   texts for the same URL are joined with ` / `.
4. **Grouped by module in course order**, one table per module, with a final `Uncategorized`
   group for links no lesson owns.
5. **Module-description links are attributed to every lesson in that module** — a link that
   governs twelve lessons should not look like it belongs to none.
6. **Dead and gated links stay.** A dead link is a finding, not a row to delete.

## Column contract

| Column | Meaning |
|---|---|
| Anchor text | The link text exactly as the course wrote it |
| URL | Verbatim |
| Type | From the `external_links[].type` vocabulary in `_system/manifest.schema.json` |
| Lessons | `[[NN - Title]]` wikilink per depending lesson |
| Access | `public` (opens with no extra auth) / `gated` (separate account, purchase or request) / `unknown` (not verified) / `dead` (404 or removed) |
| Notes | Where it was found, occurrence count, and anything the manifest flagged |

---
""".strip()
    return fm + "\n\n" + body + "\n"


# ---------------------------------------------------------------------------
# Output B — the localization work order
# ---------------------------------------------------------------------------

@dataclass
class Candidate:
    rec: LinkRecord
    score: int
    priority: str
    reasons: list[str]


def notes_readme_glob(layout: NoteLayout) -> str:
    """The glob matching every lesson synthesis, for whichever layout this corpus is on."""
    base = layout.base.relative_to(layout.corpus_root)
    return f"{base}/*/*/README.md" if layout.nest else f"{base}/*/README.md"


def load_syntheses(corpus_root: Path, records: OrderedDict[str, LinkRecord],
                   layout: NoteLayout) -> dict[str, str]:
    """Read each depending lesson's synthesis once. Missing ones are simply absent."""
    slugs: set[str] = set()
    for rec in records.values():
        slugs.update(rec.all_lessons)
    texts: dict[str, str] = {}
    for slug in sorted(slugs):
        readme = note_dir(corpus_root, slug, layout) / "README.md"
        if readme.exists():
            texts[slug] = readme.read_text(errors="replace")
    missing = len(slugs) - len(texts)
    if missing:
        logging.warning(
            "%d depending lesson(s) have no synthesis yet — their links are scored on type and "
            "reuse alone, and their wikilinks will not resolve until Phase 7 finishes.", missing)
    return texts


def _mentions(text: str, needles: list[str]) -> list[tuple[int, int]]:
    """(offset, length) of every place a needle occurs. Case-insensitive."""
    hits: list[tuple[int, int]] = []
    low = text.lower()
    for needle in needles:
        if not needle or len(needle) < 4:
            continue  # too short to be a meaningful match ("here", "link")
        probe = needle.lower()
        start = 0
        while True:
            i = low.find(probe, start)
            if i < 0:
                break
            hits.append((i, len(probe)))
            start = i + len(probe)
    return hits


def score_candidate(rec: LinkRecord, syntheses: dict[str, str],
                    exercise_words: list[str]) -> Candidate:
    """Apply H1 + H2 + H3 and record, in plain words, which of them fired."""
    reasons: list[str] = []
    score = 0

    # H1 — type.
    weight = TYPE_WEIGHT.get(rec.link_type, 0)
    score += weight
    if weight >= 3:
        reasons.append(f"`{rec.link_type}` is a document/container type (localizable)")
    elif weight == 1:
        reasons.append(f"`{rec.link_type}` is a recording (capturable, not fillable)")
    else:
        reasons.append(f"`{rec.link_type}` is a reference or signup (probably nothing to localize)")

    # H2 — proximity to exercise language in the lessons that depend on it.
    mentioned_in: list[str] = []
    exercise_in: list[str] = []
    for slug in rec.all_lessons:
        text = syntheses.get(slug)
        if not text:
            continue
        offsets = _mentions(text, [rec.url] + rec.anchor_texts)
        if not offsets:
            continue
        mentioned_in.append(slug)
        low = text.lower()
        for i, length in offsets:
            # The mention itself is cut out of the window. An anchor text like "Offer Template"
            # contains an exercise keyword, so leaving it in would let every such link vouch for
            # itself — the signal we want is the surrounding PROSE using that vocabulary.
            before = low[max(0, i - PROXIMITY_WINDOW_CHARS):i]
            after = low[i + length: i + length + PROXIMITY_WINDOW_CHARS]
            window = before + " " + after
            if any(w in window for w in exercise_words):
                exercise_in.append(slug)
                break
    if exercise_in:
        score += 2
        reasons.append("exercise/worksheet language near its mention in "
                       + ", ".join(f"[[{s}]]" for s in exercise_in[:3])
                       + ("…" if len(exercise_in) > 3 else ""))
    elif mentioned_in:
        score += 1
        reasons.append("named in the synthesis of "
                       + ", ".join(f"[[{s}]]" for s in mentioned_in[:3])
                       + ("…" if len(mentioned_in) > 3 else ""))

    # H3 — reuse. Counted over DIRECT lesson links only. A module-description link is inherited
    # by every lesson in its module, so counting inherited lessons here would hand every
    # module-level link a top score for free — a false signal, not a real one.
    direct = len(rec.direct_lessons)
    if direct >= 3:
        score += 2
        reasons.append(f"linked directly by {direct} lessons")
    elif direct == 2:
        score += 1
        reasons.append("linked directly by 2 lessons")
    elif direct == 0 and rec.inherited_lessons:
        reasons.append(f"module-level link inherited by {len(rec.inherited_lessons)} lessons "
                       "(no per-lesson dependency recorded)")

    if rec.access == "dead":
        reasons.append("**flagged dead in the manifest** — verify before attempting a fetch")
    elif rec.access == "gated":
        reasons.append("gated — a fetching agent may be stopped by an access wall")

    priority = next(p for threshold, p in PRIORITY_BANDS if score >= threshold)
    return Candidate(rec=rec, score=score, priority=priority, reasons=reasons)


def _resource_name(rec: LinkRecord) -> str:
    """Operator-facing name: the course's own anchor text, else something derived from the URL."""
    if rec.anchor_texts and rec.anchor_texts[0]:
        return rec.anchor_texts[0]
    tail = rec.url.rstrip("/").split("/")[-1].split("?")[0]
    return tail or rec.url


def _fallback_slug(rec: LinkRecord) -> str:
    """A readable, COLLISION-FREE filename stem for a link with no usable anchor text.

    The previous fallback kebab'd the whole URL and truncated at a fixed width, which produced
    instructions to a future agent to create files literally named

        httpsdrivegooglecomdriveu3folders1kdvh8lf32cylporg4cc_i73mio

    and — because the truncation happened before the distinguishing part of the id — made any two
    Drive resources sharing a URL prefix collide onto one filename. The work order was telling
    someone to overwrite one resource with another.

    So: name it after its host and type, and append a short digest of the full URL. The digest is
    what guarantees uniqueness; the rest is for a human scanning the column.
    """
    host = urlparse(rec.url).netloc.lower()
    for prefix in ("www.", "docs.", "drive."):
        host = host[len(prefix):] if host.startswith(prefix) else host
    host = kebab(host.rsplit(".", 1)[0] if "." in host else host)[:24] or "resource"
    digest = hashlib.sha1(rec.url.encode("utf-8")).hexdigest()[:8]
    kind = kebab(rec.link_type or "")[:20]
    return "-".join(p for p in (host, kind, digest) if p)


def _usable_anchor(rec: LinkRecord) -> str | None:
    """The course's own name for this resource, when it actually names it.

    A bare URL pasted into lesson prose is harvested with the URL as its own anchor text (the
    appendix records anchor text verbatim, deliberately, and must keep doing so). But as a FILENAME
    it is useless: kebab-casing it produces
    `httpsdrivegooglecomdriveu3folders1kdvh8lf32cylporg4cc_i73mio`, and truncating that at a fixed
    width cuts off exactly the part that distinguishes one Drive resource from another. Anchor text
    that is just the URL is not a name, so it does not count as one here.
    """
    for a in rec.anchor_texts or []:
        a = (a or "").strip()
        if a and not a.lower().startswith(("http://", "https://", "www.")):
            return a
    return None


def suggest_local_path(rec: LinkRecord, config: Config, layout: NoteLayout) -> str:
    """Co-locate with the single depending lesson; otherwise park it in the shared directory."""
    anchor = _usable_anchor(rec)
    name = (kebab(anchor)[:60] if anchor else "") or _fallback_slug(rec)
    ext = TYPE_EXTENSION.get(rec.link_type, "")
    leaf = f"{name}/" if rec.link_type in FOLDER_TYPES else (f"{name}.{ext}" if ext else name)

    lessons = rec.all_lessons
    if len(lessons) == 1:
        return f"{layout.note_dir(lessons[0]).relative_to(layout.corpus_root)}/{leaf}"
    localized = str(config.get("resources.localized_dir", "resources/localized")).rstrip("/")
    return f"{localized}/{leaf}"


def render_localization(candidates: list[Candidate], config: Config, today: str,
                        layout: NoteLayout) -> str:
    localized = str(config.get("resources.localized_dir", "resources/localized")).rstrip("/")
    p0 = sum(1 for c in candidates if c.priority == "P0")
    p1 = sum(1 for c in candidates if c.priority == "P1")
    p2 = sum(1 for c in candidates if c.priority == "P2")

    out: list[str] = [
        "## Candidates",
        "",
        f"> **UNREVIEWED — do not act on this table yet.** {len(candidates)} candidate(s) "
        f"({p0} P0, {p1} P1, {p2} P2). Priorities were assigned by the three mechanical "
        "heuristics below, by a script that has not read the course and cannot tell crucial from "
        "incidental. A human or an agent must review and prune this table before any fetching "
        f"starts. Generated {today} by `_system/scripts/10_build_resources.py`; "
        "**nothing was downloaded**.",
        "",
        "### How these priorities were computed (audit this)",
        "",
    ]

    doc_types = ", ".join(f"`{t}`" for t, w in sorted(TYPE_WEIGHT.items()) if w >= 3)
    rec_types = ", ".join(f"`{t}`" for t, w in sorted(TYPE_WEIGHT.items()) if w == 1)
    out += _table(
        ["Heuristic", "Signal", "Points"],
        [
            ["H1 type", f"document / container type ({doc_types})", "+3"],
            ["H1 type", f"recording ({rec_types})", "+1"],
            ["H1 type", "article, book, docs, community, tool-signup, other", "+0"],
            ["H2 proximity",
             "a depending lesson's synthesis mentions the URL or anchor text within "
             f"{PROXIMITY_WINDOW_CHARS} characters of exercise/worksheet vocabulary", "+2"],
            ["H2 proximity", "mentioned in a synthesis, but not near that vocabulary", "+1"],
            ["H3 reuse", "linked directly by 3+ lessons", "+2"],
            ["H3 reuse", "linked directly by 2 lessons", "+1"],
        ])
    bands = ", ".join(f"`{p}` at score >= {t}" for t, p in PRIORITY_BANDS)
    out += [
        "",
        f"Bands: {bands}.",
        "",
        "Known blind spots, stated so nobody mistakes this for judgment: a lesson whose synthesis "
        "does not name a link still scores 0 on H2 even if the link is essential; "
        "module-description links score 0 on H3 by design (they are inherited by every lesson in "
        "the module, which would otherwise inflate them); and no URL was opened, so `Access` is "
        "only as good as the manifest.",
        "",
        "### What to do with this table",
        "",
        "1. **Prune first.** Delete the rows that are not worth local copies — signups, stable "
        "public documentation, book recommendations, anything already fully captured in a "
        "transcript. A short reviewed table beats a long generated one.",
        "2. **Re-rank by hand.** The heuristics cannot see that one spreadsheet is the spine of "
        "the course and another is a throwaway example.",
        "3. **Then fetch, top to bottom**, P0 first. Confirm scope with the operator before "
        "bulk-downloading any folder — folders are routinely larger than they look.",
        "4. **Preserve the original filename** in a note even when saving under a different local "
        "name, so provenance survives.",
        "5. **After fetching**, add the local relative link to the depending lesson's resources "
        "section and record the resolved path here. Never overwrite an existing localized file "
        "without being asked.",
        "6. **Report rot.** A newly-dead resource is worth telling the operator about — it may "
        "still be recoverable from the course platform itself.",
        "7. **Check the terms that apply to anything you fetch.** These are third-party "
        "resources; what you may do with a local copy is governed by wherever it came from, "
        "not by this page.",
        "",
        f"Suggested paths follow one convention: co-locate with the lesson when exactly one "
        f"lesson depends on the resource, otherwise `{localized}/`.",
        "",
    ]

    if not candidates:
        out += ["_No candidates — the manifest recorded no external links._", ""]
        return "\n".join(out)

    header = ["#", "Resource", "Type", "Priority", "Why (heuristic)", "Depended on by",
              "URL", "Access", "Suggested local path", "Fetch method"]
    rows = []
    for n, cand in enumerate(candidates, start=1):
        rec = cand.rec
        rows.append([
            str(n),
            _cell(_resource_name(rec)),
            _cell(rec.link_type),
            f"{cand.priority}",
            _cell("; ".join(cand.reasons)),
            _wikilinks(rec.all_lessons),
            _cell(rec.url),
            _cell(rec.access),
            _cell(suggest_local_path(rec, config, layout)),
            _cell(TYPE_FETCH_METHOD.get(rec.link_type, DEFAULT_FETCH_METHOD)),
        ])
    out += _table(header, rows)
    out.append("")
    return "\n".join(out)


def localization_preamble(config: Config, today: str, resource_count: int,
                          layout: NoteLayout) -> str:
    # Provenance must name the layout actually in use, not a literal that goes stale.
    notes_glob = notes_readme_glob(layout)
    localized = str(config.get("resources.localized_dir", "resources/localized")).rstrip("/")
    fm = frontmatter(
        "localization_index", config,
        type_="work_order",
        extra={
            "derived_from": ["_system/manifest.json", str(notes_glob)],
            "generated_by": "_system/scripts/10_build_resources.py",
            "consumed_by": "a later agent, on demand — this phase downloads nothing",
            "review_required": True,
            "reviewed_by": None,
            "reviewed_at": None,
            "resource_count": resource_count,
        },
        tags=["resources", "localization", "worklist", "agent-actionable", "needs-review"],
        today=today,
    )
    body = f"""
# Localization Candidates — ranked work order

> **This page is a work order, not a record of work done — and it is UNREVIEWED.**
> It lists the external resources that *might* be worth pulling to local disk, so they are
> searchable in Obsidian and readable by future agents. Priorities were assigned by mechanical
> heuristics (stated in full below the marker), **not** by judgment. Review and prune before
> acting. **Phase 10 downloads nothing**; a later agent does the fetching.

## How this differs from the link appendix

[[link-appendix]] is exhaustive and unopinionated: every external link in the course, preserved.
This page is the candidate subset plus the operational detail a fetching agent needs. Because the
script cannot tell crucial from incidental, it emits every candidate and ranks them rather than
silently dropping any — pruning is the reviewer's job, and an over-long table is a cheaper
failure than a missing row.

## What a reviewer should keep

Keep a row if **at least one** of these is true:

1. **A lesson's exercise cannot be completed without it** — a template to fill in, a sheet to
   copy, a checklist to work through.
2. **It is the substance of a lesson** — the lesson walks through the document, so the transcript
   alone is close to useless without it.
3. **It is reusable working material** the operator will return to after finishing the course.
4. **It is at material risk of disappearing** — third-party drives and wikis rot, and part of the
   course's value lives in them.

Delete a row if it is a signup link, stable public product documentation, a book recommendation,
a community invite, or a link whose content the transcript already fully captures.

## Priority vocabulary

| Priority | Meaning |
|---|---|
| `P0` | Blocking — a lesson's core exercise is impossible without it |
| `P1` | Important — materially improves fulfillment; reusable working material |
| `P2` | Nice to have — worth archiving against link rot, not needed to progress |

## Column contract

- **Resource** — the course's own name for it where one exists, else derived from the URL.
- **Type** — the `external_links[].type` vocabulary from `_system/manifest.schema.json`.
- **Why** — which heuristics fired. Replace with a real reason when you review the row.
- **Depended on by** — `[[NN - Title]]` per lesson. This is what makes a row auditable.
- **URL** — verbatim.
- **Access** — `public` / `gated` / `unknown` / `dead`. A gated or dead row still has value: it
  tells the fetching agent to stop and report rather than thrash.
- **Suggested local path** — `notes/<notes_dir>/…/<NN - Title>/…` when exactly one lesson depends on
  it; `{localized}/…` when several do. An extension the script could not infer is left off.
- **Fetch method** — concretely how, so the later agent does not have to work it out.

---
""".strip()
    return fm + "\n\n" + body + "\n"


# ---------------------------------------------------------------------------
# Writing — preserve everything above the marker
# ---------------------------------------------------------------------------

_FM_BLOCK = re.compile(r"\A---\n(.*?\n)---\n", re.DOTALL)


def update_frontmatter_scalars(text: str, updates: dict[str, object]) -> str:
    """Rewrite a few top-level frontmatter scalars inside an otherwise untouched preamble.

    The preamble is the operator's, but `updated:` and the count fields are machine-owned facts
    that would be stale lies if we preserved them verbatim. Only top-level `key: value` lines are
    touched; nested blocks and prose are never parsed.
    """
    m = _FM_BLOCK.match(text)
    if not m:
        return text
    block = m.group(1)
    lines = block.split("\n")
    for key, value in updates.items():
        rendered = f"{key}: {'null' if value is None else value}"
        pattern = re.compile(rf"^{re.escape(key)}\s*:.*$")
        for i, line in enumerate(lines):
            if pattern.match(line):
                lines[i] = rendered
                break
        else:
            # Insert before the trailing empty element left by the split, i.e. at block end.
            insert_at = len(lines) - 1 if lines and lines[-1] == "" else len(lines)
            lines.insert(insert_at, rendered)
    return "---\n" + "\n".join(lines) + "---\n" + text[m.end():]


def write_page(target: Path, builtin_preamble: str, generated: str, *,
               fm_updates: dict[str, object], force: bool, dry_run: bool) -> str:
    """Write `preamble + marker + generated`. Returns the action taken, for the stats line."""
    action = "created"
    preamble = builtin_preamble

    if target.exists() and not force:
        existing = target.read_text(errors="replace")
        if GENERATED_MARKER in existing:
            # Cut at the FIRST occurrence: notes belong above the marker, and anything below it
            # is ours to replace.
            preamble = existing.split(GENERATED_MARKER, 1)[0]
            action = "regenerated"
        else:
            # An older or hand-written version of this page. Keeping ALL of it as the preamble is
            # lossless, which matters more here than tidiness — the operator may have written
            # these words. The warning tells them how to tidy it themselves.
            preamble = existing
            action = "regenerated (adopted pre-existing content as preamble)"
            logging.warning(
                "%s has no %s marker. Keeping its entire current content as the preamble and "
                "appending the generated block after it. Move the marker to wherever you want "
                "the generated block to start, or re-run with --force to replace the preamble "
                "with this script's built-in one.", target, GENERATED_MARKER)
    elif target.exists() and force:
        action = "rewritten (--force: built-in preamble restored)"

    # A preserved preamble that has lost its frontmatter block is damaged, not customized —
    # the page would fail Phase 11's frontmatter check. Fall back to the built-in preamble rather
    # than writing a file we know is non-conformant.
    if not _FM_BLOCK.match(preamble):
        logging.warning("%s has no frontmatter block above the marker — falling back to the "
                        "built-in preamble. Anything you had written there is in git, not here.",
                        target)
        preamble = builtin_preamble
        action += " (preamble repaired)"

    preamble = update_frontmatter_scalars(preamble, fm_updates)
    content = preamble.rstrip() + "\n\n" + GENERATED_MARKER + "\n\n" + generated.rstrip() + "\n"

    if dry_run:
        logging.info("DRY-RUN would write %s (%d bytes, %s)", target, len(content), action)
        return f"dry-run ({action})"

    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content)
    logging.info("Wrote %s (%d bytes, %s)", target, len(content), action)
    return action


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    add_common_args(parser)
    args = parser.parse_args()
    resolve_paths(args)
    configure_logging(args.verbose)

    if args.list_todo:
        logging.info("--list-todo does not apply: P10 derives corpus-wide resource pages in one pass, "
                     "so it has no per-lesson worklist.")
        return 0

    config = Config.load(args.config)

    if not config.get("resources.capture_external_links", True):
        logging.info("Phase 10 skipped: resources.capture_external_links is false in "
                     "course.config.json. Set it to true if this course links out at all.")
        return 0

    build_appendix = bool(config.get("resources.build_link_appendix", True))
    build_localization = bool(config.get("resources.build_localization_index", True))
    if not (build_appendix or build_localization):
        logging.info("Phase 10 skipped: both resources.build_link_appendix and "
                     "resources.build_localization_index are false.")
        return 0

    if args.only:
        # Both outputs are corpus-wide aggregates. Honoring --only would write a page that
        # silently describes one lesson while claiming to describe the course, which is worse
        # than ignoring the flag.
        logging.warning("--only '%s' ignored: Phase 10 builds corpus-wide pages and is always "
                        "a full rewrite.", args.only)

    manifest = load_manifest(args.manifest)
    lock = PhaseLock(args.corpus_root, "P10 resources").__enter__()
    atexit.register(lock.__exit__, None, None, None)
    layout = NoteLayout(args.corpus_root, config, manifest)
    records, harvest = collect_links(manifest, config)
    today = date.today().isoformat()

    ordered_modules = module_order(manifest, config)
    module_numbers = {m.get("title"): m.get("module_number")
                      for m in (manifest.get("modules") or []) if m.get("title")}

    if harvest["empty_url"]:
        logging.warning("%d external_links entry/entries had an empty url and were dropped. "
                        "Check Phase 1 extraction.", harvest["empty_url"])
    logging.info("Harvested %d unique URL(s) from %d occurrence(s) "
                 "(lesson=%d module=%d course=%d non-lesson-page=%d).",
                 len(records), sum(r.occurrences for r in records.values()),
                 harvest["lesson_links"], harvest["module_links"],
                 harvest["course_links"], harvest["page_links"])

    stats = {"appendix": "skipped (disabled in config)",
             "localization": "skipped (disabled in config)",
             "candidates": 0}
    failed = False

    # -- Output A --------------------------------------------------------
    if build_appendix:
        body = render_appendix(records, ordered_modules, module_numbers, today)
        try:
            stats["appendix"] = write_page(
                args.corpus_root / APPENDIX_REL,
                appendix_preamble(config, today, len(records)),
                body,
                fm_updates={"updated": today, "link_count": len(records)},
                force=args.force, dry_run=args.dry_run)
        except OSError as e:
            logging.error("Could not write %s: %s", args.corpus_root / APPENDIX_REL, e)
            stats["appendix"] = "FAILED"
            failed = True

    # -- Output B --------------------------------------------------------
    if build_localization:
        exercise_words = [w.lower() for w in
                          (config.get("resources.exercise_keywords")
                           or DEFAULT_EXERCISE_KEYWORDS)]
        syntheses = load_syntheses(args.corpus_root, records, layout)
        # Same-platform links are not third-party resources to pull to disk — they are the course
        # pointing at itself. Including them told a future agent to "download" the course's own
        # in-app tooling. They stay in the exhaustive appendix (which is a record of every link,
        # verbatim) and are excluded from the WORK ORDER, which is a list of things to fetch.
        localizable = [rec for rec in records.values() if not rec.same_platform]
        excluded_same_platform = len(records) - len(localizable)
        if excluded_same_platform:
            logging.info("Excluded %d link(s) pointing back into the course platform from the "
                         "localization work order (they remain in the appendix).",
                         excluded_same_platform)
        candidates = [score_candidate(rec, syntheses, exercise_words)
                      for rec in localizable]
        # P0 first; within a band, course order, then URL for determinism.
        band_rank = {p: i for i, (_, p) in enumerate(PRIORITY_BANDS)}
        candidates.sort(key=lambda c: (band_rank[c.priority], -c.score,
                                       c.rec.first_lesson_number, c.rec.url))
        stats["candidates"] = len(candidates)
        body = render_localization(candidates, config, today, layout)
        try:
            stats["localization"] = write_page(
                args.corpus_root / LOCALIZE_REL,
                localization_preamble(config, today, len(candidates), layout),
                body,
                fm_updates={"updated": today, "resource_count": len(candidates),
                            "review_required": "true"},
                force=args.force, dry_run=args.dry_run)
        except OSError as e:
            logging.error("Could not write %s: %s", args.corpus_root / LOCALIZE_REL, e)
            stats["localization"] = "FAILED"
            failed = True

    logging.info(
        "Phase 10 done. unique_urls=%d occurrences=%d modules=%d candidates=%d "
        "appendix=%s localization=%s",
        len(records), sum(r.occurrences for r in records.values()),
        len(ordered_modules), stats["candidates"],
        stats["appendix"], stats["localization"])
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
