#!/usr/bin/env python3
"""Phase 8 (Concepts) — derive recurring concepts across all finished syntheses and write
notes/concepts/<Concept>.md pages that backlink every lesson discussing them.

DESIGN RULE — course identity is a value, never structure (see course.config.json and
_common.py). The reference implementation this script was adapted from hardcoded a
CONCEPT_REGISTRY of one course's vocabulary (Vision, Mastery, Flow, ...). That cannot
generalize: nobody can know a course's vocabulary before reading the course. So this script
does not ship a vocabulary at all. Instead, when `concepts.derive` is true (the default), it
runs a frequency pass over notes/**/README.md and promotes a term to a concept page
once it recurs across `concepts.min_lessons_for_page` lessons. `concepts.registry` in
course.config.json is merged OVER the derived set afterward, so an operator can force a
concept in (even below threshold) or pin its exact match patterns — derivation handles the
bulk, the registry is the curated remainder.

Candidate signal (all drawn from what the synthesis template already produces, so this works
across synthesis-template variants without caring what they call their sections):
  1. Bolded terms          — **Term**
  2. Orphan wikilinks       — [[Something]] that doesn't resolve to a lesson slug
  3. Repeated Title Case    — "Zone of Genius", "Limiting Beliefs", 2-4 word runs
phrases

Candidates are filtered against a built-in generic-word list plus `concepts.stopwords`, then
grouped by a normalized (lowercased, naively singularized) key so "Offer" and "offers"
converge into one concept counted once per lesson.

Idempotent: wipes and rewrites every *.md under notes/concepts/ (except README.md) on every
run. No skip-if-exists logic — a derived/registry-backed artifact type is meant to be cheap to
regenerate wholesale, per the framework's phase invariants.

Usage:
  python 08_extract_concepts.py
  python 08_extract_concepts.py --discover     # report-only: ranked candidates, writes nothing
  python 08_extract_concepts.py --only "01 - Introduction"   # pilot-only, see warning below
"""
from __future__ import annotations

import argparse
import atexit
import logging
import math
import re
import sys
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

from _common import (
    Config,
    NoteLayout,
    PhaseLock,
    add_common_args,
    clean_title,
    configure_logging,
    frontmatter,
    iter_lessons,
    kebab,
    load_manifest,
    note_dir,
    resolve_paths,
    template_path,
    template_sections,
    update_frontmatter,
)


# ---------------------------------------------------------------------------
# Built-in stopwords — generic English function words plus generic course/pipeline
# vocabulary that would otherwise get picked up as a "concept" on every course (module,
# lesson, worksheet, ...). `concepts.stopwords` in course.config.json is unioned with this
# list, never replaces it — an operator adds to it, doesn't have to reconstruct it.
# Kept as ONE commented constant per the framework's course-identity-is-a-value rule: this
# list is genuinely course-agnostic, so (unlike CONCEPT_REGISTRY in the reference script) it
# is safe to bake into the skeleton.
# ---------------------------------------------------------------------------
_DEFAULT_STOPWORDS: frozenset[str] = frozenset(
    w.lower()
    for w in [
        # Generic English function words. These matter most as the first/last word of a
        # candidate phrase — e.g. they reject "The Offer" (sentence-initial capital + a real
        # term) down to nothing, while still letting a real multi-word term's *interior*
        # connector ("Zone of Genius") through untouched.
        "the", "this", "that", "these", "those", "a", "an", "it", "he", "she", "they", "we",
        "you", "i", "in", "on", "at", "for", "to", "and", "but", "or", "so", "as", "if",
        "when", "while", "because", "although", "however", "therefore", "also", "thus",
        "then", "than", "of", "vs", "with", "from", "by", "is", "are", "was", "were", "be",
        "not", "no", "yes", "just", "very", "much", "more", "most", "some", "any", "all",
        # Generic pipeline / course-structure vocabulary — describes the container, not the
        # subject matter, so it recurs in every course regardless of domain.
        "module", "modules", "lesson", "lessons", "video", "videos", "course", "courses",
        "step", "steps", "chapter", "chapters", "section", "sections", "part", "parts",
        "unit", "units", "topic", "topics", "thing", "things", "people", "person",
        "overview", "introduction", "conclusion", "summary", "recap", "takeaway",
        "takeaways", "exercise", "exercises", "worksheet", "worksheets", "homework",
        "assignment", "assignments", "quiz", "quizzes", "resource", "resources", "action",
        "actions", "item", "items", "note", "notes", "quote", "quotes", "example",
        "examples", "tip", "tips", "key", "concept", "concepts", "distinction",
        "distinctions", "misconception", "misconceptions", "related", "review", "reviews",
        "transcript", "transcripts", "synthesis", "syntheses", "tldr",
    ]
)

