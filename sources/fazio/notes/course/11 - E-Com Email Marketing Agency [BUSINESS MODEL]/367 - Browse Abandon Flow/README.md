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
  lesson_number: 367
  module: "E-Com Email Marketing Agency [BUSINESS MODEL]"
  position_in_module: 18
  title: "Browse Abandon Flow"
  duration: "8:34"
  duration_seconds: 514
  video_host: "wistia"
  media_id: "jnrzspiwah"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158294134/posts/2190275745"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[366 - Site Abandon Flow - Klaviyo Setup]]"
  - "[[368 - Browse Abandon Flow - Klaviyo Setup]]"
display_name: Browse Abandon Flow
summary: The browse abandon flow targets visitors who viewed a product but never added to cart, started checkout, or ordered — the weakest signal in the funnel.
module_dir: "11 - E-Com Email Marketing Agency [BUSINESS MODEL]"
prev: "[[366 - Site Abandon Flow - Klaviyo Setup]]"
next: "[[368 - Browse Abandon Flow - Klaviyo Setup]]"
concepts: ["[[Klaviyo]]"]
tags: [ai-assisted-agency, client-ascension, klaviyo, email-flow, browse-abandonment, ecommerce]
---

# 367 - Browse Abandon Flow

## TL;DR

The browse abandon flow targets visitors who viewed a product but never added to cart, started checkout, or ordered — the weakest signal in the funnel. It's a fixed five-email Klaviyo sequence that starts with a plain reminder, escalates through trust-building and testimonials, and optionally closes with a discount. Short and mostly reference material — worth skimming even if you already know standard abandonment flows, since the instructor gives concrete delay times and a stated performance rank for the closing email.

## What This Lesson Teaches

After this lesson you can build a complete browse-abandon email flow in Klaviyo from trigger logic to subject-line copy, matching each email's content to why a low-intent browser likely didn't convert (distraction, low trust, or preference for a different product) rather than treating every abandoner the same.

## The Play

1. Set the trigger: viewed a product, and zero add-to-carts, zero checkouts started, zero orders placed, and not already in this flow within the last 30 days (prevents over-messaging).
2. Delay email 1 by 45 minutes to 2 hours from the trigger as a starting point — test longer delays (up to ~4 hours) for higher-AOV stores; generally, higher AOV justifies a longer delay.
3. Email 1 — simple reminder: just the dynamic abandoned-product block plus a couple of lifestyle images. Keep it plain; plainness is what the instructor says converts best here.
4. Wait 1–2 days. Email 2 — brand info and risk reversals (shipping info, refund guarantee, social proof) plus a "you may also like" section, since the visitor may not trust the brand or may prefer a different product.
5. Email 3 — testimonials, chosen for overcoming specific objections (price, quality) rather than generic praise, placed above the dynamic product block.
6. Optional: Email 4 — a simple discount offer, kept minimal; the instructor reports that adding more information or polish to this email consistently hurts conversion.
7. Optional: Email 5, sent 1–2 days after email 4 — a closer built around urgency and the same offer, framed as the deadline for the discount.

## Tools & Stack

- **Klaviyo** — the platform this whole flow is built in; its dynamic abandoned-product block auto-populates the item(s) the visitor viewed in every email.

## Numbers & Benchmarks

- **45 minutes–2 hours** — typical delay window before email 1 fires after the trigger; instructor's own starting default.
- **Up to ~4 hours** — delay some stores use successfully; instructor links a longer delay to a higher AOV.
- **1–2 days** — spacing between each subsequent email in the flow (emails 2 through 5).
- **30 days** — suppression window: a contact who has already entered this flow in the last 30 days is excluded from re-triggering it.
- **5 emails** — total flow length, with the last two (discount + urgency closer) explicitly optional.
- Email 5 (urgency closer) is called out as likely the **second-best performer** in the flow, behind only email 1 — no metric given, stated as the instructor's observed pattern.

## Pitfalls

- **Over-designing the discount email** — the instructor says every time they've made this email fancier or added more information, it converts worse; keep it to the offer and a few social-proof icons.
- **Using generic testimonials** — a review that just says "nice shirt" does less work than one that answers a specific objection like price or quality; pick testimonials for what they overcome, not just positive sentiment.
- **Ignoring the 30-day suppression rule** — without it, a browsing habit (people who "like shopping around") turns into repeated near-identical emails to the same person.

## Related Lessons

- [[366 - Site Abandon Flow - Klaviyo Setup]] — the lesson just before this one in sequence
- [[368 - Browse Abandon Flow - Klaviyo Setup]] — the lesson just after this one, the Klaviyo build-out of this flow
- [[369 - Winback Flow]] — the next flow in the same lifecycle-automation sequence, aimed at lapsed rather than low-intent visitors

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158294134/posts/2190275745._
