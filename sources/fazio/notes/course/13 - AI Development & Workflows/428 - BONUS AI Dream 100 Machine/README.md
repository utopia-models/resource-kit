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
  lesson_number: 428
  module: "AI Development & Workflows"
  position_in_module: 2
  title: "BONUS: AI Dream 100 Machine"
  duration: "6:42"
  duration_seconds: 402
  video_host: wistia
  media_id: ueohb6f65p
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2159184305/posts/2198130055"
transcript: "[[transcript|Full transcript]]"
transcript_provenance: "machine-transcribed (mlx-whisper large-v3) — no host captions for this lesson"
references:
  - "[[427 - Hermes Agent Masterclass]]"
  - "[[429 - START HERE How To Use AI Agents To Capitalize On Sales Velocity]]"
display_name: "BONUS: AI Dream 100 Machine"
summary: "This is a demo, not a tutorial: the instructor screen-shares a homemade internal tool — his \"Dream 100 Machine\" — that turns a handful of prospect details into a live, personalized quiz funnel, a Gamma-style landing page, and ten ready ad drafts, deployed automatically."
module_dir: 13 - AI Development & Workflows
prev: "[[427 - Hermes Agent Masterclass]]"
next: "[[429 - START HERE How To Use AI Agents To Capitalize On Sales Velocity]]"
concepts: ["[[Claude Code]]", "[[Gamma]]"]
tags: [ai-assisted-agency, client-ascension, dream-100, claude-code, funnel-automation]
---

# 428 - BONUS AI Dream 100 Machine

> _Transcript note: raw STT rendered the build tool as "cloud code" throughout and the hosting target as "tuber sell" — corrected below to Claude Code and Vercel. A few seconds around 2:44–3:17 are garbled beyond reliable reconstruction and are not quoted._

## TL;DR

This is a demo, not a tutorial: the instructor screen-shares a homemade internal tool — his "Dream 100 Machine" — that turns a handful of prospect details into a live, personalized quiz funnel, a Gamma-style landing page, and ten ready ad drafts, deployed automatically. There's no build walkthrough here, just the finished system and the two-asset method he used to get Claude Code to build it. Watch it for the "what's possible" inspiration; skip it if you want step-by-step instructions.

## What This Lesson Teaches

After this lesson you understand the shape of a Claude-Code-built internal ops tool for Dream 100 prospecting: one dashboard that replaces a manually-built Gamma doc with an auto-generated funnel-plus-landing-page-plus-ad-set per prospect, tracked through a Kanban and a basic analytics view. The lesson doesn't teach you to build the exact tool, but it shows the pattern — give the AI a finished example to copy, then wrap it in a form-driven UI — well enough to attempt your own version.

## The Play

1. Build the target asset by hand first — he already had a working quiz funnel and a Gamma doc he liked, so there was a concrete template to hand the AI rather than a description of one.
2. Feed both references into Claude Code and ask it to replicate their structure and content pattern on demand.
3. Instruct Claude Code to accept a set of "new business" inputs — contact name, business name, email, website, LinkedIn URL, logo, positioning, and short research pulled from the prospect's About page — and use them to dynamically generate both the quiz funnel and the landing page.
4. Have Claude Code wire in auto-deployment so each generated build pushes to GitHub and then goes live on Vercel automatically.
5. Add a UI layer on top for tracking: a Kanban to move prospects through stages, plus a dashboard for page-view and engagement notifications.
6. For each new prospect: gather their info manually from their site (he flags this step as a candidate for future scraping/agent automation, but does it by hand today), use the built-in lookup to pull their email from name + website, then click "generate 10 ads and build page."
7. Watch the system auto-deploy the funnel and landing page, review the draft, and send the finished link out — plus record a short Loom walkthrough per prospect as he normally does.

## Tools & Stack

- **Claude Code** — built the entire system: the generation logic, the dynamic funnel/page templating, and the dashboard UI, running locally on his machine.
- **GitHub** — auto-deploy target each generated build pushes to before going live.
- **Vercel** — hosts the live, prospect-facing funnel and landing pages.
- **Gamma** — the doc format his automated landing page is designed to replace; he fed Claude Code an existing Gamma doc as one of the two templates to copy.

## Numbers & Benchmarks

- **10 ads** — generated automatically per prospect with a single "generate" click, alongside the funnel and landing page.
- **Seconds to a minute or two** — cited build/deploy time for a new prospect's funnel and page, versus "an hour plus" for the old manual process of building a Gamma doc by hand.
- **~5-minute Loom** — the walkthrough video he says he records per prospect alongside each generated asset (a habit, not something this tool automates).

## Pitfalls

- **Unfiltered view notifications** — the dashboard's "someone viewed your doc" alerts are currently picking up data-center/cloud IP traffic, not just real prospects; he's still working on filtering it out, so treat early view counts as noisy.
- **Metrics still skewed** — he says the dashboard numbers are "a little skewed" at this stage, so don't lean on them as clean benchmarks yet.
- **Prospect research is still manual** — the system doesn't yet scrape or research the prospect itself; a person still has to gather the inputs before the automation kicks in.

## Related Lessons

- [[427 - Hermes Agent Masterclass]] — the lesson immediately before this one in sequence.
- [[429 - START HERE How To Use AI Agents To Capitalize On Sales Velocity]] — the lesson immediately after this one in sequence.

## Resources / Links

**Links**
- [https://www.demanddynasty.com/](https://www.demanddynasty.com/)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2159184305/posts/2198130055._