# A candidate longer than this many words is almost always a mis-captured sentence fragment,
# not a coined term. Real concept names run 1-4 words; 5 is a deliberately generous ceiling.
_MAX_CANDIDATE_WORDS = 5

# Share of a term's mentions that must sit inside a tool-inventory section before the page is
# labelled a tool rather than an idea.
#
# This exists because Pass 01 asked whether frequency derivation produces a useful concept graph and
# the measured answer was no: of 55 derived pages on one 470-lesson course, ~38 were SaaS product
# names, 2 the publisher, 1 a guest instructor, 2 document titles — about four were the course's
# actual conceptual vocabulary. The heuristic was not broken, it was pointed at the wrong surface.
#
# Deleting the product pages would have been the wrong fix: "which lessons use Zapier" is a real
# question a reader asks. The defect was that the graph did not DISTINGUISH them, so it claimed to
# be a concept index while being mostly a tool index. So: label both, and derive the label from
# where a term appears rather than from a list of product names nobody would maintain.
#
# 0.5 sits in a genuine gap in the measured distribution: PandaDoc 75%, Google Docs 74%, HubSpot 62%
# at one end; Pattern Interrupt 0%, Lead Gen 3%, Inbox Management 6% at the other.
TOOL_SHARE_THRESHOLD = 0.5

_BOLD_RE = re.compile(r"\*\*([^*\n]{2,60})\*\*")
_WIKILINK_RE = re.compile(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]")
# 2-4 capitalized words, optionally joined by a single short lowercase connector
# ("of", "vs", "the", ...) — catches "Zone of Genius", "Limiting Beliefs", "Creator vs
# Competitor" while still requiring every content word to be capitalized like a coined term.
_TITLECASE_PHRASE_RE = re.compile(
    r"\b[A-Z][\w'’-]+(?:\s+(?:[a-z]{1,4}\s+)?[A-Z][\w'’-]+){1,3}\b"
)
# The manifest's slug shape (see manifest.schema.json: '^[0-9]{2,} - .+'). Used to recognize
# a wikilink target as "this points at a lesson, not a candidate concept" without needing the
# full slug list (useful as a defensive fallback even though we also check the real slug set).
_LESSON_SLUG_RE = re.compile(r"^\d{2,}\s*-\s*.+")


def _strip_frontmatter_and_headings(text: str) -> str:
    """Body text with YAML frontmatter and markdown headings removed.

    Without this, every synthesis's own heading names ("Key Distinctions", "Related Videos",
    "Common Misconceptions", ...) would be Title Case 2-3 word phrases appearing in literally
    every lesson — trivially clearing any min_lessons_for_page threshold and polluting the
    concept graph with the template's own scaffolding. Stripping headings generalizes across
    synthesis-template variants (§7.1 of the framework README) without needing to know what
    any given variant calls its sections.
    """
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            text = text[end + 4:]
    return "\n".join(
        line for line in text.splitlines() if not re.match(r"^\s{0,3}#{1,6}\s", line)
    )


def _clean_surface(term: str) -> str:
    return re.sub(r"\s+", " ", term).strip(" .,:;!?\"'’")


def _tokens(term: str) -> list[str]:
    return [t.lower() for t in re.findall(r"[A-Za-z']+", term)]


def normalize_key(term: str) -> str:
    """Lowercase + naive singularize, so 'Offer' and 'offers' converge to one key.

    Deliberately simple (strip a trailing 's' unless the word ends 'ss'/'us'/'is') rather than
    a real lemmatizer. A wrong call here only merges two very similar surface forms into one
    concept page — it never silently drops a real one, which is the failure mode that would
    actually matter.
    """
    t = re.sub(r"\s+", " ", term.strip().lower())
    if len(t) > 3 and t.endswith("s") and not t.endswith(("ss", "us", "is")):
        t = t[:-1]
    return t


def merge_key(term: str) -> str:
    """A key that collapses SPELLING variants of one name, not just plural/singular.

    normalize_key() only lowercases and singularizes, so it treats these as four distinct
    concepts, which is exactly what a real 470-lesson corpus produced:

        <Product> / <Pro duct> / <Product> (<PD>)   -> three pages, spacing and a parenthetical
        <Things> / <Thing>                          -> two pages, plural
        <Name> / <Name>'s                           -> two pages, possessive
        <Tool> / <Tool> Doc                         -> two pages, one a compound of the other

    Six of fifty-six pages were duplicates of another page. Dropping every non-alphanumeric
    character and any parenthetical collapses the first three groups; singularizing each token
    handles the rest. Used ONLY to detect duplicates — the display name still comes from the
    surface forms actually written in the lessons.
    """
    t = re.sub(r"\([^)]*\)", " ", term.lower())
    t = re.sub(r"['\u2019]s\b", "", t)      # possessive: "<Name>'s" collapses onto "<Name>"
    toks = [w for w in re.findall(r"[a-z0-9]+", t) if w]
    toks = [w[:-1] if len(w) > 3 and w.endswith("s") and not w.endswith(("ss", "us", "is")) else w
            for w in toks]
    return "".join(toks)


