#!/usr/bin/env python3
"""Phase 9 (Index) — build every navigational artifact in the corpus from the manifest and the
syntheses.

Writes, idempotently:
  notes/<notes_dir>/README.md                    course index: one row per module
  notes/<notes_dir>/<NN - Module>/README.md      module index: one row per lesson  (when nested)
  README.md (between the TOC markers)            the corpus front door

DESIGN RULE — course identity is a value, never structure (see course.config.json and
_common.py). The reference implementation this script was adapted from hardcoded one course's
section names in a `section_order()` function and located the TOC to rewrite by matching two
exact heading strings ('## 3. Table of Contents' / '## 4. Directory Map'). Neither generalizes:
- Section/module names come from `_common.module_order()`, which reads `structure.module_order`
  from course.config.json (falling back to manifest order, then first-seen) — never a list here.
- The TOC's location is marked with `<!-- BEGIN:TOC -->` / `<!-- END:TOC -->` rather than inferred
  from heading text, which breaks the moment an operator retitles a heading. Missing markers are a
  refusal to run, not a guess — silently corrupting an operator's README is the worse failure.
- The summary heading ('## TL;DR' in every shipped variant) is READ FROM THE ACTIVE TEMPLATE via
  `_common.template_sections()`, not hardcoded. It used to be a literal, while the template
  explicitly invites an operator to write a fourth variant; one without that exact heading would
  have yielded '_no TL;DR found_' on every row of the index, with this script still exiting 0.

WHY THE PER-LESSON TOC IS NOT IN THE ROOT README ANY MORE. It was, and on a 470-lesson course that
made the corpus front door 155,895 bytes — about 40K tokens an agent spends before reading a single
lesson, and `zip-wiki.sh` ships it as context. The root README is now a map: one row per module,
with the lesson rows in the module indexes this script also writes. Same information, one level
down, reachable in one hop.

Idempotent: rewrites the marked block and regenerates the index files on every run. Everything else
in README.md is left untouched apart from `updated:`, `status:` and `version:`, which this script
owns because it is the only thing that knows whether the corpus is complete.

Usage:
  python 09_build_index.py
  python 09_build_index.py --dry-run
"""
from __future__ import annotations

import argparse
import atexit
import logging
import re
import sys
from datetime import date
from pathlib import Path

from _common import (
    Config,
    Lesson,
    NoteLayout,
    PhaseLock,
    add_common_args,
    configure_logging,
    format_timestamp,
    frontmatter,
    iter_lessons,
    load_manifest,
    module_order,
    resolve_paths,
    template_path,
    template_sections,
    update_frontmatter,
)

_BEGIN_MARKER = "<!-- BEGIN:TOC -->"
_END_MARKER = "<!-- END:TOC -->"

_PENDING_MARKERS = ("_synthesis pending_", "_no TL;DR found_")

# Used only when the active template declares no sections at all (a corpus whose template predates
# the section markers). Named rather than silent, so the fallback is visible in the logs.
_FALLBACK_SUMMARY_HEADING = "TL;DR"


def extract_summary(readme_path: Path, heading: str) -> str:
    """First sentence of a lesson synthesis's summary section, or a pending placeholder."""
    if not readme_path.exists():
        return "_synthesis pending_"
    text = readme_path.read_text()
    pattern = rf"##\s*{re.escape(heading)}\s*\n+(.+?)(\n#{{1,6}}\s|\n---|\Z)"
    match = re.search(pattern, text, re.DOTALL)
    if not match or not match.group(1).strip():
        return "_no TL;DR found_"
    block = match.group(1).strip()
    return re.split(r"(?<=[.!?])\s+", block)[0].strip()


def _is_pending(line: str) -> bool:
    return any(marker in line for marker in _PENDING_MARKERS)


def _runtime(lessons: list[Lesson]) -> str:
    total = sum(l.duration_seconds or 0 for l in lessons)
    return format_timestamp(total) if total else "—"


def lesson_row(lesson: Lesson, summary: str, extracted: bool = True) -> str:
    """One lesson, as a table row.

    The wikilink is BARE — `[[<slug>]]`, never `[[notes/<dir>/<module>/<slug>|<slug>]]`. It used to
    carry the full path, which meant 470 generated links had to be rewritten the moment the layout
    changed, and would have to be rewritten again by any renderer that computes its own URLs. A bare
    link resolves by basename at any depth (slugs are unique — the gate enforces it), so it survives
    the course being reorganized above the lesson, which is the invariant the corpus documents.
    """
    duration = lesson.duration or "—"
    locked = " **(locked)**" if lesson.locked else ""
    if not extracted:
        # A lesson the corpus does not cover has no note to link to. Rendering it as a wikilink
        # would manufacture an orphan — and a corpus with a declared partial scope would fail its
        # own gate for being honest about what it contains. Listed as plain text so a reader still
        # learns the lesson exists, with the reason it is not here.
        return f"| {lesson.slug} | {duration} | _not extracted — outside this corpus's scope_ |"
    return f"| [[{lesson.slug}]]{locked} | {duration} | {summary} |"


