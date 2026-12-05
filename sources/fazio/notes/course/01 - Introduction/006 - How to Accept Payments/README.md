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
  lesson_number: 6
  module: "Introduction"
  position_in_module: 6
  title: "How to Accept Payments"
  duration: "3:46"
  duration_seconds: 226
  video_host: wistia
  media_id: "qidi19ku8q"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158042006/posts/2190458324"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[005 - Onboarding Module]]"
  - "[[007 - How To Maximize Productivity & Scale Your Agency]]"
display_name: How to Accept Payments
summary: "A short, informal walkthrough of the actual mechanics of taking a client's money: default to Whop over Stripe for new revenue because of lower fees and fewer holds, still keep Stripe around for accounting, and know the one real tradeoff between card and bank-transfer checkout — chargeback exposure versus settlement speed."
module_dir: 01 - Introduction
prev: "[[005 - Onboarding Module]]"
next: "[[007 - How To Maximize Productivity & Scale Your Agency]]"
concepts: ["[[Stripe]]"]
tags: [ai-assisted-agency, client-ascension, payments, whop, stripe, checkout-links]
---

# 006 - How to Accept Payments

## TL;DR

A short, informal walkthrough of the actual mechanics of taking a client's money: default to Whop over Stripe for new revenue because of lower fees and fewer holds, still keep Stripe around for accounting, and know the one real tradeoff between card and bank-transfer checkout — chargeback exposure versus settlement speed.

## What This Lesson Teaches

After this lesson the viewer can sign up for a Whop account, build a product inside it, and generate a working checkout link to send a client — plus knows which payment method to offer for which situation instead of defaulting blindly to credit card.

## The Play

1. Sign up for Whop through the affiliate link the instructor provides (rather than defaulting to Stripe) for all new payment activity.
2. Keep an existing Stripe account running in parallel only for legacy accounting integration — don't migrate it.
3. Inside Whop, go to Products and create a new product (the demo uses a one-time $9,000 "webinar funnel build-out" as the example).
4. Hide the product from the public store and open its advanced options: set stock/waitlist questions the buyer must answer at checkout, and set a post-checkout redirect (e.g., to an onboarding form or instructions page).
5. In the payment-method settings, enable card, PayPal, and crypto as needed; leave ACH bank transfer off by default, turning it on only for specific high-ticket situations.
6. Save the product, open Checkout Links, and copy the generated link to send to the client.

## Tools & Stack

- **Whop** — recommended default payment processor for new revenue: product creation, hidden/advanced checkout options, and shareable checkout links.
- **Stripe** — kept only because it was already wired into the business's existing accounting setup; not recommended for new setups here.

## Numbers & Benchmarks

- **2.4% (Whop) vs. 2.9% (Stripe)** — the transaction-fee difference the instructor cites as the main reason to prefer Whop.
- **$9,000** — the one-time price used in the live product-creation demo (illustrative example, not a pricing recommendation).

## Pitfalls

- **Treating ACH as strictly worse than card** — it settles far slower, but the instructor notes it can't be charged back, so he'll deliberately route a client to bank transfer only in specific high-value situations to remove chargeback risk, while using card by default elsewhere.
- **Assuming a strong contract guarantees a chargeback win** — the instructor is explicit that even with good contracts in place, a card chargeback dispute can still be lost.
- **Not knowing Stripe can restrict revenue-claim language or hold funds** — cited as a real, if occasional, risk with Stripe that doesn't come up with Whop.

## Related Lessons

- [[005 - Onboarding Module]] — the lesson just before this one in sequence
- [[007 - How To Maximize Productivity & Scale Your Agency]] — the lesson just after this one in sequence

## Resources / Links

**Links**
- [https://whop.com/sell/?a=danielfazio](https://whop.com/sell/?a=danielfazio)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158042006/posts/2190458324._

_Correction note: the host captions repeatedly render the product name as "WAP" — this is corrected to "Whop" throughout based on the lesson's own affiliate link (whop.com). No other names in this transcript were ambiguous._
