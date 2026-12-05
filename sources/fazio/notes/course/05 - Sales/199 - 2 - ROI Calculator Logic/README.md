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
  lesson_number: 199
  module: "Sales"
  position_in_module: 33
  title: "2 - ROI Calculator Logic"
  duration: "8:28"
  duration_seconds: 508
  video_host: "wistia"
  media_id: "au8bzml6go"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158433201/posts/2190844474"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[198 - 1 - What's an ROI Calculator]]"
  - "[[200 - 3 - Prompt Engineering ROI Calculators]]"
display_name: 2 - ROI Calculator Logic
summary: Walks through the actual math behind an ROI calculator in Google Sheets across three lead-gen models — paid ads/VSL, cold email, and LinkedIn outbound — so you understand every formula before asking Claude to build or prompt one.
module_dir: 05 - Sales
prev: "[[198 - 1 - What's an ROI Calculator]]"
next: "[[200 - 3 - Prompt Engineering ROI Calculators]]"
concepts: ["[[Claude]]", "[[Cold Email]]", "[[Gamma]]", "[[Google Sheets]]"]
tags: [ai-assisted-agency, client-ascension, sales, roi-calculator, google-sheets, cac]
---

# 199 - 2 - ROI Calculator Logic

## TL;DR

Walks through the actual math behind an ROI calculator in Google Sheets across three lead-gen models — paid ads/VSL, cold email, and LinkedIn outbound — so you understand every formula before asking Claude to build or prompt one. Skip only if you already know your own funnel math cold; the value here is the formula chains and the worked numbers, not narrative.

## What This Lesson Teaches

After this lesson you can lay out the full input-to-output formula chain for a client-facing ROI calculator from scratch: which numbers the user enters, which get derived, and the exact arithmetic linking them, for a paid-ads funnel, a cold-email funnel, and a LinkedIn outbound funnel.

## The Play

1. **Paid ads / VSL book-a-call funnel** — chain two formula layers. Inputs ad spend, CPM, CTR → impressions = ad spend ÷ CPM × 1,000; unique clicks = CTR × impressions; cost per click = ad spend ÷ clicks. Inputs page visits, applications, cost → application rate = applications ÷ visits; cost per application = ad spend ÷ applications; booked-call rate = calls booked ÷ visits; cost per booked call = ad spend ÷ calls booked. Inputs live calls, deals closed, avg sale price → show rate, cost per live call, close rate, total revenue, ROAS.
2. **Cold email funnel** — build a tech-fee dropdown (50k emails/mo = $500, 100k/mo = $1,000, 200k/mo = $2,000) plus a cost-per-call input. Chain: total people contacted = total emails ÷ emails sent per contact → reply-rate slider → positive-reply-rate slider (floor the result) → call-booking rate → close rate → net new monthly revenue = deals closed × avg sale price → amount client pays agency = tech fee + (calls booked × cost per call) → CAC = amount paid ÷ deals closed → ROI = revenue ÷ amount paid.
3. **LinkedIn outbound funnel** — chain: leads contacted → connection-acceptance rate → reply rate → positive-reply rate (floor) → call-booking rate → close rate → CAC = flat retainer ÷ deals closed → ROI = net new revenue ÷ retainer paid.

## Tools & Stack

- **Google Sheets** — every calculator is actually built here; instructor works from a live Sheet and tells viewers to duplicate it, not request edit access.
- **Claude** — the target tool for turning this math into a working calculator, but only after the builder understands the formulas themselves ("only once you do this for your own business model would you even get an understanding as to what prompt to even give Claude").

## Numbers & Benchmarks

- **Cold email example**: 50,000 emails/mo, $500 tech fee, $300 cost per booked call, 2 emails per contact → 25,000 people contacted/mo.
- **2% reply rate** → 500 replies; **12.5% positive-reply rate** → 62.5, floored to 62 (`FLOOR()` in Sheets).
- **25% call-booking rate** on 62 positive replies → 15 booked calls; **25% close rate** on 15 → 3 closed deals (instructor states this outcome directly: "you got them three clients").
- Net new monthly revenue: **$30,000**. Amount client pays agency: $500 + (15 × $300) = **$5,000**. CAC = $5,000 ÷ 3 ≈ **$1,667**. ROI ≈ **6x** ($30,000 ÷ $5,000).
- **LinkedIn example**: 800 leads contacted, **60% connection-acceptance** → 480 accepted; **40% reply rate** → 192 replies; **40% positive-reply rate** → 76 (floored from 76.8); **40% booking rate** → 30 booked calls; **20% close rate** → 6 closed deals.
- Flat retainer **$2,500/mo** → CAC = $2,500 ÷ 6. Net new revenue again cited at **$30,000**. ROI = **12x**.
- Instructor's stated reason LinkedIn's positive-reply rate runs higher than cold email's: outreach goes to a smaller, more personalized list of connections.

## Pitfalls

- **Rounding instead of flooring** — fractional people (62.5 replies, 76.8 positive replies) must be floored, not rounded, or the funnel overstates bookings and revenue.
- **Skipping your own math before prompting Claude** — building a calculator without first understanding the formula chain yourself produces a tool you can't defend when a client questions it.
- **Sharing editable access to your template** — instructor is explicit that viewers should copy the Sheet, never request edit rights to his original.

## Related Lessons

- [[198 - 1 - What's an ROI Calculator]] — the lesson just before this one
- [[200 - 3 - Prompt Engineering ROI Calculators]] — the lesson just after this one, turning this math into a Claude prompt

## Resources / Links

**Links**
- [https://gamma.app/docs/AIAA-ROI-Calculators-ilzu084jkdfyz87](https://gamma.app/docs/AIAA-ROI-Calculators-ilzu084jkdfyz87)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158433201/posts/2190844474._