def _is_plausible(term: str, stopwords: frozenset[str]) -> bool:
    """Cheap plausibility gate applied to every raw candidate before it's counted at all."""
    term = _clean_surface(term)
    if not term or len(term) < 2 or len(term) > 60:
        return False
    toks = _tokens(term)
    if not toks or len(toks) > _MAX_CANDIDATE_WORDS:
        return False
    if len(toks) == 1:
        return toks[0] not in stopwords
    # Multi-word: only the first/last token is checked against stopwords. Interior connector
    # words ("of", "vs", "the") are allowed even though they're in the stopword set — they're
    # only disqualifying when they *lead* a phrase, which is the sentence-initial-capital
    # false-positive pattern ("The Offer...", "This Exercise...").
    return toks[0] not in stopwords and toks[-1] not in stopwords


# A bolded string that is really a MEASUREMENT, not a concept. Synthesis templates commonly bold
# figures in a "Numbers & Benchmarks"-style section, which floods the candidate pool: one real
# course produced ~3,000 candidates, almost all of them things like "~80% refund rate" and
# "~54 minutes". Those are facts about one lesson, never cross-cutting concepts, and they crowd
# out the genuine vocabulary.
_MEASUREMENT_RE = re.compile(
    r"""^(?:[~<>=+\-]|\$|\d)            # opens with a digit, currency, tilde or comparator
      | ^\W*\d+(?:[.,]\d+)?\s*%          # a bare percentage
      | \b\d+\s*(?:x|k|m|bn?|hrs?|hours?|mins?|minutes?|secs?|seconds?|days?|weeks?|
                    months?|years?|px|pt|kbps|mb|gb|words?|pages?)\b
    """,
    re.IGNORECASE | re.VERBOSE,
)


def is_measurement(term: str) -> bool:
    """True when a candidate is a figure rather than a concept."""
    if _MEASUREMENT_RE.search(term):
        return True
    digits = sum(c.isdigit() for c in term)
    return bool(term) and digits / len(term) > 0.25



def _sections_of(text: str) -> list[tuple[str, str]]:
    """[(section heading, body)] for one synthesis, so a candidate's CONTEXT is recoverable."""
    body = text
    if body.startswith("---"):
        end = body.find("\n---", 3)
        if end != -1:
            body = body[end + 4:]
    parts = re.split(r"^##\s+(.+?)\s*$", body, flags=re.M)
    out = []
    for i in range(1, len(parts) - 1, 2):
        out.append((parts[i].strip(), parts[i + 1]))
    return out


def tool_section_names(template_file: Path) -> set[str]:
    """Template sections that inventory TOOLS rather than teach ideas.

    Derived from the active template's own section list — 'Tools & Stack' in the
    business-operations variant, 'API / Config Reference' in the technical one. Nothing is
    hardcoded per course; a fourth variant naming its section something else is matched by the same
    two words, and a variant with no such section simply classifies nothing.
    """
    return {s for s in template_sections(template_file)
            if re.search(r"\btool|\bstack\b|\bconfig\b|\bapi\b", s, re.I)}


def extract_candidates(text: str, lesson_slugs: set[str], stopwords: frozenset[str]) -> set[str]:
    """Raw (not yet key-normalized) candidate concept strings found in one synthesis body."""
    body = _strip_frontmatter_and_headings(text)
    found: set[str] = set()

    for m in _BOLD_RE.finditer(body):
        term = _clean_surface(m.group(1))
        if term and is_measurement(term):
            continue          # a bolded figure is a fact about one lesson, not a concept
        if _is_plausible(term, stopwords):
            found.add(term)

    for m in _WIKILINK_RE.finditer(body):
        raw_target = m.group(1).strip()
        alias = (m.group(2) or "").strip()
        # Handle both bare `[[Slug]]` links (the synthesis template's own convention) and
        # path-prefixed `[[notes/concepts/Foo|Foo]]` links (Phase 9's convention) by checking
        # the last path segment against the known lesson slugs, and preferring the alias as
        # the human-readable label when one is given.
        last_segment = raw_target.rsplit("/", 1)[-1]
        if last_segment in lesson_slugs or _LESSON_SLUG_RE.match(last_segment):
            continue  # points at a lesson, not a concept candidate
        label = _clean_surface(alias or last_segment)
        if _is_plausible(label, stopwords):
            found.add(label)

    for m in _TITLECASE_PHRASE_RE.finditer(body):
        term = _clean_surface(m.group(0))
        if _is_plausible(term, stopwords):
            found.add(term)

    return found


