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
  lesson_number: 223
  module: "Ads/Funnels/Copywriting Agency [BUSINESS MODEL]"
  position_in_module: 13
  title: "How to Set Up Pixel and Standard Event Code"
  duration: "3:37"
  duration_seconds: 217
  video_host: "wistia"
  media_id: "s89eyqy8ej"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158354618/posts/2190209839"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[222 - Launching Ads]]"
  - "[[224 - BONUS 3 things you need to make ads run on easy mode by Evan Seech]]"
display_name: How to Set Up Pixel and Standard Event Code
summary: "A short screen-share on wiring up Meta conversion tracking: install the pixel's base code once at the funnel level, then attach a separate standard-event snippet to the confirmation page so a booked call or submitted application reports back to Meta as a conversion."
module_dir: "07 - Ads Funnels Copywriting Agency [BUSINESS MODEL]"
prev: "[[222 - Launching Ads]]"
next: "[[224 - BONUS 3 things you need to make ads run on easy mode by Evan Seech]]"
concepts: ["[[ChatGPT]]", "[[GoHighLevel]]"]
tags: [ai-assisted-agency, client-ascension, meta-pixel, standard-events, conversion-tracking, funnel-setup]
---

# 223 - How to Set Up Pixel and Standard Event Code

## TL;DR

A short screen-share on wiring up Meta conversion tracking: install the pixel's base code once at the funnel level, then attach a separate standard-event snippet to the confirmation page so a booked call or submitted application reports back to Meta as a conversion. Skip the video and use this if you've done pixel setup before.

## What This Lesson Teaches

After this lesson you can find or create a Meta Pixel in Events Manager, install its base code across an entire funnel in one place instead of per page, and attach the correct standard event code to the right confirmation page so completed actions get counted as conversions.

## The Play

1. In Meta Business Manager, open Events Manager (or find it under All Tools) and confirm you're in the right ad account.
2. Go to Data Sources and select the pixel in use. No pixel yet? Click Connect Data, choose Web, and follow the setup wizard to create a new dataset/pixel.
3. With an existing pixel, go to Add Events > New Integration > Meta Pixel, choose manual setup ("add code to your website"), and copy the code.
4. Turn on Advanced Matching before copying (the instructor's habit — he notes Meta oddly has no "Country" field in that matching list).
5. In the funnel builder (e.g. GoHighLevel), open the funnel's own Settings and paste the pixel code into the head code at the full-funnel level, not per page, then update/save.
6. Separately grab the standard event code, which fires the specific conversion — e.g. "Schedule" for booked calls, or "Lead," "CompleteRegistration," "Submit Application." Find these on Meta's site or ask ChatGPT for the code, specifying "simplified" — an unqualified request returns a much longer script than needed.
7. Paste the `fbq('track', '<Event>')` snippet only on the actual post-conversion confirmation page (after a form submit or call booking) — never on the full site or the initial landing page. Where a funnel has separate qualified/unqualified outcome pages, it goes on the qualified page only.

## Tools & Stack

- **Meta Events Manager** — where pixels are created, selected, and where both the base code and standard event code are generated.
- **GoHighLevel** — funnel builder referenced for pasting the pixel code once at the funnel-settings level.
- **ClickFunnels 2.0** — called out specifically: the pixel/event code goes in the **footer**, not the header (the header doesn't fire there).
- **ChatGPT** — used to fetch a simplified standard-event snippet instead of Meta's longer default one.

## Scripts / Templates / Prompts

Base pattern for the conversion snippet:

```text
fbq('track', '<StandardEvent>');
```

Standard events named in the lesson: `Schedule`, `Lead`, `CompleteRegistration`, `Submit Application`.

Suggested prompt: "give me the standard event code for Meta for [event], and give me the simplified version" — asking without "simplified" returns a long, more complex script.

_(Transcribed from spoken instruction, not shown on screen — verify exact event names and code against Meta's own documentation before reusing.)_

## Pitfalls

- **Standard event code on the wrong page** — placing it on the main site or the initial landing page instead of the post-action confirmation page reports false or premature conversions.
- **Using the header on ClickFunnels 2.0** — that slot doesn't fire there; the code must go in the footer instead.
- **Asking ChatGPT for the event code without saying "simplified"** — the default reply is a long, unnecessarily complex script.
- **Placing standard event code on an unqualified confirmation page** — the instructor's example fires it only from the qualified outcome page, since that's the one confirming a genuine scheduled call.

## Related Lessons

- [[222 - Launching Ads]] — the lesson just before this one in sequence
- [[224 - BONUS 3 things you need to make ads run on easy mode by Evan Seech]] — the lesson just after this one in sequence

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158354618/posts/2190209839._
