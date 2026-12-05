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
  lesson_number: 44
  module: "Website & VSL"
  position_in_module: 11
  title: "BONUS: How to Use Microsoft Clarity on Your Landing Pages - Free Heatmaps & Session Recordings"
  duration: "5:01"
  duration_seconds: 301
  video_host: "wistia"
  media_id: "tnmmjyhpap"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2159184545/posts/2190923180"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[043 - BONUS Build Your WebFlow Site With AI]]"
  - "[[045 - VSL's Intro]]"
display_name: "BONUS: How to Use Microsoft Clarity on Your Landing Pages - Free Heatmaps & Session Recordings"
summary: Microsoft Clarity is a free tool that records every visitor session on a landing page, producing heatmaps, scroll-depth data, and playback recordings so you can see exactly where people stop engaging.
module_dir: 03 - Website & VSL
prev: "[[043 - BONUS Build Your WebFlow Site With AI]]"
next: "[[045 - VSL's Intro]]"
tags: [ai-assisted-agency, client-ascension, microsoft-clarity, heatmaps, landing-pages, cro]
---

# 044 - BONUS How to Use Microsoft Clarity on Your Landing Pages - Free Heatmaps & Session Recordings

## TL;DR

Microsoft Clarity is a free tool that records every visitor session on a landing page, producing heatmaps, scroll-depth data, and playback recordings so you can see exactly where people stop engaging. This lesson is a straight install walkthrough for three builders (Card, Webflow, WordPress) plus a quick tour of the dashboard — worth watching once if you haven't installed it yet, otherwise the steps below are enough.

## What This Lesson Teaches

After this lesson you can install Microsoft Clarity on a landing page built in Card, Webflow, or WordPress, and read the resulting scroll-depth, heatmap, and session-recording data to find the specific point where visitors drop off — so you know what to redesign to push more of them to book a call.

## The Play

1. Go to clarity.microsoft.com and sign up free (Google or Microsoft login).
2. Add a new website: enter its URL and a name.
3. On the setup screen, choose manual install and copy the tracking code (needed for Card and Webflow).
4. **Card**: add a new embed at the top of the page, name it (e.g. "clarity"), set Style to **hidden** and placement to **head** — these two settings are the ones that matter — then paste in the code, click Done, and Publish.
5. **Webflow**: open Site Settings → Custom Code → Head Code, paste the code in, Save, then publish/push.
6. **WordPress** (a different, simpler flow): Plugins → Add New → search "Clarity" → Install Now → Activate. Clarity then appears in the left sidebar; log in and select or create a project to link it to the site.
7. Wait a few minutes for visit data to start appearing in the dashboard.
8. Review scroll-depth metrics, click heatmaps, and individual session recordings (time on page, click count, device type).
9. Use the 30%-scroll-depth example logic: if most visitors stop at a given point, inspect what's there and change it to keep them moving toward booking a call.

## Tools & Stack

- **Microsoft Clarity** — free heatmap, scroll-depth, and session-recording tool; subject of this lesson.
- **Card** — one of three recommended landing-page builders; needs the manual embed method.
- **Webflow** — recommended builder; installs via Site Settings → Custom Code → Head Code.
- **WordPress** — recommended builder; installs via a dedicated Clarity plugin instead of pasted code.

## Numbers & Benchmarks

- **5:01** — total runtime of this lesson.
- **~5 minutes** — time the instructor says the Clarity install takes, on any of the three platforms.
- **30% scroll depth** — the instructor's worked example: if visitors only scroll 30% down a page before stopping, that's the exact point to inspect and redesign.
- Instructor also switches the dashboard's reporting window from "last three days" to "last 30 [days]" live, to pull more session volume into the heatmap — no conversion or booking-rate figures are given, only this demonstration of the date-range control.

## Pitfalls

- **Skipping the hidden/head setting on the Card embed** — the instructor flags this as "the important part": if the embed isn't set to Style: hidden and placement: head, the tracking snippet can render visibly on the page instead of running silently in the background.
- **Judging data from the default short window** — a default range like "last three days" can look sparse; widen it (the instructor uses 30 days) before concluding a page has no drop-off problem.
- **Assuming a thin mobile recording means low engagement** — Clarity hides some interaction detail on mobile sessions for privacy, so a sparse-looking mobile recording isn't necessarily a disengaged visitor.

## Related Lessons

- [[043 - BONUS Build Your WebFlow Site With AI]] — the lesson just before this one in sequence.
- [[045 - VSL's Intro]] — the lesson just after this one in sequence.

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2159184545/posts/2190923180._
