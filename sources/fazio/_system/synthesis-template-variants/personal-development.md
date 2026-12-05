---
artifact_type: template
role: synthesis_template
status: active
version: 1.0
tenant: personal
created: 2026-09-11
updated: 2026-09-11
applies_to: "notes/**/README.md"
tags: [template, synthesis, personal-development]
---

<!--
VARIANT: personal development / self-help / mindset / coaching courses.

Suits: courses whose load-bearing content is ideas, frameworks, and behavior change — the viewer's
inner world and beliefs are the subject matter, not a procedure or a codebase.

Changes versus the default (../synthesis-template.md): structurally, almost none. The default
template's body shape WAS this shape — it was generalized directly from a personal-development
reference course, so this variant restates it explicitly rather than leaving an operator to
inherit that framing by accident. Copy this over ../synthesis-template.md, or just leave the
default in place; either produces the same output for this kind of course. This file exists so a
personal-development course is a deliberate choice next to business-operations.md and technical.md,
not a silent default nobody decided on.

HOW TO USE: copy this file's content over `_system/synthesis-template.md` before the Phase 3 pilot.
This file is a complete replacement, not a diff — Phase 7 reads whatever sits at
`_system/synthesis-template.md`, so the variant must stand on its own.
-->

# Lesson Synthesis Template — Personal Development

This is the canonical shape every lesson's `README.md` (the synthesis note) must follow for a
personal-development course. Phase 7 (Synthesis) is an agent reading a transcript and writing this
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
whether they should watch/read it in full or rely on this synthesis.>

## Core Concept

<The single load-bearing idea this lesson teaches. One paragraph, maybe two. State it cleanly.
Don't bury the lede.>

## Key Distinctions

<The non-obvious distinctions the instructor draws that separate their framing from the
conventional view. List 3–7. Each is one or two sentences. This is usually the highest-density
value a personal-development lesson provides; capture it carefully rather than compressing it away.>

- **<Distinction 1>** — <one or two sentences>
- **<Distinction 2>** — <one or two sentences>
- ...

## Common Misconceptions

<The wrong-but-popular framings this lesson debunks. List 2–5. Each is one or two sentences naming
the misconception and the corrective.>

- **<Misconception>** — Actually, <correction>.
- ...

## Exercises / Action Items

<What the instructor explicitly asks the viewer to do — journaling prompts, reflection questions,
behavioral experiments, worksheet completions. List 2–8. If a step references a downloadable
asset, don't re-describe the asset here — point at it in Resources / Links.>

1. <Exercise 1>
2. <Exercise 2>
3. ...

## Notable Quotes

<3–7 direct quotes from the transcript, chosen for memorability and density. Include a timestamp
when the transcript has one. Format: `> "Quote text." — [HH:MM:SS]`>

> "<Quote>" — [HH:MM:SS]

> "<Quote>" — [HH:MM:SS]

## Related Lessons

<Wikilinks to other lessons in this course that touch the same material. Phase 8 (Concepts) may
add more via the concept graph, but the synthesizer should include at least the immediate
before/after lessons and any obvious thematic siblings.>

- [[<NN - Previous>]] — the lesson just before this one in sequence
- [[<NN - Next>]] — the lesson just after this one in sequence
- [[<NN - Thematic sibling>]] — <one-line explanation of the connection>
- [[<Concept>]] — concept page

## Resources / Links

<Everything this lesson makes available beyond the transcript itself: files captured into this
lesson's directory by Phase 5, and every external link the lesson pointed to (the manifest's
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

1. **Don't flatten the instructor's phrasing into neutral AI prose.** The point of a synthesis is
   to preserve *this course's* specific framing, not to produce a generic summary that could have
   come from any course on the topic. If the instructor says something in their own words, keep
   their words.
2. **Preserve the course's own vocabulary over generic synonyms.** When the instructor coins a term
   or uses one idiosyncratically, use their term, not a synonym. (Governed by
   `synthesis.preserve_vocabulary` in `course.config.json`, default true.)
3. **Quote selection criterion**: a quote earns its place only if it communicates something
   specific on its own — if someone could share just that line and it would land without the rest
   of the video around it. A generic motivational line is not worth quoting; it makes the synthesis
   feel hollow.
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
