# Research notes: reel DhHHjUHtEDr ("6 cracked tools = your $1M marketing agency")

Source: https://www.instagram.com/reel/DhHHjUHtEDr/ (kit entry `ui-reel-crew-roster-hud`, fleet#18945)

## Ingest route

- `yt-dlp` 2026.10.26, anonymous (no login, no cookies) → MP4, 1440x2560, 78.4 s.
- Frames: ffmpeg, one every 2 s (39) plus scene cuts (31), read as contact sheets by a vision model (Claude Opus 5.5 image reader).
- Audio: faster-whisper `small` (int8, CPU), transcript below.

## Creator

@davecto (as shown; "Dave, your CTO" on screen). Posted 2026-12-19. About 4.7K likes. Comment-for-links CTA ("Comment STACK").

## Transcript (faster-whisper)

```
[   0.0-   4.1] If you're great at building products but your marketing is falling flat,
[   4.1-   8.8] here's six crack tools that'll make it seem like you hired a million-dollar marketing agency.
[   8.8-  12.2] By the way, I'm Dave, your CTO on trying to help you build cool stuff with AI.
[  12.2-  14.8] One, Tesseract, your own little creative department.
[  14.8-  18.8] Think of it like an AI-powered Adobe's creative cloud.
[  18.8-  21.8] Create logos, custom fonts, edit videos,
[  21.8-  25.4] all using the subscription with an AI that you already pay for.
[  25.4-  27.4] Two, GojiBerry, Li-jen in a box.
[  27.4-  30.5] It goes out to LinkedIn, finds people engaging with your competitors,
[  30.5-  34.8] starts conversations with them, and then tries to book you demos with those people.
[  34.8-  37.2] Three, PlayAd, your ad manager.
[  37.2-  40.5] Give it your website, it'll find your competitors, create ads,
[  40.5-  42.0] and then manage them on your behalf.
[  42.0-  44.6] Four, Spyglass 4 competitive analysis.
[  44.6-  49.3] It'll go look at your competitors, ad, website, pricing, landing pages,
[  49.3-  52.1] and reverse engineer their entire marketing strategy.
[  52.1-  55.0] Five, Video Database as your own social strategist.
[  55.0-  59.7] Use it to find viral videos from the opening hooks to individual cuts.
[  59.7-  61.8] Use those insights to create your own content.
[  61.8-  64.2] Six, Stefan Brain for copywriting.
[  64.2-  67.8] Get your ads and landing pages critiqued by the methodologies
[  67.8-  70.2] of one of the industry's best copywriters.
[  70.2-  71.8] If you want links to all six of these,
[  71.8-  73.8] plus four more that I'd recommend taking a look at,
[  73.8-  76.3] comment, stack below, and I'll send them to you for free,
[  76.3-  78.2] and follow along for more tips on building with AI.
```

Whisper spellings vs the screen: "crack tools" = Cracked Tools, "Li-jen in a box" = lead gen in a box, "Spyglass 4" = Spyglass for.

## On screen (vision read)

- Title card: "6 Cracked Tools = your $1M marketing agency" in white heavy grotesk on a dark label with a pink "6".
- Overlay system used the whole reel: small window cards with a monospace title bar (file-like name on the left: falcon.launch, hologram.agency, cloud.city, docking.bay.94, macrobinoculars, guild.comms, tantive.iv, red.squadron, spyglass.scope, deathstar.plans, jedi.archives, dagobah, copy.review, force.ghostwriter; a status on the right: building..., punch it!, projecting..., receipt, linkedin 40X, bounty no.0417, secret plans, 3 ads live, decrypting..., sort: viral, reviewer: D. Vader), pixel-art scenes inside (Star Wars ships and characters) and pink progress bars (PRODUCT 6/10, MARKETING 0/10).
- One full-screen card per tool, "crew member no.N": No.1 Tesseract (creative studio: logos, fonts, videos), No.2 Gojiberry ("lead gen in a box"), No.3 Playad ("your ad manager"), No.4 Spyglass (competitor ads, pricing, landing pages), No.5 Video Database (viral videos by views, hook cuts frame by frame), No.6 Stefan Brain (copywriting; scores hook, proof, offer, CTA). Each card has a 1-6 step tracker at the bottom that ticks as the roster fills, and a pixel character per tool (Jawa, Mandalorian, R2-D2, stormtrooper, Yoda, Obi-Wan).
- Palette: candy pink, charcoal, mid grey with a dot grid, white; corner crop marks around full-screen cards. Close: "ALL SIX" roster grid, "+4" hidden characters, "COMMENT STACK".
- The caption lists seven tools (adds HyperFrames, motion graphics, already a kit entry); the video shows six.

## Teaching

A solo builder can cover a marketing department with six AI tools: creative studio, lead generation, ad manager, competitor research, viral video database, copywriting.

## Eagle Eye product family takeaways (new logo, light-gold palette, Islamic symbolism)

- Present the product family as a crew: one roster card per product (Eagle Eye, Eagle Live and the rest of the family), each with its own glyph drawn in one shared system, a number and a one-line job. Replace the pixel characters with geometric glyphs cut from one eight-pointed star (khatam) grid so the family reads as one set.
- Copy the HUD card: a small window with a monospace title bar (product or object name left, live status right) for status panels and notifications across web, desktop and mobile.
- Copy the step tracker (1..N boxes that tick) for onboarding and setup.
- Swap the candy pink for the light gold and keep the charcoal and grey dot grid as neutrals.
