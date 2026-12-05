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
  lesson_number: 97
  module: "Client Acquisition"
  position_in_module: 35
  title: "Leads List Building 101: AI Ark Example"
  duration: "24:39"
  duration_seconds: 1479
  video_host: "wistia"
  media_id: "uwdhx8fkmc"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2160266579/posts/2198206527"
transcript: "[[transcript|Full transcript]]"
transcript_provenance: "machine-transcribed (mlx-whisper large-v3) — no host captions for this lesson"
references:
  - "[[096 - Leads List Building 101 Two Types Of Lists]]"
  - "[[098 - Leads List Building 101 Clay Example]]"
display_name: "Leads List Building 101: AI Ark Example"
summary: A live walkthrough of the lead database AI Ark, building the same AI-startup prospect list two ways — company search first vs.
module_dir: 04 - Client Acquisition
prev: "[[096 - Leads List Building 101 Two Types Of Lists]]"
next: "[[098 - Leads List Building 101 Clay Example]]"
concepts: ["[[Claude Code]]", "[[Clay]]", "[[Leads List Building]]"]
tags: [ai-assisted-agency, client-ascension, client-acquisition, lead-generation, ai-ark, claude-code]
---

# 097 - Leads List Building 101 AI Ark Example

## TL;DR

A live walkthrough of the lead database AI Ark, building the same AI-startup prospect list two ways — company search first vs. people search first — to show how filters and keywords interact and why the tuning should be time-boxed instead of chasing a "perfect" list.

## What This Lesson Teaches

After this lesson you can run a full list-build in a tool like AI Ark: set broad filters first, use an AI assistant to draft and test keyword sets, judge when a list is big enough, and clean an export with a second AI pass instead of eyeballing rows by hand.

## The Play

1. Rough out the TAM first — Claude Code estimates a U.S. AI-startup count, then apply a 60% reachability discount and ~3 reachable contacts per company as a size gut-check.
2. Pick an entry point (company or people search) and set broad filters before any keywords: geography, headcount (11–200), funding window.
3. Ask Claude Code to propose industry/description keywords, having it ask back what's missing rather than guess.
4. Add keywords one at a time, watching the count — dumping every suggestion in at once zeroed the results; single keywords ("software," then "artificial intelligence") stepped the pool down in controlled jumps.
5. Once the company list looks right, pivot into people search on it and paste in a bulk job-title list (founders, CTOs, growth/GTM roles) instead of adding titles one by one.
6. Cross-check against a people-search-only run of the same profile, and spot-check individual company profiles before trusting the volume.
7. Export in batches (10,000-contact cap), then re-run the CSV through Claude Code to drop irrelevant rows off the company-description column, with reasoning for each cut.
8. Bulk-exclude previously pulled contacts before the next export, and time-box the whole exercise — if a niche isn't yielding fast, switch instead of over-tuning keywords.

## Tools & Stack

- **AI Ark** — lead database used throughout: company/people search, keyword and firmographic filters, bulk export, bulk include/exclude to dodge duplicate charges.
- **Claude Code** — drafts the TAM estimate and keyword candidates up front, then filters the exported CSV by company description afterward.
- **Apollo / ListKit** — comparable databases with similar UIs, named as reference points but not demoed.
- **Clay** — alternative export destination; its Claygent agent can auto-verify prospect relevance.

## Scripts / Templates / Prompts

Two Claude Code prompts anchor this lesson, described rather than quoted. The keyword prompt hands Claude the niche (industry, geography, funding recency) and asks it to request whatever's missing before producing a comma-separated keyword list. The cleanup prompt hands Claude the exported CSV, points it at the company-description column, and asks it to cut irrelevant rows and explain each cut.

_(Summarized from speech; verify exact wording against the source video before reusing.)_

## Numbers & Benchmarks

- **~23,700 reachable companies** — back-of-envelope TAM for U.S. AI startups, past 5 years, after the 60% reachability discount and 3-contacts-per-company assumption.
- **9,000 companies** — AI Ark company search: U.S., 11–200 employees, funded in last 5 years, keyword "software" only.
- **Under 3,000** — same filters plus keyword "artificial intelligence."
- **~11,000 people** — that company list pivoted to people search with a broad founder/GTM title paste; a parallel people-search-only run with the same filters landed close but slightly lower, used as a cross-check.
- **79,000 people** — same people-search filters/titles with the "artificial intelligence" keyword removed.
- **10,000** — AI Ark's per-export contact cap (no-email contacts billed at half credit) and, separately, the max size of one bulk-exclude paste of LinkedIn URLs.
- **~70%, plus or minus** — typical share of an export that resolves to an email, pre-verification.

## Pitfalls

- **Stacking too many keywords at once** — the first full batch returned zero matches; add one at a time to see which keyword kills the list.
- **Trusting count over quality** — a large export can still be full of irrelevant companies; spot-check descriptions before committing.
- **Over-iterating one niche** — chasing a bigger list from the same keywords for an hour is the exact time sink this lesson warns against; switch niches if volume isn't coming fast.

## Related Lessons

- [[096 - Leads List Building 101 Two Types Of Lists]] — the company-search vs. people-search distinction demonstrated live here
- [[098 - Leads List Building 101 Clay Example]] — next lesson, same kind of build in Clay

---

**Transcript correction**: STT renders the tool's name as "AI Arc" (a homophone slip); corrected here to "AI Ark" per the manifest title. A few short passages (near 6:20, 7:14) are STT noise from crosstalk, left as-is in the transcript and unused here.

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2160266579/posts/2198206527._
