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
  lesson_number: 98
  module: "Client Acquisition"
  position_in_module: 36
  title: "Leads List Building 101: Clay Example"
  duration: "14:41"
  duration_seconds: 881
  video_host: "wistia"
  media_id: "wqjwt0wdxk"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2160266579/posts/2198206531"
transcript: "[[transcript|Full transcript]]"
transcript_provenance: "machine-transcribed (mlx-whisper large-v3) — no host captions for this lesson"
references:
  - "[[097 - Leads List Building 101 AI Ark Example]]"
  - "[[099 - Leads List Building 101 Google Maps Scraping]]"
display_name: "Leads List Building 101: Clay Example"
summary: "A screen-share build of a cold-outreach list inside Clay: filter to target companies, use Claude to cut an oversized result down to size, pivot to the people there, then enrich and verify emails before handoff to a sequencer."
module_dir: 04 - Client Acquisition
prev: "[[097 - Leads List Building 101 AI Ark Example]]"
next: "[[099 - Leads List Building 101 Google Maps Scraping]]"
concepts: ["[[Claude]]", "[[Clay]]", "[[Leads List Building]]", "[[Smartlead]]"]
tags: [ai-assisted-agency, client-ascension, client-acquisition, lead-generation, clay, cold-outreach]
---

# 098 - Leads List Building 101 Clay Example

## TL;DR

A screen-share build of a cold-outreach list inside Clay: filter to target companies, use Claude to cut an oversized result down to size, pivot to the people there, then enrich and verify emails before handoff to a sequencer. Watch in full for the click-by-click UI; this note captures the sequence and the filter numbers.

## What This Lesson Teaches

After this lesson, the viewer can build a company-to-people lead list inside Clay in one pass: layered company filters, a Claude-generated keyword list to shrink an oversized search, the right matching key when pivoting to people, and an enrichment-verification waterfall ending in a sequencer-ready list.

## The Play

1. Start under "Find Companies" (not "Find People," as in the AI Ark lesson) and pick industries — Clay has no "FinTech" category, so combine adjacent ones (financial services, software, IT services & consulting, technology, internet).
2. Layer on size buckets, exclude public/self-employed/non-profit entities, add exclusionary keywords, set location, and add technographics for a specific tech stack.
3. Watch the live result count — standard plans cap a search at 25,000 and silently truncate past that, so stay near the ceiling and split into a second, exclusionary search if needed.
4. If still too broad, ask Claude for a comma-separated keyword list for the niche and paste it into the description-keyword filter.
5. Save as a table, switch to "Find People," source from "Companies Table," and pick that table — match on LinkedIn URL, not domain, which pulls in noise.
6. Filter by job title ("contains" for the widest net, "is exactly" for tightest); add many title variants, since a short list can shrink the pool far more than intended.
7. Alternatively, describe the buyer directly in Clay's natural-language "Find People" bar, but check its auto-added filters — an overly literal keyword can wrongly collapse the count.
8. Save the sized list to a new workbook, which also pulls free firmographic data at no cost.
9. Optionally run leads through Claygent, Clay's AI agent, with a prompt scoring each as a good or bad lead from title and description.
10. Run email enrichment as a "waterfall" across data providers (Blitz, here) so Clay tries each in turn for coverage.
11. Verify with Million Verifier, then push confirmed leads to a sequencer like SmartLead via API.

## Tools & Stack

- **Clay** — orchestration layer: search, enrichment, verification, sequencer handoff in one place, replacing CSV exports between tools.
- **Claude** — generates the keyword list narrowing an oversized company search, and title variants for the people filter.
- **Claygent** — Clay's built-in AI agent, scores or qualifies leads via a custom prompt.
- **Blitz** — data provider run in the enrichment waterfall here.
- **Million Verifier** — confirms enriched emails are deliverable before handoff.
- **SmartLead** — sequencer verified leads are pushed to via API.
- Mentioned, not demoed: **Prospeo** (heard as "Prospio") and **LeadMagic** as alternatives; **AI Ark**, last lesson's source.

## Numbers & Benchmarks

- **2.5 million companies** — worldwide, industry-only filter before other narrowing.
- **90,000 results** — after adding size, entity-type, keyword-exclusion, and US-location filters.
- **25,000 per search** — Clay's cap on standard plans; excess silently truncates.
- **90,000 → 7,500 companies** — after pasting a Claude-generated FinTech keyword list.
- **7,500 companies → 146,000 people** — after pivoting to "Find People."
- **146,000 → 3,000 people** — from a short exact-title filter, called too narrow.
- **10,000–20,000 people (estimate)** — target from ~7,000 companies with multiple contacts each.
- **10,000–10,500 people** — from a direct broad "Find People" search on the same keywords, versus an unreliably small count from Clay's own auto-added keywords.

## Pitfalls

- **Domain matching instead of LinkedIn URL** when pivoting companies to people — pulls in unrelated noise.
- **Trusting Clay's auto-added keywords unchecked** — can collapse a promising count to an implausibly small one.
- **Too few job-title variants** — a short exact-match list can shrink a large pool to a fraction of its size.
- **Exceeding the 25,000-result cap** — truncates silently rather than erroring, so data quietly disappears unless split.

## Related Lessons

- [[097 - Leads List Building 101 AI Ark Example]] — the lesson just before this one; same walkthrough using AI Ark instead of Clay.
- [[099 - Leads List Building 101 Google Maps Scraping]] — the lesson just after; a different sourcing method for companies without strong LinkedIn presence.
- [[096 - Leads List Building 101 Two Types Of Lists]] — the company-first vs. people-first framework behind this lesson's search choice.
- [[101 - Leads List Building 101 Cleaning Your Lists]] — the step that follows building a raw list like this one.

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2160266579/posts/2198206531._

_Correction: "Prospio" read as "Prospeo," a known email-finding provider. "Blitz" did not resolve confidently and is kept as transcribed._
