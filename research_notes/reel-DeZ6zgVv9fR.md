# Research notes: reel DeZ6zgVv9fR

Source: https://www.instagram.com/reel/DeZ6zgVv9fR/

## Ingest route

(First attempt, 12-18: no video could be fetched. Superseded by the 2026-12-26 download and vision read at the end of this note.)

- `yt-dlp https://www.instagram.com/reel/DeZ6zgVv9fR/` anonymously → login wall ("Main webpage is locked behind the login page"). Retried `embed/` URL and `?__a=1` JSON — same wall. This Instagram reel is not anonymously downloadable with `yt-dlp`.
- Plain fetch (urllib, browser UA) → returns the app shell only (no reel data).
- Waypoint 2 — headless browser (Chromium via Playwright, `--no-sandbox`, rendered `domcontentloaded`): the page renders and exposes creator, caption, comments, and 15 CDN video fragments (`scontent-phl2-1.cdninstagram.com`, `moof+mdat` fMP4 blocks). Downloaded the largest fragment (3.1 MB, `video_5.mp4`); ffmpeg/ffprobe cannot decode it — no `trex`/`tfhd` linking boxes, so it's an incomplete Instagram fragment, not a full video.
- No working video/audio file could be obtained, so no `faster-whisper` transcript was possible. The reel's explicit on-screen caption text is used as the transcript (see below).

## Creator

itsvicchang (Vic Chang, verified). Posted October 12 (~9 weeks before this session). ~6.7K likes, 24 comments.

## Transcript (on-screen caption, verbatim)

"Good visuals = good content"

"Use these resources to find thought-provoking, compelling images that make your audience think."

"All of these collections are on [@aredotna]"

Then three named sources:
- Chattering Teeth - false planets + pained expressions
- Martin Murphy - diagrams of thought
- Amelie Barnathan - Justesses

Audio: linked audio page — "Flying Lotus • Using What You Got"

## Teaching

Claim: **good visuals = good content**.

System / playbook: a short resource-sharing tip. Instead of ad-hoc image sourcing, keep a curated list of image collections as sources of "thought-provoking, compelling images that make your audience think" — use those collections for content (video thumbnails, LinkedIn posts, outreach images).

Numbers: ~6.7K likes, 24 comments (post-level reach only; no framework metrics). No on-screen text beyond the caption. Two commenters raised copyright questions about using the images in a 1+ minute video — the creator did not reply in the visible thread.

## Sources

- @aredotna (Instagram curator — the three collections live there)
- Chattering Teeth — "false planets + pained expressions"
- Martin Murphy — "diagrams of thought"
- Amelie Barnathan — "Justesses"
- Audio: Flying Lotus — "Using What You Got"

## Map to Utopia fleet

Goal moved: **O5 Videos** (Tyler: videos live on Tyler Youk YouTube channel and Tyler Youk LinkedIn every week; volume first, quality improves with volume). Good visuals = good content is the exact visual-quality lever behind video engagement, which feeds O1 (applications/interviews via LinkedIn presence) and O8 (lesson visuals).

Verb: **copy** — adopt the playbook verbatim: "good visuals = good content; keep a curated list of image collections." Point at the collections (pointers.docs URL), never paste/copy images (matches repo rule in FORK.md / README: "point at it, never paste a copy" — and commenters raised a copyright question the creator never answered).

What it deletes: ad-hoc / stock-photo image sourcing for Tyler Youk video thumbnails and LinkedIn posts — replaced by a named curated-collection list. It deletes a recurring manual step, not a structural fleet piece.

## Picks (card-sized, recommendation first)

**1. RECOMMENDED — copy.** Add a resource-kit `map.yaml` entry (domain `personal_brand`, feeds `universe`) pointing to the three named collections curated on @aredotna as visual assets for Tyler Youk video thumbnails and LinkedIn posts. `what_we_copy`: keep a curated image list instead of ad-hoc stock sourcing; pointer to each collection URL, no images pasted in. Moves O5 (and feeds O1).

