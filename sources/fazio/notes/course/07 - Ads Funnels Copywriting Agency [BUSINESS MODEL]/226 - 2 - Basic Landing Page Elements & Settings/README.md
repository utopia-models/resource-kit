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
  lesson_number: 226
  module: "Ads/Funnels/Copywriting Agency [BUSINESS MODEL]"
  position_in_module: 16
  title: "2 - Basic Landing Page Elements & Settings"
  duration: "12:22"
  duration_seconds: 742
  video_host: wistia
  media_id: asonbsxxc2
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158354623/posts/2190570348"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[225 - 1 - Workplace Settings & Style Sheets]]"
  - "[[227 - 3 - Live Page Edit]]"
display_name: 2 - Basic Landing Page Elements & Settings
summary: "A live screen-share tour of a real client's ClickFunnels 2.0 funnel — funnel-level settings (domain, master URL, split testing, style sheet) plus the section/row/element editing model."
module_dir: "07 - Ads Funnels Copywriting Agency [BUSINESS MODEL]"
prev: "[[225 - 1 - Workplace Settings & Style Sheets]]"
next: "[[227 - 3 - Live Page Edit]]"
concepts: ["[[ChatGPT]]", "[[GoHighLevel]]"]
tags: [ai-assisted-agency, client-ascension, clickfunnels, landing-pages, funnel-settings, split-testing]
---

# 226 - 2 - Basic Landing Page Elements & Settings

## TL;DR

A live screen-share tour of a real client's ClickFunnels 2.0 funnel — funnel-level settings (domain, master URL, split testing, style sheet) plus the section/row/element editing model. Watch in full if you've never opened a live funnel; otherwise this synthesis covers the UI conventions.

## What This Lesson Teaches

The viewer learns to open any ClickFunnels funnel, configure its top-level settings correctly, and navigate the section > row > element hierarchy to add, save, move, or restyle content without guessing at ClickFunnels' quirks or breaking a live client build.

## The Play

1. Open the funnel from the Funnels tab. A "funnel" is the whole multi-step container; "funnel steps" are the individual pages inside it — support staff use this distinction precisely.
2. In funnel settings, pick the domain, set the name, and locate the master URL. Step 1 always starts here, and it's the only URL that respects a split test's traffic slider.
3. To send all traffic to one specific page with no test running, copy that page's own URL and use it directly in the ads manager instead of the master URL.
4. Flip the funnel to Live once launched, even for funnels that don't take payments.
5. Confirm head code is set, and attach the client's style sheet (built in the prior lesson) at the funnel level so every page inherits it by default; fonts can still be overridden per page.
6. Learn the editor toolbar left to right: Help for errors/warnings, an overview panel for selecting rows/sections that are hard to click directly (useful when ClickFunnels glitches), and a section-add panel of CF's built-in templates — used mainly for inspiration, not final builds.
7. To reuse a section, row, or element across clients: hover until the green outline appears, click Save, and file it into a folder (e.g., named per client).
8. For pop-ups: set the trigger (exit-intent or page-load — the instructor dislikes both), then margins, backdrop color/opacity, left/right padding, and background. Always check the mobile view separately — desktop and mobile edit independently via the computer/mobile toggle icon.
9. Pull colors, borders, shadows, and corners from the client's Style Guide (sourced from the style sheet) instead of hand-picking values, to keep branding consistent; override per element only when necessary.
10. Skip the Advanced tab entirely — the instructor says he never touches it.
11. Save constantly — roughly every 15 minutes, or right after any big edit — because ClickFunnels does not autosave and a connectivity blip can wipe unsaved work.
12. For a visual tweak with no native toggle (e.g., strikethrough on specific text), ask ChatGPT for the custom CSS. Place standard Meta event code in the funnel's footer, not the header — header placement does not fire on ClickFunnels 2.0.

## Tools & Stack

- **ClickFunnels 2.0** — the funnel/landing-page builder the entire lesson is conducted inside; sections, rows, elements, style sheets, and pop-up settings all live here.
- **ChatGPT** — used ad hoc to generate custom CSS/code snippets (e.g., strikethrough styling) instead of relying on native ClickFunnels controls.
- **Meta Pixel / standard event code** — must be placed in the funnel footer, not the header, for tracking to fire.

## Numbers & Benchmarks

- **12 pages** — how many funnel steps the instructor keeps inside one client's single ClickFunnels funnel object, spanning an opt-in funnel, a free-training/lead-magnet funnel, and the call-booking flow together.
- **~15 minutes** — the instructor's personal save cadence, since ClickFunnels has no autosave.
- **12:22** — total runtime of this walkthrough.

## Pitfalls

- **Confusing "funnel" with "landing page"** — the funnel is the container; pages are steps inside it. Getting this backwards wastes time with ClickFunnels support.
- **Using the wrong URL for ads** — sending traffic to a single page's own URL when a split test was intended (or vice versa) breaks the test.
- **Editing a pop-up only in desktop view** — a mistake the instructor admits making; mobile pop-ups need separate edits or they ship broken.
- **Not saving frequently** — a dropped connection (e.g., mid-flight) can wipe an entire session since there's no offline autosave.
- **Placing Meta's event code in the header** — it silently fails to fire; it must go in the footer on ClickFunnels 2.0.

## Related Lessons

- [[225 - 1 - Workplace Settings & Style Sheets]] — builds the style sheet this lesson attaches to the funnel.
- [[227 - 3 - Live Page Edit]] — continues into per-element, per-section editing in the next video.

## Resources / Links

**Links**
- [https://www.clickfunnels.com/signup-flow?aff=2bc65466-a90d-4de5-a42b-fdfba4445d77](https://www.clickfunnels.com/signup-flow?aff=2bc65466-a90d-4de5-a42b-fdfba4445d77)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158354623/posts/2190570348._
