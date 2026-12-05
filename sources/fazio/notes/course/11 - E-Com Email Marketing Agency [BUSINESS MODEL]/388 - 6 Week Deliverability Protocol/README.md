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
  lesson_number: 388
  module: "E-Com Email Marketing Agency [BUSINESS MODEL]"
  position_in_module: 39
  title: "6 Week Deliverability Protocol"
  duration: "22:47"
  duration_seconds: 1367
  video_host: wistia
  media_id: "8n2y9ak979"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158300801/posts/2190350594"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[387 - Technical Deliverability Setup]]"
  - "[[389 - Deliverability Footer Trick]]"
display_name: 6 Week Deliverability Protocol
summary: When open rates are low and email is landing in spam despite correct domain technicals (DMARC etc.), the fix is either better emails or a sender-reputation rebuild.
module_dir: "11 - E-Com Email Marketing Agency [BUSINESS MODEL]"
prev: "[[387 - Technical Deliverability Setup]]"
next: "[[389 - Deliverability Footer Trick]]"
concepts: ["[[GoHighLevel]]", "[[Klaviyo]]"]
tags: [ai-assisted-agency, client-ascension, e-com-email, deliverability, klaviyo, sender-reputation]
---

# 388 - 6 Week Deliverability Protocol

## TL;DR

When open rates are low and email is landing in spam despite correct domain technicals (DMARC etc.), the fix is either better emails or a sender-reputation rebuild. This lesson lays out a six-week Klaviyo protocol: segment subscribers by recency of engagement, send only to the most-responsive tier, and widen the send list as open rates prove out — illustrated with a real client's before/after numbers.

## What This Lesson Teaches

The viewer learns a concrete, week-by-week method for recovering a domain's sender reputation when emails are landing in spam, using engagement-based segmentation in Klaviyo rather than technical fixes, and how to judge when it's safe to expand sending back toward the full list.

## The Play

1. Confirm domain technicals (DMARC, etc.) are already set up — this protocol assumes that's true.
2. Identify the cause: per the instructor, low opens come from only two possibilities — weak email quality (copy/design) or a damaged sender reputation with inbox providers.
3. In parallel, improve email quality — better design/copy earns a "dopamine" response that builds positive brand association and drives future opens. Study reference sites and the course's copy/design modules.
4. Build four engagement segments in Klaviyo: 14-day, 30-day, 60-day, and 90-day, each defined as "opened OR clicked in the past N days," with subscribed status confirmed and lifetime bounces kept low (roughly under 1-2).
5. Weeks 1-3: turn off all flows except Welcome, Browse Abandon, Cart/Checkout Abandon, and Post-Purchase (these have naturally high engagement). Send campaigns only to the 14-day engaged segment, three times per week (e.g. Sunday/Tuesday/Friday) — raising send volume, not cutting it, is what rebuilds reputation.
6. Once the 14-day segment holds 50%+ opens for about three consistent weeks, expand sending to the 30-day segment and re-enable a couple more flows (weeks 3-4).
7. Weeks 5-6: keep widening toward the 60-day and then 90-day segments as long as opens stay above roughly 40-50%. A drop below that threshold on a wider segment means retreating to the narrower one that was working.
8. Steady state by week 6: send regularly only to the 90-day engaged segment, not the full list.
9. Once a month, send one campaign to a further-extended segment (e.g. 365-day engaged) purely to re-permission dormant contacts back into an engaged tier.

## Tools & Stack

- **Klaviyo** — builds the 14/30/60/90-day "opened or clicked" engagement segments and manages which flows/campaigns are live during the recovery window.
- **mild.com** — reference site suggested for studying strong email design.
- **reallygoodemails.com** — reference site suggested for studying strong email design and copy.

## Numbers & Benchmarks

- **Segment definitions** — 14/30/60/90-day lists, each meaning "opened or clicked at least once in that window," plus subscribed status and lifetime bounces under roughly 1-2; click is used as a fail-safe because Klaviyo doesn't always register opens accurately.
- **3 campaigns/week** — the recovery-phase send cadence (e.g. Sun/Tue/Fri); framed as a healthy volume against the instructor's claim that people see about 170 e-com brand emails per day on average.
- **50%+ opens** — the bar a segment needs to clear consistently (roughly 3 weeks) before expanding to the next wider engagement tier.
- **~40-50% floor** — dropping below this on an expanded segment is treated as a red flag to retreat to the previous, narrower segment.
- **20-30% opens** — expected result of the once-monthly reactivation send to a ~365-day engaged list; accepted as the cost of pulling some dormant profiles back into engagement.
- **Client case study** (~100,000+ contacts) — Day 1 opens in the 20-30% range (examples cited: 24%, 29%, 27%, 47%, 29%, 29%, 11%, 25%); by Day 60, opens on the same list reached roughly 60%, with ~60,000-65,000 people opening.
- **Client case study revenue** — early campaigns cited around $2,000-$5,000 each; post-recovery campaigns cited around $6,000-$23,000 each (e.g. "19,000, 23,000, 15,000, 15,000, 6,000, 12,000, 10,000, 12,000") on the same underlying list.

## Pitfalls

- **Opening sends back up too early** — jumping to a wider segment (or the full list) before the current tier has proven 50%+ opens risks a fresh reputation hit and can undo the recovery.
- **Cutting send volume out of fear of "spamming"** — the instructor argues the opposite works: increasing frequency to the engaged segment rebuilds reputation faster than sending less.
- **Leaving low-engagement flows running during recovery** — flows with unknown engagement dilute the positive signal you're trying to send to inbox providers; only the highest-engagement flows (welcome, browse/cart abandon, post-purchase) stay on.
- **Trusting open rate alone** — Klaviyo can under-report opens, so segments should also key off clicks to avoid excluding genuinely engaged subscribers.

## Related Lessons

- [[387 - Technical Deliverability Setup]] — the domain/DMARC technical setup this protocol assumes is already in place.
- [[389 - Deliverability Footer Trick]] — the next lesson in the deliverability sequence.

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158300801/posts/2190350594._
