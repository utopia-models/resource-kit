---
artifact_type: note
role: directory_index
status: active
version: 1.0
tenant: personal
created: 2026-09-11
updated: 2026-09-11
tags: [template, synthesis]
---

# Synthesis Template Variants

Three complete, droppable replacements for `../synthesis-template.md`, one per broad course shape:

- **`personal-development.md`** — mindset, psychology, self-improvement, coaching. TL;DR, Core
  Concept, Key Distinctions, Common Misconceptions, Exercises / Action Items, Notable Quotes,
  Related Lessons, Resources / Links.
- **`business-operations.md`** — agency, marketing, sales, ops. TL;DR, What This Lesson Teaches,
  The Play, Tools & Stack, Scripts / Templates / Prompts, Numbers & Benchmarks, Pitfalls, Related
  Lessons, Resources / Links.
- **`technical.md`** — coding, engineering. TL;DR, Concept, Code Examples, API / Config Reference,
  Gotchas & Error Modes, Exercises, Related Lessons, Resources / Links.

**How to use one.** During Phase 2 (Scaffold), pick whichever matches this course and copy its
content over `_system/synthesis-template.md` before the Phase 3 pilot — do this before, not after,
piloting, since the pilot exists precisely to catch a framing problem on one lesson before it
propagates to the whole course. Record the choice in `synthesis.variant` in `course.config.json`.
None of the three a fit? Use the default template as-is, or write a fourth variant in this
directory following the same shape (frontmatter contract + body structure + notes for the
synthesizer) — don't force a course into a variant that doesn't suit it.

Each file here is self-contained (frontmatter contract, body structure, and synthesizer notes all
included) because Phase 7 reads whatever sits at `_system/synthesis-template.md` — a variant that
only stated a diff against the default would leave nothing complete to copy into that path.
