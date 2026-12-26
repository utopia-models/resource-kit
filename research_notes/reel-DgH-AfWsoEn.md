# Research notes: reel DgH-AfWsoEn ("Breaking down a Viral Video")

Source: https://www.instagram.com/reel/DgH-AfWsoEn/ (kit entry `ui-reel-one-accent-colour-system`, fleet#18945)

## Ingest route

- `yt-dlp` 2026.10.26, anonymous (no login, no cookies) → MP4, 1080x1920, 36.4 s.
- Frames: ffmpeg, one every 2 s (18) plus scene cuts (12), read as contact sheets by a vision model (Claude Opus 5.5 image reader).
- Audio: faster-whisper `small` (int8, CPU), transcript below.

## Creator

@abdullahiseditingg (as shown). Posted 2026-11-24. About 8.9K likes. The video he breaks down is credited on screen to @shcreativedept (177K views shown on the clip).

## Transcript (faster-whisper)

```
[   0.0-   9.8] no shitter effect, red block transition, kinetic title, detail shots, flash transitions, tracking
[   9.8-  20.9] effect, red frame bottle, invert effect, red duot on, red litter box bars, roto silhouette,
[  20.9-  33.1] object pop effect, red box highlights, match cut, comment which one was your favorite so that
[  33.1-  36.4] I can recreate it and follow me so you don't miss that video.
```

Whisper mishears three labels; the on-screen list is the spelling: "no shitter" = Low Shutter, "red frame bottle" = Red Frame Border, "red litter box bars" = Red Letterbox Bars.

## On screen (vision read)

- Layout held the whole reel: the creator in a dark room (top), a numbered list "Effects Breakdown:" in white italic sans on the right that fills in one line per effect, and the analysed New York clip in a rounded card at the bottom with its credit above it.
- The 14 effects, in order: 1 Low Shutter, 2 Red Block Transition, 3 Kinetic Title ("NEW YORK CITY" in condensed red caps over a lens barrel), 4 Detail Shots, 5 Flash Transitions, 6 Tracking effect, 7 Red Frame Border, 8 Invert Effect, 9 Red Duotone, 10 Red Letterbox Bars, 11 Roto Silhouette (a white cut-out figure on a red field with "MANHATTAN"), 12 Object Pop Effect, 13 Red Box Highlights, 14 Match Cut.
- Close: kinetic white italic word "favorite" ("comment which one was your favorite").

## Teaching

A viral edit is a short list of nameable techniques, and most of them reuse one accent colour (red): block transitions, frame border, duotone, letterbox bars, box highlights and the title. The single accent is what makes 14 effects read as one style.

## Eagle Eye product family takeaways (new logo, light-gold palette, Islamic symbolism)

- Make light gold the family's only accent and give it fixed jobs, as this edit does with red: the focus ring and selected state, the one highlight box on the key number, the frame around a featured card, the block wipe between screens, and the letterbox or border in product videos. Everything else stays neutral (ivory, ink, grey).
- Never use the accent for decoration; when everything is gold nothing is.
- The numbered "breakdown" list that fills in step by step beside the content is a reusable pattern for onboarding and changelog screens.
