# Research notes: reel DdEjvN9OvjX ("day 24/30 of TD30", named aesthetics)

Source: https://www.instagram.com/reel/DdEjvN9OvjX/ (kit entry `ui-reel-named-aesthetics`, fleet#18945)

The fleet already cites this reel as prior art for the Eagle Eye intro B-roll (fleet `eagle/video/broll/intro-style.md`, "Prior art: Qdrant lead video formula + Tyler's 5 reels | DdEjvN9OvjX | copy"), but the kit held no entry for it until this note.

## Ingest route

- `yt-dlp` 2026.10.26, anonymous (no login, no cookies) → MP4, 1080x608, 7.7 s.
- Frames: ffmpeg, one every 2 s (4), scene cuts (7) and, because the reel is short and fast, two frames a second (15) at 640 px; read as contact sheets by a vision model (Claude Opus 5.5 image reader).
- Audio: faster-whisper `small` (int8, CPU).

## Creator

@wxll.hx (as shown). Posted 2026-09-09, day 24 of a 30-day TouchDesigner series. About 348K likes.

## Transcript (faster-whisper)

```
[   0.0-   7.4] CRT, receipt paper, depth map, log drive, data marsh, one bit dither, night vision, peace.
```

(Whisper hears "log drive" and "data marsh"; the on-screen labels are Blob Tracking and Datamosh.)

## On screen (vision read)

- The creator talks to a webcam; the whole frame sits inside TouchDesigner window chrome (path bar on top, timeline, timecode and frame counter at the bottom).
- Seven aesthetics, about one second each: the name in a white bold sans beside a collage of 6-8 reference images. CRT (cyan scanline portraits), Receipt Paper (thermal receipts printed with photos), Depth Map (grey depth renders of figures), Blob Tracking (photos with tracking boxes and lines), Datamosh (smeared pixel glitches), 1-bit Dither (black-and-white dithered photos, a classical bust), Night Vision (green scope footage). Ends with a peace sign: "Peace."

## Teaching

You may not know the names of the aesthetics you like; naming them (CRT, receipt paper, depth map, blob tracking, datamosh, 1-bit dither, night vision) lets you ask for them and build them. Format: label + collage, one second each.

## Eagle Eye product family takeaways (new logo, light-gold palette, Islamic symbolism)

- Name the family's aesthetic before drawing it, the way this reel names seven: for example "gold-leaf geometric", "manuscript ivory", "1-bit dithered star pattern" as a texture for empty states and video backgrounds.
- 1-bit dither and receipt-paper textures read well at small sizes and in one colour, useful for a light-gold-on-ivory pattern layer behind the logo.
- The label + collage card is a good style-picker pattern for the logo and palette walkthrough with Tyler: one named option per card, its references beside it.
