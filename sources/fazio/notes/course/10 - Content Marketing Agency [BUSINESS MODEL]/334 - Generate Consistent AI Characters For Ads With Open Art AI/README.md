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
  lesson_number: 334
  module: "Content Marketing Agency [BUSINESS MODEL]"
  position_in_module: 15
  title: "Generate Consistent AI Characters For Ads With Open Art AI"
  duration: "7:32"
  duration_seconds: 452
  video_host: "wistia"
  media_id: "g3tokcbgjc"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158566498/posts/2191400467"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[333 - How to Make Static Ads]]"
  - "[[335 - Creating UGC with Seedance 2.0 🎬]]"
display_name: Generate Consistent AI Characters For Ads With Open Art AI
summary: "A short screen-recorded demo of turning one screenshot of an existing AI UGC actor into new b-roll: generate a matching still in Open Art AI, then animate that still into a clip with Cling."
module_dir: "10 - Content Marketing Agency [BUSINESS MODEL]"
prev: "[[333 - How to Make Static Ads]]"
next: "[[335 - Creating UGC with Seedance 2.0 🎬]]"
tags: [ai-assisted-agency, client-ascension, content-marketing-agency, ai-ugc, image-to-video, ai-characters]
---

# 334 - Generate Consistent AI Characters For Ads With Open Art AI

## TL;DR

A short screen-recorded demo of turning one screenshot of an existing AI UGC actor into new b-roll: generate a matching still in Open Art AI, then animate that still into a clip with Cling. The real lesson is about faking imperfection (iPhone-grade griminess) to beat the "too clean, obviously AI" look, not about the software's mechanics.

## What This Lesson Teaches

The viewer leaves able to take a character already generated on an AI UGC platform and reuse that same face/body across new scenes and new video clips, instead of generating a fresh, inconsistent-looking actor for every ad. This is how a single UGC persona gets stretched into a full set of ad variations.

## The Play

1. Start from a screenshot of the character already generated on an AI UGC platform (here, Make UGC).
2. In Open Art AI, open the Images tab and switch to the Nano Banana model.
3. Upload the character screenshot as the reference image and write a scene prompt describing the action and setting — e.g. the man sitting in his kitchen eating chicken and broccoli, looking sad while scrolling his phone.
4. Turn on auto/quick enhance so the tool expands the prompt into a fuller scene description before generating; check spelling first, since enhance quality depends on it.
5. Review the two generated images. If they look too polished or high-production, add explicit language — "shot on iPhone 12," low quality, grainy texture, muted colors, "user generated content" — and regenerate.
6. If Nano Banana still won't hit the look, switch to a different, more photorealistic image-to-image model inside Open Art AI, confirm it accepts an image input, set the aspect ratio (9:16), and re-run.
7. Keep iterating — there is no fixed formula, it's trial and error until you land the "perfect first frame," since that still is what gets animated next.
8. Take the chosen still into the Video tab, select Cling (2.1), pull the image from history, and add a short motion prompt describing what happens in the clip — e.g. his food going cold as he keeps scrolling.
9. While a clip renders, go back to Images and generate the next still in parallel so multiple shots are moving through the pipeline at once.
10. Discard weak generations (character drift, off-model look, clips that "just didn't work"); keep and download what works — even a couple of usable seconds — and send finished assets to the editor.

## Tools & Stack

- **Open Art AI** — the platform used for both image generation (Images tab) and image-to-video generation (Video tab) throughout this workflow.
- **Nano Banana** — the image model inside Open Art AI used first, for image-to-image generation of the character in new scenes.
- **Image Gen** — an alternate, more photorealistic image-to-image model in Open Art AI, used when Nano Banana doesn't land the target look.
- **Cling (2.1)** — the video model used to animate the finished still into a short clip; described as "pretty strong."
- **Make UGC** — the AI UGC platform where the original character was first generated; its output screenshot is the seed image for this whole process.

## Numbers & Benchmarks

- **7:32** — total runtime of this lesson (452 seconds).
- **9:16** — aspect ratio set when switching to the alternate photorealistic image model, for vertical ad format.
- **iPhone 12** — repeatedly cited as the reference quality bar to imitate: low quality, grainy, not "high production camera."

## Pitfalls

- **Over-polished output reads as AI** — a too-clean, high-production image or clip breaks the UGC illusion; the fix is prompt language that forces lower fidelity (iPhone 12, grainy, muted).
- **No universal prompt formula** — the instructor says directly that this is experimentation; expecting one prompt recipe to work every time wastes generations.
- **A generation can fail outright** — one attempt is called out as not working at all, with the character changing entirely; those outputs get discarded, not patched.
- **Bad spelling degrades auto-enhance** — since quick/auto enhance rewrites the prompt for you, a misspelled input can carry through into the enhanced version and the resulting image.

## Related Lessons

- [[333 - How to Make Static Ads]] — the lesson just before this one in sequence.
- [[335 - Creating UGC with Seedance 2.0 🎬]] — the lesson just after this one in sequence.

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158566498/posts/2191400467._
