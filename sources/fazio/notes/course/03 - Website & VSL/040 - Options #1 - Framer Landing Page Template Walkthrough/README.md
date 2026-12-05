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
  lesson_number: 40
  module: "Website & VSL"
  position_in_module: 7
  title: "Options #1 - Framer Landing Page Template Walkthrough"
  duration: "17:46"
  duration_seconds: 1066
  video_host: wistia
  media_id: "516usfyeqk"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2159184545/posts/2191431444"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[039 - 5 - Embedding a Wistia Video in Carrd Landing Page]]"
  - "[[041 - Options #2 - Carrd Landing Page Template Walkthrough]]"
display_name: "Options #1 - Framer Landing Page Template Walkthrough"
summary: Lucas Siddett walks through the pre-built Framer landing page template he made for the course, section by section, showing exactly which elements to edit and which to leave alone.
module_dir: 03 - Website & VSL
prev: "[[039 - 5 - Embedding a Wistia Video in Carrd Landing Page]]"
next: "[[041 - Options #2 - Carrd Landing Page Template Walkthrough]]"
concepts: ["[[Calendly]]", "[[ChatGPT]]", "[[Slack]]"]
tags: [ai-assisted-agency, client-ascension, website-vsl, framer, landing-page-template, video-hosting]
---

# 040 - Options #1 - Framer Landing Page Template Walkthrough

## TL;DR

Lucas Siddett walks through the pre-built Framer landing page template he made for the course, section by section, showing exactly which elements to edit and which to leave alone. Watch it in full if you're actually building this page in Framer; the synthesis below is enough if you just need the sequence and gotchas (Vimeo for video, the Calendly-slug trick, how the color tokens cascade).

## What This Lesson Teaches

After this lesson you can take the duplicated Framer template and fully re-skin it into a working, on-brand landing page — swapping copy, images, logo, colors, and section links — without breaking the responsive layout across desktop, tablet, and phone breakpoints.

## The Play

1. Pick a platform: Carrd for simplicity, Framer for a nicer look at lower cost than Webflow, Webflow for max control.
2. Duplicate the Framer template (see Resources). All copy is placeholder — draft real copy separately via the Kajabi ChatGPT copywriting module.
3. Note the three breakpoints (desktop, tablet, phone) — one shared component per section, so desktop edits usually propagate; check tablet/phone only for a variant-specific fix.
4. Double-click a section to enter its "module," then edit text/images inline or via the bottom-right panel.
5. Hero: host the VSL on Vimeo and paste the link in (Framer's native video hosting needs a paid upgrade).
6. Re-point CTA buttons via the "link" field to named on-page sections (e.g., "Get Started" → "Calendly"; "Learn More" → "Why Choose You") — name the target as a scroll section first.
7. Logo/testimonial tickers: delete placeholder image children, add new ones, rename each child layer to match.
8. Icon sections (3-step process, etc.) use built-in icon variants — swap icon and style (flat/gradient/stroke) from the variant panel, no image upload needed.
9. Calendly: paste only what follows `calendly.com/` (e.g., `companyname/discovery-call`), and confirm the Calendly layer — not the form wrapper — is selected.
10. FAQs: toggle each item's open/closed variant; edit question and answer as separate content fields.
11. Footer: point each link to an on-page section or external URL/social; delete unused slots.
12. Swap the site logo under Pages > Logos (~46–50px tall) — it updates everywhere the component is used.
13. Recolor via Pages > Colors: edit one token (Neutral, Primary/Brand, Secondary, Tertiary, Success, Warning, Danger, Text, Alphas) and everything using it updates site-wide — faster than per-section recoloring.
14. Optional: drop in the bundled background-image assets (stacked in the layers panel) for visual variety.

## Tools & Stack

- **Framer** — the builder hosting this template; between Carrd (simpler, cheaper) and Webflow (more capable, pricier).
- **Vimeo** — recommended VSL host, avoiding Framer's paid native video tier.
- **Calendly** — booking embed for the CTA section.
- **ChatGPT** — used in a separate Kajabi module to write the real page copy.
- **Slack** — Lucas's channel for template troubleshooting.

## Numbers & Benchmarks

- **~46–50px** — target logo height when replacing the placeholder logo (width is flexible).
- **17:46** — total runtime of this walkthrough.

## Pitfalls

- **Pasting the full Calendly URL** instead of just the slug after `calendly.com/` breaks the embed.
- **Selecting the outer frame instead of the inner element** (e.g., the video layer) means the field you edit won't be the one that actually updates.
- **Recoloring section-by-section** instead of via shared color tokens breaks brand consistency and creates more places to fix later.
- **Underestimating the learning curve** — Lucas is explicit this is more involved than Carrd; budget real time rather than expecting Carrd-speed edits.

## Related Lessons

- [[039 - 5 - Embedding a Wistia Video in Carrd Landing Page]] — the lesson just before this one in sequence
- [[041 - Options #2 - Carrd Landing Page Template Walkthrough]] — the lesson just after this one, covering the Carrd alternative

## Resources / Links

**Links**
- [https://framer.com/projects/new?duplicate=wLTJpSAegSJTuf9HwSPQ](https://framer.com/projects/new?duplicate=wLTJpSAegSJTuf9HwSPQ)
- [https://calendly.com/copylinemedia/template-customization](https://calendly.com/copylinemedia/template-customization)
- [https://www.youtube.com/watch?v=P5H7zs0RsUM&pp=ygUGZnJhbWVy](https://www.youtube.com/watch?v=P5H7zs0RsUM&pp=ygUGZnJhbWVy)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2159184545/posts/2191431444._
