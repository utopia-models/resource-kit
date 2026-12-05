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
  lesson_number: 284
  module: "Cold Email Lead Gen Agency [BUSINESS MODEL]"
  position_in_module: 19
  title: "Module 3 -Billing Ops"
  duration: "15:14"
  duration_seconds: 914
  video_host: "wistia"
  media_id: "si1bdkl7r0"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2160717978/posts/2200116115"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[283 - Module 2 -Infrastructure]]"
  - "[[285 - Module 4 -The Campaign Engine]]"
display_name: Module 3 -Billing Ops
summary: Billing ops turns booked calls into collected cash.
module_dir: "08 - Cold Email Lead Gen Agency [BUSINESS MODEL]"
prev: "[[283 - Module 2 -Infrastructure]]"
next: "[[285 - Module 4 -The Campaign Engine]]"
concepts: ["[[Calendly]]", "[[Cold Email]]", "[[Gamma]]", "[[GoHighLevel]]", "[[ListKit]]", "[[Slack]]", "[[Stripe]]", "[[Zapier]]"]
tags: [ai-assisted-agency, client-ascension, model-cold-email-leadgen, billing-ops, weekly-invoicing, cac, qualification-fight]
---

# 284 - Module 3 -Billing Ops

## TL;DR

Billing ops turns booked calls into collected cash. The lesson covers a three-line fee structure, a weekly invoicing loop anchored on a signed-off leads list, and the two recurring client conversations — the qualification fight and the CAC conversation — that decide whether a client keeps paying without disputing every invoice.

## What This Lesson Teaches

After this lesson the operator can run a pay-per-call-booked pricing model end to end: structure the three revenue lines, run a weekly charge cycle that surfaces payment problems fast, pre-empt disputes over which calls "count," and coach a client through the stretch where they've paid out but not yet closed a deal.

## The Play

1. Price in three lines: a one-time setup fee (only once you have case studies to justify it), a monthly tech fee (Stripe subscription covering the ListKit sending cost), and a performance fee per call booked — the instructor explicitly rejects charging per positive reply as needless extra ops.
2. Get the client to sign off on the leads list before any campaign launches; that sign-off is the reference point for later disputes.
3. Automate a booked-call trigger: each new booking is added to a shared invoicing sheet the client can see live.
4. Give the client 24 hours to challenge any specific name on that sheet before it's charged.
5. Charge weekly, not monthly — bill the stored card (via WAP) for every uncontested call, skipping weeks with no bookings.
6. Run a Slack "booked caller" bot that notifies the client the instant a call books.
7. Run a second Slack automation, a post-call feedback request, timed about an hour after the scheduled call ends.
8. Use that feedback as both billing proof and a tuning signal for targeting, inbox management, or offer framing.
9. When a client resists paying for calls that haven't closed, reframe the conversation around CAC rather than deals closed, citing the sales-cycle length they already told you.

## Tools & Stack

- **Stripe** — runs the monthly tech-fee subscription.
- **ListKit** — sending-infrastructure subscription the tech fee is sized to cover, sold per bundle.
- **WAP** — payment processor used to store and charge the client's card for performance invoices.
- **Slack** — hosts the booked-call bot and the post-call feedback request.
- **Calendly** and **Zapier** — pull call-timing data to trigger the feedback request automatically.

## Scripts / Templates / Prompts

The post-call feedback bot is described, not scripted verbatim: it fires roughly an hour after a call's scheduled end and asks the client to react to that specific prospect's call, e.g. a short message like _"How was your call with John?"_ The instructor treats the trigger timing — anchored to the calendar event, not a fixed clock time — as the detail worth replicating exactly, more than the wording.

## Numbers & Benchmarks

- **ListKit tech fee** — around $597/month per sending bundle; instructor suggests billing clients ~$600/month, scaling per bundle (e.g. two bundles for 2,000 sends/day).
- **$300 per call booked** — example performance rate used throughout the CAC illustration.
- **~$1,500 CAC target** — five or fewer calls booked (at $200–300/call) to sign one deal.
- **$10,000 example LTV** — shows a ~3x return even at a $3,000 CAC, framed as the pitch to make directly to the client.
- **24-hour window** — time the client gets to challenge a name on the weekly sheet before it's charged.
- **Weekly vs. monthly** — weekly invoicing surfaces a declined card in 7 days instead of 30, giving faster leverage (e.g. pausing campaigns until paid).
- **~30-day sales cycle** — the instructor's recurring finding when asking clients how long call-to-close takes; used to set expectations before the "moment of maximum resistance."

## Pitfalls

- **Monthly instead of weekly billing** — slower failure detection on declined cards and less leverage over a stalling client.
- **No signed leads-list sign-off** — no reference point to win the "qualification fight" over a disputed booking.
- **Weak post-call feedback loop** — called the more important of the two bots; without it, unqualified calls pile up and clients churn even while technically paying.
- **Letting the client think they're paying for closed deals** — the fee is for calls booked, not outcomes; must be stated explicitly before the first invoice.
- **Not preparing the client for the "moment of maximum resistance"** — pushback peaks after several invoices land with no deal closed yet; skipping the warning invites disputes.

## Related Lessons

- [[283 - Module 2 -Infrastructure]] — the prior module in sequence.
- [[285 - Module 4 -The Campaign Engine]] — the next module in sequence.

## Resources / Links

**Links**
- [https://gamma.app/docs/Module-2-Infrastructure-g8i8dkxozi0mwse](https://gamma.app/docs/Module-2-Infrastructure-g8i8dkxozi0mwse)
- [https://drive.google.com/file/d/11iGljrGDy8nvc_3Z8tuNsbBjJLrLPKbW/view?usp=sharing](https://drive.google.com/file/d/11iGljrGDy8nvc_3Z8tuNsbBjJLrLPKbW/view?usp=sharing)
- [https://drive.google.com/file/d/1UaQ2WjmCRiVbtzkrGzD--ESJO8_y9dwl/view?usp=sharing](https://drive.google.com/file/d/1UaQ2WjmCRiVbtzkrGzD--ESJO8_y9dwl/view?usp=sharing)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2160717978/posts/2200116115._
