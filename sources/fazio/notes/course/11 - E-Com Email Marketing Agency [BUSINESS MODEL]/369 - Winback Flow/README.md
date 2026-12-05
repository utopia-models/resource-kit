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
  lesson_number: 369
  module: "E-Com Email Marketing Agency [BUSINESS MODEL]"
  position_in_module: 20
  title: "Winback Flow"
  duration: "12:28"
  duration_seconds: 748
  video_host: wistia
  media_id: oumsfut03j
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158294134/posts/2190344354"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[368 - Browse Abandon Flow - Klaviyo Setup]]"
  - "[[370 - Winback Flow - Klaviyo Setup]]"
display_name: Winback Flow
summary: "The winback flow re-engages customers who haven't purchased in 90+ days with a short three-email sequence."
module_dir: "11 - E-Com Email Marketing Agency [BUSINESS MODEL]"
prev: "[[368 - Browse Abandon Flow - Klaviyo Setup]]"
next: "[[370 - Winback Flow - Klaviyo Setup]]"
concepts: ["[[Klaviyo]]"]
tags: [ai-assisted-agency, client-ascension, model-ecom-email, klaviyo, winback-flow, retention-email]
---

# 369 - Winback Flow

## TL;DR

The winback flow re-engages customers who haven't purchased in 90+ days with a short three-email sequence. The instructor is explicit that this flow is a minor revenue driver — most repeat purchases already come from regular campaign sends — so the point here is customer experience and journey coverage, not optimization. Watch only if you want the exact email-by-email structure; the philosophy is fully captured below.

## What This Lesson Teaches

After this lesson you can build a lightweight, three-email Klaviyo winback flow that reactivates lapsed customers without over-investing agency time in a flow that was never going to be a major revenue lever.

## The Play

1. Trigger the flow off **Placed Order**, filtered to contacts who have made **0 purchases** since entering the flow.
2. Add a time delay before the first email fires — a **90–120 day** default, adjusted per product category (see Numbers below). The instructor's preferred alternative: build a Klaviyo **segment** for "last order ≥ 90 days ago" and trigger the flow off "joined segment" instead of a flat delay, though he used the simpler flat-delay version for this build.
3. **Email 1** (fires at the delay): pure customer-experience touch, no discount. Reminds the customer of the brand and tells them they're missed. Layout: branded hero image, short body copy about restocking/missing them, an optional social-proof block, then a product grid inviting them to "shop what you missed."
4. Wait **7 days**.
5. **Email 2**: introduces a discount that reads as personal rather than a generic seasonal code (see Scripts below for the code trick). Layout is deliberately spare — one product/lifestyle image, a couple of feature bullets, one CTA button.
6. Wait **7 days**.
7. **Email 3**: a text-style, "from the founder" closer. Personal tone, checks in on whether the last order was okay, restates the discount as a final chance, and closes with a thank-you for their support.

## Tools & Stack

- **Klaviyo** — builds the flow; trigger options are a Placed Order + purchase-count filter, or a segment-based trigger keyed to days-since-last-order.
- **Shopify** — hosts the discount code used in Email 2/3 as a static coupon that only *looks* unique to the recipient.

## Scripts / Templates / Prompts

No verbatim copy given — the instructor describes structure and subject-line angles rather than reading full text.

- **Discount-code trick**: one static Shopify coupon with a random-looking string (brand fragment + jumbled suffix) so it reads as personal even though every recipient gets the same code.
- **Subject-line angles**: Email 1 = being-missed/nostalgia ("it's been a while," restock/new-arrivals framing). Email 2 = personalized-gift framing around the discount. Email 3 = urgency plus a check-in ("just checking in," last-chance-to-claim).
- **Email 3's founder message** flows: acknowledge the gap → ask if the last order was fine → offer support if not → restate the discount → thank them.

## Numbers & Benchmarks

- **90–120 days** — default delay before the flow fires, measured from last purchase.
- **7 days** — wait between each of the three emails.
- **3 emails** total in the flow.
- **3–4 campaign emails/week** — the cadence he treats as "optimized" for a client's regular sends; the reason he says winback doesn't need to carry much weight.
- **"99% of repeat-purchase attention"** — his estimate that campaigns, not this flow, drive nearly all repeat purchases. His own working observation, not a measured statistic — directional, not a benchmark.
- **~1 year delay** — suggested for long-repurchase categories, e.g. a hot tub company.
- **~120 day delay** — suggested for short-repurchase categories, e.g. supplements.

## Pitfalls

- **Over-optimizing the flow** — he says he's never seen a winback flow generate outsized revenue for any brand, even pushing hard on it. Time here is better spent on campaigns.
- **One flat delay for every client** — 90 days fits a fast-repurchase product but is wrong for something like a hot tub; set it to the client's real purchase cycle.
- **A discount code that reads as generic** — a code that looks like a sitewide seasonal sale undercuts the "just for you" framing the winback discount depends on.

## Related Lessons

- [[368 - Browse Abandon Flow - Klaviyo Setup]] — the build-along immediately before this lesson, for the prior flow in the retention sequence.
- [[370 - Winback Flow - Klaviyo Setup]] — the hands-on Klaviyo build-along that implements the flow described here.

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158294134/posts/2190344354._
