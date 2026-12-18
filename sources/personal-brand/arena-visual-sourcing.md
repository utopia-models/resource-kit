# Are.na visual sourcing for the video engine (from reel DeZ6zgVv9fR)

Tyler, 2026-12-18: "he sent that reel for its material, not to make a video. Mine it as a visual-sourcing resource for the video engine (the Are.na channels Chattering Teeth, False Planets, Pained Expressions, Martin Murphy 'Diagrams of Thought', Amélie Barnathan 'Justesses')."
Issue UTO-23111. Companion to `external-courses-and-corporate-motion.md` (which covers pacing and motion); this file covers **where the video engine sources premium thought-influencer visuals** when a script needs an image that makes the viewer think.

Prior art: Are.na public channels | https://www.are.na/chattering-teeth | copy
Prior art: `eagle/video/broll_plan.py` + `tools/reel_match/make_broll.py` (B-roll stage of `catalog/platform/video-engine.yaml`) | copy

Method: the reel `DeZ6zgVv9fR` (37.8 s, "Good Visuals = Good Content") was transcribed and every shot sheeted. Each channel below was verified live on 2026-12-18 via its Are.na page `<meta property="og:title">` / `description` tags. Block counts are from Are.na search snippets on that date and drift as channels grow.

Machine-readable copy for the B-roll planner: `arena-visual-sourcing.json` next to this file.

## 1. The five sources

| Source | Are.na URL | Status | What it holds (channel description) | What the video engine uses it for |
|---|---|---|---|---|
| **Chattering Teeth** (profile) | https://www.are.na/chattering-teeth | read (search + meta) | Curated collections index ("Photography / Art referenced", 308+ blocks). | Entry point when a script names an abstract mood; browse its child channels first rather than generic stock. |
| **False Planets** (Chattering Teeth) | https://www.are.na/chattering-teeth/false-planets | read (meta + search) | "Terrestrially sourced worlds" (~853 blocks). Surreal miniature/landscape photography that reads as other planets. | Hook and concept visuals for "other worlds", scale, systems, first-principles or sci-fi-adjacent claims; square 1:1 crops sit cleanly beside a corner A-roll. |
| **Pained Expressions** (Chattering Teeth) | https://www.are.na/chattering-teeth/pained-expressions | read (meta + search) | "Disfigurement on human fascimile" [sic] (~258 blocks). Distorted faces, masks, stretched or fragmented human figures. | Tension, cognitive dissonance, "hard to find", pain-point or contradiction beats; strong texture behind a short 2-3 word caption. |
| **Diagrams Of Thought** (Martin Murphy) | https://www.are.na/martin-murphy/diagrams-of-thought | read (meta + search) | "a diagram" (~1.3k blocks). Hand-drawn cognitive maps, constellations of ideas, black-and-white conceptual diagrams. | Explaining a complex thought before our own D2/ELK diagram lands; reference for sparse hand-drawn nodes, arrows and whitespace in `arch-c4@1` / Remotion diagram styling. |
| **Justesses** (Amélie Barnathan) | https://www.are.na/amelie-barnathan/justesses | read (meta + search) | ~481 blocks. Sharp visual metaphors and editorial illustrations ("one of the best ways to illustrate a point"). | Closing the loop on an abstract claim with a single memorable image; end-card or section-turn visual. |

## 2. How the reel uses them (structure worth copying)

- **One labeled source per beat**: the reel names the account in a blue highlight label (`Are.na: 1. Chattering Teeth`, `2. Martin Murphy - Diagrams of Thought`, `3. Amélie Barnathan - Justesses`) before showing 3-5 cuts from that source. Copy the label-then-proof order when a script credits a visual source.
- **Fast visual cuts under a steady camera**: B-roll cuts every 0.6-2.5 s while the A-roll stays in a small corner rectangle (top-left, bottom-right, right, or bottom-left depending on where the image's subject sits).
- **Square / 4:5 art crops**: Are.na images are mostly square or 4:5; crop to the rectangle without stretching, and never cover the creator's face with the label.
- **Licensing and attribution**: Are.na blocks are curated references, not auto-cleared stock. For public videos, recreate diagrams in our own Remotion/D2 style, use public-domain/CC0 or credited images, and keep the source URL in the script's `[source]` / caption list.

## 3. Wiring into the B-roll stage

- Lookup: `docs/universe/references/arena-visual-sourcing.json` maps `mood` / `beat` -> `channel_url`, `crop`, `label`.
- A script note `[visual] arena:<channel-slug> | <what to show>` selects the source for that beat (same stage-note convention as `[diagram]` and `[box]` in `docs/universe/video-system.md`).
- Deterministic check: `python3 -m pytest -q eagle/universe/test_broll_registry_keys.py docs/universe/references/test_arena_visual_sourcing.py` validates every entry's URL, slug, and beat mapping.
