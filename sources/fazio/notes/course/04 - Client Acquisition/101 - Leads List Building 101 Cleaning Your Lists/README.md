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
  lesson_number: 101
  module: "Client Acquisition"
  position_in_module: 39
  title: "Leads List Building 101: Cleaning Your Lists"
  duration: "10:54"
  duration_seconds: 654
  video_host: wistia
  media_id: "r7ywdc445v"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2160266579/posts/2198206539"
transcript: "[[transcript|Full transcript]]"
transcript_provenance: "machine-transcribed (mlx-whisper large-v3) — no host captions for this lesson"
references:
  - "[[100 - Leads List Building 101 Custom Scraping]]"
  - "[[102 - Leads List Building 101 KPIs]]"
display_name: "Leads List Building 101: Cleaning Your Lists"
summary: "This lesson is the cleanup pass that follows list-building: verifying every email regardless of what the provider claims, deciding how to segment contacts, and stripping out addresses sitting behind a secure email gateway."
module_dir: 04 - Client Acquisition
prev: "[[100 - Leads List Building 101 Custom Scraping]]"
next: "[[102 - Leads List Building 101 KPIs]]"
concepts: ["[[Clay]]", "[[Gamma]]", "[[GoHighLevel]]", "[[Leads List Building]]"]
tags: [ai-assisted-agency, client-ascension, client-acquisition, list-cleaning, email-verification, segmentation]
---

# 101 - Leads List Building 101 Cleaning Your Lists

## TL;DR

This lesson is the cleanup pass that follows list-building: verifying every email regardless of what the provider claims, deciding how to segment contacts, and stripping out addresses sitting behind a secure email gateway. It's a short, checklist-style lesson rather than a tool demo.

## What This Lesson Teaches

After this lesson, you can take a raw exported list from a data provider and turn it into something safe to load into an outreach campaign — verified for deliverability, segmented so messaging matches the actual buyer, and trimmed of contacts that would silently block your sends.

## The Play

1. Re-verify emails yourself with a dedicated verifier even when the provider claims the list is already verified — that verification can be stale.
2. Run the list through MillionVerifier, the instructor's pick for accuracy. It buckets results as good, risky, or very risky; only send to "good."
3. If you want to expand your total addressable market and are open to catch-all addresses, pull them into a separate segment and further verify them with Bounceban, which can actually validate catch-alls.
4. Inside Clay, verification runs as a built-in enrichment (also powered by MillionVerifier) that checks every row automatically — faster than the manual CSV-upload flow.
5. Segment the list, usually decided upfront while building it (though back-end segmentation also works). Default axis: company headcount — roughly 1–50 employees, up to ~200, and 200+ — since who you should be reaching (C-suite founder vs. a delegated growth lead) shifts with company size.
6. Layer in buyer-profile segmentation beyond headcount when a client's decision-makers genuinely differ (e.g., a CEO who owns budget vs. a CTO who owns the technical outcome) — give each its own campaign and messaging rather than mixing them in one list.
7. Prioritize your own outreach list over client lists — client relationships can churn, but your agency's pipeline needs to survive that.
8. Before sending, strip out secure-email-gateway (SEG) contacts: pull MX records as a Clay enrichment, then prompt an AI tool (Claude, Codex) that knows common SEG providers to flag and exclude matching rows. Some data providers expose this as a ready-made column already.

## Tools & Stack

- **Clay** — source platform for pulling and enriching lists; verification and MX-record lookups run here as enrichment steps.
- **MillionVerifier** — the instructor's preferred email verifier, used both as a standalone CSV upload and as a Clay enrichment.
- **Bounceban** — secondary verifier used specifically to validate catch-all addresses.
- **Claude / Codex** — prompted with knowledge of common SEG providers to identify and exclude gated contacts from MX-record data.
- **AI Ark** — a data provider called out as already including SEG/MX-record info as a column, saving a lookup step.

## Numbers & Benchmarks

- **Under 1% bounce rate** — the instructor's target ceiling for a healthy campaign.
- **2–3% bounce rate on a single campaign** — not ideal, but the instructor says one campaign at that level won't wreck your sending infrastructure; the real risk is cumulative.
- **~5–10% list shrinkage** — typical drop in list size once contacts behind secure email gateways are excluded.

## Pitfalls

- **Trusting a provider's "verified" label** — the instructor describes getting a roughly 10% bounce rate after relying on a provider's stale verification claim.
- **Sending to "risky" or "very risky" verifier tiers** to pad list size — raises bounce rate and burns sending infrastructure faster.
- **Mixing multiple segments into one campaign** — makes it much harder to tell what's actually working; run separate campaigns per segment instead.
- **Neglecting your own list while buried in client work** — called "cardinal sin number one" of running an agency, from the instructor's own experience of losing pipeline continuity after a client churned.

## Related Lessons

- [[100 - Leads List Building 101 Custom Scraping]] — the previous lesson, where the raw list this one cleans gets assembled.
- [[102 - Leads List Building 101 KPIs]] — the next lesson, covering the KPIs to track once cleaned lists go live in campaigns.
- [[097 - Leads List Building 101 AI Ark Example]] — walks through AI Ark, the provider referenced here for built-in SEG/MX data.

## Resources / Links

**Links**
- [https://gamma.app/docs/Cleaning-Lists-si09qsg575du4fn?mode=doc](https://gamma.app/docs/Cleaning-Lists-si09qsg575du4fn?mode=doc)

---

_Transcription corrections: "million verifier" → MillionVerifier; "bounce ban" → Bounceban; "minecast" → Mimecast; "AI Arc" → AI Ark; "lead magic" and "find email," named in passing as competing verifiers, could not be confidently resolved (likely LeadMagic and FindyMail) and are omitted above rather than guessed. A few seconds of audio near 2:44 transcribed as unintelligible noise and were dropped as unusable._

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2160266579/posts/2198206539._
