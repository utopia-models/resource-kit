---
artifact_type: template
role: synthesis_template
status: active
version: 1.0
tenant: personal
created: 2026-09-11
updated: 2026-09-11
applies_to: "notes/**/README.md"
tags: [template, synthesis, technical]
---

<!--
VARIANT: coding / engineering / technical courses.

Suits: courses whose load-bearing content is code, APIs, configuration, and tooling — correctness
of the reproduced artifact matters more than prose framing.

Changes versus the default (../synthesis-template.md): "Key Distinctions" and "Common
Misconceptions" are dropped in favor of "Code Examples" (fenced, language-tagged, captured
accurately) and "API / Config Reference" (the flags, parameters, endpoints, or config keys the
lesson introduces). "Common Misconceptions" is replaced by "Gotchas & Error Modes," which plays a
similar role but is framed around failure at the terminal/compiler rather than a wrong belief.
"Exercises / Action Items" is kept, since technical courses commonly do assign hands-on exercises.

HOW TO USE: copy this file's content over `_system/synthesis-template.md` before the Phase 3 pilot.
This file is a complete replacement, not a diff — Phase 7 reads whatever sits at
`_system/synthesis-template.md`, so the variant must stand on its own.
-->

# Lesson Synthesis Template — Technical

This is the canonical shape every lesson's `README.md` (the synthesis note) must follow for a
coding/engineering course. Phase 7 (Synthesis) is an agent reading a transcript and writing this
file directly — the agent IS the model, so this template is the contract it writes against, not a
prompt fed to a separate API call. `07_synthesize.py` consumes the same structure for
unattended/CI runs where no agent is in the room.

---

## Frontmatter contract

Every per-lesson `README.md` MUST carry exactly this frontmatter:

```yaml
---
artifact_type: note
type: source                          # per OCP — summarizes immutable source media
role: video_synthesis
status: active
version: 1.0
tenant: <corpus.tenant from course.config.json>
created: <ISO date when synthesis was generated>
updated: <ISO date>
source:
  lesson_number: <global ordinal, matches the manifest — not a per-module counter>
  module: "<module_title from the manifest, or null for a flat course>"
  title: "<exact title from the manifest>"
  duration: "<MM:SS or H:MM:SS, as displayed>"
  duration_seconds: <integer>
  video_host: "<manifest lessons[].video.host — wistia | vimeo | youtube | loom | mux | html5 | null>"
  media_id: "<manifest lessons[].video.media_id, or null>"
  source_url: "<manifest lessons[].source_url>"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[<NN - Previous Lesson Title>]]"
  - "[[<NN - Next Lesson Title>]]"
  - "[[<Concept>]]"
tags: [<corpus.base_tags>, <module tag>, <concept tags>]
---
```

Use `null` for any `source:` field the manifest genuinely doesn't have. Do not omit the key or
invent a value.

## Body structure

Below the frontmatter, the body MUST contain these sections in this exact order:

