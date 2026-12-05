---
artifact_type: prompt
role: subagent_brief
display_name: Lesson synthesis subagent brief
status: active
version: 1.0
tenant: personal
created: 2026-09-11
updated: 2026-09-11
applies_to: "one lesson, dispatched by the Phase 7 orchestrator"
tags: [pipeline, synthesis, subagent]
---

# Subagent brief — write one lesson's synthesis

**Orchestrator: send this file by reference, with the parameters filled in below. Do not paraphrase
it.**

`install-course/SKILL.md` §5.1 already says: *"Give every subagent the same spec, by reference. A
paraphrase is a second template that drifts from the first, and then the course has two synthesis
shapes and no record of why."* That rule was stated about the synthesis template — and then the
brief that carried the reference was itself composed fresh, in the orchestrator's own words, on
every single fan-out. An unversioned paraphrase with no stop conditions, generated N times.

That is why, on one real build, two subagents improvised when their inputs were missing: one ran a
pipeline script concurrently with the orchestrator's own run, and one reconstructed metadata it
could not read. Neither was told not to, because the thing that would have told them was
improvised per call. A rule you restate is a rule you can drop.

---

## Parameters

| | |
|---|---|
| **Slug** | `<SLUG>` |
| **Transcript** | `<TRANSCRIPT_PATH>` |
| **Write to** | `<README_PATH>` |
| **Template** | `_system/synthesis-template.md` — **read it yourself; do not rely on this brief to summarize it** |
| **Word budget** | `<MIN>`–`<MAX>` words (already computed for this lesson's source length — do not recompute) |
| **Previous / next** | `<PREV_SLUG>` / `<NEXT_SLUG>` |

## STOP CONDITIONS — check these before writing anything

Each of these means **write nothing, change nothing, and report back**. Returning "I could not do
this and here is why" is a successful outcome. Producing a plausible file from missing inputs is the
one genuinely bad outcome, because it is indistinguishable from success at a glance and it survives
into the corpus.

1. **The transcript does not exist, or is shorter than 50 words.** Do not substitute the lesson's
   page text, its title, or your own knowledge of the topic. A 48-word blurb standing in for eight
   hours of video is a real incident in this pipeline's history, and skip-if-exists would have made
   it permanent.
2. **The transcript says its lesson is silent or has no speech.** Some lessons are wordless screen
   recordings. Write nothing; report the slug.
3. **The target README already exists.** The orchestrator is working from a stale list. Report it —
   do not overwrite, and do not assume you were meant to.
4. **Anything about the parameters does not match what you find on disk** — a slug that resolves
   nowhere, a path outside the corpus. Report; do not go looking for the "real" one.

## Hard rules

- **Never run anything in `_system/scripts/`.** Not to check state, not to regenerate an index, not
  to "help". Those scripts are the orchestrator's alone; several rewrite corpus-wide files
  wholesale, and one concurrent run can undo a phase. If you think a script needs running, say so
  and stop.
- **Read the template file yourself.** Its section list is the contract, and Phase 11 checks the
  synthesis against it.
- **Write exactly one file**, at `<README_PATH>`. Create nothing else, anywhere.
- **Do not reproduce the transcript.** Phase 11 measures the share of your 10-word sequences that
  appear verbatim in it and fails above a threshold. Where the lesson's value *is* its exact wording
  — a call script, a prompt, an email template — describe its structure and say where the wording
  lives.
- **Wikilinks are bare**: `[[<NNN - Lesson Title>]]`, never a path. Use the exact slugs you were
  given for previous/next; do not invent links to lessons you have not been told exist.
- **Frontmatter must be valid YAML.** A lesson title can contain a quote; a value containing one
  must be escaped inside a double-quoted scalar or wrapped in single quotes. Fourteen notes in one
  real corpus had frontmatter no parser could load, and every property in them was silently lost.

## Report back

One line: the slug, the word count you wrote, and anything you could not honour. If you stopped,
say which stop condition fired.
