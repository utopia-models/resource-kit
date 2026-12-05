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
  lesson_number: 335
  module: "Content Marketing Agency [BUSINESS MODEL]"
  position_in_module: 16
  title: "Creating UGC with Seedance 2.0 🎬"
  duration: "13:29"
  duration_seconds: 809
  video_host: "wistia"
  media_id: "48tgdotkmn"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158566498/posts/2197446712"
transcript_provenance: "machine-transcribed (mlx-whisper large-v3) — no host captions for this lesson"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[334 - Generate Consistent AI Characters For Ads With Open Art AI]]"
  - "[[336 - How to Create UGC Scripts in Poppy]]"
display_name: Creating UGC with Seedance 2.0 🎬
summary: This lesson is a screen-recorded walkthrough of turning a written UGC ad script into a finished AI-generated video, using a custom Claude skill paired with the Seedance 2.0 video model.
module_dir: "10 - Content Marketing Agency [BUSINESS MODEL]"
prev: "[[334 - Generate Consistent AI Characters For Ads With Open Art AI]]"
next: "[[336 - How to Create UGC Scripts in Poppy]]"
concepts: ["[[GoHighLevel]]"]
tags: [ai-assisted-agency, client-ascension, content-marketing-agency, ugc, ai-video-generation, seedance]
---

# 335 - Creating UGC with Seedance 2.0 🎬

## TL;DR

This lesson is a screen-recorded walkthrough of turning a written UGC ad script into a finished AI-generated video, using a custom Claude skill paired with the Seedance 2.0 video model. It shows the actual reference-image sourcing, prompting, and iteration loop the instructor uses to get a realistic "shot on iPhone" result, not just the button clicks. Watch the full video to see the actual generations; this note gives the reusable process.

## What This Lesson Teaches

After this lesson, the viewer can take any existing UGC ad script and turn it into a multi-scene AI-generated video that reads as authentic creator-shot footage, using a Claude skill to convert the script into segmented, image-referenced Seedance 2.0 prompts, and knows how to hold a consistent "creator" identity and product across every 15-second segment of the ad.

## The Play

1. Download the instructor's custom Claude skill (a "Seedance 2.0 UGC Ad Director") from the link on the lesson page.
2. In Claude desktop, open the sidebar menu, go to Customize skills, choose "+ Create skill," then "Upload skill," and drag in the provided zip to install it.
3. Trigger the skill (three-dot menu → "try in chat," or its slash command) on Claude Opus 4.7, and upload an existing UGC ad script as the input.
4. Confirm the run is working by watching for the skill to visibly read its own director rules before producing output; if it jumps straight to an answer, re-run it.
5. Let the skill split the script into 15-second segments (Seedance 2.0's per-clip length limit) and generate Pinterest search links for each: one set for the on-camera "creator," one per scene for locations and props.
6. Browse the Pinterest links like a casting director: pick a clean reference photo (no emojis, no watermarks) matching the realistic, amateur-shot look, and save it under a clear filename such as "creator."
7. Do the same for each scene's setting and prop references (e.g. a kitchen counter, a $100 bill, the product itself), saving each image separately.
8. Move to the tool hosting Seedance 2.0 (heard in the recording as "Max Fusion" — see naming note below), open its Seedance 2.0 video generator, and upload the saved reference images (up to 9 per generation).
9. Paste in the skill's generated prompt for that segment, which already tags each uploaded image by number and includes the exact dialogue line from the original script.
10. Set the clip to 15 seconds and 720p — the lower resolution is deliberate, to avoid an overly polished look that would break the "real iPhone footage" illusion — then generate.
11. Review the result against the script's intent; use the "Remix" option to regenerate with the same setup rather than re-uploading everything, tightening the prompt (more blocking/action detail, extra reference images) each pass until product and hand-action consistency hold.
12. For the next segment, extract a still frame from the accepted prior clip and feed it back in as the new "creator" reference, so the same person and outfit carry across all four segments, then repeat steps 8–11 for each remaining segment.

## Tools & Stack

- **Claude (desktop app)** — runs the custom skill that reads the UGC script and breaks it into directed, image-referenced prompts per scene.
- **Seedance 2.0 UGC Ad Director (custom Claude skill)** — instructor-authored skill, distributed as a zip, installed through Claude's Skills UI.
- **Claude Opus 4.7** — the model the instructor specifies for running the skill.
- **Pinterest** — sourced for realistic creator, location, and product-styling reference photos.
- **Seedance 2.0** — the video generation model that turns the images plus prompt into each 15-second clip.
- **"Max Fusion"** (name uncertain, see note below) — the platform hosting Seedance 2.0 in this workflow; supports up to 9 reference images per generation, a "Remix" regenerate button, and a frame-extraction tool used for continuity references.

## Scripts / Templates / Prompts

The skill outputs one full text-to-video prompt per 15-second segment rather than a single freeform description. Each prompt names the shot type and camera position (for example, a handheld medium shot at roughly eye level), tags the uploaded reference images by number so the model knows which face, location, and prop belongs where, spells out the physical action beat by beat (hand placement, what is being picked up or gestured at), and appends the segment's actual line of dialogue from the source script verbatim. The instructor hand-edits this generated prompt between attempts — adding stricter blocking or swapping in a tighter reference image — rather than writing prompts from scratch each time.

_(Prompt structure is transcribed from screen narration — verify exact phrasing against the source video before reusing.)_

## Numbers & Benchmarks

- **15 seconds** — Seedance 2.0's per-clip length limit; the skill automatically splits any longer script into that many segments (4 segments for the script used in this lesson).
- **Up to 9 reference images** — the maximum the instructor shows uploading into a single Seedance 2.0 generation in this tool.
- **720p** — the resolution the instructor deliberately sets, rather than higher, specifically to preserve an authentic "shot on iPhone" look instead of an AI-polished one.
- **13:29** — the runtime of this lesson itself.

## Pitfalls

- **Not checking the skill actually read its own rules first** — if Claude jumps straight to an answer instead of visibly processing the ad-director instructions, the output isn't following the intended structure; re-run it.
- **Leaving resolution at a higher default** — a crisper render reads as AI-generated rather than real creator footage; the instructor holds it at 720p on purpose.
- **Vague scene prompts** — under-specified direction produced visible errors in the instructor's own attempts (a stemless glass with no wine in it, inconsistent product identity); more explicit physical blocking and extra reference images fixed it.
- **Dropping creator continuity between segments** — without reusing a frame extracted from the previous accepted clip as the next segment's creator reference, the same "person" can drift in appearance across segments.
- **Expecting a first-pass result** — the instructor runs several remix passes and multiple full variants of the same scene before picking a final one; budget for iteration rather than a single generate-and-done pass.

## Related Lessons

- [[334 - Generate Consistent AI Characters For Ads With Open Art AI]] — the lesson just before this one in sequence.
- [[336 - How to Create UGC Scripts in Poppy]] — the lesson just after this one in sequence.
- [[337 - Seedance 2.0 UGC Example Final Result]] — shows a finished output produced with this same Seedance 2.0 workflow.

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158566498/posts/2197446712._

**Transcription note:** corrected "Seed Dance," "C-DAN," and "C-DAN Superno" (speech-to-text mishearings) to "Seedance 2.0" throughout. The tool name transcribed as "Max Fusion" could not be confidently resolved to a known product from context and is left as heard — verify it against the source video before relying on it.
