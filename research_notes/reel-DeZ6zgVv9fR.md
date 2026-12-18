# Research notes: reel DeZ6zgVv9fR

Source: https://www.instagram.com/reel/DeZ6zgVv9fR/

## Ingest route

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