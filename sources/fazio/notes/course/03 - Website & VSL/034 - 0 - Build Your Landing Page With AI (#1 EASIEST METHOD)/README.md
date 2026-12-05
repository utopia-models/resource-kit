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
  lesson_number: 34
  module: "Website & VSL"
  position_in_module: 1
  title: "0 - Build Your Landing Page With AI (#1 EASIEST METHOD)"
  duration: "11:47"
  duration_seconds: 707
  video_host: "wistia"
  media_id: "fh8vwonhb3"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2159184545/posts/2194136374"
transcript: "[[transcript|Full transcript]]"
transcript_provenance: "machine-transcribed (mlx-whisper large-v3) — no host captions for this lesson"
references:
  - "[[033 - Offer Packagings for AdsFunnels Agency]]"
  - "[[035 - 1 - Landing Pages 101]]"
display_name: "0 - Build Your Landing Page With AI (#1 EASIEST METHOD)"
summary: "Default method for an agency landing page: start from a prebuilt aura.build template, edit copy and swap components entirely via chat prompts (no code), embed a Wistia VSL the same way, then export the HTML and deploy on static.app."
module_dir: 03 - Website & VSL
prev: "[[033 - Offer Packagings for AdsFunnels Agency]]"
next: "[[035 - 1 - Landing Pages 101]]"
concepts: ["[[GoHighLevel]]"]
tags: [ai-assisted-agency, client-ascension, landing-pages, ai-website-builder, no-code]
---

# 034 - 0 - Build Your Landing Page With AI (#1 EASIEST METHOD)

## TL;DR

Default method for an agency landing page: start from a prebuilt aura.build template, edit copy and swap components entirely via chat prompts (no code), embed a Wistia VSL the same way, then export the HTML and deploy on static.app.

## What This Lesson Teaches

After this lesson you can take a template landing page to a live, mobile-checked site — editing copy, swapping in a VSL, adding components, fixing layout bugs — by describing what you want in a chat interface, then exporting and hosting without touching code.

## The Play

1. Sign up at aura.build (free tier), open one of the two course templates (light/dark), preview it, click "use for free," then "remix full template" — not the base prompt or a single-component remix — for a fully editable copy in the chat-and-preview builder.
2. For simple copy or minor tweaks, use "design" mode: click any text element to edit it in place.
3. For anything larger, use the chat. To add your VSL: host it on Wistia (YouTube/Vimeo also work), grab the responsive inline embed code, and prompt the chat to swap it into the hero section's video placeholder.
4. Choose "Default" generation over "Edits" for page-level changes — Edits suits small tweaks; Default rebuilds the whole page and is more reliable here, even if slower.
5. Browse aura's component library for extras (backgrounds, buttons, animations); copy one and prompt the chat to place it with a visibility/positioning instruction.
6. Generate copy elsewhere (instructor points to the CA dashboard) and paste it in section by section, telling the builder where each block goes.
7. Swap any photo by attaching the new image and naming the section it replaces.
8. Check mobile view; if broken, screenshot it, paste into chat, describe the issue, let the AI fix it.
9. Export: "Export and download HTML," compress the folder into a zip, then create a static.app account and drag-and-drop the zip to deploy.
10. For a custom domain: Settings → Domains, add it, copy the DNS records static.app gives you into your registrar (Cloudflare, GoDaddy, etc.), and save — the free-hosting badge disappears on a paid plan.

## Tools & Stack

- **aura.build** — AI site builder; chat-driven editing, "design" mode for direct text edits, component library. Two agency templates ship with the course.
- **Google Gemini 3 Pro** — model aura.build runs under the hood for edits; instructor calls it a strong website builder.
- **Wistia** — recommended VSL host; free plan, theme-matchable player, analytics.
- **static.app** — one-click static hosting for the exported HTML; free tier to start, paid plan ~$5–6/month.
- **Cloudflare / GoDaddy** (registrar) — where custom-domain DNS records get pasted in.
- **Lovable**, likely **bolt.new** — alternative AI builders for the exported HTML.

## Scripts / Templates / Prompts

The payload is a small set of chat prompts, all built the same way: name the target section, say what to swap in or fix, add a precision constraint. The video-embed prompt names the section and target and asks for the pasted embed — e.g. "*replace the video placeholder in the hero section with this Wistia embed*." The component-swap prompt adds a visibility instruction after the pasted code. The mobile-fix prompt is shortest: screenshot, state the bug, ask for a fix.

## Numbers & Benchmarks

- **static.app pricing** — roughly $5/month annually or $6/month monthly, base plan (two sites, storage, custom domain, limited traffic, analytics, forms, integrations, QR codes).
- **aura.build Pro** — $20/month, called "really, really solid" for more templates and components.
- Both offer free tiers the instructor calls enough to start; no specific limits given.

## Pitfalls

- **Remixing the wrong way** — editing off a template preview or single component instead of "remix full template" skips getting a proper editable copy.
- **Using "Edits" for a full-page change** — it's for small tweaks on large codebases; a rebuild like the hero section needs "Default" for reliability.
- **Skipping the mobile check** — layout isn't guaranteed mobile-optimized by default; verify on an actual phone.
- **Uploading the raw HTML folder** — static.app's drag-and-drop expects a compressed zip, not the unzipped export.

## Related Lessons

- [[033 - Offer Packagings for AdsFunnels Agency]] — the lesson just before this one in sequence
- [[035 - 1 - Landing Pages 101]] — the lesson just after this one in sequence
- [[036 - 2 - Landing Page Formula]] — the structural formula this build workflow is meant to be filled with

## Resources / Links

**Links**
- [https://www.aura.build/templates/ca-agency-template-81](https://www.aura.build/templates/ca-agency-template-81)
- [https://www.aura.build/templates/ca-agency-template-63](https://www.aura.build/templates/ca-agency-template-63)
- [https://static.app/](https://static.app/)
- [https://wistia.com/](https://wistia.com/)

---

_Transcript corrections: "aura dot build" / "or build" normalized to aura.build throughout; "ball. New" is likely bolt.new but unresolved with certainty. A short garbled, non-English passage near 4:29 was omitted as noise._

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2159184545/posts/2194136374._
