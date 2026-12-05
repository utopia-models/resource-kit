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
  lesson_number: 386
  module: "E-Com Email Marketing Agency [BUSINESS MODEL]"
  position_in_module: 37
  title: "Intro to Deliverability"
  duration: "13:11"
  duration_seconds: 791
  video_host: "wistia"
  media_id: "fwzen7rx22"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158300801/posts/2190350577"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[385 - How to Upload Email Designs to Klaviyo]]"
  - "[[387 - Technical Deliverability Setup]]"
display_name: Intro to Deliverability
summary: This is the conceptual primer before the course gets hands-on with deliverability setup.
module_dir: "11 - E-Com Email Marketing Agency [BUSINESS MODEL]"
prev: "[[385 - How to Upload Email Designs to Klaviyo]]"
next: "[[387 - Technical Deliverability Setup]]"
concepts: ["[[Klaviyo]]"]
tags: [ai-assisted-agency, client-ascension, email-marketing, email-deliverability, klaviyo, sender-reputation]
---

# 386 - Intro to Deliverability

## TL;DR

This is the conceptual primer before the course gets hands-on with deliverability setup. The instructor argues deliverability is a solved, simple problem that industry jargon makes seem harder than it is: inbox placement comes down to two levers, correct technical records and a healthy sender reputation. Watch it if you want the mental model before the next lesson's technical walkthrough; skip it if you already understand why engagement drives inbox placement.

## What This Lesson Teaches

After this lesson the viewer can explain, in plain terms, why an email lands in the primary inbox versus promotions versus spam, and can name the two specific things they control to influence that outcome — rather than treating deliverability as an opaque specialist discipline that requires hiring someone else.

## The Play

1. Reframe deliverability as an inbox provider's (e.g., Gmail's) internal "credit score" for a sending domain — not a mysterious external audit.
2. Recognize that this score is driven almost entirely by recipient engagement: opens, clicks, and complaints tell the provider whether its users actually want the mail.
3. Diagnose the spiral: low engagement lowers the score, which pushes more mail to spam/promotions, which further suppresses opens — and the reverse loop reinforces itself upward too.
4. Fix technical setup first, since it's one-time and mechanical: verify domain-level authentication records and use a dedicated (not shared) sending domain in the email platform.
5. Build sender reputation through actual engagement — there's no dashboard that reports it directly, so infer it from inbox placement and open/click performance.
6. Warm up any new sending domain gradually rather than mailing a full list on day one.
7. Let automated flow emails run for an extended period, since flows target already-engaged recipients and warm a domain passively.

## Tools & Stack

- **Klaviyo** — the instructor's exclusively recommended sending platform ("don't use anything else"); it flags missing authentication records and walks the user through fixing them, and supports setting up a dedicated sending domain instead of a shared one.
- **Domain provider DNS settings** — where the underlying authentication records (MX, SPF, DMARC, DKIM) live; the instructor admits he doesn't know the technical meaning of each and says that's fine — you just need them present and correctly configured.

## Numbers & Benchmarks

- **61% open rate / 2.79% click rate** — cited as the post-recovery result for a brand whose deliverability the instructor fixed, measured on general engaged-segment sends; offered as the target zone for "great deliverability," alongside strong conversion and revenue-per-recipient on the same sends.
- **~20% open rate** — called out as a common pattern among brands the instructor audits; framed as clearly bad (2 in 10 recipients opening) and as the trigger that starts the downward reputation spiral.
- **10–15 minutes** — the one-time cost of setting up technical/authentication records correctly.
- **A couple of weeks** to a **couple of months** — the domain warmup window: a few weeks if manually ramping send volume to a new domain, or naturally complete after a couple months if automated flows are simply left running.

## Pitfalls

- **Treating deliverability as a specialist black box** — the instructor says the jargon (SPF, DKIM, etc.) is deliberately used to make people think they can't do it themselves and need to pay someone; in his framing, getting the records right and watching engagement is enough.
- **Ignoring a mediocre open rate as "good enough"** — a rate like 20% isn't neutral; it actively degrades sender reputation over time and pushes future sends further into spam/promotions.
- **Blasting a brand-new domain at full volume** — sending to a large list (the instructor's example: 50,000 people) immediately after registering a domain reads as suspicious to inbox providers and risks getting the domain blacklisted.
- **Staying on a shared sending domain** — Klaviyo's shared domain option ties your reputation to other senders on it; a dedicated domain is the setup the instructor expects everyone to move to.

## Related Lessons

- [[385 - How to Upload Email Designs to Klaviyo]] — the lesson just before this one in sequence.
- [[387 - Technical Deliverability Setup]] — the lesson just after this one, where the technical-setup half of this lesson's framework gets implemented step by step.

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158300801/posts/2190350577._
