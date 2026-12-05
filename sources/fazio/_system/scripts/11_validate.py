#!/usr/bin/env python3
"""Phase 11 — Validate. The corpus GATE.

`CLAUDE.md` asserts a set of structural rules: artifact types stay inside the OCP closed five,
every note carries the required frontmatter, every directory containing markdown has a README that
declares a `role:`, the manifest matches its schema, generated files are not hand-edited. Until
this script existed, nothing could FAIL those rules — and a rule that nothing can fail is a rule
on a decay clock. This is where they become executable.

Checks (each independently reportable, each with its own pass/fail and counts):

  wikilinks        every [[link]] and [[link|alias]] resolves to something on disk
  relative-links   every relative markdown link — [x](./y.pdf) — points at a real file
  frontmatter      every .md has frontmatter that a real YAML parser loads; artifact_type is in
                   the closed five; role, status, version, tenant, created, updated present;
                   tenant matches corpus.tenant; dates are ISO
  directory-index  every directory with markdown anywhere beneath it has a README declaring a role
  manifest         _system/manifest.json validates against _system/manifest.schema.json via
                   jsonschema, plus lesson_number contiguity, slug uniqueness and case/NFC
                   collision, unknown-key drift, and platform-asserted totals
  coverage         per lesson: media / transcript / synthesis present; N/M complete; short
                   syntheses flagged; orphan lesson directories reported
  transcripts      every transcript is PLAUSIBLE for its lesson's duration (words-per-minute
                   against the corpus's own distribution, plus a lexical-variety floor)
  reproduction     no synthesis copies its transcript verbatim beyond a measured threshold
  config           course.config.json parses and its identity fields are filled in

Exit codes:
  0  all clean (warnings allowed unless --strict)
  1  errors found
  2  could not run (no corpus root, no config, unparseable config, unknown --check name,
     or a required validation dependency is absent)

REQUIRED DEPENDENCIES: `pyyaml` and `jsonschema`. Both used to be probed and silently skipped,
which is how this gate came to report two green lines that were false for the lifetime of two
corpora — see the notes at `read_frontmatter` and `check_manifest`. A validator that degrades
quietly when a library is missing is not a validator; it is a mood. If either import fails, this
script exits 2 and tells you what to install.

Deliberately NOT checked: whether a generated file was hand-edited. Detecting that needs stored
checksums, and hidden mutable state is exactly what the filesystem-as-state rule forbids. Re-run
the owning phase with --force if you suspect drift.

Usage:
  python 11_validate.py
  python 11_validate.py --strict                      # warnings become errors
  python 11_validate.py --check wikilinks             # one check (repeatable)
  python 11_validate.py --only "01 - Introduction"    # narrow coverage to the pilot lesson
  python 11_validate.py --no-ignore-templates         # also validate placeholder wikilinks
"""
from __future__ import annotations

import argparse
import json
import logging
import os
import re
import sys
import unicodedata
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

# Required, not probed. See the REQUIRED DEPENDENCIES note in the module docstring: both of these
# were once optional-with-silent-fallback, and both silently-degraded paths shipped a false green
# line for the lifetime of two corpora.
_MISSING_DEPS: list[str] = []
try:
    import yaml
except ImportError:  # pragma: no cover
    yaml = None  # type: ignore[assignment]
    _MISSING_DEPS.append("pyyaml")
try:
    from jsonschema import Draft202012Validator
except ImportError:  # pragma: no cover
    Draft202012Validator = None  # type: ignore[assignment]
    _MISSING_DEPS.append("jsonschema")

from _common import (
    Config,
    NoteLayout,
    add_common_args,
    configure_logging,
    iter_lessons,
    load_manifest,
    note_dir,
    prose_word_count,
    raw_dir,
    resolve_paths,
    template_path,
    template_sections,
    word_budget_for,
)


# ---------------------------------------------------------------------------
# Contracts being enforced
# ---------------------------------------------------------------------------

# OCP closed five (ADR-020 P16). A sixth type is never the answer; express new ideas as
# `role:` / `type:` metadata on one of these.
CLOSED_FIVE = ("note", "adr", "prompt", "template", "report")

REQUIRED_FRONTMATTER = ("role", "status", "version", "tenant", "created", "updated")

CHECK_NAMES = ("wikilinks", "relative-links", "frontmatter", "directory-index", "manifest",
               "coverage", "transcripts", "reproduction", "config")

# Markdown files that answer to a DIFFERENT schema than OCP frontmatter, and must not be
# "fixed" to carry one. Matched on filename.
#
#   CLAUDE.md  — a Claude Code convention file, read by the harness as plain instructions.
#                It has no frontmatter by design.
#   SKILL.md   — governed by the skill frontmatter contract (`name:` + `description:`).
#                Adding OCP fields here does not make it more conformant; it risks breaking
#                the loader that reads it.
#
# This exemption exists because the first version of this check required OCP frontmatter on
# every .md file, which made a freshly-scaffolded corpus fail the gate on files that were
# correct. A gate that is red on a clean corpus teaches people to ignore it — which is worse
# than having no gate, because it still looks like enforcement.
FOREIGN_SCHEMA_FILENAMES = {"CLAUDE.md", "SKILL.md"}

# Directories whose markdown is instruction/substrate rather than corpus notes, and which
# therefore need no `role:`-bearing README. OCP P20 governs the knowledge graph, not the
# toolchain that builds it. Matched against the path relative to the corpus root.
NON_NOTE_DIR_PREFIXES = ("_system/scripts", "_system/skills", "_sources")
# `_sources` is on that list because it is immutable RAW INGEST, not knowledge graph. Its per-lesson
# directories hold media, captions, and (when video lives on external storage) a `video.md` pointer.
# The pointer is what first put markdown down there, and requiring a role-bearing README beside it in
# every one of several hundred lesson directories would be noise, not conformance. `_sources/README.md`
# at the directory root already declares the role for the whole tree.

# Where an unresolvable wikilink is an ERROR versus merely a WARNING.
#
# In the knowledge graph — notes/, resources/, the root README — a dead link is a real defect:
# something generated a reference to a lesson or concept that does not exist, and a reader
# following it hits nothing.
#
# In instructional substrate — templates, SKILLs, browser prompts, CLAUDE.md — unresolvable
# links are the normal case and usually deliberate. `synthesis-template.md` says
# `[[transcript]]` because that resolves inside a lesson directory once a lesson exists; a SKILL
# writes `[[Concept]]` to show the shape of a link; CLAUDE.md mentions `[[wikilink]]` to name the
# syntax. Erroring on those would mean the gate is red on a clean corpus forever, so it would
# stop being run at all.
#
# So: enforce resolution where the graph lives, advise where the instructions live.
INSTRUCTIONAL_PATH_PREFIXES = ("_system",)
INSTRUCTIONAL_FILENAMES = {"CLAUDE.md"}


def is_instructional(where: str) -> bool:
    """True when `where` (a corpus-relative path) is substrate rather than knowledge graph."""
    return where.startswith(INSTRUCTIONAL_PATH_PREFIXES) or where in INSTRUCTIONAL_FILENAMES

# Config keys that must be filled in for the corpus to be meaningfully identified.
REQUIRED_CONFIG_KEYS = ("course.title", "course.source_url", "course.platform", "corpus.tenant",
                        "course.access_basis")
# `access_basis` is required: a corpus should record HOW it was obtained, which is a fact about the
# build and useful to anyone who inherits it.
#
# `copyright_notice` is ADVISORY, not required. It was briefly required on the reasoning that
# extracted third-party material should carry its terms in the artifact — but what notice a corpus
# carries, or whether it carries one, is a decision about the operator's own material and their own
# arrangements with the publisher. A validator that refuses to pass without a particular legal string
# is asserting a judgement it is not positioned to make. It warns when absent, which keeps the
# question visible without answering it.
ADVISORY_CONFIG_KEYS = ("course.publisher", "course.instructor", "course.acquired_at",
                        "course.copyright_notice")

# Directories never walked: tool state, not corpus content.
SKIP_DIR_NAMES = {".git", ".venv", "venv", "node_modules", "__pycache__",
                  ".pytest_cache", ".mypy_cache", ".idea", ".vscode", ".obsidian"}

# Lazy up to the first `]]`, with the alias split off afterwards, rather than a character class
# that excludes brackets.
#
# The old pattern was `\[\[([^\[\]|]+)(?:\|[^\[\]]+)?\]\]` — the target could contain no '[' or ']'.
# Real lesson titles do: six slugs in one live corpus are things like '148 - [STEP #1] LinkedIn
# Profile Optimization' and '430 - [DO NOT SKIP] VSCode Setup', and five module directories are
# named '... [BUSINESS MODEL]'. Every wikilink pointing at any of them failed to match this regex at
# all, so it was never counted and never checked. The gate reported thousands of links "resolved"
# while silently declining to look at an entire class of them — the failure mode where a guard looks
# enforced and is not.
#
# A '|' cannot occur in a slug (manifest.schema.json forbids it in the slug pattern), so splitting
# the alias off at the first '|' is unambiguous.
#
# The `(?!\])` lookahead handles a target that ENDS in a bracket, e.g. a module named
# '... [BUSINESS MODEL]', which is written `[[... [BUSINESS MODEL]]]` — three closing brackets. A
# plain lazy match stops at the first `]]` and silently truncates the final ']' off the target,
# reporting a real link as an orphan. The lookahead forces the longer, correct reading. The
# alternative interpretation (a link followed by a literal ']') is far rarer than a bracketed title,
# and erring toward the link is what a link checker is for.
WIKILINK_RE = re.compile(r"\[\[(.+?)\]\](?!\])")

# Placeholder links that template and scaffold files legitimately contain. Skipped when
# --ignore-templates is on (the default).
PLACEHOLDER_PATTERNS = (
    re.compile(r"\{\{.*?\}\}"),       # {{COURSE_TITLE}} — an unsubstituted template token
    re.compile(r"<[^>]*>"),           # <slug>, <Concept> — an angle-bracket placeholder
    re.compile(r"(?:^|[\s/])NN\b"),   # 'NN - Title' — the canonical example slug
)

ISO_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
SLUG_RE = re.compile(r"^[0-9]{2,} - .+")

# A synthesis shorter than this fraction of synthesis.word_budget_min is suspicious: usually a
# truncated generation or a stub committed by accident.
SHORT_SYNTHESIS_FRACTION = 0.4

# Problems printed per check before truncating. A gate nobody can read is a gate nobody runs.
MAX_PROBLEMS_SHOWN = 25

# There is DELIBERATELY no inlined copy of the manifest's enums here.
#
# There used to be a FALLBACK_ENUMS dict, used whenever manifest.schema.json was absent. By the
# time anyone looked, it had drifted from the schema it mirrored: it was missing `course_sidebar`
# from `found_in`, a value one real corpus used three times and which this script treats as a
# CLOSED vocabulary whose violation is an error. So a corpus whose schema file went missing would
# have had three hard errors invented for it, out of yesterday's configuration, with full
# mechanical confidence.
#
# That is precisely the failure the Harness-Hardening note names as the worst available — a guard
# enforcing a stale copy of its own rule while still LOOKING enforced. The schema is the single
# authority. If it is absent, this check cannot run and says so.

