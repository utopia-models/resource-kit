---
artifact_type: note
type: source
role: video_synthesis
status: active
version: 1.0
tenant: personal
created: 2026-09-10
updated: 2026-09-10
source:
  lesson_number: 462
  module: "AI Development & Workflows"
  position_in_module: 36
  title: "Poppy.ai Overview"
  duration: "10:23"
  duration_seconds: 623
  video_host: wistia
  media_id: "e7z10im1zw"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2159184314/posts/2189330750"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[461 - 13 - LIVE RAG Agent Build Walkthrough]]"
  - "[[463 - POPPY TEAM VIDEO Basics of Poppy AI]]"
display_name: Poppy.ai Overview
summary: Poppy AI is a visual whiteboard where you drop in reference media — videos, docs, links, notes — group it so an attached AI chat understands what each cluster is for, and then prompt against the whole board.
module_dir: 13 - AI Development & Workflows
prev: "[[461 - 13 - LIVE RAG Agent Build Walkthrough]]"
next: "[[463 - POPPY TEAM VIDEO Basics of Poppy AI]]"
concepts: ["[[ChatGPT]]", "[[GoHighLevel]]", "[[Poppy AI]]", "[[YouTube]]"]
tags: [ai-assisted-agency, client-ascension, ai-development-workflows, poppy-ai, ai-whiteboard, content-generation]
---

# 462 - Poppy.ai Overview

## TL;DR

Poppy AI is a visual whiteboard where you drop in reference media — videos, docs, links, notes — group it so an attached AI chat understands what each cluster is for, and then prompt against the whole board. The lesson is a live demo: the instructor builds a small knowledge base and generates a full cold-email sequence from it in a few minutes. Watch it if you want the exact click-path; skip it if you already know how a context/knowledge-base whiteboard tool works and just need the concept.

## What This Lesson Teaches

After this lesson, the viewer can set up a Poppy AI board that turns someone else's training content plus their own business details into ready-to-use marketing copy, instead of manually re-watching source material and drafting from scratch. The lesson demonstrates the mechanism end to end — importing reference material, telling the AI what it's looking at, feeding it business context, and locking in formatting rules — rather than just describing the tool.

## The Play

1. Open the Poppy board and add an AI chat panel (keyboard shortcut "C"); pick a model from the dropdown.
2. Pull in reference material by pasting a source link directly onto the canvas — here, two YouTube videos on Jeremy Haynes's email-sequence strategy.
3. Drag related items into a named "group" (e.g. "Email sequence writing training") so the AI has a labeled category for that content rather than loose, uncategorized items.
4. Build a second group with information about the operator/business: a website link, an optional note, and a personal YouTube video for background/voice.
5. Create a third, initially empty group named "output instructions" for formatting rules.
6. Connect the relevant groups to the chat node by dragging a line between them, then run a first prompt referencing the knowledge base and naming the client/business to get an initial draft.
7. Fill the "output instructions" group with short text rules (reading level, sign-off, follow-up reminder, opening line) as separate text notes, then connect that group too.
8. Re-run the prompt telling the AI to follow every instruction in the knowledge base, and check the output against those rules.

## Tools & Stack

- **Poppy AI** — the core tool: an AI whiteboard that lets you drop in video, text, images, and documents, group them for context, and connect the groups to an AI chat to generate content.
- **YouTube** — source of the training videos imported onto the board as reference material.
- **ChatGPT** — mentioned only in passing as an alternative way to generate "about me" background content before importing it.

## Scripts / Templates / Prompts

Two prompts drive the demo. The first pulls a draft from the knowledge base and strategy source:

```text
Using the information in your knowledge base, write a high converting email sequence following Jeremy Haynes' strategy for [client] from [business].
```

The second, run after the "output instructions" group is connected, forces the model to apply the formatting rules:

```text
Follow all instructions in your knowledge base.
```

_(Transcribed from host captions; wording may not be pixel-exact to what was typed on screen.)_

The output-instruction rules themselves are not quoted verbatim here — in the demo they cover: writing at roughly an eighth-grade reading level, always signing off with the sender's name and business, reminding the prospect to book a call if they haven't, and opening every email the same way.

## Numbers & Benchmarks

- **~4–5 minutes** — instructor's estimate of how long it took Poppy to generate the full email sequence during the demo, versus what he says could be "a few hours" if you manually watched the full-length strategy videos and wrote/tested the emails yourself. Self-reported, single demo run, no independent verification.
- **10:23** — total runtime of this lesson (623 seconds).

## Pitfalls

- **Skipping the "about you" group** — the instructor is explicit that the AI "needs to know about you" (name, business, website, voice) before it can personalize output; without that group, generated copy has nothing to draw on beyond the imported strategy source.
- **Skipping the output-instructions group** — the instructor sets this up specifically because he wants "the same kind of similar output each time"; without explicit rules connected to the chat, formatting (reading level, sign-off, opening line) won't be consistent run to run.

## Related Lessons

- [[461 - 13 - LIVE RAG Agent Build Walkthrough]] — the lesson just before this one in sequence
- [[463 - POPPY TEAM VIDEO Basics of Poppy AI]] — the lesson just after this one in sequence, a Poppy-team-produced deeper walkthrough

## Resources / Links

**Links**
- [https://start.getpoppy.ai/clientascension](https://start.getpoppy.ai/clientascension)
- [https://drive.google.com/drive/u/3/folders/1kdvh8Lf32CYLPOrG4CC_I73Mios3nZXQ](https://drive.google.com/drive/u/3/folders/1kdvh8Lf32CYLPOrG4CC_I73Mios3nZXQ)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2159184314/posts/2189330750._
