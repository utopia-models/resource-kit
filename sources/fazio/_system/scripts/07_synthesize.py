#!/usr/bin/env python3
"""Phase 7 — Synthesis: generate each lesson's README.md from its transcript.

STATUS: FALLBACK ONLY. Read this before running it.

The default path for Phase 7 is that Claude Code — the agent running the install skill —
writes each lesson's README.md directly, by reading _system/synthesis-template.md and the
lesson's transcript.md and composing the synthesis itself. That is not a simplification of
this script; it is the intended architecture. Calling an LLM API from *inside* an agent
session to do writing the agent could just do would be redundant: the agent already IS the
model. See the framework README's "agentic vs scripted split."

This script exists solely for the case where no agent is in the loop at all — an unattended
cron job, a CI pipeline, a batch re-synthesis kicked off from a shell script. If you're
reading this from inside an interactive Claude Code session, you almost certainly want the
agentic path instead, not this file.

Design note — the prompt is NOT embedded in this script. It is read fresh from
`synthesis.template` (course.config.json) on every run and combined with per-lesson context
(slug, title, module, duration, source_url, prev/next lesson via lesson_neighbors(), asset
list, external links, epigraph) plus the word budget from `synthesis.word_budget_min/_max`.
That template is the single source of truth for the synthesis SHAPE (section headings, order,
frontmatter contract as documented prose) for both this script and the agentic path — a
course's synthesis structure lives in one file, editable without touching Python.

Resumable: skips any lesson whose README.md already exists (use --force to redo).

Auth: set $ANTHROPIC_API_KEY, or pass --api-key.

Model: pass --model with a current Claude model id (see the Anthropic docs / the claude-api
skill for current model slugs). No default is set here on purpose — a fallback script that
silently drifted onto whatever model generation happened to be the hardcoded default when it
was written is exactly the kind of staleness this framework tries to avoid. Cost scales with
transcript length x lesson count x the chosen model's price; check current pricing before a
full-course run.

Usage:
  export ANTHROPIC_API_KEY=sk-ant-...
  python 07_synthesize.py --only "01 - Introduction" --model <model-id>   # pilot
  python 07_synthesize.py --model <model-id>                              # full run
"""
from __future__ import annotations

import argparse
import logging
import os
import sys
from datetime import date
from pathlib import Path

from _common import (
    Config,
    Lesson,
    NoteLayout,
    add_common_args,
    configure_logging,
    frontmatter,
    iter_lessons,
    lesson_neighbors,
    load_manifest,
    note_dir,
    print_todo,
    resolve_paths,
    should_skip,
)


