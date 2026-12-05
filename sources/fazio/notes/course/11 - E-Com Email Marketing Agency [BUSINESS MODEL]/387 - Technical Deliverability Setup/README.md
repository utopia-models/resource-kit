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
  lesson_number: 387
  module: "E-Com Email Marketing Agency [BUSINESS MODEL]"
  position_in_module: 38
  title: "Technical Deliverability Setup"
  duration: "4:31"
  duration_seconds: 271
  video_host: wistia
  media_id: zuk10lrc9z
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158300801/posts/2190350589"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[386 - Intro to Deliverability]]"
  - "[[388 - 6 Week Deliverability Protocol]]"
display_name: Technical Deliverability Setup
summary: Before sending any e-com email campaigns, the domain needs three DNS authentication records in place — SPF, DKIM, and DMARC — plus a Klaviyo dedicated sending domain.
module_dir: "11 - E-Com Email Marketing Agency [BUSINESS MODEL]"
prev: "[[386 - Intro to Deliverability]]"
next: "[[388 - 6 Week Deliverability Protocol]]"
concepts: ["[[Klaviyo]]"]
tags: [ai-assisted-agency, client-ascension, email-marketing, deliverability, klaviyo, dns-authentication]
---

# 387 - Technical Deliverability Setup

## TL;DR

Before sending any e-com email campaigns, the domain needs three DNS authentication records in place — SPF, DKIM, and DMARC — plus a Klaviyo dedicated sending domain. The instructor frames this as a quick, mostly-mechanical checklist rather than technical work: verify what's missing with a free checker, patch it, done. Short lesson, short watch — this note covers it fully.

## What This Lesson Teaches

After this lesson the viewer can audit any client (or their own) sending domain for the email-authentication records mailbox providers expect, close whatever gaps exist, and complete Klaviyo's dedicated-sending-domain requirement so outbound campaigns don't get suppressed into spam.

## The Play

1. Run the domain through a free deliverability checker (GlockApps, or an equivalent spam checker like DMARC Analyzer or Inbox Insight) to see which records already exist.
2. Confirm the domain has all three: SPF, DKIM, and DMARC. The instructor flags DMARC as the record most often missing.
3. If a record is missing, follow the linked step-by-step guide covering SPF, DKIM, and DMARC setup specifically for Klaviyo senders.
4. Separately, complete Klaviyo's dedicated sending domain setup — part of Klaviyo's own onboarding flow — since sending from a shared domain no longer works reliably.
5. Re-check the domain to confirm everything passes, then move on; nothing further is required for technical setup.

## Tools & Stack

- **GlockApps** — free account lets you check a domain for SPF/DKIM/DMARC and run a spam-placement test.
- **DMARC Analyzer** / **Inbox Insight** — alternative free checkers for the same authentication records.
- **Klaviyo** — the sending platform this setup is built around; its onboarding flow includes the dedicated sending domain step and a support article walking through SPF/DKIM/DMARC configuration for its users specifically.

## Numbers & Benchmarks

- **February 2024** — when Klaviyo made a dedicated sending domain mandatory; sending from Klaviyo's shared domain stopped being viable around this time and pushed campaigns toward spam.
- **20–30 minutes** — the instructor's estimate for how long the whole technical setup actually takes once you know what to check.
- **"A couple hours"** — the outside-case ceiling the instructor gives if you hit friction, versus the 20–30 minute typical case.

## Pitfalls

- **Assuming records are already correct** — most domains have some but not all three records; DMARC is the one the instructor says is most commonly absent, so don't skip the check just because SPF and DKIM look fine.
- **Skipping the Klaviyo dedicated sending domain** — since the shared-domain change, mail sent without it is described as going straight to the spam inbox, not just underperforming.
- **Treating this as complex** — the instructor is explicit that this step is simple and shouldn't be over-engineered; it's a checklist, not a technical project.

## Related Lessons

- [[386 - Intro to Deliverability]] — the lesson just before this one in sequence.
- [[388 - 6 Week Deliverability Protocol]] — the lesson just after this one in sequence; builds on a technically-sound domain.

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158300801/posts/2190350589._
