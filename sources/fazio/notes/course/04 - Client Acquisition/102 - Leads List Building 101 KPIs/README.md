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
  lesson_number: 102
  module: "Client Acquisition"
  position_in_module: 40
  title: "Leads List Building 101: KPIs"
  duration: "8:08"
  duration_seconds: 488
  video_host: wistia
  media_id: jyu1b18ck2
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2160266579/posts/2198922535"
transcript: "[[transcript|Full transcript]]"
transcript_provenance: "machine-transcribed (mlx-whisper large-v3) — no host captions for this lesson"
references:
  - "[[101 - Leads List Building 101 Cleaning Your Lists]]"
  - "[[103 - How to Write a High-Converting Cold Email Script]]"
display_name: "Leads List Building 101: KPIs"
summary: Once a cold-email campaign has run long enough to trust the data, this lesson gives the checklist for judging whether the list itself was any good.
module_dir: 04 - Client Acquisition
prev: "[[101 - Leads List Building 101 Cleaning Your Lists]]"
next: "[[103 - How to Write a High-Converting Cold Email Script]]"
concepts: ["[[ChatGPT Claude]]", "[[Cold Email]]", "[[Gamma]]", "[[Leads List Building]]"]
tags: [ai-assisted-agency, client-ascension, client-acquisition, cold-email, kpis, list-building]
---

# 102 - Leads List Building 101 KPIs

## TL;DR

Once a cold-email campaign has run long enough to trust the data, this lesson gives the checklist for judging whether the list itself was any good. It separates two different signals — infrastructure health (bounce rate, overall reply rate) from list/offer/copy quality (positive reply rate) — and walks through how to isolate which one actually broke when results disappoint.

## What This Lesson Teaches

After this lesson, the viewer can read a finished cold-email campaign's results and correctly diagnose whether a weak outcome is a deliverability problem, a targeting problem, or an offer/copy problem — instead of guessing or blaming the list by default.

## The Play

1. Don't judge a list too early: let the campaign run at least 48 hours and reach at least a few thousand sends before drawing conclusions.
2. Check bounce rate first as a list-hygiene gate; re-verify the list or switch verifiers if it's consistently high.
3. Check sender bounce rate separately — if that number is high, the problem is on the sending side (inbox setup), not the list, and should be escalated to the data provider or sending tool.
4. With bounces under control, check overall reply rate (including out-of-office replies) as a proxy for deliverability health.
5. Treat positive reply rate — the subset of replies that are genuine interest — as the real signal on list, offer, and copy quality, and isolate variables one at a time to find which one moved it.
6. When positive reply rate collapses despite an unchanged offer and similar copy, pull the actual reply text and read it for patterns like "wrong person" or "not relevant to us."
7. Hand the reached-out job titles and campaign context to an AI assistant and ask directly whether targeting looks off.
8. Use that answer to decide what to test next — job titles, offer fit for the niche, or copy — by comparing against what worked in a prior, similar campaign.

## Tools & Stack

- **ChatGPT / Claude** — fed the reached-out job titles plus context on offer and reply-rate performance, and asked to flag whether targeting is the likely problem.
- A generic list-verification tool is referenced for keeping bounce rate low; no specific product is named.

## Scripts / Templates / Prompts

The instructor describes, rather than reads verbatim, a diagnostic prompt for an AI assistant: state that a similar offer worked before, note the current reply rate is low, flag targeting as the suspected cause, and attach the titles actually reached. The distinctive move is framing it as a targeting audit, not a generic "why isn't this working" question — meant to surface whether the titles reached are adjacent to, but not exactly, the right buyer (the example given: broadly hitting the C-suite while missing the technical buyer, e.g. the CTO).

## Numbers & Benchmarks

- **48 hours minimum runtime, several thousand sends** — the minimum data volume before a list's performance can be judged at all.
- **Bounce rate ≤ 1%** — the instructor's target; up to ~1.5% is tolerable, and 2–3% is flagged as worth investigating rather than acceptable.
- **Overall reply rate < 1%** — treated as a deliverability red flag (infrastructure/inbox issue), separate from list quality.
- **Positive reply rate** — cited as "the king of all metrics" for list/offer/copy quality; no fixed target percentage given, only that it's the number to isolate and test against.

## Pitfalls

- **Judging a list too early** — under 48 hours or a few thousand sends isn't enough volume, and it produces false verdicts on a list that might be fine.
- **Ignoring a high bounce rate** — it silently damages sending infrastructure and inbox reputation beyond just this campaign.
- **Conflating overall reply rate with positive reply rate** — a healthy overall rate with a poor positive rate points at offer/copy/list, not deliverability; treating them as one metric misdiagnoses the problem.
- **Skipping the actual reply text** — replies like "wrong person" or "we're a nonprofit" are often the fastest confirmation of a targeting miss.
- **Assuming a "similar" job title is close enough** — an adjacent title (broad C-suite instead of the specific technical buyer) can tank positive reply rate even with a proven offer and copy.

## Related Lessons

- [[101 - Leads List Building 101 Cleaning Your Lists]] — the list-hygiene step that precedes this KPI check
- [[103 - How to Write a High-Converting Cold Email Script]] — the copy variable this lesson teaches you to isolate from list and offer

## Resources / Links

**Links**
- [https://gamma.app/docs/List-Building-KPIs-655154yaathzhz3?mode=doc](https://gamma.app/docs/List-Building-KPIs-655154yaathzhz3?mode=doc)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2160266579/posts/2198922535._

<!-- Transcript correction note: no proper nouns or product names in this transcript needed correction; "ChatGPT" and "Claude" as spoken were both clear and are used as-is. -->
