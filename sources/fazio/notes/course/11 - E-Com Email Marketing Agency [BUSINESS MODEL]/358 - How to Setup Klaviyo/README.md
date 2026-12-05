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
  lesson_number: 358
  module: "E-Com Email Marketing Agency [BUSINESS MODEL]"
  position_in_module: 9
  title: "How to Setup Klaviyo"
  duration: "6:45"
  duration_seconds: 405
  video_host: "wistia"
  media_id: "gqm2fj6rry"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158294126/posts/2189335476"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[357 - Deliverability Metrics]]"
  - "[[359 - Klaviyo Walkthrough]]"
display_name: How to Setup Klaviyo
summary: "Stop shopping for an ESP — use Klaviyo — then get it properly wired up: connect it to Shopify, turn on full onsite tracking (including the added-to-cart event Shopify doesn't fire on its own), and lock down deliverability with a branded sending domain, DMARC, and a matching reply-to address."
module_dir: "11 - E-Com Email Marketing Agency [BUSINESS MODEL]"
prev: "[[357 - Deliverability Metrics]]"
next: "[[359 - Klaviyo Walkthrough]]"
concepts: ["[[Klaviyo]]"]
tags: [ai-assisted-agency, client-ascension, ecom-email-marketing, klaviyo, deliverability, dmarc]
---

# 358 - How to Setup Klaviyo

## TL;DR

Stop shopping for an ESP — use Klaviyo — then get it properly wired up: connect it to Shopify, turn on full onsite tracking (including the added-to-cart event Shopify doesn't fire on its own), and lock down deliverability with a branded sending domain, DMARC, and a matching reply-to address. Skim this note for the checklist; watch the video only if you need to see the actual settings screens.

## What This Lesson Teaches

After this lesson you can take a client off manual Gmail sends and into a correctly instrumented Klaviyo account: Shopify connected, onsite tracking live, an added-to-cart trigger firing (which the default Shopify integration skips), and the DNS-level deliverability work done so Google and Yahoo's 2024 bulk-sender rules don't route the client's campaigns to spam.

## The Play

1. Default to Klaviyo as the ESP — the instructor has used MailChimp, ActiveCampaign, HubSpot, and Drip, and rates Klaviyo the only real option at scale, especially once a brand has more than a handful of customers.
2. Create a Klaviyo account and follow its built-in onboarding to connect Shopify (or another e-com platform); this should take well under a day.
3. In Klaviyo, check Settings → Integrations → Shopify and confirm status shows "enabled."
4. Inside that integration, enable onsite tracking (the "add viewed product to my site" checkbox) — needed later for flows and behavioral triggers.
5. Sync Shopify's email subscribers into Klaviyo onto a basic newsletter list.
6. Fully enable onsite tracking if it isn't already — Klaviyo will link straight to the Shopify theme-embed toggle to finish it. This alone unlocks viewed-product, active-onsite, and checkout-started triggers.
7. Add an added-to-cart trigger manually, since Shopify doesn't generate it by default and it's distinct from checkout-started. Use a theme's custom liquid blocks if available, or paste the snippet directly into theme code otherwise, then confirm it fires with a UTM-tagged test.
8. Set up a dedicated, branded sending domain in Klaviyo by adding the DNS records it provides — required for Google/Yahoo's 2024 sender rules and to avoid sending from a generic Klaviyo address.
9. Add a DMARC record to the domain (instructions and the exact record are in Klaviyo's help docs), then verify it with a DMARC lookup tool.
10. Confirm the reply-to address shares the same root domain as the sending address, and set that in Klaviyo's settings.

## Tools & Stack

- **Klaviyo** — the ESP the whole lesson is built around; design, send, and store list data here.
- **Shopify** — the e-com platform being integrated; source of subscriber sync and behavioral tracking.

## Numbers & Benchmarks

- **More than ~5 customers** — the rough point past which the instructor says manual Gmail sending stops being reasonable.
- **~$50/month** — the amount instructor says you might save on a cheaper ESP than Klaviyo; dismissed as not worth the tradeoff.
- **Under 1 day** — instructor's estimate for completing Klaviyo's guided Shopify integration.
- **2024** — the year Google and Yahoo's new bulk-sender requirements (dedicated sending domain, DMARC) took effect.

## Pitfalls

- **Stopping at the default integration** — checkout-started alone misses everyone who adds to cart and leaves without checking out; added-to-cart has to be built separately.
- **Sending from Klaviyo's generic domain** — fails Google/Yahoo's 2024 requirements and hurts deliverability.
- **Skipping DMARC** — without it, the instructor says you're "pretty much just going to be guaranteed to go to spam."
- **Mismatched reply-to domain** — sending from one subdomain (e.g. a "get&lt;brand&gt;.com") while replying from the root domain (e.g. "&lt;brand&gt;.com") reads as suspicious to spam filters.

## Related Lessons

- [[357 - Deliverability Metrics]] — the lesson just before this one in sequence.
- [[359 - Klaviyo Walkthrough]] — the lesson just after this one in sequence.

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158294126/posts/2189335476._
