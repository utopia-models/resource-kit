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
  lesson_number: 357
  module: "E-Com Email Marketing Agency [BUSINESS MODEL]"
  position_in_module: 8
  title: "Deliverability Metrics"
  duration: "3:52"
  duration_seconds: 232
  video_host: "wistia"
  media_id: "5rxpu58qep"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158294126/posts/2190272100"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[356 - Technical Deliverability Setup]]"
  - "[[358 - How to Setup Klaviyo]]"
display_name: Deliverability Metrics
summary: "A quick reference for the five numbers to watch on a client's email program — open rate, click rate, bounce rate, spam complaint rate, and unsubscribe rate — with the threshold for each and what to do when you're off target."
module_dir: "11 - E-Com Email Marketing Agency [BUSINESS MODEL]"
prev: "[[356 - Technical Deliverability Setup]]"
next: "[[358 - How to Setup Klaviyo]]"
concepts: ["[[Gmail]]", "[[GoHighLevel]]", "[[Klaviyo]]"]
tags: [ai-assisted-agency, client-ascension, model-ecom-email, deliverability, email-metrics, klaviyo]
---

# 357 - Deliverability Metrics

## TL;DR

A quick reference for the five numbers to watch on a client's email program — open rate, click rate, bounce rate, spam complaint rate, and unsubscribe rate — with the threshold for each and what to do when you're off target. Short lesson, mostly a benchmark sheet; skip the video if you just need the numbers below.

## What This Lesson Teaches

After this lesson you can look at a Klaviyo dashboard and immediately tell which of the five core deliverability metrics is out of range, and you know the one lever (list segmentation by engagement) that fixes the metric that matters most: open rate.

## The Play

1. Check open rate first — it's the metric with the biggest overall impact, and the instructor says he doesn't pay close attention to the others by comparison.
2. If a campaign or flow's open rate sits below 45%, build a segment of contacts who opened an email in the last 30 days and send only to them going forward — this raises sender reputation over time and pulls flow open rates back up.
3. If open rate can't be recovered this way, the course points to a separate six-week delivery recovery protocol covered in another module.
4. Check click rate. If it's low, treat it as an email design/content problem, not a deliverability problem, and go back to the design modules rather than chasing list health.
5. Check bounce rate. Create an exclusion segment that permanently removes any contact who has ever bounced, so future sends don't keep hitting dead addresses.
6. Check spam complaint rate, understanding it's the hardest of the five to track cleanly since some complaints happen inside Gmail and never surface in Klaviyo.
7. Check unsubscribe rate last — it does not hurt deliverability on its own, but a rate above target signals the content itself isn't holding subscriber interest.

## Tools & Stack

- **Klaviyo** — the email platform where these metrics are monitored and where engagement/bounce exclusion segments are built.
- **Gmail** — called out as a place spam complaints can register directly, outside of what Klaviyo reports.

## Numbers & Benchmarks

- **Open rate: greater than 45%** — the target across both flows and campaigns; the instructor treats this as the metric that matters most.
- **Click rate: greater than 1%** — general target, but framed as a design/content signal rather than a deliverability one.
- **Click rate exception: ~0.6%** — cited for one eight-figure brand sending to a roughly one-million-person list; acceptable there because inbox placement is "perfect," so a lower click rate isn't read as a red flag at that scale.
- **Click rate for smaller lists** — if sending to under 5,000–10,000 people and click rate is below 1%, the instructor attributes it to email design, pointing back to the design modules.
- **Bounce rate: less than 1%, ideally around 0.5%** — bounces are emails that fail delivery (blocked or non-existent addresses).
- **Spam complaint rate: target under 0.01%**, with 0.05% described as "really where we want to be." Rates of 0.1–2% are called a red flag. Hard to track precisely since Gmail-side complaints don't always reach Klaviyo.
- **Unsubscribe rate: less than 0.5%.** Unsubscribes don't hurt deliverability by themselves — the instructor frames them as natural list hygiene. Above ~1% is read as a content-engagement problem.

## Pitfalls

- **Reading a low click rate as a deliverability failure** — the instructor is explicit that click rate is mostly a design/content signal, and chasing it as a list-health issue wastes effort that belongs in the design modules.
- **Assuming spam complaint tracking is complete** — complaints lodged directly in Gmail don't always show up in Klaviyo, so the visible number can understate the real problem.
- **Ignoring open rate segmentation as a fix** — sending campaigns to your whole list when open rate is under 45% keeps suppressing your own reputation; the instructor's fix is to narrow sends to recently-engaged openers first.
- **Treating a healthy unsubscribe rate as risk-free at face value** — a rate creeping above 0.5%, and especially near 1%, is a proxy for weak content, not just normal list churn.

## Related Lessons

- [[356 - Technical Deliverability Setup]] — the lesson just before this one, covering the technical setup that these metrics are then used to evaluate.
- [[358 - How to Setup Klaviyo]] — the lesson just after this one, setting up the platform where these metrics are actually monitored.

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158294126/posts/2190272100._
