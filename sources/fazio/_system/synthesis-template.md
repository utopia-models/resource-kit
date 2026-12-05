---
artifact_type: template
role: synthesis_template
status: active
version: 1.0
tenant: personal
created: 2026-09-09
updated: 2026-09-09
applies_to: "notes/course/*/*/README.md"
tags: [template, synthesis, business-operations]
---

<!--
VARIANT: agency / marketing / sales / ops courses.

Suits: courses whose load-bearing content is procedures, scripts, tool stacks, and numbers rather
than philosophy or mindset. The viewer is trying to replicate a workflow, not adopt a worldview.

Changes versus the default (../synthesis-template.md): "Key Distinctions" and "Common
Misconceptions" are dropped — this content rarely turns on a conceptual reframe the way a
personal-development lesson does. In their place: "The Play" (the ordered, executable steps),
"Tools & Stack" (named software/services), "Scripts / Templates / Prompts" (copy captured
verbatim — on this kind of course the exact wording of an outreach script or a prompt often IS
the deliverable), and "Numbers & Benchmarks" (every figure the instructor cites, kept with its
context). "Exercises / Action Items" is also dropped in favor of "The Play," since on an
operations course the lesson usually already presents its content as an ordered procedure rather
than a separate set of homework prompts.

HOW TO USE: copy this file's content over `_system/synthesis-template.md` before the Phase 3 pilot.
This file is a complete replacement, not a diff — Phase 7 reads whatever sits at
`_system/synthesis-template.md`, so the variant must stand on its own.
-->

# Lesson Synthesis Template — Business Operations

This is the canonical shape every lesson's `README.md` (the synthesis note) must follow for an
agency/marketing/sales/operations course. Phase 7 (Synthesis) is an agent reading a transcript and
writing this file directly — the agent IS the model, so this template is the contract it writes
against, not a prompt fed to a separate API call. `07_synthesize.py` consumes the same structure
for unattended/CI runs where no agent is in the room.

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

## What This Lesson Teaches

<One paragraph naming the specific outcome or capability this lesson delivers — what the viewer
can DO after watching that they couldn't before. Frame it as a result, not a topic.>

## The Play

<The ordered, executable steps the instructor lays out. This is the operational core of the
lesson — reconstruct the actual sequence, not a thematic summary of it. Number the steps in the
order the instructor gives them, even if the transcript presents them non-linearly.>

1. <Step 1>
2. <Step 2>
3. ...

## Tools & Stack

<Every named piece of software, service, or platform the instructor uses or recommends in this
lesson. Name it exactly as said (product name, not category — "ClickUp," not "a project
management tool"). One line each: what it's for, in this lesson's context.>

- **<Tool name>** — <what it's used for here>
- ...

## Scripts / Templates / Prompts

<Any outreach script, email copy, ad copy, sales line, SOP snippet, or AI prompt the instructor
reads or shows verbatim. Capture it EXACTLY — word for word, including any obviously informal
phrasing or filler the instructor used deliberately. This is the asset a course like this is
often actually being paid for; verbatim capture matters more than paraphrase here. If the source
is spoken and may contain a transcription error, mark it (see notes below).>

```text
<verbatim script/prompt text>
```

## Numbers & Benchmarks

<Every figure the instructor cites — a conversion rate, a price point, a timeframe, a headcount,
a revenue number — WITH the context that makes it meaningful (what it measures, over what period,
under what conditions, whether the instructor calls it typical or exceptional). A cited number
without its context is worse than no number: it looks precise while being unusable, and a future
reader will trust it more than it deserves.>

- **<Number>** — <what it measures and the conditions under which the instructor cites it>
- ...

## Pitfalls

<Mistakes, traps, or "don't do this" warnings the instructor calls out explicitly. List 2–6. Each
is one or two sentences: the mistake and why it costs the viewer.>

- **<Pitfall>** — <why it costs you>
- ...

## Related Lessons

<Wikilinks to other lessons in this course that touch the same play, tool, or numbers. Phase 8
(Concepts) may add more via the concept graph, but the synthesizer should include at least the
immediate before/after lessons and any obvious thematic siblings.>

- [[<NN - Previous>]] — the lesson just before this one in sequence
- [[<NN - Next>]] — the lesson just after this one in sequence
- [[<NN - Thematic sibling>]] — <one-line explanation of the connection>
- [[<Concept>]] — concept page

## Resources / Links

<Everything this lesson makes available beyond the transcript itself: files captured into this
lesson's directory by Phase 5 (templates, spreadsheets, SOP docs — often the real deliverable on
this kind of course), and every external link the lesson pointed to (the manifest's
`external_links` for this lesson). List all of them — a dropped link is a real defect on a
resource-heavy course. Omit either subheading if this lesson genuinely has none of that kind.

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

1. **Verbatim capture beats paraphrase for scripts, copy, and prompts.** On this kind of course
   the exact wording is frequently the product — a paraphrased cold-email script is a different,
   less useful artifact than the one the instructor actually tested. When in doubt, quote it in
   full rather than summarizing it.
2. **A cited number without its context is worse than no number.** "20% conversion rate" with no
   stated baseline, timeframe, or sample invites false confidence. Either capture the context the
   instructor gave, or note explicitly that the number was cited without context — don't silently
   drop the qualifier the instructor did give.
3. **Mark transcript-derived scripts/prompts that may contain transcription error.** A verbatim
   block transcribed from speech (as opposed to on-screen text or a document the instructor
   shared) can contain speech-to-text mistakes in punctuation, product names, or numbers. Add a
   one-line caveat under the block when the source was spoken rather than shown on screen, e.g.
   "_(transcribed from speech — verify exact wording against the source video before reusing.)_"
4. **Preserve the course's own vocabulary over generic synonyms.** If the instructor names a
   framework or gives a named process, use their term, not a generic substitute. (Governed by
   `synthesis.preserve_vocabulary` in `course.config.json`, default true.)
5. **TL;DR criterion**: it must pass the "watch or skip" test. After reading it, the reader should
   know whether they want the full lesson or can rely on the synthesis alone.
6. **Length budget**: the budget is a BAND read from `synthesis.word_budget_bands` in
   `course.config.json`, chosen by how much source material the lesson actually has (transcript +
   body words), and the orchestrator passes you the two numbers — you do not compute them. Treat
   them as permission, not a target. A short lesson deserves a short note: rewriting a 500-word
   transcript into a 500-word synthesis is a paraphrase, not a distillation, and Phase 11 will say
   so. A long procedural lesson may legitimately sit near the top of its band. Where the lesson's
   value IS its exact wording — a call script, a prompt, an email template — describe its structure
   and say where the wording lives rather than reproducing it; a synthesis that copies its
   transcript fails the `reproduction` check regardless of length.