def build_prompt(template_text: str, config: Config, lesson: Lesson,
                 prev_slug: str | None, next_slug: str | None,
                 transcript_text: str, today: str) -> str:
    """Assemble the full LLM prompt: the course's own synthesis template (read verbatim,
    never reformatted or partially substituted) plus a per-lesson context block plus the
    transcript. The template is treated as opaque prose/structure the model should follow —
    this function does not try to parse its section headings or fill placeholders inside it,
    so any synthesis-template variant works without a code change here.
    """
    word_min = config.get("synthesis.word_budget_min", 400)
    word_max = config.get("synthesis.word_budget_max", 900)
    preserve_vocab = config.get("synthesis.preserve_vocabulary", True)

    epigraph_block = "(none)"
    if lesson.epigraph and lesson.epigraph.get("quote"):
        epigraph_block = f"\"{lesson.epigraph['quote']}\" — {lesson.epigraph.get('author') or 'Unknown'}"

    assets_block = "(none)"
    if lesson.assets:
        assets_block = "\n".join(
            f"- {a.get('title') or a.get('filename_hint')} (saved as ./{a.get('filename_hint')})"
            for a in lesson.assets
        )

    links_block = "(none)"
    if lesson.external_links:
        links_block = "\n".join(
            f"- [{l.get('anchor_text') or l.get('url')}]({l.get('url')})"
            for l in lesson.external_links
        )

    # Judgment call: "preserve_vocabulary" is a config toggle, not a hardcoded course stance,
    # because whether to keep an instructor's coined terms vs. normalize to generic language
    # is a real per-course editorial decision (a technical course's jargon is often standard
    # terminology worth keeping verbatim; a motivational course's coined terms are more of a
    # branding choice the operator may or may not want preserved).
    vocab_note = (
        "Preserve the instructor's own coined terms rather than generic synonyms — the point "
        "of a synthesis is to keep THIS course's specific framing, not to produce a generic "
        "summary that could describe any course."
        if preserve_vocab else
        "Prefer clear, generic terminology over course-specific jargon where either would "
        "communicate the idea equally well."
    )

    context = f"""
# Lesson context

- Slug: {lesson.slug}
- Title: {lesson.title}
- Module: {lesson.module_title or "(flat course — no module)"}
- Duration: {lesson.duration or "unknown"}
- Source URL: {lesson.source_url}
- Previous lesson: {f"[[{prev_slug}]]" if prev_slug else "(course start)"}
- Next lesson: {f"[[{next_slug}]]" if next_slug else "(course end)"}
- Epigraph: {epigraph_block}

# Assets attached to this lesson

{assets_block}

# External links surfaced in this lesson

{links_block}

# Vocabulary guidance

{vocab_note}

# Length budget

Target {word_min}-{word_max} words for the synthesis body (frontmatter is added separately
by the script — do not count it, and do not produce it yourself).

# TRANSCRIPT

{transcript_text}

# Output contract

Follow the template above exactly: same section headings, same order, same level of detail
it asks for. Output ONLY the markdown body, starting with a top-level heading for this
lesson. No YAML frontmatter, no preamble, no postscript, no code fences wrapping the whole
output. (Generated on {today}.)
"""
    return template_text.strip() + "\n\n---\n" + context


def synthesize_one(client, model: str, template_text: str, config: Config, lesson: Lesson,
                   prev_slug: str | None, next_slug: str | None,
                   transcript_text: str, today: str) -> str:
    prompt = build_prompt(template_text, config, lesson, prev_slug, next_slug,
                          transcript_text, today)
    logging.debug("[%s] prompt size: %d chars", lesson.slug, len(prompt))

    word_max = config.get("synthesis.word_budget_max", 900)
    # Rough token budget: ~2 tokens/word covers markdown formatting overhead comfortably,
    # clamped to a floor so short lessons still get enough headroom for headings and lists.
    max_tokens = max(2048, int(word_max * 2))

    msg = client.messages.create(
        model=model,
        max_tokens=max_tokens,
        messages=[{"role": "user", "content": prompt}],
    )
    body = msg.content[0].text.strip()
    if body.startswith("```"):
        # Strip accidental code fences around the whole response.
        body = body.strip("`").lstrip("markdown").strip()
    return body