def pick_display_name(surfaces: Counter) -> str:
    """Choose a concept's display name from its observed surface forms.

    We deliberately do NOT re-title-case the normalized key ourselves — the synthesis writer
    (honoring `synthesis.preserve_vocabulary`) already chose good casing, e.g. 'Zone of
    Genius'. Algorithmically title-casing the key would wrongly capitalize connector words
    ('Zone Of Genius'). Instead trust the most-common as-written form, preferring a
    title-cased one on ties (it reads better as a heading than an all-lowercase form).
    """
    def is_titlecase(s: str) -> bool:
        words = [w for w in re.split(r"\s+", s) if w]
        return bool(words) and all(w[0].isupper() for w in words if w[:1].isalpha())

    ranked = sorted(surfaces.items(), key=lambda kv: (-kv[1], not is_titlecase(kv[0]), kv[0].lower()))
    return ranked[0][0]


def write_concept_page(concepts_dir: Path, name: str, slugs: list[str], config: Config, today: str,
                       kind: str = "concept", tool_share: float | None = None) -> Path:
    from _common import frontmatter  # local import mirrors _common's own lazy import style

    filename = clean_title(name) + ".md"  # same filesystem-safety helper lessons use
    target = concepts_dir / filename
    extra = {"concept_name": name, "lesson_count": len(slugs), "kind": kind}
    if tool_share is not None:
        extra["tool_section_share"] = round(tool_share, 2)
    fm = frontmatter(
        "concept_page",
        config,
        artifact_type="note",
        type_="concept",
        extra=extra,
        tags=["concept", kind, kebab(name)],
        today=today,
    )
    noun = "use this tool" if kind == "tool" else "discuss this concept"
    blurb = ("A **tool**, not an idea — this page exists so you can find every lesson that uses it. "
             "It was classified as a tool because most of its mentions sit in the synthesis "
             "template's tool-inventory section rather than in prose."
             if kind == "tool" else
             "A recurring **idea** in this course, derived by frequency across every synthesis.")
    lines = [
        fm,
        "",
        f"# {name}",
        "",
        f"> {blurb} {len(slugs)} lesson(s) {noun}.",
        "",
        f"## Lessons that {noun}",
        "",
    ]
    for slug in slugs:
        lines.append(f"- [[{slug}]]")
    lines += [
        "",
        "---",
        "",
        "_Regenerated by `_system/scripts/08_extract_concepts.py` on every Phase 8 run — the "
        "whole file is rewritten wholesale, so hand edits here will be lost. For personal "
        "commentary on this concept, use a separate note and link to this page instead._",
        "",
    ]
    target.write_text("\n".join(lines))
    return target


def write_concepts_index(concepts_dir: Path, pages: list[tuple[str, str, int, str]],
                         config: Config, today: str, scoped: tuple[int, int] | None,
                         min_lessons: int) -> None:
    """Regenerate notes/concepts/README.md from what Phase 8 just wrote.

    This index used to be hand-written, and it rotted the first time the derivation changed: the
    rule that stops a lesson title from also becoming a concept dropped one page, and the index went
    on listing it — an orphan link in the directory's own entry point. A hand-maintained index OF
    DERIVED CONTENT is the same defect as a hand-maintained list of anything else the pipeline
    computes, and it fails the moment the computation is improved, which is exactly when nobody is
    looking at the index.

    `pages` is (filename stem, display name, lesson count, kind).
    """
    ideas = sorted([p for p in pages if p[3] != "tool"], key=lambda p: -p[2])
    tools = sorted([p for p in pages if p[3] == "tool"], key=lambda p: -p[2])
    fm = frontmatter(
        "directory_index", config,
        extra={"display_name": "Concepts & Tools" if tools else "Concepts",
               "summary": (f"{len(ideas)} recurring idea(s)"
                           + (f" and {len(tools)} tool(s)" if tools else "")
                           + ", each backlinking every lesson that uses it.")},
        tags=["directory-index", "concepts"], today=today)

    out = [fm, "", "# Concepts" + (" & Tools" if tools else ""), "",
           f"Every page here is **derived**, not authored: Phase 8 runs a frequency pass over the "
           f"syntheses and gives a page to anything recurring in at least {min_lessons} of them — a "
           f"floor derived from corpus size, not a number anyone picked. Each page lists every "
           f"lesson that uses it, so these are entry points into the course rather than glossary "
           f"entries.", ""]
    if scoped:
        out += [f"Derived from {scoped[0]} of the course's {scoped[1]} lessons — see "
                f"`course.scope.lesson_numbers`. Extending the scope changes what appears here.", ""]
    if tools:
        out += ["## Two kinds, and why the distinction is labelled", "",
                "Frequency analysis over course syntheses surfaces **proper nouns far more than "
                "ideas**. That is not a defect to hide — \"which lessons use this tool\" is a real "
                "question — but an index that calls a product a \"concept\" is lying about what it "
                "holds. So each page declares `kind:` in its frontmatter, derived from WHERE the "
                "term appears: a term whose mentions sit mostly inside a synthesis's tool-inventory "
                "section is a tool; one that appears in prose is an idea. Each page records its own "
                "`tool_section_share` so you can disagree with the call.", ""]
    for label, rows in (("Ideas", ideas), ("Tools", tools)):
        if not rows:
            continue
        out += [f"## {label} ({len(rows)})", "", "| Name | Lessons |", "|---|---|"]
        out += [f"| [[{stem}\\|{name}]] | {n} |" for stem, name, n, _ in rows]
        out += [""]
    out += ["---", "",
            "Regenerated wholesale by `_system/scripts/08_extract_concepts.py` on every Phase 8 run, "
            "these tables included. Hand edits do not survive — pin a name or its match patterns via "
            "`concepts.registry` in `course.config.json` instead.", "",
            "Up: [[../README|notes]] · [[../../README|corpus home]]", ""]
    (concepts_dir / "README.md").write_text("\n".join(out))


