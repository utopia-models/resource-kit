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
  lesson_number: 356
  module: "E-Com Email Marketing Agency [BUSINESS MODEL]"
  position_in_module: 7
  title: "Technical Deliverability Setup"
  duration: "2:15"
  duration_seconds: 135
  video_host: wistia
  media_id: "9c26aura3a"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158294126/posts/2190272071"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[355 - The 3.5 Pillars of Email Marketing]]"
  - "[[357 - Deliverability Metrics]]"
display_name: Technical Deliverability Setup
summary: "A short checklist lesson: before running email marketing for a client, confirm the sending domain has the three standard DNS authentication records (SPF, DKIM, DMARC) and that Klaviyo's dedicated sending domain is configured."
module_dir: "11 - E-Com Email Marketing Agency [BUSINESS MODEL]"
prev: "[[355 - The 3.5 Pillars of Email Marketing]]"
next: "[[357 - Deliverability Metrics]]"
concepts: ["[[Klaviyo]]"]
tags: [ai-assisted-agency, client-ascension, email-marketing, deliverability, klaviyo, dns-authentication]
---

# 356 - Technical Deliverability Setup

## TL;DR

A short checklist lesson: before running email marketing for a client, confirm the sending domain has the three standard DNS authentication records (SPF, DKIM, DMARC) and that Klaviyo's dedicated sending domain is configured. The instructor frames it as a near-trivial, one-time task — most domains already have most of this in place.

## What This Lesson Teaches

After this lesson, the viewer can audit any client's sending domain for the DNS records that email deliverability depends on, use a free checker to confirm which are missing, fix gaps using a linked Klaviyo-specific guide, and complete Klaviyo's dedicated-sending-domain requirement — the minimum technical foundation that has to be in place before deliverability metrics (covered in the next lesson) mean anything.

## The Play

1. Confirm the domain has all three authentication records: SPF, DKIM, and DMARC.
2. Run the domain through GlockApps (free account) or an equivalent spam/deliverability checker to see which records pass and which are missing. DMARC is called out as the one most commonly absent.
3. If a record is missing, follow the linked step-by-step article covering SPF, DKIM, and DMARC setup specifically for Klaviyo senders rather than figuring it out from scratch.
4. Set up a Klaviyo dedicated sending domain — a separate, required step inside Klaviyo's own onboarding, distinct from the DNS records above.
5. Re-test to confirm everything passes. Once it does, technical setup is complete and nothing further is needed.

## Tools & Stack

- **GlockApps** — free domain checker used to verify SPF/DKIM/DMARC are correctly set up.
- **DMARC Analyzer** — alternative tool mentioned for checking DMARC specifically.
- **Inbox Insight** — another alternative spam/deliverability checker mentioned as an option.
- **Klaviyo** — the ESP in use; requires its own "dedicated sending domain" configuration, separate from generic DNS records.

## Numbers & Benchmarks

- **20–30 minutes** — the time the instructor says this task typically takes once you know what to check.
- **A couple of hours** — the outer bound the instructor gives if it takes longer than typical.
- **February 2024** — when Klaviyo made the dedicated sending domain a required part of setup; before that, accounts could send from a shared domain.

## Pitfalls

- **Assuming an existing domain is fully set up** — most already have SPF and DKIM but are commonly missing DMARC specifically; check all three rather than assuming.
- **Skipping the Klaviyo dedicated sending domain step** — sending from a shared domain was allowed before the February 2024 change; doing so now routes mail to spam.

## Related Lessons

- [[355 - The 3.5 Pillars of Email Marketing]] — the lesson just before this one in sequence
- [[357 - Deliverability Metrics]] — the lesson just after this one, on measuring the deliverability this setup protects

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158294126/posts/2190272071._