# --- transcript plausibility ---------------------------------------------------------------
# Bounds are derived from the corpus's OWN words-per-minute distribution, not from a literature
# value, so they cannot rot as courses with different speaking styles arrive. Measured on one
# 470-lesson course: median 205.5 wpm, p5 154.9, p95 241.8 — and the four slowest transcripts in
# the whole corpus were exactly its four silent screen recordings.
# Two tiers, because the two failures this check exists to catch differ by an order of magnitude and
# the gap between them is where honest variation lives. The 29-blurb incident measured ~6 wpm (0.03x
# the median) — categorically impossible. A demo-heavy lesson that is mostly silent typing measured
# 100 wpm (0.49x) and is entirely legitimate. So: below 0.25x is an error, 0.25x-0.5x is a warning
# worth a human glance, and above is fine. One threshold could not separate those without either
# missing the catastrophe or failing correct lessons.
WPM_CRITICAL_FACTOR = 0.25
WPM_LOWER_FACTOR = 0.5
WPM_UPPER_FACTOR = 2.0
# Below this many transcripts there is no distribution to speak of, so the check advises instead.
WPM_MIN_SAMPLE = 12
# Lexical variety: unique words / total words over the first N words. Speech-to-text over silence
# emits the same filler token hundreds of times, which is dense but not varied.
TTR_WINDOW = 400
TTR_FLOOR = 0.20

# --- verbatim reproduction ----------------------------------------------------------------
# Share of a synthesis's n-grams that appear verbatim in its own transcript. A synthesis is
# supposed to DISTILL a lesson; past a point it is just copying it, which is both a quality defect
# and a rights problem for licensed third-party material.
#
# Thresholds are measured, not guessed. On one 470-lesson course: median 0.015, p95 0.041,
# max 0.096. `difflib.SequenceMatcher` over the same 470 pairs does not finish in two minutes;
# shingle-set intersection covers the corpus in about thirty seconds.
SHINGLE_N = 10
REPRODUCTION_WARN = 0.12
REPRODUCTION_ERROR = 0.25
# Share of a synthesis that may be explicitly-quoted material. See _strip_quotes.
QUOTE_SHARE_WARN = 0.35
QUOTE_SHARE_ERROR = 0.50


# ---------------------------------------------------------------------------
# Result model
# ---------------------------------------------------------------------------

@dataclass
class Problem:
    """One failure. `file` says WHERE, `fix` says WHAT TO DO — a guard that omits the fix is a
    guard people learn to ignore.

    `strictable` is what `--strict` is allowed to promote. Some warnings report an OPEN-ended fact
    about the world rather than a defect in this corpus: a course linked to a product whose name is
    not yet in the recommended vocabulary, for instance. Those are worth saying and can never be
    driven to zero, because the set of products grows with the world and not with this codebase.

    Promoting them made `--strict` fail on a correct corpus — and `--strict` is the last command in
    the install runbook, so the documented happy path ended in a red gate. Measured: 0 errors, 48
    warnings, of which 39 were exactly this class. Pass 01b had already diagnosed the pattern ("a
    gate that is red on a clean corpus teaches people to ignore it") and fixed it once elsewhere;
    it came back through the strict flag.
    """
    file: str
    message: str
    fix: str
    severity: str = "error"   # "error" | "warning"
    strictable: bool = True


@dataclass
class CheckResult:
    name: str
    detail: str = ""
    problems: list[Problem] = field(default_factory=list)
    skipped: bool = False
    skip_reason: str = ""

    def add(self, severity: str, file: str, message: str, fix: str,
            strictable: bool = True) -> None:
        self.problems.append(Problem(file=file, message=message, fix=fix, severity=severity,
                                     strictable=strictable))

    def errors(self, strict: bool) -> int:
        return sum(1 for p in self.problems
                   if p.severity == "error" or (strict and p.strictable))

    def warnings(self, strict: bool) -> int:
        return sum(1 for p in self.problems
                   if p.severity == "warning" and not (strict and p.strictable))

    def status(self, strict: bool) -> str:
        if self.skipped:
            return "SKIP"
        return "FAIL" if self.errors(strict) else "PASS"


# ---------------------------------------------------------------------------
# Filesystem walk — one pass, shared by three checks
# ---------------------------------------------------------------------------

@dataclass
class CorpusScan:
    md_files: list[Path] = field(default_factory=list)
    all_files: list[Path] = field(default_factory=list)
    dirs_with_md: list[Path] = field(default_factory=list)
    dirs_md_beneath: list[Path] = field(default_factory=list)


def scan_corpus(corpus_root: Path, skip_abs: set[Path]) -> CorpusScan:
    scan = CorpusScan()
    for dirpath, dirnames, filenames in os.walk(corpus_root):
        here = Path(dirpath)
        # Prune in place so os.walk never descends into tool state or excluded trees.
        dirnames[:] = [n for n in sorted(dirnames)
                       if n not in SKIP_DIR_NAMES
                       and not n.startswith(".")
                       and (here / n).resolve() not in skip_abs]
        files = sorted(filenames)
        md = [here / f for f in files if f.endswith(".md")]
        scan.all_files.extend(here / f for f in files if not f.startswith("."))
        scan.md_files.extend(md)
        if md:
            scan.dirs_with_md.append(here)

    # Ancestor closure: every directory with markdown ANYWHERE beneath it, not just directly in it.
    # See check_directory_index for why the direct-only version could not do its job.
    ancestors: set[Path] = set()
    for p in scan.md_files:
        d = p.parent
        while True:
            ancestors.add(d)
            if d == corpus_root or d.parent == d:
                break
            d = d.parent
    scan.dirs_md_beneath = sorted(ancestors)
    return scan


def read_text_safe(path: Path) -> str | None:
    try:
        return path.read_text(errors="replace")
    except OSError as e:
        logging.error("Cannot read %s: %s", path, e)
        return None


def rel(path: Path, corpus_root: Path) -> str:
    try:
        return str(path.relative_to(corpus_root))
    except ValueError:
        return str(path)


def note_rel(note_path: Path, corpus_root: Path) -> str:
    """Corpus-relative path of a lesson's note directory, for display.

    Exists so this script never spells the notes layout as a literal. Every message here used to
    build `f"notes/sources/{slug}/..."` by hand, which meant the paths it printed — and the fix
    commands an operator pastes — went stale the moment the layout became configurable.
    """
    return rel(note_path, corpus_root)


# ---------------------------------------------------------------------------
# Frontmatter reader — no YAML dependency
# ---------------------------------------------------------------------------