def _report_discovery(
    concept_lessons: dict[str, set[str]],
    concept_surfaces: dict[str, Counter],
    registry: dict,
    lesson_texts: dict[str, str],
    min_lessons: int,
) -> None:
    logging.info("Discovery pass (report-only — nothing written).")
    ranked = sorted(
        concept_lessons.items(),
        key=lambda kv: (-len(kv[1]), pick_display_name(concept_surfaces[kv[0]]).lower()),
    )
    if not ranked:
        logging.info("  (no derived candidates — check concepts.derive is true and that syntheses exist)")
    for key, slugs in ranked:
        name = pick_display_name(concept_surfaces[key])
        status = "PROMOTE" if len(slugs) >= min_lessons else f"below threshold ({min_lessons})"
        top = ", ".join(f"{s!r}={c}" for s, c in concept_surfaces[key].most_common(3))
        logging.info("  %-32s lessons=%-3d [%s]  surfaces: %s", name, len(slugs), status, top)

    if registry:
        logging.info("Registry entries in course.config.json (always included, threshold-exempt):")
        for name, patterns in registry.items():
            matched = {slug for slug, text in lesson_texts.items()
                       if any(re.search(p, text, re.IGNORECASE) for p in patterns)}
            logging.info("  %-32s lessons=%d  patterns=%s", name, len(matched), patterns)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    add_common_args(parser)
    parser.add_argument(
        "--discover", action="store_true",
        help="Report-only: print ranked derivation candidates and exit without writing anything.",
    )
    args = parser.parse_args()
    resolve_paths(args)
    configure_logging(args.verbose)

    if args.list_todo:
        logging.info("--list-todo does not apply: P8 derives the whole concept graph in one pass, "
                     "so it has no per-lesson worklist.")
        return 0

    config = Config.load(args.config)
    manifest = load_manifest(args.manifest)
    lock = PhaseLock(args.corpus_root, "P8 concepts").__enter__()
    atexit.register(lock.__exit__, None, None, None)
    layout = NoteLayout(args.corpus_root, config, manifest)

    all_lesson_slugs = {l.slug for l in iter_lessons(manifest)}
    lessons = list(iter_lessons(manifest, args.only, config=config))

    if args.only:
        # --only is in the shared CLI contract for every phase script (see _common.py), and is
        # genuinely useful here for previewing derivation on a single lesson during the Phase 3
        # pilot. But this phase is defined as "wipe and rewrite wholesale" (see module
        # docstring) — running it with --only against a corpus that already has other lessons
        # synthesized would shrink notes/concepts/ down to just this one lesson's concepts.
        # Warn loudly rather than silently doing something an operator almost never wants.
        logging.warning(
            "--only restricts Phase 8 to a single lesson. Concept pages are always rewritten "
            "wholesale from whatever lessons are scanned, so this will shrink notes/concepts/ "
            "to just this lesson's concepts. Fine for the Phase 3 pilot; do not use --only for "
            "a real full-corpus run."
        )

    lesson_texts: dict[str, str] = {}
    for lesson in lessons:
        readme = note_dir(args.corpus_root, lesson.slug, layout) / "README.md"
        if readme.exists():
            lesson_texts[lesson.slug] = readme.read_text()

    if not lesson_texts:
        logging.error("No lesson synthesis READMEs found under the notes tree. Run Phase 7 first.")
        return 1

    logging.info("Scanning %d lesson synthesis README(s)...", len(lesson_texts))

    # Stopwords are DERIVED from the active synthesis template, not hand-listed.
    #
    # The template's own section names appear in every single lesson, so without this they clear
    # any threshold instantly and fill the concept graph with the template's scaffolding.
    # `_strip_frontmatter_and_headings` already removes them when they are `##` HEADINGS — but a
    # variant may render a section as a **bold label** instead (the business-operations variant
    # does exactly that for two of its sections), and _BOLD_RE then harvests those from all 470
    # lessons. That is why `concepts.stopwords` had to be hand-filled with 21 entries that were,
    # literally, the active template's own section names and bold labels.
    #
    # Reading them from the template means the configuration IS the template and cannot drift from
    # it. `concepts.stopwords` remains as an operator override for course vocabulary, not for
    # scaffolding.
    tpl = template_path(args.corpus_root, config)
    template_terms: set[str] = set()
    for section in template_sections(tpl):
        template_terms.add(section.strip().lower())
        for part in re.split(r"[/&,]| and ", section):
            part = part.strip().lower()
            if len(part) > 2:
                template_terms.add(part)
    if tpl.exists():
        for m in _BOLD_RE.finditer(tpl.read_text()):
            label = m.group(1).strip().lower()
            if len(label) > 2:
                template_terms.add(label)
    if template_terms:
        logging.info("Derived %d stopword(s) from the active template's section names and bold "
                     "labels.", len(template_terms))

    stopwords = (_DEFAULT_STOPWORDS
                 | template_terms
                 | {w.strip().lower() for w in (config.get("concepts.stopwords") or []) if w})
    derive_enabled = bool(config.get("concepts.derive", True))
    # Both bounds DERIVE from corpus size; config is an override, not the source.
    #
    # The floor had to be hand-raised 3 -> 8 for a 470-lesson course, which is the tell that it was
    # a property of the corpus rather than a constant. A cube-root floor fits both observed corpora
    # (32 lessons -> 4, 470 -> 8) without anyone remembering to tune it.
    #
    # The CEILING is new and matters more. There was none, so the largest derived page backlinked
    # 192 of 470 lessons — 41% of the course. A page indexing 41% of a corpus is not a filter; it is
    # background vocabulary wearing a concept page's clothes, and it costs a reader a click to learn
    # nothing.
    n_lessons = max(1, len(lesson_texts))
    derived_floor = max(3, math.ceil(n_lessons ** (1 / 3)))
    min_lessons = int(config.get("concepts.min_lessons_for_page") or derived_floor)
    max_share = float(config.get("concepts.max_lesson_share") or 0.4)
    max_lessons = max(min_lessons + 1, int(n_lessons * max_share))
    logging.info("Concept thresholds for %d lessons: floor=%d (derived %d), ceiling=%d (%.0f%%).",
                 n_lessons, min_lessons, derived_floor, max_lessons, max_share * 100)
    registry: dict = config.get("concepts.registry", {}) or {}

    concept_lessons: dict[str, set[str]] = defaultdict(set)
    concept_surfaces: dict[str, Counter] = defaultdict(Counter)

    tool_sections = tool_section_names(tpl)
    tool_hits: Counter = Counter()
    all_hits: Counter = Counter()

    if derive_enabled:
        for slug, text in lesson_texts.items():
            for term in extract_candidates(text, all_lesson_slugs, stopwords):
                key = normalize_key(term)
                if not key or key in stopwords:
                    continue
                concept_lessons[key].add(slug)
                concept_surfaces[key][term] += 1
            # Second pass for CLASSIFICATION only — which sections did this term appear under?
            for heading, section_body in _sections_of(text):
                is_tool_section = heading in tool_sections
                for term in extract_candidates(section_body, all_lesson_slugs, stopwords):
                    key = normalize_key(term)
                    if not key or key in stopwords:
                        continue
                    all_hits[key] += 1
                    if is_tool_section:
                        tool_hits[key] += 1
    else:
        logging.info("concepts.derive is false — skipping frequency derivation; using concepts.registry only.")

    if args.discover:
        _report_discovery(concept_lessons, concept_surfaces, registry, lesson_texts, min_lessons)
        return 0

    # Registry FIRST, so its merge keys are known before derived names are admitted.
    # Registry entries are included regardless of min_lessons_for_page — they were named explicitly.
    final_lessons: dict[str, set[str]] = {}
    registry_names: set[str] = set()
    registry_keys: set[str] = set()
    registry_tool_share: dict[str, float | None] = {}
    for name, patterns in registry.items():
        matched = {slug for slug, text in lesson_texts.items()
                   if any(re.search(p, text, re.IGNORECASE) for p in patterns)}
        if not matched:
            logging.warning("concepts.registry entry '%s' matched zero lessons — check its patterns.", name)
            continue
        final_lessons[name] = matched
        registry_names.add(name)
        registry_keys.add(merge_key(name))
        hits = tot = 0
        for slug in matched:
            for heading, section_body in _sections_of(lesson_texts[slug]):
                if any(re.search(pat, section_body, re.IGNORECASE) for pat in patterns):
                    tot += 1
                    if heading in tool_sections:
                        hits += 1
        registry_tool_share[name] = (hits / tot) if tot else None

    # Product names the link appendix ALREADY models are not concepts.
    #
    # Answering the open question Pass 01 left: frequency analysis over syntheses surfaces proper
    # nouns, not ideas. Of 55 derived pages on one real course, ~38 were SaaS product names, 2 the
    # publisher's own name, 1 a guest instructor, 2 document titles — leaving about four pages that
    # were the course's actual conceptual vocabulary. The heuristic was not broken; it was pointed
    # at the wrong surface.
    #
    # Tools are already first-class elsewhere: `external_links[].type: tool-signup` in the manifest,
    # rendered in resources/link-appendix.md. Subtracting that set here derives the exclusion from an
    # artifact the same pipeline builds in the same run, so it grows with the course automatically.
    tool_keys: set[str] = set()
    for entry in manifest.get("lessons", []) + manifest.get("modules", []):
        for link in (entry.get("external_links") or []):
            if link.get("type") in ("tool-signup", "community", "book"):
                anchor = (link.get("anchor_text") or "").strip()
                if anchor and not anchor.lower().startswith(("http", "www.")):
                    k = merge_key(anchor)
                    if len(k) > 2:
                        tool_keys.add(k)
    if tool_keys:
        logging.info("Excluding %d product/community name(s) already modelled as external links.",
                     len(tool_keys))

    # A LESSON TITLE is not a concept — it is the name of a page that already exists.
    #
    # `_LESSON_SLUG_RE` only recognized the 'NN - Title' slug form, so a synthesis writing the bare
    # title ("Creating Your Vision", "Impact Statement", "Vision Board") had it harvested as a
    # recurring idea. On a self-inquiry course, where lesson titles ARE noun phrases, that produced a
    # concept graph substantially made of lesson names pointing back at the lessons they came from.
    #
    # But a BAN is wrong, and trying one proved it: on a self-inquiry course where the lessons are
    # named after the ideas they teach ("Limiting Beliefs", "Making Small Bets"), banning titles
    # emptied the concept graph completely. Both course shapes are real — one names lessons after
    # actions, the other after ideas — and no fixed list distinguishes them.
    #
    # So a title-matching candidate clears a RAISED bar instead. Part of such a term's frequency is
    # trivially explained by the lesson of the same name; genuine recurrence ACROSS other lessons is
    # the evidence that it is a concept. One lesson past the floor is enough to ask for that, and a
    # gentler bar than it sounds: doubling the floor emptied a 29-lesson graph entirely, because on a
    # small corpus twice the floor is a quarter of the whole course.
    title_keys = {merge_key(e.get("title") or "") for e in manifest.get("lessons", [])}
    title_keys |= {merge_key((e.get("slug") or "").split(" - ", 1)[-1])
                   for e in manifest.get("lessons", [])}
    title_keys.discard("")
    if title_keys:
        logging.info("%d lesson title(s) must clear a raised bar to earn a concept page.",
                     len(title_keys))

    # Derived concepts that clear BOTH bounds and do not duplicate a registry entry or a tool.
    derived_names: set[str] = set()
    dropped_ceiling: list[tuple[str, int]] = []
    dropped_dupe: list[str] = []
    dropped_tool: list[str] = []
    dropped_title: list[str] = []
    for key, slugs in sorted(concept_lessons.items(), key=lambda kv: -len(kv[1])):
        if len(slugs) < min_lessons:
            continue
        name = pick_display_name(concept_surfaces[key])
        mk = merge_key(name)
        if len(slugs) > max_lessons:
            dropped_ceiling.append((name, len(slugs)))
            continue
        # A derived name that CONTAINS or is contained by a registry key is the same thing spelled
        # differently ('Gamma Doc' vs 'Gamma'); the operator's spelling wins.
        if any(mk == rk or mk.startswith(rk) or rk.startswith(mk) for rk in registry_keys):
            dropped_dupe.append(name)
            continue
        if mk in tool_keys:
            dropped_tool.append(name)
            continue
        if mk in title_keys and len(slugs) <= min_lessons:
            dropped_title.append(f"{name} ({len(slugs)})")
            continue
        existing = next((n for n in derived_names if merge_key(n) == mk), None)
        if existing:
            final_lessons[existing].update(slugs)
            dropped_dupe.append(name)
            continue
        final_lessons.setdefault(name, set()).update(slugs)
        derived_names.add(name)

    for label, items in (("above the ceiling (background vocabulary)", dropped_ceiling),
                         ("duplicates of another concept or a registry entry", dropped_dupe),
                         ("already modelled as tool/community links", dropped_tool),
                         (f"lesson titles recurring in no more than the {min_lessons}-lesson floor",
                          dropped_title)):
        if items:
            shown = ", ".join(f"{i[0]} ({i[1]})" if isinstance(i, tuple) else i for i in items[:8])
            logging.info("Dropped %d %s: %s%s", len(items), label, shown,
                         " ..." if len(items) > 8 else "")

    overridden = set(dropped_dupe)
    concepts_dir = args.corpus_root / "notes" / "concepts"
    concepts_dir.mkdir(parents=True, exist_ok=True)

    if args.dry_run:
        logging.info(
            "[dry-run] Would wipe notes/concepts/*.md (except README.md) and write %d page(s): %s",
            len(final_lessons), ", ".join(sorted(final_lessons)) or "(none)",
        )
        logging.info("Phase 8 done (dry-run). %d concept page(s) would be written.", len(final_lessons))
        return 0

    wiped = 0
    for old in concepts_dir.glob("*.md"):
        if old.name != "README.md":
            old.unlink()
            wiped += 1

    today = date.today().isoformat()
    written = 0
    kinds: Counter = Counter()
    written_pages: list[tuple[str, str, int, str]] = []
    for name in sorted(final_lessons):
        slugs = sorted(final_lessons[name])
        if not slugs:
            continue
        key = normalize_key(name)
        total = all_hits.get(key, 0)
        share = (tool_hits.get(key, 0) / total) if total else None
        if share is None and name in registry_names:
            # A registry entry may never surface as a derived candidate, so it has no counts. Score
            # it directly against the same sections. The registry pins a NAME and its PATTERNS; it
            # makes no claim about whether the thing is an idea or a tool, and forcing every pinned
            # entry to "concept" mislabelled four products as ideas.
            share = registry_tool_share.get(name)
        kind = "tool" if (share is not None and share >= TOOL_SHARE_THRESHOLD) else "concept"
        kinds[kind] += 1
        written_pages.append((clean_title(name), name, len(slugs), kind))
        write_concept_page(concepts_dir, name, slugs, config, today, kind=kind, tool_share=share)
        written += 1
    scope_cfg = config.get("course.scope.lesson_numbers")
    scoped = (len(scope_cfg), len(manifest.get("lessons") or [])) if scope_cfg else None
    write_concepts_index(concepts_dir, written_pages, config, today, scoped, min_lessons)
    logging.info("Classified %d tool page(s) and %d concept page(s) from the active template's "
                 "tool-inventory sections.", kinds["tool"], kinds["concept"])

    # Make the concept graph BIDIRECTIONAL.
    #
    # Concept pages backlink their lessons, and nothing pointed the other way: measured on a real
    # corpus, 2 of 470 lesson notes linked any of the 55 concept pages. A reader inside a lesson had
    # no route to the idea, so the graph was an index rather than a graph, and half its value was
    # unreachable from where people actually read.
    #
    # Written into FRONTMATTER, not into the body. The body is the agent's — injecting a "Related
    # concepts" section would put this phase and the synthesis writer in permanent conflict over the
    # same file. Frontmatter is machine-owned and regenerated wholesale on every run.
    by_lesson: dict[str, list[str]] = defaultdict(list)
    for name, slugs in final_lessons.items():
        for slug in slugs:
            by_lesson[slug].append(name)
    linked = 0
    for slug, names in by_lesson.items():
        readme = note_dir(args.corpus_root, slug, layout) / "README.md"
        # Link the page's FILENAME stem, not its display name: write_concept_page names the file
        # clean_title(name), which deletes characters like '/' that are illegal in a path. A
        # backlink built from the display name then points at a file that does not exist.
        if update_frontmatter(readme, {"concepts": [f"[[{clean_title(n)}]]"
                                                    for n in sorted(names)]}):
            linked += 1
    logging.info("Wrote concept backlinks into %d lesson note(s) — the graph is now bidirectional.",
                 linked)

    logging.info(
        "Phase 8 done. Wrote %d concept page(s) (wiped %d stale). "
        "Derived %d (%d overridden by registry), %d from registry. Scanned %d/%d lesson(s) "
        "(%d lack a synthesis).",
        written, wiped, len(derived_names), len(overridden), len(registry_names),
        len(lesson_texts), len(all_lesson_slugs), len(all_lesson_slugs) - len(lesson_texts),
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
