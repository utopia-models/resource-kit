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
  lesson_number: 365
  module: "E-Com Email Marketing Agency [BUSINESS MODEL]"
  position_in_module: 16
  title: "Site Abandon Flow"
  duration: "2:56"
  duration_seconds: 176
  video_host: "wistia"
  media_id: "ri1hl5vykl"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158294134/posts/2190275663"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[364 - Welcome Flow - Klaviyo Setup]]"
  - "[[366 - Site Abandon Flow - Klaviyo Setup]]"
display_name: Site Abandon Flow
summary: A short walkthrough of the Site Abandon flow — an underused Klaviyo automation for visitors who land on the store but never engage with a product.
module_dir: "11 - E-Com Email Marketing Agency [BUSINESS MODEL]"
prev: "[[364 - Welcome Flow - Klaviyo Setup]]"
next: "[[366 - Site Abandon Flow - Klaviyo Setup]]"
concepts: ["[[Klaviyo]]"]
tags: [ai-assisted-agency, client-ascension, ecom-email-marketing, klaviyo, abandon-flow, email-flows]
---

# 365 - Site Abandon Flow

## TL;DR

A short walkthrough of the Site Abandon flow — an underused Klaviyo automation for visitors who land on the store but never engage with a product. The whole flow is a single email; the value here is in the trigger/filter logic that keeps it from overlapping with the browse, cart, and checkout abandon flows, plus the reasoning behind the send delay.

## What This Lesson Teaches

After this lesson, the viewer can configure a Klaviyo flow that catches "silent" visitors — people who opened the site and left without viewing a product — and can correctly set the filters so this flow never fires for someone who should instead land in a further-down-funnel abandon flow.

## The Play

1. Define the target audience: people who visited the site but did nothing further — the instructor frames this as one of two situations, either they never found a product they liked or they got distracted mid-browse.
2. Set the trigger to "active on site."
3. Add filters requiring zero events since the flow started: zero product views, zero add-to-carts, zero checkout starts, zero completed orders. This is what routes anyone who went further down the funnel into the browse abandon, cart abandon, or checkout abandon flow instead — not this one.
4. Add a frequency filter: the person must not have entered this same flow in the past 30 days, since repeat site visitors within a week shouldn't get it every time.
5. Set the send delay to 2–4 hours after the visit — deliberately not sooner.
6. Build a single email themed around offering help: acknowledge they were on the site, show best-selling products, and invite them to keep browsing.
7. Stop at one email. The instructor is explicit that no second email is needed here, since the visitor stays inside the store's regular campaign cadence anyway.

## Tools & Stack

- **Klaviyo** — the flow trigger ("active on site"), event-count filters, and the 30-day flow-entry filter are all Klaviyo automation mechanics referenced directly in this lesson.

## Scripts / Templates / Prompts

The instructor gives about six interchangeable subject-line options for this single email, all built around the same two moves: acknowledge the visit, then offer to help them find something. One example given verbatim: "Did you find something you like?" The email body itself follows a simple outline — a headline framing them as undecided (e.g., "lost in choices"), an offer to point them in the right direction, a best-sellers list, and a "shop all" button.

_(Subject lines and the layout are read directly from the instructor's screen — treat the wording above as illustrative rather than a full verbatim capture; check the source video for the complete list.)_

## Numbers & Benchmarks

- **2–4 hours** — recommended delay before sending, so the visitor returns with what the instructor calls a "fresh mind" rather than feeling like they only just left the site.
- **0** — the event count required (product views, add-to-carts, checkout starts, orders placed) since the flow began, for someone to qualify for this flow rather than a later-funnel one.
- **30 days** — lookback window; a visitor who already entered this flow within that window is excluded from re-entering.
- **1 email** — total length of this flow.
- **3–4x per week** — the cadence of ongoing store campaigns the instructor assumes is already running, which is why no second flow email is needed.
- **2:56** — duration of this lesson.

## Pitfalls

- **Sending too soon (e.g., within 15–30 minutes)** — the visitor just left the site and knows they didn't find anything; an immediate nudge reads as tone-deaf rather than helpful, per the instructor's own example.
- **Skipping the down-funnel filters** — without the zero-event conditions, someone who abandoned at checkout would get this generic email instead of the more relevant checkout abandon flow, weakening both messages.
- **Over-building the flow with extra emails** — the instructor treats a second email as wasted effort here, since regular campaign sends already carry the follow-up load.

## Related Lessons

- [[364 - Welcome Flow - Klaviyo Setup]] — the lesson just before this one in sequence
- [[366 - Site Abandon Flow - Klaviyo Setup]] — the lesson just after this one in sequence
- [[367 - Browse Abandon Flow]] — the next flow up the funnel, for visitors who did view a product but went no further

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158294134/posts/2190275663._
