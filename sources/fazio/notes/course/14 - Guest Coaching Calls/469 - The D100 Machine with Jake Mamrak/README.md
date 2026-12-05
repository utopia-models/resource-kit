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
  lesson_number: 469
  module: "Guest Coaching Calls"
  position_in_module: 2
  title: "The \"D100 Machine\" with Jake Mamrak"
  duration: "57:03"
  duration_seconds: 3423
  video_host: "wistia"
  media_id: "um49wwfsbh"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2160244832/posts/2198142042"
transcript: "[[transcript|Full transcript]]"
transcript_provenance: "machine-transcribed (mlx-whisper large-v3) — no host captions for this lesson"
references:
  - "[[468 - How To Turn $3k Ecom Clients Into $100k+ Relationships Guest Coaching Call with Andrej Tumachowitsch]]"
  - "[[470 - Content Automation Mastery with Ryne Bandolik of MakeItRyne.ai]]"
display_name: "The \"D100 Machine\" with Jake Mamrak"
summary: "Jake Mamrak, an ads-and-funnels agency owner, demos the \"Dream 100 Machine\" he built entirely in Claude Code: a form-driven system that auto-generates a personalized deliverable and matching HTML document per prospect, pushes both live via GitHub and Vercel, and Slack-pings him when a prospect opens it."
module_dir: 14 - Guest Coaching Calls
prev: "[[468 - How To Turn $3k Ecom Clients Into $100k+ Relationships Guest Coaching Call with Andrej Tumachowitsch]]"
next: "[[470 - Content Automation Mastery with Ryne Bandolik of MakeItRyne.ai]]"
concepts: ["[[Claude Code]]", "[[Gamma]]", "[[Slack]]"]
tags: [ai-assisted-agency, client-ascension, guest-coaching-calls, dream-100, claude-code, prospecting-automation]
---

# 469 - The D100 Machine with Jake Mamrak

*Corrections vs. the raw transcript: "Cloud Code"→Claude Code, "Bursell"→Vercel, "chat gbt"/"chat chibi t"→ChatGPT, "any mail finder"→AnyMailFinder, throughout. Short stretches (~9–10, ~31, ~53 min) transcribed as nonsense during audio glitches are skipped; context shows nothing lost. One term near 24:00, heard as "fouled on AI," doesn't resolve confidently (possibly Fal.ai) and is flagged, not guessed.*

## TL;DR

Jake Mamrak, an ads-and-funnels agency owner, demos the "Dream 100 Machine" he built entirely in Claude Code: a form-driven system that auto-generates a personalized deliverable and matching HTML document per prospect, pushes both live via GitHub and Vercel, and Slack-pings him when a prospect opens it. The value is the reusable three-piece pattern and the discipline of earning the right to automate first — not his specific deliverable (a quiz funnel plus AI ads). Watch in full for the live demo and Q&A; this note carries the structure and numbers.

## What This Lesson Teaches

After this lesson, a viewer can plan an automated Dream 100 pipeline: the order of operations (validate manually, then automate), the three pieces a build needs, and the minimum stack to go from "prospect submitted" to "live page tracked in Slack."

## The Play

1. Don't automate first — watch the Dream 100 modules, build/send the deliverable manually, put it in a Gamma doc, and get a coach (Daniel, James, or Evan) to confirm it's worth delivering.
2. Get proof of demand — positive replies to the manual version — before investing build time.
3. Pick one deliverable per service line (Jake's: a quiz funnel plus AI-generated ads).
4. Build that asset once by hand, then rebuild it in Claude Code as a template that fills dynamically from business data (name, logo, colors, positioning).
5. Separately, rebuild the original Gamma doc/PDF as a one-time HTML template in Claude Code — not redone per prospect.
6. Build a front-end (Jake uses a Kanban board) with an intake form per prospect: contact, business name, website, LinkedIn, logo, positioning, research notes.
7. Wire submission to auto-fill the deliverable and document, then push both live via GitHub to Vercel — one project/domain, a distinct path per client.
8. Add tracking: the page pings the server on open, the server logs it to a database, and the Kanban updates live with a Slack notification.
9. Close the loop manually for now: record and send a short Loom per prospect.
10. Next: connect an agent (Hermes) to send LinkedIn requests, scrape accepted prospects for ICP fit, and auto-fill the intake form.

## Tools & Stack

- **Claude Code** — builds the deliverable template, HTML document, and Kanban UI; Jake frames it as "just talking to Claude Code," not a technical skill.
- **GitHub** — stores and pushes the code for each generated page.
- **Vercel** — hosts live pages under one project with per-client paths; ~$20/month base plus usage-based compute.
- **Gamma** — the original manual deliverable/document format, rebuilt once as an HTML template.
- **AnyMailFinder** — optional; looks up a prospect's email from name and website.
- **OpenAI (API)** — optional; generates ad creative on the backend.
- **ChatGPT's image generator** — starting point for a consistent AI visual before wiring it via API.
- **Slack** — notifies Jake when a prospect opens their document.
- **Hermes (agent)** — planned next layer for LinkedIn connecting, scraping, and form-filling.

## Numbers & Benchmarks

- **5–10x** — Jake's stated goal/result for Dream 100 output after automating, without sacrificing quality.
- **~$10k → $50k+** — agency growth attributed to Evan Seech's manual Dream 100 method, cited as proof the method works before automation.
- **25 LinkedIn connection requests/day** — Jake's stated daily cap.
- **5–10 deliverables/day** currently; **~20/day** estimated possible with less Loom time and high focus.
- **~5 minutes per Loom video** per deliverable — the current bottleneck.
- **~1–2 hours/day** total to run the pipeline at ~10 deliverables.
- **Build time**: a few hours on the deliverable, **2–3 hours** on the Gamma-to-HTML template, a few more on the UI — **under 10 hours** total for someone comfortable in Claude Code.
- **~$20/month base** Vercel plus usage-based fees — adds up at "500 plus projects" live, hence retiring stale pages periodically.

## Pitfalls

- **Automating before validating** — building the full system before coach approval or real positive replies risks weeks behind undemonstrated demand.
- **One Vercel project per client** — Jake's early setup; switched to one project/domain with per-client paths since scattered projects break tracking.
- **Vercel's default auto-generated domain** — reads as spammy and suppresses clicks; attach a real custom domain first.
- **Over-polishing the deliverable page** — an obviously templated, enterprise-grade look signals mass-production; keep personal touches (a prospect-specific note that auto-fills).
- **Unmanaged hosting costs** — compute scales with live project count, so dead prospect pages need periodic cleanup.

## Related Lessons

- [[468 - How To Turn $3k Ecom Clients Into $100k+ Relationships Guest Coaching Call with Andrej Tumachowitsch]] — the call just before this one.
- [[470 - Content Automation Mastery with Ryne Bandolik of MakeItRyne.ai]] — the call just after this one.
- [[063 - Full D100 Masterclass (90 Minutes)]] — the Dream 100 modules Jake tells viewers to watch before attempting any of this.
- [[427 - Hermes Agent Masterclass]] — the agent Jake names as the next layer for this pipeline.

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2160244832/posts/2198142042._