def build_module_index(title: str, number: int | None, lessons: list[Lesson],
                       summaries: dict[str, str], config: Config,
                       prev_mod: str | None, next_mod: str | None,
                       in_scope: set[int]) -> str:
    """A module's README: what it covers, how long it is, and every lesson in order."""
    present = [l for l in lessons if l.lesson_number in in_scope]
    pending = sum(1 for l in present if _is_pending(summaries.get(l.slug, "")))
    tags = [t for t in (config.module_tag(title), "module-index") if t]
    fm = frontmatter(
        "module_index", config, type_="module",
        extra={
            "display_name": title,
            "module": {"number": number, "title": title,
                       "lesson_count": len(lessons), "runtime": _runtime(lessons)},
            "summary": f"{len(lessons)} lessons, {_runtime(lessons)} of material.",
        },
        tags=tags)

    out = [fm, "", f"# {number:02d} — {title}" if number else f"# {title}", ""]
    scope_note = (f" · _{len(present)} extracted_" if len(present) != len(lessons) else "")
    out.append(f"**{len(lessons)} lesson{'s' if len(lessons) != 1 else ''} · "
               f"{_runtime(lessons)} of material**" + scope_note
               + (f" · _{pending} pending synthesis_" if pending else ""))
    out += ["", "| Lesson | Length | What it covers |", "|---|---|---|"]
    out += [lesson_row(l, summaries.get(l.slug, "—"), l.lesson_number in in_scope)
            for l in lessons]
    out += ["", "---", ""]

    nav = []
    if prev_mod:
        nav.append(f"← Previous module: [[{prev_mod}]]")
    if next_mod:
        nav.append(f"Next module: [[{next_mod}]] →")
    if nav:
        out += [" · ".join(nav), ""]
    out += [f"Up: [[README|all modules]] · [[../../README|corpus home]]", ""]
    return "\n".join(out)


def build_course_index(groups: list[tuple[str, int | None, list[Lesson]]],
                       summaries: dict[str, str], config: Config, layout: NoteLayout,
                       nested: bool) -> str:
    """notes/<notes_dir>/README.md — the course, one row per module."""
    all_lessons = [l for _, _, ls in groups for l in ls]
    pending = sum(1 for l in all_lessons if _is_pending(summaries.get(l.slug, "")))
    fm = frontmatter(
        "directory_index", config,
        extra={"display_name": str(config.get("course.title") or "Course"),
               "summary": (f"{len(all_lessons)} lessons across {len(groups)} modules, "
                           f"{_runtime(all_lessons)} of material.")},
        tags=["directory-index", "course"])

    out = [fm, "", f"# {config.get('course.title') or 'Course'}", ""]
    out.append(f"**{len(all_lessons)} lessons · {len(groups)} modules · "
               f"{_runtime(all_lessons)} of material**"
               + (f" · _{pending} pending synthesis_" if pending else ""))
    out += ["",
            "Each module below is a directory; each lesson inside it is a directory holding its "
            "synthesis (`README.md`) and the transcript it was written from.", ""]
    out += ["| # | Module | Lessons | Runtime |", "|---|---|---|---|"]
    for title, number, lessons in groups:
        name = layout.module_dir_name(number, title)
        # BARE link to the module directory: collect_link_targets() indexes a directory
        # name as a stand-in for its README, so this resolves from anywhere in the corpus and
        # survives the tree being reorganized. A path-qualified link would not.
        link = f"[[{name}\\|{title}]]" if (nested and name) else title
        out.append(f"| {number if number else '—'} | {link} | {len(lessons)} | "
                   f"{_runtime(lessons)} |")
    out += ["", f"_Totals: {len(all_lessons)} lessons, {_runtime(all_lessons)}._", ""]
    out += ["---", "", "Up: [[../README|notes]] · [[../../README|corpus home]]", ""]
    return "\n".join(out)


