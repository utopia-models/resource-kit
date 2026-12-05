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
  lesson_number: 429
  module: "AI Development & Workflows"
  position_in_module: 3
  title: "START HERE: How To Use AI Agents To Capitalize On Sales Velocity"
  duration: "2:47:42"
  duration_seconds: 10062
  video_host: wistia
  media_id: ak1y3dvvrd
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2159641070/posts/2195864054"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[428 - BONUS AI Dream 100 Machine]]"
  - "[[430 - [DO NOT SKIP] VSCode Setup - OpenCode Claude Access Removed]]"
display_name: "START HERE: How To Use AI Agents To Capitalize On Sales Velocity"
summary: "Live 2h47m Day-2 session of Client Ascension's AI Business Challenge."
module_dir: 13 - AI Development & Workflows
prev: "[[428 - BONUS AI Dream 100 Machine]]"
next: "[[430 - [DO NOT SKIP] VSCode Setup - OpenCode Claude Access Removed]]"
concepts: ["[[Apify]]", "[[Claude Code]]", "[[Client Ascension]]", "[[Gamma]]", "[[Google Docs]]"]
tags: [ai-assisted-agency, client-ascension, claude-code, ai-agents, sales-velocity, agency-operations]
---

# 429 - START HERE How To Use AI Agents To Capitalize On Sales Velocity

## TL;DR

Live 2h47m Day-2 session of Client Ascension's AI Business Challenge. Andre Hegel Jr. frames when and what to automate; Lucas Sinnott live-builds five reusable Claude Code prompts. Watch the full recording for the build sequences and Q&A; this note carries the framework, use cases, and numbers.

## What This Lesson Teaches

A method for deciding which task to hand to AI versus a hire, plus five Claude Code prompts that replace hours of manual agency fulfillment (dashboards, contracts, ad creatives, proposals, funnel pages) with one prompt each.

## The Play

1. Run a 72-hour task audit: log every task for three working days (notepad or Clockify).
2. Sort tasks as energy-giving (keep) or draining; split draining tasks into repeatable (automate) vs. teachable (hire); assign each a $/hr value, delegate the lowest first.
3. Apply the filter before touching any AI tool: "Does this speed up getting clients or delivering on what I sold?" If no, skip it.
4. Document the repeatable process as a system: start/end points, definition of done, steps, expected outcome.
5. Automate one bottleneck at a time, not the whole workflow (Connor's Dream 100 case: research, then copywriting, then presentation, each solved while still running the business).
6. Build it in Claude Code (desktop app, "Auto accept edits," Opus model) with one prompt covering goal, inputs, method, and any API key; once it works, chain it to a trigger so it becomes a standing workflow.

## Tools & Stack

- **Claude Code** (Claude desktop app) — builder for all five demos and the bonus workflow; no terminal or coding required
- **Claude Pro plan** ($20/mo entry) — recommended over the raw API, the fast way to a large bill
- **FAL.ai** — image API behind the ad-creative generator; routes to Google's Nano Banana 2, chainable to **Cling 3.0** for video
- **Apify** — scraper marketplace; its YouTube scraper (subtitle/date filters) powers the bonus workflow
- **Fathom / Read.ai / Granola / Fireflies / Zoom / Google Meet** — call transcription tools feeding the proposal and contract prompts
- **Vercel / Netlify / Cloudflare Workers / GitHub Pages** — free-to-cheap hosting for generated pages

## Scripts / Templates / Prompts

The five prompts were shared as a Google Doc (linked below) and read from a prepared Gamma deck, so no reliable word-for-word text exists here to quote. Each states the goal, required inputs (transcript, onboarding data, or API key), and desired output.

The only prompt spoken live was the bonus YouTube workflow: give Claude Code the objective, the process (search term → top videos → pull transcripts → report), the scraper to call by name, and the request format plus API token. A second prompt reused that report plus a creator's three latest transcripts to draft a script matching that creator's speaking style.

## Numbers & Benchmarks

- **10-20%** — typical monthly agency/B2B churn (Andre); at ListKit's ~500 clients that's 50 signings/month to stay flat
- **500 / 500** — coaching students in Client Ascension; paid done-for-you clients at ListKit
- **2-3 hrs → minutes** — a client dashboard, manual (Google Data Studio) vs. one Claude Code prompt
- **~5 min** — a signable service agreement generated live on the call
- **20 creatives/week** — standard for a top ecommerce static-ad agency; the demo made 5 in ~5 min, vs. ~2 days for an equivalent n8n build (per two attendees)
- **$1,500-$2,000/page** — Lucas's old landing-page rate; students now give one away free as outreach
- **~2 min, 240-line report** — Apify YouTube scrape (20 pages), vs. ~1 week by hand (attendee Declan, via Manus)
- **$20/$100/$200 per month** — suggested Claude Pro tiers to start at and scale into

## Pitfalls

- **Automating a process that doesn't exist yet** — "decorating a house that doesn't even exist"; fix offer, niche, outreach first
- **Automating a whole workflow in one shot** — quality drops; chunk it, one bottleneck at a time
- **No human-in-the-loop on an autonomous agent** — an inbox-replying AI leaked a founder's pricing catalog; an exec's agent deleted her inbox
- **Calling the API directly instead of buying a plan** — the quickest way to a large bill
- **Giving AI a task with no context** — main cause of bad output; give it what you'd give a new hire
- **Pausing sales to "catch up" on fulfillment** — the "flywheel that makes you go broke": sign clients → overwhelmed → pause sales → pipeline dries up → fizzles out

## Related Lessons

- [[428 - BONUS AI Dream 100 Machine]] — previous lesson in sequence
- [[430 - [DO NOT SKIP] VSCode Setup - OpenCode Claude Access Removed]] — next lesson in sequence

## Resources / Links

**Links**
- [https://gamma.app/docs/How-to-Use-AI-to-Capitalize-on-Your-Sales-Velocity-327h4z7xylrlj4z](https://gamma.app/docs/How-to-Use-AI-to-Capitalize-on-Your-Sales-Velocity-327h4z7xylrlj4z)
- [https://docs.google.com/document/d/17n-1RObHemPusv2lXf3EaZp9RH98OEmNPX3sStewBYQ/edit?tab=t.0](https://docs.google.com/document/d/17n-1RObHemPusv2lXf3EaZp9RH98OEmNPX3sStewBYQ/edit?tab=t.0)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2159641070/posts/2195864054._
