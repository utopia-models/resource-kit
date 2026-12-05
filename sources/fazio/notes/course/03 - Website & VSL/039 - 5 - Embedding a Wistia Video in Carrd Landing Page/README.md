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
  lesson_number: 39
  module: "Website & VSL"
  position_in_module: 6
  title: "5 - Embedding a Wistia Video in Carrd Landing Page"
  duration: "2:29"
  duration_seconds: 149
  video_host: wistia
  media_id: "kq6j6ectd3"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2159184545/posts/2193892397"
transcript_method: stt
transcript_provenance: "machine-transcribed (mlx-whisper large-v3) — no host captions for this lesson"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[038 - 4 - ChatGPT Landing Page Copy]]"
  - "[[040 - Options #1 - Framer Landing Page Template Walkthrough]]"
display_name: 5 - Embedding a Wistia Video in Carrd Landing Page
summary: "A short troubleshooting clip answering one specific student question: how to get a Wistia-hosted video working inside a Carrd landing page."
module_dir: 03 - Website & VSL
prev: "[[038 - 4 - ChatGPT Landing Page Copy]]"
next: "[[040 - Options #1 - Framer Landing Page Template Walkthrough]]"
tags: [ai-assisted-agency, client-ascension, website-vsl, carrd, wistia, video-embed]
---

# 039 - 5 - Embedding a Wistia Video in Carrd Landing Page

## TL;DR

A short troubleshooting clip answering one specific student question: how to get a Wistia-hosted video working inside a Carrd landing page. The fix is one setting change — stop using Carrd's native Video block and use an Embed block with Wistia's own embed code instead, wrapped in a Container so it can be resized afterward. Two and a half minutes; the synthesis below covers it fully.

## What This Lesson Teaches

After this lesson, the viewer can correctly place a Wistia video (e.g. a VSL) inside a Carrd page and resize it without breaking the embed — something that was apparently going wrong for at least one student (addressed directly to "Emily") before this fix.

## The Play

1. Open the target video in Wistia.
2. In Carrd, add a Container element to the page — this is what will let you resize the video later.
3. Inside the container, do not add a Video block. Add an Embed block instead, name it anything (the instructor uses "VSL"), and set its style to Inline.
4. In Wistia, click "Embed & Share," leave the default options as-is, and copy the generated embed code.
5. Paste that code into the Embed block's code field in Carrd.
6. Use the container's width, spacing, and alignment controls to resize the video — shrinking or growing the container resizes the video with it.
7. Publish and click "View Site" to confirm the embed renders and resizes correctly.

## Tools & Stack

- **Carrd** — the landing-page builder hosting the page; the Container + Embed elements (not the native Video element) are the relevant pieces here.
- **Wistia** — the video host; its "Embed & Share" panel generates the code pasted into Carrd.

## Pitfalls

- **Using Carrd's native "Video" element instead of "Embed"** — this appears to be the actual mistake that prompted the question. The Video element doesn't take a Wistia embed code the same way; Embed is the correct block.
- **Placing the embed without a wrapping Container** — without a container around it, there's no clean way to resize the video after the fact.

## Related Lessons

- [[038 - 4 - ChatGPT Landing Page Copy]] — the lesson just before this one in sequence
- [[040 - Options #1 - Framer Landing Page Template Walkthrough]] — the lesson just after this one in sequence
- [[034 - 0 - Build Your Landing Page With AI (#1 EASIEST METHOD)]] — same landing-page build arc; this lesson is a narrow fix within it

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2159184545/posts/2193892397._

_Correction note: the transcript renders the embed's label as "BSL" twice (e.g. "I'm just going to call it BSL... your BSL is going to be there"); given the module is "Website & VSL" and the lesson is about embedding a video, this is almost certainly a mis-transcription of "VSL" (Video Sales Letter) and is corrected as such above._
