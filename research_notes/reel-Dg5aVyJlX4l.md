# Research notes: carousel Dg5aVyJlX4l ("Agents with taste")

Source: https://www.instagram.com/p/Dg5aVyJlX4l/ (kit entry `ui-reel-agents-with-taste`, fleet#18945)

## Ingest route

- `yt-dlp` 2026.10.26, anonymous (no login, no cookies). The post is a 5-image carousel, so yt-dlp finds no video formats; `yt-dlp -J --ignore-no-formats-error` lists the 5 slides and each slide's full image URL (`thumbnail`), downloaded with curl: 5 JPEGs, 1080x1350.
- Every slide was read with a vision model (Claude Opus 5.5 image reader), one slide at a time at full size. No audio (still images).

## Creator

@theedgarr (as shown on the post). Posted 2026-12-13. About 2.3K likes, 36 comments.

## Caption (verbatim, first lines)

"Agents with taste. In an era where agents write most of the code, teaching them good taste and giving them clear direction is essential. That's why I believe creative thinking and visual taste will matter more than ever. Here are a few ways I teach my agents my taste."

## Slides (vision read)

1. Photo of a desk: monitor with an anime room illustration, laptop screen repeating "no plan B, i'll make this sh*t happen." in white on blue. Title overlay in heavy tight-tracked white grotesk: "[How I teach AI my taste]".
2. "I have a set of UI skills packed with my interface knowledge that I use every time I build UIs". Photo of a notes app page "Taste notes" with five notes: Working with typography ("avoid using too many font weights"), Building a good looking input, Working with alignment ("Avoid using too many vertical alignment lines"), Working with spacing ("Good spacing helps us visually group elements"), Building good forms (minimise the number of fields).
3. "I keep a big list of top-tier references I consider best-in-class so my agents can see them." Photo of a reference board app: a grid of saved PNG and MP4 cards (UI screenshots, an onboarding list, a city/region picker), each with source and date.
4. "I prototype a lot, never on the first idea. I build 3 prototypes and make tools to tweak styles in code." Photo of a prototype: a 3D "Taste" card lifting out of a stack, with a dark "Tune" side panel of sliders (zoom, duration, easing "Drawer", blur, opacity, offset Y, float, float cycle, sway; per-layer delay, duration, stagger; stack gap) and preset chips (5 cards, 6 cards, Lift out, Face on, Depth).
5. Solid red slide, small white type: "AI only amplifies your taste".

Design language of the post itself: black slides, white heavy grotesk with negative tracking, rounded-corner photo cards, one solid red closing slide.

## Teaching

Taste is given to agents as files and examples, not prompts: (a) short UI rule notes per component (typography, input, alignment, spacing, forms) loaded every time a UI is built; (b) a curated reference board the agents can see; (c) three prototypes per idea, tuned with an in-code panel of sliders before one is picked.

## Eagle Eye product family takeaways (new logo, light-gold palette, Islamic symbolism)

- Write the Eagle Eye taste notes as one skill file per rule (type weights: at most two; inputs; alignment lines; spacing groups; forms with the fewest fields) and load it in every Eagle Eye, Eagle Live and mobile UI build.
- Keep one reference board for the family (Islamic geometric patterns, gold-on-ivory print, calm dashboards) that agents read before designing; cite it as `copied_from`.
- For the new logo and the light-gold palette, build three prototypes, not one, with a live tuning panel (gold hue/lightness, stroke weight, star-pattern density, motion easing) so Tyler picks between real renders.
