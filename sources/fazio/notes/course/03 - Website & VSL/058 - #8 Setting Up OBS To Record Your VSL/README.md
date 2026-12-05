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
  lesson_number: 58
  module: "Website & VSL"
  position_in_module: 25
  title: "#8: Setting Up OBS To Record Your VSL"
  duration: "8:27"
  duration_seconds: 507
  video_host: wistia
  media_id: suy9oy4j29
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158348403/posts/2190543889"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[057 - #7 How To Turn Your VSL Script Into A Gamma Doc]]"
  - "[[059 - Finished VSL Example #1]]"
display_name: "#8: Setting Up OBS To Record Your VSL"
summary: A live, from-scratch walkthrough of building an OBS Studio scene that records a talking-head webcam next to a Gamma doc slide deck for a VSL — camera source, screen/window capture, a matching color background, and mic input.
module_dir: 03 - Website & VSL
prev: "[[057 - #7 How To Turn Your VSL Script Into A Gamma Doc]]"
next: "[[059 - Finished VSL Example #1]]"
concepts: ["[[Gamma]]"]
tags: [ai-assisted-agency, client-ascension, obs-studio, vsl-production, screen-recording, webcam-setup]
---

# 058 - #8 Setting Up OBS To Record Your VSL

## TL;DR

A live, from-scratch walkthrough of building an OBS Studio scene that records a talking-head webcam next to a Gamma doc slide deck for a VSL — camera source, screen/window capture, a matching color background, and mic input. Watch the video if you want to see the exact drag-and-crop motions; this note gives you the sequence and settings to replicate it.

## What This Lesson Teaches

After this lesson you can build an OBS scene from zero that places your face beside your slides with no visible gaps, mismatched colors, or stray browser chrome, and with clean single-source audio — the standard look used for the course's VSL recordings.

## The Play

1. Open OBS, delete any existing scene, and create a new scene from scratch.
2. Click **+** under Sources, choose **Video Capture Device**, name it (e.g. "camera"), and select the physical device. The instructor compares options live: a built-in ultra-fine display camera looks weak unless paired with a good iPad/MacBook camera; the FaceTime camera is acceptable; an external camera (his Sony ZV-E10) looks noticeably crisper than either.
3. If using FaceTime camera, hold **Option** and drag a corner handle to crop/zoom into a tighter framing.
4. Once satisfied with the better source, delete the other camera source so only one remains.
5. Add a second source: **Window Capture** (or **Display Capture** if the window won't register) pointed at the Gamma doc/slides. If capture doesn't populate, restart the computer — it often fails to register a window opened before OBS was running. Put this capture on a second monitor if available.
6. Resize and reposition both sources with Option+drag so the camera and the slides fill the frame side by side with no empty gap and nothing cut off.
7. If the slide capture shows a stray purple browser/tab bar at the edge, Option+drag that edge inward to crop it out rather than using the Properties > Crop dialog.
8. Add a **Color Source** behind everything to fill the remaining background, and use the color picker's eyedropper to match it exactly to the slide deck's background color (white, in this case) — an unmatched background reads as a visible seam.
9. For audio, click **+**, add **Audio Input Capture**, select the external mic (his Scarlett Solo USB), and set it to **Mono** in Advanced Audio Properties — stereo caused audio to only play from the left channel.
10. In the audio mixer, find the **Mic/Aux** track (the computer's built-in mic) and pull its fader all the way down to zero so only the external mic is ever picked up.

## Tools & Stack

- **OBS Studio** — scene/source compositor used to record the VSL.
- **Gamma** — the slide-deck tool being screen-captured as the VSL's visual track (built in the prior lesson).
- **Sony ZV-E10** — external camera used as the preferred video source.
- **FaceTime camera / built-in webcam** — fallback video source if no external camera is available.
- **Scarlett Solo (USB)** — external audio interface/mic used as the input source.

## Pitfalls

- **Leaving Mic/Aux active** — if the built-in computer mic fader isn't zeroed out, it keeps capturing alongside the external mic, muddying audio.
- **Stereo mic input** — left uncorrected, it can route audio to only one channel; set the input to mono.
- **Opening OBS after other tabs/windows** — Window/Display Capture may fail to register the target; a restart usually fixes it.
- **Mismatched background color** — skipping the Color Source/eyedropper step leaves a visible seam between the capture and the surrounding frame.
- **Relying on Properties > Crop** for stray browser bars — the instructor found Option+drag cropping faster and more precise for trimming edges.

## Related Lessons

- [[057 - #7 How To Turn Your VSL Script Into A Gamma Doc]] — builds the Gamma slide deck that this lesson's Display/Window Capture source records.
- [[059 - Finished VSL Example #1]] — a finished VSL recorded with this OBS setup.

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158348403/posts/2190543889._
