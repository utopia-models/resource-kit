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
  lesson_number: 222
  module: "Ads/Funnels/Copywriting Agency [BUSINESS MODEL]"
  position_in_module: 12
  title: "Launching Ads"
  duration: "9:00"
  duration_seconds: 540
  video_host: wistia
  media_id: "0syvc660z0"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158354618/posts/2190209825"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[221 - Building an ABO]]"
  - "[[223 - How to Set Up Pixel and Standard Event Code]]"
display_name: Launching Ads
summary: "A screen-recorded walkthrough of launching a live client's Meta ad campaign, built by duplicating an existing CBO campaign rather than starting from scratch."
module_dir: "07 - Ads Funnels Copywriting Agency [BUSINESS MODEL]"
prev: "[[221 - Building an ABO]]"
next: "[[223 - How to Set Up Pixel and Standard Event Code]]"
tags: [ai-assisted-agency, client-ascension, meta-ads, campaign-launch, ad-organization]
---

# 222 - Launching Ads

## TL;DR

A screen-recorded walkthrough of launching a live client's Meta ad campaign, built by duplicating an existing CBO campaign rather than starting from scratch. The value is entirely in the naming/labeling discipline, the interest-stack approach to audiences, and a couple of Ads Manager quirks — not in any new strategy.

## What This Lesson Teaches

After watching, the viewer can replicate the instructor's actual client-account workflow for launching a new batch of ads: how to structure and label a campaign so it stays legible months later, how to build an interest-stack audience without over-narrowing it, and how to avoid two easy-to-miss Ads Manager mistakes (bad placements, partial publishing).

## The Play

1. Duplicate an existing CBO campaign for the client rather than building fresh — the instructor's default setup for an established agency relationship is SMO/CBO.
2. Name the campaign with three tags: strategy (CBO), the optimization event, and a DCT (dynamic creative test) batch number — e.g. DCT103. Numbering starts at 101, not 001, "because it doesn't look as clean."
3. Track each batch in a shared "creative roadmap" spreadsheet mapping the ad set to what's actually being tested.
4. Set the daily budget ($500/day here) and split the ad set between an interest stack and Broad; flag internally whether a lookalike variant deserves its own duplicate ad set.
5. Configure the ad set: Website conversions objective, Max Conversions bidding, correct pixel and conversion event, no cost-per-goal cap, Dynamic Creative on.
6. Build the interest stack broad, not granular — stack every plausibly relevant interest (contractor type, trade terms, "business page admins," "small business owner") rather than one narrow pick.
7. Turn off Audience Network in Placements — it "never gets any good placements."
8. Upload and label each new creative individually (e.g. tag ones testing a message around the client's estimating software) so the ad library stays sortable later.
9. Set ad-level copy — 3 body copy variants, 5 headlines — deliberately under Meta's max even at $500/day.
10. Turn on browser add-ons for the URL field, attach the HYROS tracking code, pass UTMs through to the CRM.
11. Duplicate the interest-stack ad set again for a lookalike test, deleting the interest stack from the copy so the lookalike is isolated rather than stacked. Leave Advantage+ Audience on as a "suggestion" — Meta increasingly restricts disabling it.
12. Swap in a more human-feeling thumbnail if the default reads as generic stock.
13. Publish from the campaign level, not ad or ad-set level — publishing lower can silently push live only one ad set.

## Tools & Stack

- **Meta Ads Manager** — where the entire campaign/ad set/ad structure in this lesson is built.
- **HYROS** — tracking code attached to each ad's destination URL for attribution.
- **Creative roadmap (spreadsheet)** — the agency's internal tracker mapping each DCT batch number to the ads inside it.
- **CRM (unnamed)** — receives UTM parameters passed through from the ad URLs.

## Numbers & Benchmarks

- **$500/day** — this client's ad set budget; cited as the reason copy slots were deliberately not maxed out.
- **3 body copy / 5 headlines** — copy variants actually used per ad, under Meta's max even at $500/day spend.
- **~70M+** — the instructor's usual audience-size floor for an interest stack.
- **~19M** — this campaign's actual audience size, called acceptable only because roofing contractors are a narrow vertical.
- **101, not 001** — DCT batch numbering start, purely for how it reads later.

## Pitfalls

- **Not labeling or numbering ads** — the instructor recalls losing track of what he'd already launched on past accounts, costing real time during later analysis.
- **Leaving Audience Network on** — placements from it were consistently poor, so it's switched off by default.
- **Stacking a lookalike audience on the interest stack** — kept as separate ad sets so each audience type reads cleanly.
- **Publishing from the ad or ad-set level** — can silently push live only one ad set; publish from the campaign level instead.

## Related Lessons

- [[221 - Building an ABO]] — the lesson just before this one, covering the ABO structure this campaign is contrasted against
- [[223 - How to Set Up Pixel and Standard Event Code]] — the lesson just after this one, covering the pixel/event setup this campaign depends on

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158354618/posts/2190209825._