def frontmatter_block(text: str) -> str | None:
    """The raw YAML between the opening '---' and its closing delimiter, or None."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    out: list[str] = []
    for line in lines[1:]:
        if line.strip() in ("---", "..."):
            return "\n".join(out)
        out.append(line)
    return None


def frontmatter_yaml_error(text: str) -> str | None:
    """None if the frontmatter block is loadable YAML, else a one-line description of why not.

    THIS is the check the field reader below cannot perform, and its absence was the single most
    consequential defect in this gate.

    `read_frontmatter` is a line scanner. It skips every indented line and every list item, so a
    frontmatter block can be unloadable by any real YAML parser and still satisfy all of this
    script's field checks. Measured on a finished, gate-passing corpus: 14 pipeline-written files
    had frontmatter `yaml.safe_load` refuses — 10 syntheses whose `references:` list items were
    double-quoted scalars containing an unescaped `"` (the lesson titles themselves contain quote
    marks), and 4 transcripts with a key indented under a scalar. The gate reported
    `frontmatter PASS — 1477/1478 conformant`.

    The consequences are not cosmetic. In Obsidian those 14 notes lose every property, tag and
    Dataview field. And the Fumadocs content loader the renderer is built on catches the parse
    error, logs it to stderr, DROPS the file, and exits 0 — so they would silently vanish from a
    rendered site with a green build.

    Note `_common._scalar()` already emits correctly-escaped YAML. It was never the problem: Phase 7
    is agentic, so the frontmatter of every synthesis is hand-written by a model and the one
    function in the repository that knows how to do this safely never runs on it.
    """
    block = frontmatter_block(text)
    if block is None:
        return None  # "no frontmatter" is reported separately by read_frontmatter
    try:
        loaded = yaml.safe_load(block)
    except yaml.YAMLError as e:
        mark = getattr(e, "problem_mark", None)
        where = f" at frontmatter line {mark.line + 2}" if mark is not None else ""
        problem = getattr(e, "problem", None) or str(e).splitlines()[0]
        return f"frontmatter is not loadable YAML{where}: {problem}"
    if loaded is not None and not isinstance(loaded, dict):
        return (f"frontmatter parses as {type(loaded).__name__}, not a mapping — "
                "it must be a block of key: value pairs")
    return None


def read_frontmatter(text: str) -> tuple[dict[str, str] | None, str | None]:
    """Return (top-level scalar fields, error). `error` is set and fields None on failure.

    A line reader, NOT a validator: the OCP field contract lives entirely in top-level
    `key: value` scalars, and reading them this way keeps working even on a file whose YAML is
    malformed further down, so the gate can still report which required fields are missing instead
    of giving up. Nested mappings and list items are skipped rather than parsed.

    Whether the block is actually valid YAML is `frontmatter_yaml_error`'s job. Do not conflate the
    two — that conflation is what let 14 unparseable files through.
    """
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, "no frontmatter block (file does not start with '---')"
    fields: dict[str, str] = {}
    closed = False
    for line in lines[1:]:
        if line.strip() in ("---", "..."):
            closed = True
            break
        if not line.strip():
            continue
        if line[:1] in (" ", "\t") or line.lstrip().startswith("- "):
            continue  # part of a nested block or a list
        m = re.match(r"^([A-Za-z_][\w.\-]*)\s*:\s*(.*)$", line)
        if m:
            value = m.group(2).strip()
            if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
                value = value[1:-1]
            fields[m.group(1)] = value
    if not closed:
        return None, "frontmatter block is never closed (missing the second '---')"
    return fields, None


def strip_frontmatter(text: str) -> str:
    """Everything after the closing '---' of the frontmatter block.

    Line-scanned rather than split on '\\n---': a synthesis body legitimately contains '---'
    horizontal rules, and splitting on them silently drops most of the body — which would make
    the short-synthesis word count lie.
    """
    lines = text.splitlines(keepends=True)
    if not lines or lines[0].strip() != "---":
        return text
    for i, line in enumerate(lines[1:], start=1):
        if line.strip() in ("---", "..."):
            return "".join(lines[i + 1:])
    return text


def has_template_token(value: str) -> bool:
    return "{{" in value and "}}" in value


# ---------------------------------------------------------------------------
# Check: wikilinks
# ---------------------------------------------------------------------------

def collect_link_targets(scan: CorpusScan, corpus_root: Path) -> set[str]:
    """Everything a [[link]] may legitimately name.

    Preserves the reference implementation's three resolution semantics — bare filename,
    full path without extension, and a directory name standing in for its README — and adds
    non-markdown files (a synthesis may wikilink a downloaded worksheet) plus the full path
    WITH extension. Both additions only ever make more links resolve, never fewer.
    """
    targets: set[str] = set()
    for path in scan.all_files:
        r = path.relative_to(corpus_root)
        targets.add(str(r))                       # notes/<notes_dir>/…/01 - X/worksheet.pdf
        targets.add(str(r.with_suffix("")))       # notes/<notes_dir>/…/01 - X/transcript
        targets.add(r.stem)                       # transcript
        targets.add(r.name)                       # worksheet.pdf
        if r.name == "README.md":
            targets.add(r.parent.name)            # [[01 - X]] -> that directory's README
            targets.add(str(r.parent))            # [[01 - X]]
    return targets


def is_placeholder(link: str) -> bool:
    return any(p.search(link) for p in PLACEHOLDER_PATTERNS)


def resolve_link(link: str, source_file: Path, corpus_root: Path, targets: set[str]) -> bool:
    link = link.strip()
    if link in targets:
        return True
    # Relative to the linking file's own directory.
    try:
        rel_path = (source_file.parent / link).resolve().relative_to(corpus_root)
    except (ValueError, OSError):
        return False
    return str(rel_path) in targets or str(rel_path.with_suffix("")) in targets


def check_wikilinks(scan: CorpusScan, corpus_root: Path, ignore_templates: bool) -> CheckResult:
    result = CheckResult("wikilinks")
    targets = collect_link_targets(scan, corpus_root)
    total = skipped = unresolved = 0

    for md in scan.md_files:
        text = read_text_safe(md)
        if text is None:
            result.add("error", rel(md, corpus_root), "file could not be read",
                       "check permissions, then re-run")
            continue
        for m in WIKILINK_RE.finditer(text):
            raw = m.group(1).split("|", 1)[0]
            total += 1
            if ignore_templates and is_placeholder(raw):
                skipped += 1
                continue
            # Obsidian allows [[page#heading]] and [[#heading]] (same-file anchor).
            # '#' is normally an Obsidian heading anchor, BUT a slug may legitimately contain
            # one — this framework's slug rules keep '#', and real lessons are titled things like
            # "#1 Tip For Email Design" or "Pass #3". Splitting blindly truncates the target and
            # reports a false orphan. So try the FULL string first and only fall back to the
            # pre-anchor portion if that fails.
            # A wikilink inside a markdown TABLE CELL must escape its own pipe — `[[target\|alias]]`
            # — or the cell ends at the pipe and the table breaks. Obsidian resolves that form; the
            # capture group here keeps the trailing backslash, so without stripping it every aliased
            # link in a table reads as an orphan. This is the normal way to link from a directory
            # index's table, so the gate must not punish it.
            raw = raw.rstrip("\\")
            raw_stripped = raw.strip()
            anchor_stripped = raw.split("#")[0].strip()
            target = raw_stripped if raw_stripped else anchor_stripped
            if not target:
                continue
            if not (resolve_link(target, md, corpus_root, targets)
                    or (anchor_stripped and anchor_stripped != target
                        and resolve_link(anchor_stripped, md, corpus_root, targets))):
                unresolved += 1
                where = rel(md, corpus_root)
                # Knowledge graph: a dead link is a defect. Instructional substrate: expected, and
                # NOT strictable — a runbook that names `[[Concept]]` to show the shape of a link can
                # never make that resolve, so promoting it under --strict would make the documented
                # final command of the install runbook fail on a correct corpus forever.
                instructional = is_instructional(where)
                result.add("warning" if instructional else "error", where,
                           f"orphan wikilink [[{raw}]] resolves to nothing",
                           f"create the target, correct the link text, or - if it is an "
                           f"intentional example - write it as a placeholder "
                           f"([[<{target}>]]) so --ignore-templates skips it",
                           strictable=not instructional)

    result.detail = (f"{total} links, {total - skipped - unresolved} resolved, "
                     f"{skipped} placeholders skipped, {len(targets)} targets indexed")
    return result


# Markdown inline links, for the relative-target check below. Captures the destination only.
MD_LINK_RE = re.compile(r"\[[^\]]*\]\(\s*([^)]+)\)")


def check_relative_links(scan: CorpusScan, corpus_root: Path,
                         ignore_templates: bool = True) -> CheckResult:
    """Every relative markdown link must point at a file that exists.

    The wikilink check only ever looked at `[[...]]`. A note can therefore link a worksheet with
    ordinary markdown — `[Worksheet](./worksheet.pdf)` — and the gate says nothing whether the file
    is there or not. Measured on a real corpus: 10 such links across 8 notes, every one pointing at a
    PDF or PSD that no lesson directory contains, because the asset-download phase was never run
    against a live session. Each of those notes was offering a reader a handout that does not exist.

    A broken promise in a note is the same defect as an orphan wikilink; only the syntax differed, and
    the check happened to be written for one syntax. External URLs, anchors and mailto: are skipped —
    this is about local files, which are the only ones a corpus can be responsible for.
    """
    result = CheckResult("relative-links")
    total = ok = 0
    for md in scan.md_files:
        text = read_text_safe(md)
        if text is None:
            continue
        where = rel(md, corpus_root)
        for m in MD_LINK_RE.finditer(text):
            raw_target = m.group(1).strip()
            # Test for a placeholder on the RAW capture, before any splitting. A placeholder may
            # contain spaces inside angle brackets anywhere in the target — e.g.
            # `./<filename Phase 5 actually saved>` — and splitting first leaves `./<filename`, which
            # no longer looks like one. Two earlier attempts at this got it wrong by splitting first.
            if ignore_templates and is_placeholder(raw_target):
                continue
            # Markdown permits `(path "title")`; an autolink is wrapped in <>.
            if raw_target.startswith("<") and ">" in raw_target:
                target = raw_target[1:raw_target.index(">")]
            else:
                target = raw_target.split()[0] if raw_target.split() else ""
            if not target:
                continue
            if (not target or target.startswith(("http://", "https://", "mailto:", "#", "tel:"))
                    or "://" in target):
                continue
            # Template and runbook files legitimately show the SHAPE of a link —
            # `[Worksheet](./<filename>)`, `(url,` inside a prose description of the syntax. Skipped
            # by the same placeholder rules the wikilink check uses, for the same reason: a gate that
            # flags a correct example is a gate that gets ignored.
            # A target with neither a path separator nor an extension is not a file reference. This
            # skips prose that DESCRIBES the syntax — a runbook writing `[text](url)` to show the
            # shape of a markdown link is not offering the reader a file called "url".
            if "/" not in target and "." not in target:
                continue
            # Strip any anchor, then resolve relative to the linking file.
            path_part = target.split("#", 1)[0]
            if not path_part:
                continue
            total += 1
            try:
                resolved = (md.parent / path_part).resolve()
            except (OSError, ValueError):
                resolved = None
            if resolved is not None and resolved.exists():
                ok += 1
                continue
            severity = "warning" if is_instructional(where) else "error"
            result.add(severity, where,
                       f"relative link [{path_part}] points at a file that does not exist",
                       "create the file, correct the path, or — if the asset was never captured — "
                       "say so in the note instead of linking it. A note that offers a reader a "
                       "handout which is not there is a broken promise, not a missing nicety",
                       strictable=(severity == "error"))
    result.detail = f"{ok}/{total} relative link(s) resolve"
    return result


# ---------------------------------------------------------------------------
# Check: frontmatter
# ---------------------------------------------------------------------------

def check_frontmatter(scan: CorpusScan, corpus_root: Path, config: Config,
                      ignore_templates: bool) -> CheckResult:
    result = CheckResult("frontmatter")
    tenant = config.tenant
    ok = 0

    skipped_foreign = 0
    for md in scan.md_files:
        where = rel(md, corpus_root)

        text = read_text_safe(md)
        if text is None:
            result.add("error", where, "file could not be read", "check permissions, then re-run")
            continue

        # Files governed by another schema are exempt from the OCP FIELD contract — but not from
        # being parseable. "We do not check your fields" is a different statement from "your YAML may
        # be broken", and conflating them hid a real defect: this framework's own
        # course-genesis/SKILL.md had a bare ': ' inside an unquoted description scalar, so its
        # frontmatter was unloadable by the very loader that reads it, and the exemption meant
        # nothing ever said so. An exemption should be as narrow as its justification.
        if md.name in FOREIGN_SCHEMA_FILENAMES:
            skipped_foreign += 1
            foreign_err = frontmatter_yaml_error(text)
            if foreign_err:
                result.add("error", where, foreign_err,
                           "this file answers to a non-OCP frontmatter schema, so its FIELDS are "
                           "not checked here — but it must still parse as YAML, because whatever "
                           "loader consumes it will use a real parser. Quote any value containing "
                           "': ' or a '{{token}}'")
            continue

        fields, err = read_frontmatter(text)
        if fields is None:
            result.add("error", where, err or "no frontmatter",
                       "add an OCP frontmatter block: artifact_type, role, status, version, "
                       "tenant, created, updated (see any generated note for the shape)")
            continue

        problems_before = len(result.problems)

        # Parseability, which the field reader above cannot judge. See frontmatter_yaml_error.
        yaml_err = frontmatter_yaml_error(text)
        if yaml_err:
            result.add("error", where, yaml_err,
                       "quote the value properly. A value containing a double quote needs it "
                       "escaped (\\\") inside a double-quoted scalar, or the whole scalar wrapped "
                       "in single quotes; a key indented under a scalar is not valid YAML at all. "
                       "Obsidian drops every property in this file, and the Fumadocs loader drops "
                       "the file entirely while exiting 0")

        atype = fields.get("artifact_type")
        if not atype:
            result.add("error", where, "missing artifact_type",
                       f"add 'artifact_type: <one of {', '.join(CLOSED_FIVE)}>'")
        elif atype not in CLOSED_FIVE:
            result.add("error", where, f"artifact_type '{atype}' is outside the OCP closed five",
                       f"use one of {', '.join(CLOSED_FIVE)} and express '{atype}' as a "
                       "role: or type: value instead (ADR-020 P16)")

        for key in REQUIRED_FRONTMATTER:
            if not fields.get(key):
                result.add("error", where, f"missing required frontmatter field '{key}'",
                           f"add '{key}: <value>' to the frontmatter block")

        got_tenant = fields.get("tenant", "")
        if got_tenant and got_tenant != tenant:
            if ignore_templates and has_template_token(got_tenant):
                result.add("warning", where,
                           f"tenant is an unsubstituted template token ('{got_tenant}')",
                           "this file was copied from the skeleton without instantiation — "
                           "re-run new-course.sh or set the value by hand")
            else:
                result.add("error", where,
                           f"tenant '{got_tenant}' does not match corpus.tenant '{tenant}'",
                           f"change it to '{tenant}', or change corpus.tenant in "
                           "course.config.json if the corpus really belongs to someone else")

        for key in ("created", "updated"):
            value = fields.get(key, "")
            if not value:
                continue  # already reported as missing
            if ignore_templates and has_template_token(value):
                result.add("warning", where,
                           f"{key} is an unsubstituted template token ('{value}')",
                           "re-run new-course.sh, or set the date by hand")
                continue
            if not ISO_DATE_RE.match(value):
                result.add("error", where, f"{key}: '{value}' is not an ISO date",
                           "use YYYY-MM-DD")
                continue
            try:
                date.fromisoformat(value)
            except ValueError:
                result.add("error", where, f"{key}: '{value}' is not a real date",
                           "use a valid YYYY-MM-DD date")

        if len(result.problems) == problems_before:
            ok += 1

    checked = len(scan.md_files) - skipped_foreign
    result.detail = f"{ok}/{checked} markdown files conformant"
    if skipped_foreign:
        result.detail += f", {skipped_foreign} on a foreign schema skipped"
    return result


# ---------------------------------------------------------------------------
# Check: directory index
# ---------------------------------------------------------------------------

def check_directory_index(scan: CorpusScan, corpus_root: Path) -> CheckResult:
    """Every directory with markdown anywhere beneath it needs a role-bearing README (OCP P20).

    This used to consider a directory only if it contained markdown DIRECTLY — which made the check
    circular, because a directory with no README and no direct markdown was skipped on the grounds
    that it had nothing to index. Two consequences:

      * `notes/` itself had no README at all in a live, gate-passing corpus, and could not be
        detected: it holds only subdirectories.
      * Once lesson notes are grouped under module directories, a module directory is considered
        ONLY BECAUSE it has a README. Forget one and the gate stays green — the check could never
        find the very thing it exists to find.

    Run against a real 470-lesson corpus, the ancestor-closure version flags exactly two directories
    the direct-only version missed: `_system/skills` (already exempt via NON_NOTE_DIR_PREFIXES) and
    `notes` (the genuine finding). Zero new exemptions required.
    """
    result = CheckResult("directory-index")
    ok = 0
    considered = 0
    for d in scan.dirs_md_beneath:
        where = rel(d, corpus_root) or "."

        # Toolchain directories hold instructions, not knowledge-graph notes — see
        # NON_NOTE_DIR_PREFIXES.
        if where.startswith(NON_NOTE_DIR_PREFIXES):
            continue
        # A directory whose only markdown answers to a foreign schema (a bare SKILL.md dir)
        # has nothing for a directory index to index. Checked across the whole subtree, since a
        # directory may qualify on a descendant's markdown rather than its own.
        md_below = [p for p in d.rglob("*.md") if p.name not in FOREIGN_SCHEMA_FILENAMES]
        if not md_below:
            continue

        considered += 1
        readme = d / "README.md"
        if not readme.exists():
            result.add("error", f"{where}/README.md",
                       "directory contains markdown but has no README.md entry point",
                       "add a README.md with frontmatter declaring 'role: directory_index' "
                       "and a short paragraph on what lives here (OCP P20)")
            continue
        text = read_text_safe(readme)
        fields, err = read_frontmatter(text or "")
        if fields is None:
            result.add("error", f"{where}/README.md", err or "no frontmatter",
                       "add frontmatter declaring a 'role:' — the README is how a directory "
                       "announces its purpose to an agent")
            continue
        if not fields.get("role"):
            result.add("error", f"{where}/README.md", "README.md does not declare a role",
                       "add 'role: <what this directory is>' to its frontmatter (OCP P20)")
            continue
        ok += 1
    result.detail = f"{ok}/{considered} note directories have a role-bearing README"
    return result


# ---------------------------------------------------------------------------
# Check: manifest
# ---------------------------------------------------------------------------

def _schema_at(schema: dict, path: list[str]):
    """Navigate into the schema, or None. No fallback — the schema is the authority."""
    cur = schema
    for part in path:
        if not isinstance(cur, dict) or part not in cur:
            return None
        cur = cur[part]
    return cur


def _all_link_arrays(m: dict):
    """Yield (where, link) for every externalLinks entry anywhere in the manifest."""
    for i, lesson in enumerate(m.get("lessons") or []):
        for link in lesson.get("external_links") or []:
            yield f"lessons[{i}] ({lesson.get('slug')})", link
    for i, mod in enumerate(m.get("modules") or []):
        for link in mod.get("external_links") or []:
            yield f"modules[{i}] ({mod.get('title')})", link
    for link in m.get("course_level_links") or []:
        yield "course_level_links", link
    for i, page in enumerate(m.get("non_lesson_pages") or []):
        for link in page.get("external_links") or []:
            yield f"non_lesson_pages[{i}] ({page.get('title')})", link


def check_manifest(manifest_path: Path, corpus_root: Path) -> tuple[CheckResult, dict | None]:
    """Validate the manifest. Returns (result, parsed manifest or None).

    A missing manifest is reported as an ERROR rather than an exit-2: the other five checks can
    still run, and a summary table that names the real problem beats a bare "could not run".
    """
    result = CheckResult("manifest")
    where = rel(manifest_path, corpus_root)

    if not manifest_path.exists():
        result.add("error", where, "manifest not found",
                   "Phase 1 produces it in a logged-in browser session: paste "
                   "_system/PHASE-1-BROWSER-PROMPT.md into the browser agent and save the "
                   "returned JSON here (run Phase 0 first if that prompt is still a placeholder)")
        result.detail = "missing"
        return result, None

    try:
        manifest = load_manifest(manifest_path)
    except json.JSONDecodeError as e:
        result.add("error", where, f"not valid JSON: {e}",
                   "fix the JSON syntax at the reported line, or re-run Phase 1")
        result.detail = "unparseable"
        return result, None

    # The schema is the ONLY authority for the manifest's shape and vocabularies. It used to be
    # optional — absent schema or absent `jsonschema` fell through to an inlined structural check
    # carrying its own copy of the enums. Two consequences, both measured:
    #
    #   1. `jsonschema` is installed by no document in this framework, so the real validation never
    #      once ran. Both corpora reported `manifest PASS` from the fallback, for their whole lives.
    #      The framework's flagship portable contract had a conformance test that had never run.
    #   2. The inlined enum copy had already drifted from the schema.
    #
    # So: a missing or unparseable schema is now an ERROR, and there is no fallback to drift.
    schema_path = corpus_root / "_system" / "manifest.schema.json"
    schema: dict | None = None
    if not schema_path.exists():
        result.add("error", rel(schema_path, corpus_root), "manifest schema is missing",
                   "copy it from _framework/skeleton/_system/manifest.schema.json. The manifest "
                   "cannot be validated without it, and this check will not guess at a "
                   "substitute — an inlined copy of the rules is how a guard comes to enforce "
                   "yesterday's configuration while still looking enforced")
        result.detail = "schema missing — not validated"
        return result, manifest
    try:
        schema = json.loads(schema_path.read_text())
    except json.JSONDecodeError as e:
        result.add("error", rel(schema_path, corpus_root), f"schema is not valid JSON: {e}",
                   "restore it from _framework/skeleton/_system/manifest.schema.json")
        result.detail = "schema unparseable — not validated"
        return result, manifest

    validator = Draft202012Validator(schema)
    for err in sorted(validator.iter_errors(manifest), key=lambda e: list(e.path)):
        loc = "/".join(str(p) for p in err.path) or "(root)"
        result.add("error", f"{where}:{loc}", err.message,
                   "edit the manifest to match _system/manifest.schema.json; if the "
                   "defect is systematic, fix the Phase 1 prompt and re-extract")

    # Things JSON Schema cannot express, so they always run.
    _check_link_type_vocabulary(manifest, schema, result, where)
    _check_unknown_keys(manifest, schema, result, where)
    _check_rendition_sizes(manifest, result, where)
    _check_asserted_totals(manifest, result, where)
    _check_lesson_ordinals(manifest, result, where)
    _check_module_consistency(manifest, result, where)
    mode = "jsonschema"

    if manifest.get("_normalized_from"):
        result.add("warning", where,
                   f"legacy manifest shape ({manifest['_normalized_from']}) was normalized "
                   "in memory before validation",
                   "re-save the manifest in the current lessons[] shape so what is on disk is "
                   "what gets validated")

    lessons = manifest.get("lessons") or []
    result.detail = f"mode={mode}, {len(lessons)} lessons, {len(manifest.get('modules') or [])} modules"
    return result, manifest


def _resolve_ref(schema: dict, node):
    """Follow a local `$ref` (#/$defs/X) one hop. Returns the node itself when there is no ref."""
    if not isinstance(node, dict):
        return node
    ref = node.get("$ref")
    if not isinstance(ref, str) or not ref.startswith("#/"):
        return node
    cur = schema
    for part in ref[2:].split("/"):
        if not isinstance(cur, dict) or part not in cur:
            return node
        cur = cur[part]
    return cur


def _check_link_type_vocabulary(m: dict, schema: dict, result: CheckResult, where: str) -> None:
    """Warn on external-link `type` values outside the RECOMMENDED set.

    `type` names third-party products, and that vocabulary is OPEN by nature: the set of tools a
    course can link to grows with the world, not with this codebase. Every future course brings one
    this list has never heard of, and erroring on that would make the gate red on a CORRECT manifest
    for essentially every new course.

    So the schema deliberately does NOT constrain `type` with an `enum` — an enum is closed by
    definition and jsonschema would error on it. It carries `x-recommended` instead, and this check
    reads that. One list, living in the schema, which is also where the fix instruction points.

    This vocabulary previously existed in THREE hand-maintained copies: the schema, an inlined
    FALLBACK_ENUMS dict here, and a "Type vocabulary" table in the operator-owned preamble of
    `resources/link-appendix.md`. They had already diverged — the appendix's table omitted the most
    common type in one real course (99 of 437 links), so the page's own legend could not explain its
    most frequent row.

    Not strictable: see Problem.strictable. This can never be driven to zero and must not make
    --strict fail on a correct corpus.
    """
    recommended = _schema_at(schema, ["$defs", "externalLinks", "items", "properties",
                                      "type", "x-recommended"])
    if not isinstance(recommended, list):
        result.add("warning", where,
                   "schema declares no `x-recommended` list for external link `type`",
                   "add one to _system/manifest.schema.json under "
                   "$defs.externalLinks.items.properties.type so link types can be sanity-checked")
        return
    for location, link in _all_link_arrays(m):
        if not isinstance(link, dict):
            continue
        if "type" in link and link.get("type") not in recommended:
            result.add("warning", f"{where}:{location}",
                       f"external link type={link.get('type')!r} is not in the recommended "
                       "vocabulary",
                       "if this is a genuinely new product, add it to `x-recommended` in "
                       "_system/manifest.schema.json so the vocabulary stays current; if it "
                       "duplicates an existing value under a different name, normalize it",
                       strictable=False)


def _check_unknown_keys(m: dict, schema: dict, result: CheckResult, where: str) -> None:
    """Warn on manifest keys the schema does not declare at that level.

    The schema is `additionalProperties: true` throughout, deliberately, so a new platform can
    record something extra without needing a schema change first. The cost of that openness is that
    EVERY MISSPELLED KEY IS A SILENT NULL and validation stays clean.

    Not hypothetical. Phase 4's disk forecast once read 0 GB across 465 lessons because the
    extraction wrote each rendition's size as `size` while the schema and the consumer both said
    `size_bytes`. Zero looks safe in every comparison, so the one guard standing between the
    operator and a multi-hundred-gigabyte download reported no risk at all. The drift validated
    cleanly for the same reason it always will: unknown keys are allowed.

    So keep the contract open and say out loud what arrived that nobody declared. A warning, not an
    error: an undeclared key is usually a new fact worth keeping and occasionally a typo, and the
    only way to tell them apart is to read it.
    """
    unknown: set[str] = set()

    def walk(value, node, path: str, depth: int = 0) -> None:
        if depth > 8 or not isinstance(node, dict):
            return
        node = _resolve_ref(schema, node)
        if not isinstance(node, dict):
            return
        if isinstance(value, list):
            items = node.get("items")
            if isinstance(items, dict):
                for v in value:
                    walk(v, items, f"{path}[]", depth + 1)
            return
        if not isinstance(value, dict):
            return
        props = node.get("properties")
        if isinstance(props, dict):
            for k in value:
                # `$`-prefixed keys are in-file documentation; `_`-prefixed are this pipeline's own
                # in-memory annotations (e.g. _normalized_from), neither of which the schema governs.
                if k not in props and not k.startswith(("$", "_")):
                    unknown.add(f"{path}.{k}" if path else k)
            for k, v in value.items():
                sub = props.get(k)
                if isinstance(sub, dict):
                    walk(v, sub, f"{path}.{k}" if path else k, depth + 1)

    walk(m, schema, "")
    for key in sorted(unknown):
        result.add("warning", f"{where}:{key}",
                   "key is not declared in the manifest schema at this level",
                   "if it is a real field, add it to _system/manifest.schema.json so consumers can "
                   "rely on the name; if it is a misspelling of a declared field, fix it — an "
                   "undeclared key validates cleanly and reads as null everywhere downstream",
                   strictable=False)


def _check_rendition_sizes(m: dict, result: CheckResult, where: str) -> None:
    """Warn when media lessons carry renditions but no usable byte sizes.

    Phase 4's disk forecast — the only thing standing between the operator and a
    multi-hundred-gigabyte surprise — sums `size_bytes` across renditions. Schema validation
    cannot catch its absence: `size_bytes` is not required, and `additionalProperties: true`
    means a manifest spelling it `size` (as several hosts natively do) validates cleanly while
    forecasting 0 GB for every lesson.

    `_common.VideoRef` now normalizes `size`/`size_bytes` at load, so this check exists for the
    remaining case: renditions present, sizes genuinely absent under any spelling. That is worth
    saying out loud rather than discovering as a suspiciously round zero in the forecast.
    """
    lessons = [ls for ls in (m.get("lessons") or []) if isinstance(ls, dict)]
    with_media = [ls for ls in lessons if (ls.get("video") or {}).get("media_id")]
    if not with_media:
        return

    def sized(ls: dict) -> bool:
        return any(r.get("size_bytes") is not None or r.get("size") is not None
                   for r in ((ls.get("video") or {}).get("renditions") or [])
                   if isinstance(r, dict))

    unsized = [ls for ls in with_media if not sized(ls)]
    if len(unsized) > len(with_media) * 0.1:
        # Not strictable: this reports a missing CAPABILITY (a pre-download size forecast), not a
        # defect in the corpus. It matters enormously before a large capture run and not at all
        # afterwards, and a corpus whose media is already on disk cannot act on it without
        # re-running Phase 1 against a live session to acquire numbers it no longer needs.
        result.add("warning", f"{where}:lessons[].video.renditions",
                   f"{len(unsized)}/{len(with_media)} media lessons have no rendition byte sizes",
                   "Phase 4's disk forecast will under-report by that much and its guard cannot "
                   "protect you. Re-run Phase 1 capturing rendition sizes BEFORE a large download; "
                   "if the media is already captured, this is moot",
                   strictable=False)


def _check_asserted_totals(m: dict, result: CheckResult, where: str) -> None:
    """Assert the enumeration against a count the PLATFORM asserted independently of the crawl.

    This is the mechanized form of the most expensive lesson this framework has learned. On one
    real course the outline paginated AND truncated each sub-section at ten items behind a
    "show more" control. A straightforward harvest of visible lesson links collected 386 of 470
    lessons and looked completely successful — an 18% silent loss, in an artifact whose whole
    purpose is to be complete.

    What caught it was not a better crawler. It was a falsifier: the platform's own UI displayed a
    progress counter ("N of 470"), and the extraction was asserted against that number until the
    two matched.

    Silent under-collection is the worst failure class available to this pipeline, because every
    downstream phase succeeds on a short manifest and the corpus looks finished. So if P1 recorded
    a platform-asserted total, the gate checks it rather than trusting that someone remembered to.
    Where no such total exists, that is recorded as a warning naming the residual risk — an
    unverifiable enumeration is a known gap, not a pass.
    """
    lessons = [ls for ls in (m.get("lessons") or []) if isinstance(ls, dict)]

    pairs = (("total_lessons", len(lessons), "lessons"),
             ("total_modules", len(m.get("modules") or []), "modules"))
    asserted_any = False
    for key, actual, label in pairs:
        claimed = m.get(key)
        if not isinstance(claimed, int):
            continue
        asserted_any = True
        if claimed != actual:
            verb = "fewer" if actual < claimed else "more"
            result.add("error", f"{where}:{key}",
                       f"manifest carries {actual} {label} but the platform asserts "
                       f"{claimed} — {abs(claimed - actual)} {verb} than expected "
                       f"({actual}/{claimed})",
                       "re-run Phase 1; the walk almost certainly missed truncated or paginated "
                       "content (a 'show more' control, a per-section item cap, a nested "
                       "sub-category, or lazy-loading). Do NOT top the manifest up by hand and do "
                       "not proceed - every later phase will succeed on a short manifest and the "
                       "corpus will look complete while silently missing content")

    if not asserted_any:
        result.add("warning", where,
                   "no platform-asserted total (total_lessons / total_modules) to check the "
                   "enumeration against",
                   "if the platform displays a lesson count or progress counter anywhere, record "
                   "it in Phase 1 so this can be verified mechanically; if it genuinely does not, "
                   "treat completeness as unverified and cross-check by a structurally different "
                   "route (e.g. walking every lesson's next-link chain)")


def _check_lesson_ordinals(m: dict, result: CheckResult, where: str) -> None:
    """lesson_number must be contiguous 1..N, and slugs must be unique.

    Not expressible in JSON Schema, and both matter: a gap means a lesson was dropped during
    extraction, and a duplicate slug means two lessons would share one directory.
    """
    lessons = [ls for ls in (m.get("lessons") or []) if isinstance(ls, dict)]
    numbers = [ls.get("lesson_number") for ls in lessons
               if isinstance(ls.get("lesson_number"), int)]

    seen: dict[int, list[str]] = {}
    for ls in lessons:
        n = ls.get("lesson_number")
        if isinstance(n, int):
            seen.setdefault(n, []).append(str(ls.get("slug")))
    for n, slugs in sorted(seen.items()):
        if len(slugs) > 1:
            result.add("error", f"{where}:lessons", f"lesson_number {n} used by {len(slugs)} "
                       f"lessons: {', '.join(slugs)}",
                       "renumber so every lesson has a unique global ordinal")

    if numbers:
        expected = set(range(1, max(numbers) + 1))
        missing = sorted(expected - set(numbers))
        if missing:
            result.add("error", f"{where}:lessons",
                       f"lesson_number is not contiguous from 1 — missing {missing}",
                       "a gap almost always means Phase 1 dropped a lesson; re-extract, or "
                       "renumber deliberately if a lesson really does not exist")

    slug_seen: dict[str, int] = {}
    for ls in lessons:
        slug = ls.get("slug")
        if isinstance(slug, str):
            slug_seen[slug] = slug_seen.get(slug, 0) + 1
    for slug, count in sorted(slug_seen.items()):
        if count > 1:
            result.add("error", f"{where}:lessons", f"slug {slug!r} appears {count} times",
                       "make slugs unique — two lessons cannot share one directory")

    # Exact-string uniqueness is not enough on the filesystem these corpora live on.
    #
    # APFS is case-insensitive and normalizes Unicode by default. Two slugs differing only in case,
    # or one written NFC and the other NFD (the same accented character composed vs. decomposed —
    # which is exactly what happens when one title is typed and another is pasted from a web page),
    # are DISTINCT strings to the check above and THE SAME DIRECTORY to the filesystem. The second
    # lesson then writes its transcript and synthesis over the first, the manifest still lists both,
    # and coverage counts two complete lessons because both paths resolve to files that exist.
    #
    # A silent merge of two lessons, reported as success. Both corpora are clean today by luck, not
    # by guard: neither is non-English, and the first one that is will hit this.
    folded: dict[str, list[str]] = {}
    for slug in slug_seen:
        key = unicodedata.normalize("NFC", slug).casefold()
        folded.setdefault(key, []).append(slug)
    for key, variants in sorted(folded.items()):
        if len(variants) > 1:
            result.add("error", f"{where}:lessons",
                       "slugs collide once case and Unicode normalization are applied "
                       f"({', '.join(repr(v) for v in sorted(variants))}) — on a "
                       "case-insensitive, NFC-normalizing filesystem these are ONE directory",
                       "rename so they differ by more than case or composition form; otherwise one "
                       "lesson silently overwrites the other and coverage reports both complete")


def _check_module_consistency(m: dict, result: CheckResult, where: str) -> None:
    """Module metadata must be sound, because the filesystem layout is now built from it.

    When `structure.nest_by_module` is on, `lessons[].module_number` and `module_title` decide which
    DIRECTORY a lesson's notes live in. That promotes two fields that nothing validated into
    load-bearing structure. Without these checks, a re-harvested manifest with one retitled module
    quietly produces an extra module directory, splits that module's lessons across two of them, and
    the gate says PASS — because every individual lesson still resolves.

    Checked here rather than in JSON Schema because all four are cross-record invariants.
    """
    lessons = [ls for ls in (m.get("lessons") or []) if isinstance(ls, dict)]
    modules = [mod for mod in (m.get("modules") or []) if isinstance(mod, dict)]
    if not modules and not any(ls.get("module_title") for ls in lessons):
        return  # a genuinely flat course: nothing to be consistent about

    # 1. module_number unique across modules[]
    by_num: dict[int, list[str]] = {}
    for mod in modules:
        n = mod.get("module_number")
        if isinstance(n, int):
            by_num.setdefault(n, []).append(str(mod.get("title")))
    for n, titles in sorted(by_num.items()):
        if len(titles) > 1:
            result.add("error", f"{where}:modules", f"module_number {n} used by {len(titles)} "
                       f"modules: {', '.join(titles)}",
                       "give every module a unique number — the number is the directory prefix, so "
                       "two modules sharing one would collide into a single directory")

    # 2. contiguous from 1
    nums = sorted(by_num)
    if nums:
        missing = [i for i in range(1, max(nums) + 1) if i not in by_num]
        if missing:
            result.add("warning", f"{where}:modules",
                       f"module_number is not contiguous from 1 — missing {missing}",
                       "usually means a module was dropped during extraction; renumber "
                       "deliberately if the gap is real")

    # 3. every lesson's module_title is a declared module
    declared = {mod.get("title") for mod in modules if mod.get("title")}
    if declared:
        for ls in lessons:
            title = ls.get("module_title")
            if title and title not in declared:
                result.add("error", f"{where}:lessons ({ls.get('slug')})",
                           f"module_title {title!r} matches no entry in modules[]",
                           "a lesson in an undeclared module gets its own directory, silently "
                           "splitting the course. Add the module to modules[], or correct the "
                           "lesson's module_title to the declared spelling")

    # 4. a lesson's module_number must agree with the module of that title
    num_of = {mod.get("title"): mod.get("module_number") for mod in modules if mod.get("title")}
    for ls in lessons:
        title, n = ls.get("module_title"), ls.get("module_number")
        if title in num_of and n is not None and num_of[title] != n:
            result.add("error", f"{where}:lessons ({ls.get('slug')})",
                       f"module_number {n} disagrees with modules[] which numbers "
                       f"{title!r} as {num_of[title]}",
                       "the lesson would be filed under a directory prefix that does not match its "
                       "own module; fix whichever of the two is wrong")


# ---------------------------------------------------------------------------
# Check: coverage
# ---------------------------------------------------------------------------

def check_coverage(manifest: dict | None, corpus_root: Path, config: Config,
                   only: str | None, verbose: bool, layout: NoteLayout) -> CheckResult:
    result = CheckResult("coverage")
    if manifest is None:
        result.skipped = True
        result.skip_reason = "no usable manifest"
        result.detail = "skipped"
        return result

    video_name = str(config.get("media.video_filename", "video.mp4"))
    audio_name = str(config.get("media.audio_filename", "audio.m4a"))
    required_sections = template_sections(template_path(corpus_root, config))

    # Where video actually lives. When `media.video_dir` is set, video is NOT under `_sources/` and
    # looking for it there can only ever fail — so `has_media` was being satisfied by the audio file
    # alone. That is how this check reported `media 465/465` for a corpus whose 465 video files were
    # on an external drive that was not mounted. A green line asserting the presence of something it
    # never looked at.
    #
    # Phase 4 has `resolve_video_dir()` and `verify_external_dir()`; the gate shared neither.
    video_dir_cfg = str(config.get("media.video_dir") or "").strip()
    external_video_dir = Path(video_dir_cfg).expanduser() if video_dir_cfg else None
    external_ok = external_video_dir.is_dir() if external_video_dir else True
    if external_video_dir and not external_ok:
        # Not an error: an unmounted archive volume is a normal state, and the pointer notes exist
        # precisely so the corpus degrades gracefully. But it must be SAID, not silently counted.
        result.add("warning", str(external_video_dir),
                   "media.video_dir is configured but not present — the volume is not mounted, so "
                   "video presence cannot be verified this run",
                   "mount the volume and re-run if you want media verified; the per-lesson "
                   "video.md pointer notes record the exact expected path either way",
                   strictable=False)

    lessons = sorted(iter_lessons(manifest, only=only, config=config),
                     key=lambda ls: ls.lesson_number or 0)
    if only and not lessons:
        result.add("error", "_system/manifest.json",
                   f"--only '{only}' matches no lesson slug",
                   "copy the slug exactly as it appears in the manifest, spaces included")

    counts = {"media": 0, "transcript": 0, "synthesis": 0, "expect_media": 0,
              "expect_transcript": 0, "video_unverifiable": 0,
              "locked": 0, "complete": 0, "considered": 0}

    for ls in lessons:
        rawd, noted = raw_dir(corpus_root, ls.slug), layout.for_lesson(ls)
        synthesis = noted / "README.md"
        transcript = noted / "transcript.md"
        # Video may live beside the audio, or on an external volume. Audio alone is NOT evidence of
        # video when video_dir is configured — see the note above.
        video_ext = Path(video_name)
        if external_video_dir is not None:
            has_video = (external_ok
                         and (external_video_dir / f"{ls.slug}{video_ext.suffix}").exists())
            video_unverifiable = not external_ok
        else:
            has_video = (rawd / video_name).exists()
            video_unverifiable = False
        has_audio = (rawd / audio_name).exists()
        has_media = has_video or has_audio
        has_transcript = transcript.exists()
        has_synthesis = synthesis.exists()
        expects = ls.expects_media

        if verbose:
            logging.debug("[%s] media=%s transcript=%s synthesis=%s locked=%s",
                          ls.slug, has_media, has_transcript, has_synthesis, ls.locked)

        if ls.locked:
            # A locked lesson has no content to fetch; it is recorded, not required. Excluded
            # from the denominator so it cannot make a complete corpus look incomplete.
            counts["locked"] += 1
            result.add("warning", note_rel(noted, corpus_root) + "/",
                       "lesson is marked locked in the manifest — no content expected",
                       "unlock it on the platform and re-run Phases 4-7 if you want it included",
                       strictable=False)
            continue

        counts["considered"] += 1
        # media and transcript are counted only among the lessons that should have them, so the
        # N/M in the summary always shares one denominator and cannot read as 2/1.
        if expects:
            counts["expect_media"] += 1
            counts["media"] += 1 if has_media else 0
            if video_unverifiable:
                counts["video_unverifiable"] += 1
        if ls.expects_transcript:
            counts["expect_transcript"] += 1
            counts["transcript"] += 1 if has_transcript else 0
        if has_synthesis:
            counts["synthesis"] += 1

        if expects and not has_media:
            # A warning, not an error: media is gitignored and operators legitimately prune it
            # once transcripts exist. Missing media with a missing transcript is the real failure,
            # and the transcript check below catches that.
            result.add("warning", f"_sources/{ls.slug}/",
                       f"no {video_name} or {audio_name}",
                       f'python _system/scripts/04_download_media.py --only "{ls.slug}" '
                       "(skip if you pruned media deliberately after transcription)")
        if ls.expects_transcript and not has_transcript:
            result.add("error", note_rel(noted, corpus_root) + "/transcript.md",
                       "transcript missing",
                       f'python _system/scripts/06_transcribe.py --only "{ls.slug}"')
        elif (expects and not ls.expects_transcript) and has_transcript:
            # A silent lesson may still carry a transcript note — one that RECORDS the silence and
            # its measurement. That is the correct artifact, not a missing one.
            pass
        if not has_synthesis:
            result.add("error", note_rel(noted, corpus_root) + "/README.md", "synthesis missing",
                       "Phase 7 is agentic: read the transcript and write this README yourself "
                       "following _system/synthesis-template.md (07_synthesize.py is the "
                       "unattended fallback only)")
        else:
            text = read_text_safe(synthesis) or ""
            words = prose_word_count(text)
            source_words = 0
            if has_transcript:
                source_words += prose_word_count(read_text_safe(transcript) or "")
            source_words += len((ls.body_markdown or "").split())
            lo, hi = word_budget_for(source_words, config)
            label = note_rel(noted, corpus_root) + "/README.md"
            # Length is ADVISORY in both directions (strictable=False): a procedure-heavy lesson
            # legitimately runs long and a link-heavy one legitimately runs short, and there is no
            # way to mark one "checked". The checks that bite are section coverage (below) and
            # reproduction.
            if words < lo:
                result.add("warning", label,
                           f"synthesis body is {words} words, under the {lo}-{hi} band for a "
                           f"lesson with {source_words} words of source material",
                           "usually a truncated or stub generation; compare it against the "
                           "template's section list before accepting it", strictable=False)
            elif words > hi:
                result.add("warning", label,
                           f"synthesis body is {words} words, over the {lo}-{hi} band for a "
                           f"lesson with {source_words} words of source material",
                           "fine when the lesson's value really is a long procedure; a signal to "
                           "check for padding or reproduced source otherwise", strictable=False)

            # Section coverage against the ACTIVE TEMPLATE — the contract the template already
            # states and nothing has ever enforced. Derived from the template file, so it cannot
            # drift from it.
            if required_sections:
                present = set(re.findall(r"^##\s+(.+?)\s*$", strip_frontmatter(text), re.M))
                missing = [s for s in required_sections if s not in present]
                if missing and len(missing) > len(required_sections) // 2:
                    result.add("warning", label,
                               f"synthesis is missing {len(missing)} of {len(required_sections)} "
                               f"template sections: {', '.join(missing[:5])}"
                               + (" ..." if len(missing) > 5 else ""),
                               "the template's section list is the contract for what a synthesis "
                               "covers; a lesson missing most of it was probably generated against "
                               "a different shape or truncated", strictable=False)

        if (has_synthesis
                and (has_transcript or not ls.expects_transcript)
                and (has_media or not expects)):
            counts["complete"] += 1

    _check_orphan_note_dirs(manifest, corpus_root, result, only, layout)
    scope = config.get("course.scope.lesson_numbers")
    if scope:
        total = len(manifest.get("lessons") or [])
        result.add("warning", "course.config.json:course.scope",
                   f"this corpus declares a PARTIAL scope: {len(scope)} of {total} "
                   "lessons. Coverage above is measured against the declared scope, "
                   "not the whole course.",
                   "extend or remove course.scope.lesson_numbers to bring the rest "
                   "of the course into scope, then run the capture phases",
                   strictable=False)

    total = counts["considered"]
    media_note = ""
    if counts["video_unverifiable"]:
        media_note = f", video unverifiable on {counts['video_unverifiable']} (volume not mounted)"
    result.detail = (f"{counts['complete']}/{total} complete "
                     f"(media {counts['media']}/{counts['expect_media']}, "
                     f"transcript {counts['transcript']}/{counts['expect_transcript']}, "
                     f"synthesis {counts['synthesis']}/{total}"
                     + (f", {counts['locked']} locked" if counts["locked"] else "")
                     + media_note + ")")
    return result


def _check_orphan_note_dirs(manifest: dict, corpus_root: Path, result: CheckResult,
                            only: str | None, layout: NoteLayout) -> None:
    """Report lesson directories on disk that no manifest entry claims.

    Coverage walks manifest -> disk. Nothing ever walked disk -> manifest, so the reverse direction
    was invisible: retitle a lesson upstream, or correct a slug, and the OLD directory stays. Every
    `[[old slug]]` still resolves, because the file is still there. The corpus then holds two
    directories for one lesson and passes every check, with a reader silently getting the stale one.

    Skipped under --only, which narrows the manifest side and would make every other lesson look
    orphaned.
    """
    if only:
        return
    slugs = {e.get("slug") for e in (manifest.get("lessons") or []) if isinstance(e, dict)}
    bases = [raw_dir(corpus_root, "x").parent]
    bases += sorted(layout.base.glob("*/")) if layout.nest else [layout.base]
    for base in bases:
        if not base.is_dir():
            continue
        for d in sorted(p for p in base.iterdir() if p.is_dir()):
            if SLUG_RE.match(d.name) and d.name not in slugs:
                result.add("error", rel(d, corpus_root) + "/",
                           "lesson directory on disk matches no manifest entry",
                           "a lesson was renamed or re-slugged upstream and the old directory "
                           "survived. Delete it if it is stale, or restore the manifest entry if "
                           "the directory is the real content — two directories for one lesson "
                           "both resolve, so readers silently get whichever link they follow")


# ---------------------------------------------------------------------------
# Check: transcripts — is each transcript PLAUSIBLE for its lesson?
# ---------------------------------------------------------------------------

def _median(xs: list[float]) -> float:
    s = sorted(xs)
    n = len(s)
    return s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2


def check_transcripts(manifest: dict | None, corpus_root: Path, only: str | None,
                      layout: NoteLayout, config: Config) -> CheckResult:
    """Flag transcripts that cannot be telling the truth about their lesson.

    This is the generalization of two defects that were found separately and fixed separately,
    which is the tell that the rule governing both was missing:

      * 29 lessons whose transcripts were ~48-word page blurbs standing in for 8.1 hours of video,
        because a `--captions-only` run fell through to the lesson's page text. Skip-if-exists would
        have made that permanent on the next run.
      * 4 lessons that are wordless screen recordings, where speech-to-text returned only the filler
        token these models emit over silence.

    Both are the same defect: nobody ever compared the transcript against the duration of the thing
    it claims to transcribe. P6 holds both numbers and never did.

    The bounds come from the corpus's OWN distribution, so they cannot rot as courses with different
    speaking styles, languages, or hosts arrive. Measured on one 470-lesson course: median 205.5 wpm,
    p5 154.9, p95 241.8 — and the four slowest transcripts in the entire corpus were exactly its four
    silent recordings. A 48-word blurb against an 8-minute video is ~6 wpm, three orders of magnitude
    outside the band.
    """
    result = CheckResult("transcripts")
    if manifest is None:
        result.skipped = True
        result.skip_reason = "no usable manifest"
        result.detail = "skipped"
        return result

    # (slug, note_dir, wpm, words, ttr)
    rows: list[tuple[str, Path, float, int, float]] = []
    for ls in iter_lessons(manifest, only=only, config=config):
        if not ls.expects_transcript or not ls.duration_seconds:
            continue
        noted = layout.for_lesson(ls)
        tpath = noted / "transcript.md"
        if not tpath.exists():
            continue  # coverage already reports a missing transcript
        words = strip_frontmatter(read_text_safe(tpath) or "").split()
        if not words:
            continue
        minutes = ls.duration_seconds / 60.0
        if minutes <= 0:
            continue
        window = words[:TTR_WINDOW]
        ttr = len(set(w.lower() for w in window)) / len(window)
        rows.append((ls.slug, noted, len(words) / minutes, len(words), ttr))

    if not rows:
        result.detail = "no transcripts with a known duration to compare"
        return result

    wpms = [r[2] for r in rows]
    med = _median(wpms)
    crit, lo, hi = (med * WPM_CRITICAL_FACTOR, med * WPM_LOWER_FACTOR, med * WPM_UPPER_FACTOR)
    small = len(rows) < WPM_MIN_SAMPLE
    flagged = 0

    for slug, noted, wpm, words, ttr in sorted(rows, key=lambda r: r[2]):
        label = note_rel(noted, corpus_root) + "/transcript.md"
        if wpm < lo:
            flagged += 1
            critical = wpm < crit
            # The warn tier is a distributional outlier, not a defect: a demo-heavy lesson really can
            # be this sparse, and there is no way to mark one "verified slow". Promoting it under
            # --strict would leave a correct corpus permanently red. The error tier still blocks.
            result.add("error" if (critical and not small) else "warning", label,
                       f"transcript is {words} words for a {wpm:.0f} words-per-minute rate — "
                       + ("impossibly far below" if critical else "well below")
                       + f" this corpus's median of {med:.0f} "
                       f"(warn under {lo:.0f}, error under {crit:.0f})",
                       "the transcript may not cover the lesson. Either the source was page text "
                       "standing in for the media, or the audio has little or no speech. Check the "
                       "audio level (ffmpeg -af volumedetect). If it really is silent, set "
                       "content_type: video-silent in the manifest and record the measurement in "
                       "the transcript rather than leaving invented words in place. A demo-heavy "
                       "lesson that is mostly silent typing can legitimately sit in the warn band",
                       strictable=critical)
        elif wpm > hi:
            flagged += 1
            result.add("warning", label,
                       f"transcript is {words} words for a {wpm:.0f} words-per-minute rate — "
                       f"far above this corpus's median of {med:.0f} (ceiling {hi:.0f})",
                       "usually a wrong duration in the manifest rather than a wrong transcript; "
                       "check duration_seconds for this lesson", strictable=False)
        elif ttr < TTR_FLOOR:
            flagged += 1
            result.add("error", label,
                       f"transcript has very low lexical variety ({ttr:.2f} unique words per word "
                       f"over the first {TTR_WINDOW}, floor {TTR_FLOOR})",
                       "speech-to-text over silence or noise repeats one token; this reads as "
                       "dense but says nothing. Verify the audio, then either re-transcribe or "
                       "record the absence honestly")

    if small:
        result.add("warning", "_system/manifest.json",
                   f"only {len(rows)} transcripts have a known duration — too few for a reliable "
                   "distribution, so rate outliers are advisory this run",
                   "no action; the check sharpens as the corpus fills in", strictable=False)

    result.detail = (f"{len(rows) - flagged}/{len(rows)} plausible "
                     f"(median {med:.0f} wpm, band {lo:.0f}-{hi:.0f})")
    return result


# ---------------------------------------------------------------------------
# Check: reproduction — does a synthesis copy its transcript?
# ---------------------------------------------------------------------------

_WORD_RE = re.compile(r"[a-z0-9']+")
_URL_RE = re.compile(r"https?://\S+")


_BLOCKQUOTE_RE = re.compile(r"^\s*>.*$", re.M)


def _strip_quotes(text: str) -> str:
    """Remove markdown blockquote lines — explicitly marked quotation.

    The reproduction check exists to catch a synthesis that COPIES its source instead of distilling
    it. A blockquote is the opposite of that failure: it is verbatim text the author has marked AS
    verbatim, attributed, and bounded. Counting it made the check contradict its own fix text, which
    says to "keep verbatim text only inside explicitly marked quotes".

    Measured consequence: a synthesis template with a `## Notable Quotes` section — one of the four
    shipped variants has one — produced five flagged notes on a real corpus whose PROSE reproduction
    was 0.3%, 0.3%, 0.7%, 1.5% and 9.2%. Four of the five were flagged entirely for doing what their
    template asked. Left unfixed, the check would have taught an operator to delete quotations from a
    course whose value is partly its instructor's exact phrasing.

    Unbounded quoting is a real risk, just a different one — `_check_quote_share` bounds it
    separately.
    """
    return _BLOCKQUOTE_RE.sub(" ", text)


def _norm_words(text: str) -> list[str]:
    return _WORD_RE.findall(_URL_RE.sub(" ", text.lower()))


def _shingles(words: list[str], n: int) -> set[tuple[str, ...]]:
    return {tuple(words[i:i + n]) for i in range(len(words) - n + 1)} if len(words) >= n else set()


def check_reproduction(manifest: dict | None, corpus_root: Path, only: str | None,
                       layout: NoteLayout, config: Config) -> CheckResult:
    """Measure how much of each synthesis is copied verbatim from its own transcript.

    A synthesis is supposed to DISTILL a lesson. Past a point it is just reproducing it, which is
    both a quality defect and a rights problem: this corpus holds licensed third-party material, and
    the framework's claim that keeping a personal distillation is fine while redistribution is not
    only holds if the artifact really is a distillation.

    The measurement had to be got right twice before it was right once, and both wrong versions
    looked reasonable:

      * counting overlapping windows punished a single legitimate 20-word quote roughly ten times;
      * counting total words punished link-heavy lessons that had copied nothing at all.

    What works is the share of the synthesis's n-gram SET that also appears in the transcript's.
    `difflib.SequenceMatcher` over 470 pairs does not finish in two minutes; shingle intersection
    covers the whole corpus in about thirty seconds.

    Thresholds are measured from a real corpus, not chosen: median 0.015, p95 0.041, max 0.096. So
    0.12 is well clear of honest quoting and 0.25 is unambiguous.
    """
    result = CheckResult("reproduction")
    if manifest is None:
        result.skipped = True
        result.skip_reason = "no usable manifest"
        result.detail = "skipped"
        return result

    ratios: list[float] = []
    shares: list[float] = []
    worst: tuple[float, str] = (0.0, "")
    flagged = 0

    for ls in iter_lessons(manifest, only=only, config=config):
        noted = layout.for_lesson(ls)
        spath, tpath = noted / "README.md", noted / "transcript.md"
        if not (spath.exists() and tpath.exists()):
            continue
        body = strip_frontmatter(read_text_safe(spath) or "")
        syn = _shingles(_norm_words(_strip_quotes(body)), SHINGLE_N)
        if not syn:
            continue
        tra = _shingles(_norm_words(strip_frontmatter(read_text_safe(tpath) or "")), SHINGLE_N)
        if not tra:
            continue
        ratio = len(syn & tra) / len(syn)
        ratios.append(ratio)

        # Quoting is sanctioned but not unlimited. Thresholds measured across two corpora: a variant
        # WITHOUT a quotes section runs a median share of 0.0% (max 15%); the variant WITH one runs a
        # median of 17.5% and a maximum of 25.1%. So a template-driven 25% is normal and 35% is not,
        # which puts the warn line clear of both shapes rather than between them.
        all_words = len(_norm_words(body))
        quoted = all_words - len(_norm_words(_strip_quotes(body)))
        share = (quoted / all_words) if all_words else 0.0
        shares.append(share)
        if share >= QUOTE_SHARE_WARN:
            flagged += 1
            result.add("error" if share >= QUOTE_SHARE_ERROR else "warning",
                       note_rel(noted, corpus_root) + "/README.md",
                       f"{share:.0%} of this synthesis is quoted material "
                       f"({quoted} of {all_words} words; warn at {QUOTE_SHARE_WARN:.0%}, "
                       f"error at {QUOTE_SHARE_ERROR:.0%})",
                       "quotation is fine and a quotes-bearing template asks for it, but past a "
                       "point the note is an anthology rather than a distillation. Keep the lines "
                       "that carry the instructor's own framing and paraphrase the rest")
        if ratio > worst[0]:
            worst = (ratio, ls.slug)

        if ratio >= REPRODUCTION_WARN:
            flagged += 1
            severity = "error" if ratio >= REPRODUCTION_ERROR else "warning"
            result.add(severity, note_rel(noted, corpus_root) + "/README.md",
                       f"{ratio:.0%} of this synthesis's {SHINGLE_N}-word sequences appear verbatim "
                       f"in its own transcript (warn at {REPRODUCTION_WARN:.0%}, "
                       f"error at {REPRODUCTION_ERROR:.0%})",
                       "rewrite in your own words and keep verbatim text only inside explicitly "
                       "marked quotes. Where the lesson's value IS its exact wording — a call "
                       "script, a prompt, an email template — describe its structure and say where "
                       "the wording lives, rather than reproducing it")

    if not ratios:
        result.detail = "no synthesis/transcript pairs to compare"
        return result
    result.detail = (f"{len(ratios) - flagged}/{len(ratios)} clean "
                     f"(prose reproduction median {_median(ratios):.1%}, max {worst[0]:.1%} in "
                     f"'{worst[1]}'; quoted share median {_median(shares):.0%})")
    return result


# ---------------------------------------------------------------------------
# Check: config
# ---------------------------------------------------------------------------

def check_config(config_path: Path, config: Config, corpus_root: Path) -> CheckResult:
    result = CheckResult("config")
    where = rel(config_path, corpus_root)
    filled = 0

    for key in REQUIRED_CONFIG_KEYS:
        value = config.get(key)
        if value in (None, ""):
            result.add("error", f"{where}:{key}", f"required identity field '{key}' is null",
                       "fill it in from the Phase 0 report and the Phase 1 manifest — this is "
                       "the only place course identity is allowed to live")
        elif isinstance(value, str) and has_template_token(value):
            result.add("error", f"{where}:{key}",
                       f"'{key}' still contains a template token ({value})",
                       "new-course.sh substitution did not reach this value; set it by hand")
        else:
            filled += 1

    for key in ADVISORY_CONFIG_KEYS:
        if config.get(key) in (None, ""):
            # Not strictable. This warning's own advice is "leave null only if it genuinely does not
            # apply", which makes null a legitimate TERMINAL state — a course with no named
            # instructor, or a corpus whose operator has decided it carries no notice, can never
            # drive this to zero by doing work. Promoting it under --strict made the documented final
            # command of the install runbook fail on a correctly-configured corpus, which is the
            # defect this gate has now shipped twice through two different doors.
            result.add("warning", f"{where}:{key}", f"'{key}' is null",
                       "fill it in if it applies; leave null only if it genuinely does not "
                       "(do not invent a value to make the file look complete)",
                       strictable=False)

    if config.get("structure.is_modular") and not (config.get("structure.module_order") or []):
        result.add("warning", f"{where}:structure.module_order",
                   "course is marked modular but module_order is empty",
                   "list the module titles in course order so the TOC and the link appendix "
                   "group correctly; manifest order is used as a fallback")

    result.detail = f"{filled}/{len(REQUIRED_CONFIG_KEYS)} required identity fields set"
    return result


# ---------------------------------------------------------------------------
# Reporting
# ---------------------------------------------------------------------------

def print_problems(results: list[CheckResult], strict: bool, verbose: bool) -> None:
    for r in results:
        if r.skipped:
            print(f"\n── {r.name} ── SKIPPED: {r.skip_reason}")
            continue
        if not r.problems:
            continue
        print(f"\n── {r.name} ──")

        # ERRORS FIRST, ALWAYS — errors are what block the gate, and the display is capped.
        # Sorting naively (or not at all) lets a pile of warnings push every error past the cap,
        # so the gate prints "3 error(s) — fix the errors above" while showing none of them. An
        # operator cannot act on that, which makes it worse than a gate that simply says nothing:
        # it asserts there is something to fix and then withholds it. Observed for real on a
        # manifest with 3 errors behind 39 warnings.
        def blocking(p: Problem) -> bool:
            """Exactly the predicate CheckResult.errors() counts. These MUST agree: labelling a
            problem ERROR while not counting it reads as a gate that cannot add up its own output."""
            return p.severity == "error" or (strict and p.strictable)

        ordered = sorted(r.problems, key=lambda p: 0 if blocking(p) else 1)
        shown = ordered if verbose else ordered[:MAX_PROBLEMS_SHOWN]
        for p in shown:
            severity = "ERROR" if blocking(p) else "WARN "
            print(f"  {severity}  {p.file}")
            print(f"          {p.message}")
            print(f"          fix: {p.fix}")

        hidden = ordered[len(shown):]
        if hidden:
            n_err = sum(1 for p in hidden if blocking(p))
            # An error must never be silently hidden. If the cap somehow still clips one, say so
            # explicitly rather than burying it in a generic "and N more".
            note = f" — INCLUDING {n_err} ERROR(S)" if n_err else ""
            print(f"  ... and {len(hidden)} more{note} (re-run with --verbose to see them all)")


def print_summary(results: list[CheckResult], strict: bool) -> None:
    rows = [(r.name, r.status(strict), str(r.errors(strict)), str(r.warnings(strict)),
             r.skip_reason if r.skipped else r.detail) for r in results]
    headers = ("CHECK", "RESULT", "ERR", "WARN", "DETAIL")
    widths = [max(len(headers[i]), *(len(row[i]) for row in rows)) for i in range(4)]

    print()
    print("  ".join(h.ljust(w) for h, w in zip(headers[:4], widths)) + "  " + headers[4])
    print("  ".join("-" * w for w in widths) + "  " + "-" * 40)
    for row in rows:
        print("  ".join(c.ljust(w) for c, w in zip(row[:4], widths)) + "  " + row[4])

    errors = sum(r.errors(strict) for r in results)
    warnings = sum(r.warnings(strict) for r in results)
    failed = [r.name for r in results if r.status(strict) == "FAIL"]
    print()
    if errors:
        print(f"GATE: FAIL — {errors} error(s), {warnings} warning(s). "
              f"Failing checks: {', '.join(failed)}.")
        print("Fix the errors above, then re-run. Each line names the file and the action.")
    elif warnings and strict:
        print(f"GATE: PASS (--strict) — 0 errors, {warnings} advisory warning(s).")
        print("Those warnings are deliberately not promotable: each reports an open-ended fact "
              "about the world (a product name outside the recommended vocabulary, an unmounted "
              "archive volume, a link a runbook shows as an example) rather than a defect in this "
              "corpus, so no amount of work would drive them to zero.")
    elif warnings:
        print(f"GATE: PASS — 0 errors, {warnings} warning(s). "
              "Re-run with --strict to treat the actionable ones as blocking.")
    else:
        print("GATE: PASS — corpus is conformant.")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    add_common_args(parser)
    parser.add_argument("--check", action="append", metavar="NAME", default=None,
                        help="Run only this check (repeatable). One of: " + ", ".join(CHECK_NAMES))
    parser.add_argument("--strict", action="store_true",
                        help="Promote every warning to an error.")
    parser.add_argument("--ignore-templates", action=argparse.BooleanOptionalAction, default=True,
                        help="Skip placeholder wikilinks ({{...}}, <...>, 'NN - ') and treat "
                             "unsubstituted frontmatter tokens as warnings. Default: on — "
                             "template and scaffold files legitimately contain examples that "
                             "cannot resolve.")
    args = parser.parse_args()
    resolve_paths(args)
    configure_logging(args.verbose)

    if args.dry_run:
        logging.info("--dry-run has no effect: Phase 11 only reads.")

    # Required, not probed. Both of these were once optional-with-silent-fallback, and both
    # silently-degraded paths shipped a false green line for the lifetime of two corpora: the
    # frontmatter check could not parse YAML, and the manifest was never once validated against its
    # own schema. Exiting 2 with an install command is the honest behavior.
    if _MISSING_DEPS:
        logging.error(
            "Phase 11 cannot run: missing required dependency/ies %s.\n"
            "  pip install %s\n"
            "  These are NOT optional. Without pyyaml this script cannot tell whether a frontmatter\n"
            "  block actually parses, and without jsonschema the manifest is not validated at all.\n"
            "  A gate that degrades quietly when a library is absent reports green and means nothing.",
            ", ".join(_MISSING_DEPS), " ".join(_MISSING_DEPS))
        return 2

    if not args.corpus_root.is_dir():
        logging.error("Corpus root %s does not exist. Pass --corpus-root.", args.corpus_root)
        return 2

    selected = list(dict.fromkeys(args.check or CHECK_NAMES))
    unknown = [c for c in selected if c not in CHECK_NAMES]
    if unknown:
        logging.error("Unknown --check %s. Valid: %s", ", ".join(unknown), ", ".join(CHECK_NAMES))
        return 2

    # A config that is absent or unparseable is "could not run": four of the six checks depend
    # on it (tenant, media filenames, word budget, excluded paths).
    if not args.config.exists():
        logging.error("course.config.json not found at %s. Phase 2 (Scaffold) creates it.",
                      args.config)
        return 2
    try:
        json.loads(args.config.read_text())
    except json.JSONDecodeError as e:
        logging.error("course.config.json is not valid JSON: %s\n"
                      "  Fix the syntax at that line; every phase reads this file.", e)
        return 2
    config = Config.load(args.config)

    # Localized third-party material is not OCP content and is not ours to validate.
    localized = str(config.get("resources.localized_dir") or "").strip("/")
    skip_abs = {(args.corpus_root / localized).resolve()} if localized else set()

    scan = scan_corpus(args.corpus_root, skip_abs)
    logging.info("Scanned %d markdown file(s) in %d directory/ies under %s.",
                 len(scan.md_files), len(scan.dirs_with_md), args.corpus_root)

    # The manifest is loaded once; the coverage check needs what the manifest check parsed.
    manifest: dict | None = None
    manifest_result: CheckResult | None = None
    if any(n in selected for n in ("manifest", "coverage", "transcripts", "reproduction")):
        manifest_result, manifest = check_manifest(args.manifest, args.corpus_root)

    layout = NoteLayout(args.corpus_root, config, manifest)

    results: list[CheckResult] = []
    for name in selected:
        if name == "wikilinks":
            results.append(check_wikilinks(scan, args.corpus_root, args.ignore_templates))
        elif name == "relative-links":
            results.append(check_relative_links(scan, args.corpus_root,
                                                args.ignore_templates))
        elif name == "frontmatter":
            results.append(check_frontmatter(scan, args.corpus_root, config, args.ignore_templates))
        elif name == "directory-index":
            results.append(check_directory_index(scan, args.corpus_root))
        elif name == "manifest":
            assert manifest_result is not None
            results.append(manifest_result)
        elif name == "coverage":
            if args.only:
                logging.info("Coverage narrowed to --only '%s'. The other checks are "
                             "corpus-wide and ignore it.", args.only)
            results.append(check_coverage(manifest, args.corpus_root, config,
                                          args.only, args.verbose, layout))
        elif name == "transcripts":
            results.append(check_transcripts(manifest, args.corpus_root, args.only, layout, config))
        elif name == "reproduction":
            results.append(check_reproduction(manifest, args.corpus_root, args.only, layout, config))
        elif name == "config":
            results.append(check_config(args.config, config, args.corpus_root))

    print_problems(results, args.strict, args.verbose)
    print_summary(results, args.strict)

    errors = sum(r.errors(args.strict) for r in results)
    warnings = sum(r.warnings(args.strict) for r in results)
    logging.info("Phase 11 done. checks=%d errors=%d warnings=%d strict=%s",
                 len(results), errors, warnings, args.strict)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
