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
  lesson_number: 163
  module: "Client Acquisition"
  position_in_module: 101
  title: "BONUS: Should I use OBS or Loom? Why and HOW"
  duration: "10:22"
  duration_seconds: 622
  video_host: wistia
  media_id: "rosg22cb6o"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158623522/posts/2191624883"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[162 - YouTube SEO and Thumbnails Strategies]]"
  - "[[164 - BONUS YouTuber Equipment & Setup Guide]]"
display_name: "BONUS: Should I use OBS or Loom? Why and HOW"
summary: Lucas walks through OBS (Open Broadcaster Software) as a free alternative to Loom for longer-form or YouTube recordings, touring the interface and the output settings that actually matter, then building both a YouTube-style multi-source scene and a Loom-style webcam-over-screen scene live.
module_dir: 04 - Client Acquisition
prev: "[[162 - YouTube SEO and Thumbnails Strategies]]"
next: "[[164 - BONUS YouTuber Equipment & Setup Guide]]"
tags: [ai-assisted-agency, client-ascension, client-acquisition, obs, screen-recording, video-setup]
---

# 163 - BONUS Should I use OBS or Loom Why and HOW

## TL;DR

Lucas walks through OBS (Open Broadcaster Software) as a free alternative to Loom for longer-form or YouTube recordings, touring the interface and the output settings that actually matter, then building both a YouTube-style multi-source scene and a Loom-style webcam-over-screen scene live. Watch it if you want the click-by-click; this note covers the settings values and the two scene recipes.

## What This Lesson Teaches

After this lesson you can install OBS correctly, configure its recording/output settings to avoid laggy or low-quality captures, and assemble two working recording setups — a full YouTube-style scene and a Loom-style talking-head-over-screen scene — including fixing oversized 4K camera sources and flipping a webcam so eye-line looks natural.

## The Play

1. Download OBS from the official site only, not a rebranded offshoot like StreamLabs or StreamElements, which bundle extra overlays.
2. Orient to the interface: **Canvas** (what recording shows), **Scenes** (saved source combos), **Sources**, **Audio Mixer**, **Scene Transitions**, **Controls**.
3. Settings → General and Stream: leave defaults unless connecting a YouTube/Twitch account for live streaming.
4. Settings → Output: Rate Control **CBR**, bitrate per use case (see Numbers), encoder left on whatever OBS auto-selects — NVENC if you have an NVIDIA GPU, else x264 (CPU).
5. Still in Output: Keyframe Interval 2 (or 0 for auto), Preset at your machine's max quality, Profile High, Multi-pass = two passes, Max B-frames 2.
6. Recording tab: confirm save path (Videos folder on Windows, Movies on Mac, or a custom one via Browse), format MP4, encoder "use stream encoder."
7. Audio: Desktop Audio on default, mic device selected — or rely on a webcam's built-in mic once added as a video source.
8. Video: both resolution fields to 1920×1080, FPS 60.
9. YouTube-style scene: add a Video Capture Device source for your webcam; if oversized (4K camera, 1080p canvas), right-click → Transform → Fit to Screen.
10. Loom-style scene: add Window Capture (one app) or Display Capture (whole monitor), fit to screen, add webcam as a second source, drag its corner handle (hold Shift for aspect ratio) to resize/reposition, flip horizontal if needed so your gaze reads as looking at the screen.
11. Stack the camera source above the screen-capture source so it's visible in output, then **Start Recording**/**Stop** with the same button; file saves to your recording path as MP4.
12. **Start Virtual Camera** sends OBS output into Zoom or Google Meet as your webcam feed.

## Tools & Stack

- **OBS (Open Broadcaster Software)** — free, open-source recording/streaming app; the subject of the whole lesson.
- **StreamLabs / StreamElements** — OBS-based offshoots flagged to avoid; they add overlays and extras the official build doesn't have.
- **Sony A7III + Cam Link 4K** — instructor's own camera and capture card, used as his webcam input.
- **Logitech Brio** — cited as another common 4K webcam likely to need the same "fit to screen" fix.
- **Zoom / Google Meet** — destinations for OBS's virtual-camera output.

## Numbers & Benchmarks

- **20,000 kbps** — instructor's own bitrate for local recording (not streaming), chosen for highest quality.
- **~6,000–8,000 kbps** — typical bitrate ceiling most streaming platforms impose.
- **~16,000–18,000 kbps** — YouTube's higher streaming bitrate allowance, per the instructor.
- **~10,000 kbps** — his suggested fallback if recordings lag or look bad; raise from there until quality breaks again.
- **1920×1080 @ 60 FPS** — his standard video output settings.
- **Keyframe interval 2, two-pass encoding, Max B-frames 2** — his output-quality settings.

## Pitfalls

- **Downloading OBS from an unofficial mirror** — offshoots like StreamLabs bundle overlays and extra software; get it straight from the official OBS site.
- **Using a 4K camera on a 1080p canvas without transforming it** — the source displays oversized until you right-click → Transform → Fit to Screen.
- **Applying streaming-grade bitrate limits to local recording** — recordings can go far higher than any streaming platform accepts, so capping at streaming levels wastes quality for no reason.
- **Leaving the camera source below the screen-capture source** — it won't show up in the final recording; the camera must sit on top in the source stack.

## Related Lessons

- [[162 - YouTube SEO and Thumbnails Strategies]] — the lesson just before this one.
- [[164 - BONUS YouTuber Equipment & Setup Guide]] — the lesson just after this one, on recording hardware.
- [[072 - How to Create 50+ Looms Per Day]] — the counterpart lesson on the Loom side of this same recording-tool decision.

## Resources / Links

**Links**
- [https://obsproject.com/download](https://obsproject.com/download)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158623522/posts/2191624883._
