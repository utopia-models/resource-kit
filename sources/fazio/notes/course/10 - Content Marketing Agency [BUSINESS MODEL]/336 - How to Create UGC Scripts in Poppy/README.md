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
  lesson_number: 336
  module: "Content Marketing Agency [BUSINESS MODEL]"
  position_in_module: 17
  title: "How to Create UGC Scripts in Poppy"
  duration: "1:24"
  duration_seconds: 84
  video_host: wistia
  media_id: bacdd4k4wn
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158566498/posts/2197446741"
transcript_provenance: "machine-transcribed (mlx-whisper large-v3) — no host captions for this lesson"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[335 - Creating UGC with Seedance 2.0 🎬]]"
  - "[[337 - Seedance 2.0 UGC Example Final Result]]"
display_name: How to Create UGC Scripts in Poppy
summary: "A 90-second walkthrough of running the \"Seedance 2.0\" skill inside Poppy to turn a UGC script into shot references."
module_dir: "10 - Content Marketing Agency [BUSINESS MODEL]"
prev: "[[335 - Creating UGC with Seedance 2.0 🎬]]"
next: "[[337 - Seedance 2.0 UGC Example Final Result]]"
tags: [ai-assisted-agency, client-ascension, ugc, poppy, ai-video-generation, content-automation]
---

# 336 - How to Create UGC Scripts in Poppy

## TL;DR

A 90-second walkthrough of running the "Seedance 2.0" skill inside Poppy to turn a UGC script into shot references. It's a companion to the prior lesson rather than a standalone technique — watch it only if you need the exact click-path for loading files into Poppy and picking a model.

## What This Lesson Teaches

After this lesson, the viewer can load a pre-built Poppy skill and a UGC script into a Poppy chat and have it generate a director's brief plus matching Pinterest visual references for each shot, ready to hand off to a creator search — without having to design that reference-finding process from scratch.

## The Play

1. Download the Seedance 2.0 skill for Poppy (delivered as a prompt file) from the resources below the lesson.
2. Download the UGC script example provided alongside it.
3. Open a new chat in Poppy and attach both files.
4. In the model selector, switch to the Claude Opus model before running anything — the instructor calls this out as the setting that determines result quality.
5. Prompt Poppy to execute the skill against the attached script.
6. Poppy returns a director's brief and pulls Pinterest reference images for each shot described in the script (the example given: a kitchen-counter shot of a woman sipping wine, paired with matching wine and setting references).
7. From the brief, begin sourcing the on-screen creator: the instructor's filter is a "realistic" UGC look — the kind of footage that reads as native, iPhone-shot content rather than produced video.

## Tools & Stack

- **Poppy** — the workspace where the skill and script are uploaded and run as a chat.
- **Seedance 2.0 skill (for Poppy)** — a packaged prompt file that drives the director's-brief-plus-Pinterest-reference workflow; downloaded separately from the script itself. (Transcribed as "Seed Dance 2.0" — corrected to match the product name used in the surrounding lessons.)
- **Claude Opus** — the model selected inside Poppy for this run. The transcript gives the version as "4.7," which does not resolve to a confirmed Claude release; treat the version number as unverified and confirm the exact model against the source video before relying on it.
- **Pinterest** — the source Poppy pulls visual shot references from.

## Scripts / Templates / Prompts

The only instruction the lesson has the viewer type into Poppy is a short trigger phrase to invoke the pre-built skill against the attached script:

```text
execute the skill for this UGC script
```

_(transcribed from speech — verify exact wording against the source video before reusing.)_

## Pitfalls

- **Skipping the model switch** — the instructor is explicit that staying on Poppy's default model rather than switching to Claude Opus will not "get you the best results," implying visibly worse output on the same skill and script.
- **Forgetting to attach the script, not just the skill** — the workflow needs both files connected to the chat; the skill alone has nothing to run against.

## Related Lessons

- [[335 - Creating UGC with Seedance 2.0 🎬]] — the lesson this one continues from; it sets up the same director's-brief/Pinterest-reference method that this lesson replays inside Poppy specifically.
- [[337 - Seedance 2.0 UGC Example Final Result]] — the finished output this setup feeds into.

---

**Transcription corrections**: "Seed Dance 2.0" corrected to "Seedance 2.0" to match the product name used in the title of lessons 335 and 337. "cloud opus" corrected to "Claude Opus" (Anthropic's model line). The model version transcribed as "4.7" is left as-is but unverified — it does not match a confirmed Claude release and should be checked against the source video rather than trusted.

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158566498/posts/2197446741._