```markdown
# <NN - Title>

> _<Epigraph from the lesson if the manifest has one, italicized, attributed. Omit this block
> entirely if there is no epigraph — do not invent one.>_
> _— <Author>_

<!-- BEGIN:SECTIONS -->

## TL;DR

<2–3 sentences. The reader should leave knowing what this lesson is fundamentally about and
whether they should watch it in full or rely on this synthesis.>

## Concept

<The single load-bearing idea or mechanism this lesson teaches — the mental model, not just the
syntax. One paragraph, maybe two. State it cleanly.>

## Code Examples

<Every meaningful code sample the instructor writes or shows on screen. Capture it EXACTLY as
written — same variable names, same structure, same (even suboptimal) style. Never "improve",
refactor, or modernize a captured example; a reader comparing this note against the video needs it
to match. Always fence with the correct language tag. If a snippet is assembled incrementally on
screen across several steps, either capture the final complete version or capture each step and
say so — don't silently merge partial states into something the instructor never actually ran.>

```<language>
<code, exactly as shown>
```

## API / Config Reference

<Flags, parameters, endpoints, config keys, or environment variables this lesson introduces or
relies on. One line each: name, what it does, default if stated. This is reference material a
reader will scan rather than read start to end — keep it terse and scannable, not narrative.>

- `<name>` — <what it does> (default: `<value>`, if stated)
- ...

## Gotchas & Error Modes

<Failure modes the instructor calls out explicitly — a specific error message, a version
mismatch, an easy-to-miss step whose omission breaks the example, a platform-specific quirk. List
2–6. Each names the failure and the fix or workaround.>

- **<Gotcha>** — <what breaks, and the fix>
- ...

## Exercises

<What the instructor explicitly asks the viewer to build, extend, or debug. List 2–6.>

1. <Exercise 1>
2. <Exercise 2>
3. ...

## Related Lessons

<Wikilinks to other lessons in this course that touch the same API, pattern, or tool. Phase 8
(Concepts) may add more via the concept graph, but the synthesizer should include at least the
immediate before/after lessons and any obvious thematic siblings.>

- [[<NN - Previous>]] — the lesson just before this one in sequence
- [[<NN - Next>]] — the lesson just after this one in sequence
- [[<NN - Thematic sibling>]] — <one-line explanation of the connection>
- [[<Concept>]] — concept page

## Resources / Links

<Everything this lesson makes available beyond the transcript itself: files captured into this
lesson's directory by Phase 5 (starter/finished code, slides, cheat sheets), and every external
link the lesson pointed to (the manifest's `external_links` for this lesson — often docs pages,
repos, or package registry links on a technical course). List all of them — a dropped link is a
real defect on a resource-heavy course. Omit either subheading if this lesson genuinely has none
of that kind.

RULE: external links are reproduced exactly as captured — URL and anchor text both. Never shorten,
normalize, retitle, or resolve a redirect.>

**Files**
- [<Asset title from the manifest>](./<filename Phase 5 actually saved>)

**Links**
- [<anchor_text, exactly as written>](<url, exactly as captured>)

---

_Synthesized from transcript on <date>. Source: <source_url>._
```

<!-- END:SECTIONS -->

## Notes for the synthesizer

1. **Code must be captured exactly, never "improved."** Do not fix a bug you notice, rename a
   variable for clarity, update deprecated syntax, or reformat to a different style. The synthesis
   documents what the instructor actually did; "fixing" it silently makes the note wrong about the
   video, even if the fix is objectively better code.
2. **Mark transcript-derived code as possibly transcription-error-prone.** A snippet reconstructed
   from spoken narration (the instructor describing code aloud, rather than clean text visible on
   screen or in shown source) can contain speech-to-text errors — a mis-heard identifier, a dropped
   symbol, wrong capitalization. Add a one-line caveat under such a block, e.g. "_(transcribed from
   speech — verify against the source video before running.)_" Code captured from an on-screen
   editor or a shared repo does not need this caveat.
3. **Preserve the course's own vocabulary over generic synonyms.** If the instructor names a
   pattern, a workflow, or a tool their own way, use their term. (Governed by
   `synthesis.preserve_vocabulary` in `course.config.json`, default true.)
4. **TL;DR criterion**: it must pass the "watch or skip" test. After reading it, the reader should
   know whether they want the full lesson or can rely on the synthesis alone.
5. **Length budget**: the budget is a BAND read from `synthesis.word_budget_bands` in
   `course.config.json`, chosen by how much source material the lesson actually has (transcript +
   body words), and the orchestrator passes you the two numbers — you do not compute them. Treat
   them as permission, not a target. A short lesson deserves a short note: rewriting a 500-word
   transcript into a 500-word synthesis is a paraphrase, not a distillation, and Phase 11 will say
   so. A long procedural lesson may legitimately sit near the top of its band. Where the lesson's
   value IS its exact wording — a call script, a prompt, an email template — describe its structure
   and say where the wording lives rather than reproducing it; a synthesis that copies its
   transcript fails the `reproduction` check regardless of length.