**2. Clone.** Wire one curated-collection image into the video/LinkedIn post production step — every published Tyler Youk video or Utopia LinkedIn post pulls 1-2 images from one of the three named collections instead of stock photos. Moves O5 / O1.

**3. Fork.** Create a fork-specific "content-visuals" pack in the resource kit holding the three collections as entries with `what_we_copy` guidance, pointing Eagle Eye to cite them on content-led posts. Moves O5 / O6 (services outbound content).

**4. Run.** Have Eagle Eye surface "today's compelling image" from a curated collection as part of daily LinkedIn post prep (template step, owner Eagle). Moves O5 / O1.

## Re-read 2026-12-26 from the downloaded video (fleet#18945)

### Ingest route

- `yt-dlp` 2026.10.26, anonymous (no login, no cookies) now returns the full reel: MP4, 1080x1920, 37.8 s.
- Frames: ffmpeg, one every 2 s (19) plus scene cuts (51), read as contact sheets by a vision model (Claude Opus 5.5 image reader).
- Audio: faster-whisper `small` (int8, CPU).

### Transcript (faster-whisper)

```
[   0.0-   3.1] If you want to make good content, it starts by having good visuals.
[   3.1-   6.8] The best visuals are the ones that make you think, and they're surprisingly hard to find.
[   6.8-  10.9] So I'm on gatekeeping all the places where I source my visuals to get that premium thought
[  10.9-  14.7] influencer look. The first account is chattering teeth. They have a ton of different collections
[  14.7-  18.8] and every one of them is perfectly curated. My favorite collections are false planets
[  18.8-  22.6] and paint expressions. Then we have Martin Murphy's Diagrams of Thought.
[  22.6-  26.7] If you're trying to express a complex thought, graphics always help demonstrate the idea.
[  26.7-  30.7] Then finally, I get a lot of resources from Emily Barnathan's Justices Account.
[  30.7-  33.4] These are unironically one of the best ways to illustrate a point,
[  33.4-  35.4] and you should definitely be using them in your content.
[  35.4-  37.7] I linked all of them in the captions, so just check out below.
```

Whisper spellings vs the screen: "paint expressions" = Pained Expressions, "Emily Barnathan's Justices" = Amelie Barnathan, Justesses. The spoken line adds what the caption lacks: the goal is "that premium thought influencer look".

### On screen (vision read)

- The creator is a cut-out in the lower corner over full-bleed references the whole time (picture-in-picture, no background).
- Labels are white sans text on solid electric-blue boxes, stacked and left-aligned: "Good Visuals = Good Content", then "Are.na :" / "1. Chattering Teeth" / "- False Planets" / "- Pained Expressions", "2. Martin Murphy" / "- Diagrams of Thought", "3. Amelie Barnathan - Justesses". Captions are one short line of white text low in the frame.
- Chattering Teeth: fragmented, tiled and sliced portraits (glitch collage), objects on white (False Planets). Martin Murphy, Diagrams of Thought: a petroglyph star map ("Texas Petroglyph ... Marks Stars of Taurus"), an equinox and ecliptic orbit diagram, a zodiac wheel with glyphs, an "Earth Day 1970" line drawing. Amelie Barnathan, Justesses: screenshot collages of text posts and photos on a warm grey ground.

### Eagle Eye product family takeaways (new logo, light-gold palette, Islamic symbolism)

- Diagrams of Thought is full of celestial line diagrams (star maps, orbits, zodiac wheels): the closest reference in the kit for an astrolabe-like, thin-line geometric layer, which ties to Islamic astronomy and star patterns. Use it as a reference for thin light-gold line diagrams on ivory in Eagle Eye explainers and empty states.
- The stacked label boxes (one solid accent box per line, white text) are a clean labelling pattern; in the family palette that is ink text on a light-gold box, or ivory text on a deep ground.
- Creator-in-corner over full-bleed visuals is the same layout as the Eagle Eye intro (Tyler in a corner rectangle over B-roll).

