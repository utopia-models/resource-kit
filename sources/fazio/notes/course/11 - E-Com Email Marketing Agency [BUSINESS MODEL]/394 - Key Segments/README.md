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
  lesson_number: 394
  module: "E-Com Email Marketing Agency [BUSINESS MODEL]"
  position_in_module: 45
  title: "Key Segments"
  duration: "17:55"
  duration_seconds: 1075
  video_host: wistia
  media_id: "9kw6zpiyk1"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158300801/posts/2190350585"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[393 - Intro to Segmentation]]"
  - "[[395 - Segmentation Use Cases]]"
display_name: Key Segments
summary: "This lesson is the instructor's standard set of Klaviyo segments used on every e-com email client, applying an 80/20 filter to segmentation: a handful of lists cover almost all sending."
module_dir: "11 - E-Com Email Marketing Agency [BUSINESS MODEL]"
prev: "[[393 - Intro to Segmentation]]"
next: "[[395 - Segmentation Use Cases]]"
concepts: ["[[Klaviyo]]"]
tags: [ai-assisted-agency, client-ascension, klaviyo, email-segmentation, ecommerce-email, deliverability]
---

# 394 - Key Segments

## TL;DR

This lesson is the instructor's standard set of Klaviyo segments used on every e-com email client, applying an 80/20 filter to segmentation: a handful of lists cover almost all sending. It walks through each segment's Klaviyo filter logic, its recommended send cadence, and a bonus trick for resending an important campaign to people who didn't open it.

## What This Lesson Teaches

After this lesson you can rebuild a client's core Klaviyo segmentation from scratch: the engaged list that carries the bulk of regular sends, the secondary lists (unengaged, high-potential, VIP, win-back, suppressed, category-interest, cross-sell) that get smaller targeted sends, and a manual technique for recovering opens on a high-stakes campaign by re-targeting non-openers with a different subject line.

## The Play

1. **X-day Engaged Email Members** — base list for regular campaigns. Subscribed AND (opened OR clicked in the window) AND zero bounces ever. Start new accounts at 30 days; instructor's own baseline is 60.
2. **Unengaged Email Members** — opened before but not lately. Subscribed, opened at least once all-time, no open/click in 90 days. Can suppress instead of sending.
3. **High Potential Purchasers** — active but not buying. Zero orders in 30 days AND (site activity OR product view OR cart add OR checkout start, any in 30 days).
4. **VIP Customers** — repeat/high-value buyers, defined by order count (preferred) or lifetime spend. Nudge people one purchase from VIP status.
5. **Win Back Potential Customers** — lapsed buyers within a window sized to the product's repurchase cycle. Example: ordered within 150 days AND zero orders in the last 90 (a 60-day win-back band).
6. **Suppressed List** — zero opens in 180 days OR any bounce ever OR any spam complaint ever. Reviewed and suppressed manually once a month.
7. **Interested in X Product/Category** — built from Shopify view/cart/checkout/purchase events on a chosen product or category; drives targeted release/sale sends.
8. **Cross-sell segment** — purchasers of item/category A, optionally excluding buyers of complementary item/category B, to target one upsell offer.
9. **Bonus — resend to non-openers**: open the sent campaign in Klaviyo, copy its campaign message ID from the URL.
10. Build a one-off segment: received that message ID at least once ever AND opened it zero times ever.
11. Duplicate the campaign, change subject/preview text, send only to that segment — used for launches and big sales, about a day or two later.

## Tools & Stack

- **Klaviyo** — builds every segment; also handles suppression, message-ID lookup, and campaign duplication.
- **Shopify** — source of the product/collection data behind category- and cross-sell segments; Shopify calls these groupings "collections," Klaviyo's own filters call them "categories."

## Numbers & Benchmarks

- **3–4 campaign emails/week** — optimal cadence for the engaged segment, per the instructor's read of 50+ seven- and eight-figure e-com brands; lower unsubscribe rates than weekly sends.
- **~90%** — share of a typical client's total email volume sent to the engaged segment alone.
- **30 → 60 → 90 → 120 days** — engaged-window progression, widened once open rate nears ~50% on the current window.
- **90 days** — default unengaged lookback (120 is an acceptable alternate; difference is minor per the instructor).
- **Cadence**: 1/month for unengaged and win-back; 1–2 extra/month for high-potential, category-interest, cross-sell; VIP gets 1 extra/month plus a quarterly exclusive offer.
- **5+ lifetime orders** — instructor's base VIP threshold (vs. an optional spend version, e.g. 5 orders and $500+ spent).
- **150 / 90 days** — example win-back definition; a 30-day-cycle supplement brand might instead start outreach around day 45.
- **180 days** — suppression list's no-open threshold, alongside any bounce or spam complaint, checked monthly.
- **60% opened → resend to the 40%** — the instructor's worked example of the non-opener resend trick, sent 1–2 days later.

## Pitfalls

- **Sending to the whole list** instead of the engaged segment drags down open rate and deliverability via churned/fake profiles.
- **Expanding the engaged window too early**, before open rate has recovered, undoes progress instead of growing the list safely.
- **Over-sending secondary segments** beyond 1–2 extra/month wastes sends, since those people already get full engaged-list volume too.
- **Spend-based VIP thresholds** are harder to act on than order counts — a customer near a dollar cutoff can buy something small, miss qualifying, and feel shortchanged.
- **Trusting a single trigger** (e.g. only cart adds) can under-populate a segment since Klaviyo doesn't always fire every native event; stack OR conditions as a safety net.
- **Resending with identical subject/preview text** reads as repetitive to people who saw but ignored the first send.

## Related Lessons

- [[393 - Intro to Segmentation]] — covers the general segmentation types this lesson builds on
- [[395 - Segmentation Use Cases]] — the next lesson, applying these segments to real scenarios
