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
  lesson_number: 142
  module: "Client Acquisition"
  position_in_module: 80
  title: "13 - Tracking Your Cold Call Metrics"
  duration: "5:55"
  duration_seconds: 355
  video_host: wistia
  media_id: "3lwsuznou9"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2159184247/posts/2191624728"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[141 - 12 - How To Practice Everything After Your Cold Call Intro & Hook]]"
  - "[[143 - 14 - How To Make Improvements Cold Calling]]"
display_name: 13 - Tracking Your Cold Call Metrics
summary: "A five-minute screen-share on operating the Cold Call Activity Tracker spreadsheet: spinning up a new month's tab, logging daily numbers without breaking the built-in formulas, and rolling month-to-date figures forward."
module_dir: 04 - Client Acquisition
prev: "[[141 - 12 - How To Practice Everything After Your Cold Call Intro & Hook]]"
next: "[[143 - 14 - How To Make Improvements Cold Calling]]"
concepts: ["[[Cold Calling]]", "[[Google Sheets]]"]
tags: [ai-assisted-agency, client-ascension, cold-calling, sales-tracking, google-sheets]
---

# 142 - 13 - Tracking Your Cold Call Metrics

## TL;DR

A five-minute screen-share on operating the Cold Call Activity Tracker spreadsheet: spinning up a new month's tab, logging daily numbers without breaking the built-in formulas, and rolling month-to-date figures forward. Purely mechanical — skip the video if you're already comfortable with Google Sheets and just need the steps below.

## What This Lesson Teaches

After this lesson you can run the tracker end to end for any month: create a correctly dated tab, enter daily dial/connect/combo counts the right way, and carry month-to-date and trend numbers into a fresh tab without corrupting the sheet's formulas.

## The Play

1. Rename the template's month tab to your start month (double-click or right-click it), or grab its bottom-right corner and drag to auto-fill the next month's dates.
2. Enter each day's raw numbers (dials, connects, combos, etc.) directly into that row — summary cells recalculate automatically; never type over them.
3. Leave a day's cells blank, not zero, for weekends or any day you didn't call — the sheet treats blank and zero differently.
4. Use Fill Color to shade weekend/off days light red so the month is scannable at a glance.
5. Build the "month to date" reference by typing `=`, clicking the source month's tab, and selecting the cell (e.g. `=May22!B4`), then drag it across the row.
6. Re-apply percentage formatting to any cell that reverted to a plain number after the drag — formatting doesn't always survive a fill.
7. To start a new month: duplicate a month tab, delete only the raw-number cells (leave the green formula cells alone), point the month-to-date and "last month" formulas at the new source cells, and drag the date-fill handle down to populate dates.

## Tools & Stack

- **Google Sheets** — host for the Cold Call Activity Tracker; every step in this lesson is a Sheets UI action (tab duplication, fill handle, Fill Color, cross-tab cell references).

## Pitfalls

- **Zero instead of blank** — entering 0 for an off day skews the averages; blank is the tracker's correct convention for non-call days.
- **Deleting formula cells while resetting a new month** — the green cells hold running formulas; clear only the raw-number cells or the sheet breaks.
- **Formatting silently resets on drag** — a percentage cell can revert to plain-number format after a fill-drag, so re-check formatting before trusting what's displayed.

## Related Lessons

- [[141 - 12 - How To Practice Everything After Your Cold Call Intro & Hook]] — the practice lesson immediately before this one
- [[143 - 14 - How To Make Improvements Cold Calling]] — uses the metrics this tracker produces to drive improvement

## Resources / Links

**Links**
- [Cold Call Activity Tracker](https://docs.google.com/spreadsheets/u/2/d/1tpe6D2A_QU18CKAdNl3wL3to9jIkr2VKvzvWOelRQOo/copy)
- [Get phone numbers from ListKit](https://www.listkit.io/)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2159184247/posts/2191624728._