def build_root_toc(groups: list[tuple[str, int | None, list[Lesson]]],
                   summaries: dict[str, str], layout: NoteLayout,
                   nested: bool) -> tuple[str, int, int]:
    """The block between the TOC markers in the root README: a map, not a listing."""
    all_lessons = [l for _, _, ls in groups for l in ls]
    missing = sum(1 for l in all_lessons if _is_pending(summaries.get(l.slug, "")))
    if not all_lessons:
        return "_No lessons in the manifest yet — run Phase 1 (Manifest)._", 0, 0

    out = ["| # | Module | Lessons | Runtime |", "|---|---|---|---|"]
    for title, number, lessons in groups:
        name = layout.module_dir_name(number, title)
        if nested and name:
            link = f"[[{name}\\|{title}]]"
        else:
            link = title or "(Other)"
        out.append(f"| {number if number else '—'} | {link} | {len(lessons)} | "
                   f"{_runtime(lessons)} |")
    out += ["", f"**{len(all_lessons)} lessons · {_runtime(all_lessons)} of material**"
                + (f" · _{missing} pending synthesis_" if missing else ""), ""]
    out.append("Full lesson listings live in each module's index above; "
               "[[notes/README|notes]] explains the two ways in.")
    return "\n".join(out), len(all_lessons), missing


def group_lessons(manifest: dict, config: Config) -> list[tuple[str, int | None, list[Lesson]]]:
    """(module_title, module_number, lessons) in course order.

    The module NUMBER comes from the lessons themselves, never from a title's index in
    structure.module_order — those agree in every corpus today and nothing enforces it.
    """
    lessons = sorted(iter_lessons(manifest), key=lambda l: l.lesson_number or 0)
    by_title: dict[str | None, list[Lesson]] = {}
    for lesson in lessons:
        by_title.setdefault(lesson.module_title, []).append(lesson)

    ordered = list(module_order(manifest, config))
    for title in by_title:
        if title not in ordered:
            ordered.append(title)

    groups = []
    for title in ordered:
        group = by_title.get(title)
        if not group:
            continue
        numbers = {l.module_number for l in group if l.module_number is not None}
        groups.append((title or "(Other)", min(numbers) if numbers else None, group))
    return groups


def write_if_changed(path: Path, content: str, dry_run: bool) -> bool:
    if path.exists() and path.read_text() == content:
        return False
    if dry_run:
        logging.info("[dry-run] Would write %s", path)
        return True
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content)
    return True


def rewrite_readme(corpus_root: Path, toc_body: str, today_str: str,
                   complete: bool, dry_run: bool) -> None:
    readme = corpus_root / "README.md"
    if not readme.exists():
        logging.error("No root README.md at %s. Phase 2 (Scaffold) creates it from the skeleton.", readme)
        sys.exit(1)
    current = readme.read_text()

    begin_count = current.count(_BEGIN_MARKER)
    end_count = current.count(_END_MARKER)
    if begin_count != 1 or end_count != 1:
        logging.error(
            "README.md must contain exactly one %s and one %s marker (found %d and %d).\n"
            "  Phase 9 only ever replaces the text between them and refuses to guess otherwise\n"
            "  — silently corrupting an operator's README is worse than refusing to run.\n"
            "  Add them around the table-of-contents section, e.g.:\n"
            "    ## Table of Contents\n    %s\n    (old content, if any)\n    %s",
            _BEGIN_MARKER, _END_MARKER, begin_count, end_count, _BEGIN_MARKER, _END_MARKER,
        )
        sys.exit(1)

    begin_idx = current.index(_BEGIN_MARKER)
    end_idx = current.index(_END_MARKER)
    if end_idx < begin_idx:
        logging.error("%s appears before %s in README.md — fix the marker order before re-running.",
                      _END_MARKER, _BEGIN_MARKER)
        sys.exit(1)

    replacement = f"{_BEGIN_MARKER}\n{toc_body}\n{_END_MARKER}"
    new = current[:begin_idx] + replacement + current[end_idx + len(_END_MARKER):]

    # count=1 + MULTILINE matches only this file's own frontmatter (lesson frontmatter lives in
    # other files entirely), so there is no risk of touching the wrong line.
    new = re.sub(r"^updated:.*$", f"updated: {today_str}", new, count=1, flags=re.MULTILINE)
    # Phase 9 owns status/version because it is the only thing that knows whether the corpus is
    # complete. A finished, gate-passing corpus was still declaring `status: scaffolding` and
    # `version: 0.1`, and the gate checked only that the keys were PRESENT, never that they
    # were TRUE.
    new = re.sub(r"^status:.*$", f"status: {'active' if complete else 'scaffolding'}",
                 new, count=1, flags=re.MULTILINE)
    if complete:
        new = re.sub(r"^version:\s*0\.1\s*$", "version: 1.0", new, count=1, flags=re.MULTILINE)

    if dry_run:
        logging.info("[dry-run] Would rewrite %s (%d -> %d bytes).", readme, len(current), len(new))
        return
    readme.write_text(new)
    logging.info("Wrote %s (%d bytes)", readme, len(new))