def build_readme_frontmatter(config: Config, lesson: Lesson, today: str) -> str:
    """OCP frontmatter for a lesson synthesis, via the shared `frontmatter()` helper so the
    field set stays identical to every other phase that writes frontmatter."""
    extra = {
        "source": {
            "lesson_number": lesson.lesson_number,
            "module": lesson.module_title,
            "title": lesson.title,
            "duration": lesson.duration,
            "duration_seconds": lesson.duration_seconds,
            "source_url": lesson.source_url,
        },
        "transcript": "[[transcript|Full transcript]]",
    }
    tags = [t for t in [config.module_tag(lesson.module_title)] if t]
    return frontmatter("video_synthesis", config, type_="source", extra=extra,
                       tags=tags, today=today)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0].strip())
    add_common_args(parser)
    parser.add_argument(
        "--model", default=None,
        help="Anthropic model id to call. Required — no default, see module docstring.",
    )
    parser.add_argument("--api-key", default=os.environ.get("ANTHROPIC_API_KEY"),
                        help="Anthropic API key (default: $ANTHROPIC_API_KEY).")
    args = parser.parse_args()
    resolve_paths(args)
    configure_logging(args.verbose)

    # --list-todo is a read-only query answered from the filesystem. It must not require the
    # prerequisites a real run needs (a session cookie, a model id) — an agent asks what is
    # left BEFORE setting those up, and a worklist query that errors out is one nobody uses,
    # which puts us straight back to hand-written lists.
    if not args.model and not args.list_todo:
        logging.error("No --model given. Pass an Anthropic model id explicitly (see --help "
                      "and the module docstring for why there's no default).")
        return 2
    if not args.api_key and not args.list_todo:
        logging.error("No API key. Set $ANTHROPIC_API_KEY or pass --api-key.")
        return 2
    client = None
    if not args.list_todo:
        try:
            from anthropic import Anthropic
        except ImportError:
            logging.error("anthropic SDK not installed. pip install --break-system-packages anthropic")
            return 1
        client = Anthropic(api_key=args.api_key)

    config = Config.load(args.config)
    manifest = load_manifest(args.manifest)
    layout = NoteLayout(args.corpus_root, config, manifest)

    template_path = args.corpus_root / config.get("synthesis.template", "_system/synthesis-template.md")
    if not template_path.exists():
        logging.error(
            "Synthesis template not found at %s. Copy a variant from "
            "_system/synthesis-template-variants/ to %s before running Phase 7 (agentic or "
            "scripted) — this is the highest-leverage decision in the build and must happen "
            "before the Phase 3 pilot, not after.",
            template_path, config.get("synthesis.template", "_system/synthesis-template.md"),
        )
        return 2
    template_text = template_path.read_text()

    lessons = list(iter_lessons(manifest, only=args.only, config=config))
    if args.list_todo:
        return print_todo(lessons,
                          lambda ls: note_dir(args.corpus_root, ls.slug, layout) / 'README.md',
                          phase='P7 synthesis')
    today_str = date.today().isoformat()

    stats = {"synthesized": 0, "skipped": 0, "no_transcript": 0, "failed": 0}

    for lesson in lessons:
        prev_slug, next_slug = lesson_neighbors(manifest, lesson.slug)

        ndir = note_dir(args.corpus_root, lesson.slug, layout)
        transcript_path = ndir / "transcript.md"
        readme_path = ndir / "README.md"

        if not transcript_path.exists():
            # Judgment call: this fallback script only synthesizes from a transcript (Phase 6's
            # output). A text-only lesson with no video has no transcript.md and is skipped here
            # rather than falling back to manifest body_markdown — the agentic default path
            # handles that richer case directly; this narrow scripted fallback does not attempt
            # to replicate it.
            logging.warning("[%s] no transcript.md — run Phase 6 first.", lesson.slug)
            stats["no_transcript"] += 1
            continue
        if should_skip(readme_path, args.force):
            logging.info("[%s] README.md exists, skip.", lesson.slug)
            stats["skipped"] += 1
            continue

        if args.dry_run:
            logging.info("DRY-RUN would synthesize %s", lesson.slug)
            continue

        transcript_text = transcript_path.read_text()
        try:
            body = synthesize_one(client, args.model, template_text, config, lesson,
                                  prev_slug, next_slug, transcript_text, today_str)
            fm = build_readme_frontmatter(config, lesson, today_str)
            full = fm + "\n\n" + body + "\n"
            readme_path.write_text(full)
            stats["synthesized"] += 1
            logging.info("[%s] synthesis written (%d chars).", lesson.slug, len(full))
        except Exception as e:
            logging.exception("[%s] synthesis failed: %s", lesson.slug, e)
            stats["failed"] += 1

    logging.info(
        "Phase 7 done. synthesized=%d skipped=%d no_transcript=%d failed=%d",
        stats["synthesized"], stats["skipped"], stats["no_transcript"], stats["failed"],
    )
    return 0 if stats["failed"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
