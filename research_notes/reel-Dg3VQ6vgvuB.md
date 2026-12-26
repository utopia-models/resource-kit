# Research notes: reel Dg3VQ6vgvuB ("10 things to feed your Claude that aren't prompts")

Source: https://www.instagram.com/reel/Dg3VQ6vgvuB/ (kit entry `ui-reel-creative-reference-library`, fleet#18945)

## Ingest route

- `yt-dlp` 2026.10.26, anonymous (no login, no cookies) → MP4, 1080x1920, 15.0 s.
- Frames: ffmpeg, one every 2 s (8) plus scene cuts `select='gt(scene,0.30)'` (11), read as contact sheets by a vision model (Claude Opus 5.5 image reader).
- Audio: faster-whisper `small` (int8, CPU), transcript below.

## Creator

@bywaviboy (as shown). Posted 2026-12-12, "EP 2" of a series. About 2.7K likes.

## Transcript (faster-whisper)

```
[   0.0-   2.0] 10 Things to Feed Your Claude That Aren't Prompts
[   2.0-  12.0] Fashion archives, typography specimens, film contact sheets, subculture documentaries, vintage advertising, material libraries, architectural monographs, independent magazines, graphic design annuals, your own anti-mood board.
[  12.0-  15.0] Comment Taste for my AI Creative Reference Library.
```

## On screen (vision read)

- Open: the creator talking to camera inside a collage of references, headline in white distressed hand-cut caps: "10 THINGS TO FEED YOUR CLAUDE THAT AREN'T PROMPTS".
- Then one card per source type, about 1 s each: two overlapping reference images at the top, the label in a white bold sans in the middle, a third image below, on a muted background that changes per card (charcoal, warm brown, slate, navy). The ten labels: Fashion archives, Typography specimens (a Greek type specimen and a psychedelic "Go to your head" lettering), Film contact sheets, Subculture documentaries, Vintage advertising, Material libraries (marble, tartan, leather), Architectural monographs (brutalist planes, Barragan-style coloured towers, arches), Independent magazines (The Face), Graphic design annuals, Your own anti-moodboard.
- Close: talking head with a hot-pink caption box "for my ai creative reference library", then "comment taste".

## Caption (key lines, verbatim)

"If your AI keeps producing generic creative work, give it a better reference library." ... "7. Architectural monographs: explore proportion, spatial composition and interesting forms." ... "10. Anti-moodboards: show it exactly what you hate and explain why." "Upload your references into a Claude Project and ask it to extract the creative principles behind them. Turn those principles into a reusable creative direction Skill."

## Teaching

Generic AI output comes from generic references. Feed the model ten non-prompt source types, extract the principles behind them, and save those principles as a reusable creative-direction skill; include an anti-moodboard of what you reject and why.

## Eagle Eye product family takeaways (new logo, light-gold palette, Islamic symbolism)

- Build the family's reference library from the same ten types, aimed at Islamic design: architectural monographs (Alhambra, Isfahan, Ottoman tilework, mashrabiya screens), typography specimens (Kufic and Naskh calligraphy, pairings of those scripts with Latin type), material libraries (gold leaf, brass, ivory paper, marble, zellige), graphic design annuals, vintage print.
- Extract the principles into one creative-direction skill for every Eagle Eye product build (web, Eagle Live desktop, mobile), so agents stop producing generic SaaS gold.
- Keep an anti-moodboard: shiny gradient gold, glow, clip-art crescents, literal mosques used as decoration; each with the reason it is rejected.