def enrich_lesson_frontmatter(lesson: Lesson, path: Path, summary: str,
                              module_dir: str | None, prev_slug: str | None,
                              next_slug: str | None, dry_run: bool) -> bool:
    """Put the navigational facts a reader or a renderer needs INTO the lesson's own frontmatter.

    Three of these existed only as a by-product of building the index, which meant they were
    reachable only by reading the index:

      display_name  OCP's own title field. The eventual renderer's content loader reads OCP
                    vocabulary, and the default Fumadocs page schema — which requires `title` —
                    was measured silently dropping 271 of 322 real files while the build exited 0.
                    A note that says what it is called is the cheapest possible insurance.
      summary       the one-liner. It lived only inside the generated TOC, so an agent answering a
                    question had to parse a 156 KB index to learn what a lesson was about. In
                    frontmatter it is greppable, and it is what a renderer shows as a description.
      prev/next     course order, as data rather than as prose in a Related Lessons section.

    Frontmatter is machine-owned (see `update_frontmatter`), so rewriting these on every Phase 9 run
    cannot disturb the synthesis body an agent wrote.
    """
    if summary.startswith("_"):          # a pending placeholder is not a summary
        summary = None
    updates = {
        "display_name": lesson.title or lesson.slug,
        "summary": summary,
        "module_dir": module_dir,
        "prev": f"[[{prev_slug}]]" if prev_slug else None,
        "next": f"[[{next_slug}]]" if next_slug else None,
    }
    if dry_run:
        return False
    return update_frontmatter(path, updates)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    add_common_args(parser)
    args = parser.parse_args()
    resolve_paths(args)
    configure_logging(args.verbose)

    if args.list_todo:
        logging.info("--list-todo does not apply: P9 indexes the whole corpus in one pass, "
                     "so it has no per-lesson worklist.")
        return 0

    if args.only:
        logging.warning("--only has no effect on Phase 9 — the index always covers the whole manifest.")

    config = Config.load(args.config)
    manifest = load_manifest(args.manifest)
    lock = PhaseLock(args.corpus_root, "P9 index").__enter__()
    atexit.register(lock.__exit__, None, None, None)
    layout = NoteLayout(args.corpus_root, config, manifest)

    sections = template_sections(template_path(args.corpus_root, config))
    heading = sections[0] if sections else _FALLBACK_SUMMARY_HEADING
    if not sections:
        logging.warning("Active synthesis template declares no sections; falling back to '## %s' "
                        "for lesson summaries.", _FALLBACK_SUMMARY_HEADING)
    logging.info("Summary heading read from the active template: '## %s'", heading)

    groups = group_lessons(manifest, config)
    scope_cfg = config.get("course.scope.lesson_numbers")
    all_nums = {l.lesson_number for _, _, ls in groups for l in ls}
    in_scope = set(scope_cfg) if scope_cfg else all_nums
    summaries = {
        l.slug: extract_summary(layout.for_lesson(l) / "README.md", heading)
        for _, _, lessons in groups for l in lessons if l.lesson_number in in_scope
    }
    nested = layout.nest

    # Enrich each lesson's own frontmatter with what the index knows.
    ordered = [l for _, _, lessons in groups for l in lessons if l.lesson_number in in_scope]
    enriched = 0
    for i, lesson in enumerate(ordered):
        mdir = layout.module_dir_name(lesson.module_number, lesson.module_title)
        if enrich_lesson_frontmatter(
                lesson, layout.for_lesson(lesson) / "README.md", summaries.get(lesson.slug, ""),
                mdir,
                ordered[i - 1].slug if i > 0 else None,
                ordered[i + 1].slug if i + 1 < len(ordered) else None,
                args.dry_run):
            enriched += 1
    if enriched:
        logging.info("Enriched frontmatter on %d lesson note(s).", enriched)

    written = 0
    if nested:
        for i, (title, number, lessons) in enumerate(groups):
            prev_mod = layout.module_dir_name(*_mod_of(groups, i - 1)) if i > 0 else None
            next_mod = (layout.module_dir_name(*_mod_of(groups, i + 1))
                        if i + 1 < len(groups) else None)
            body = build_module_index(title, number, lessons, summaries, config,
                                      prev_mod, next_mod, in_scope)
            if write_if_changed(layout.module_dir(number, title) / "README.md", body, args.dry_run):
                written += 1

    if write_if_changed(layout.base / "README.md",
                        build_course_index(groups, summaries, config, layout, nested),
                        args.dry_run):
        written += 1

    toc_body, indexed, missing = build_root_toc(groups, summaries, layout, nested)
    rewrite_readme(args.corpus_root, toc_body, date.today().isoformat(),
                   complete=(indexed > 0 and missing == 0), dry_run=args.dry_run)

    logging.info("Phase 9 done. %d module(s), %d lesson(s) indexed, %d pending, %d index file(s) written.",
                 len(groups), indexed, missing, written)
    return 0


def _mod_of(groups, i) -> tuple[int | None, str | None]:
    title, number, _ = groups[i]
    return number, title


if __name__ == "__main__":
    sys.exit(main())
