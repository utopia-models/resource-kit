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
  lesson_number: 298
  module: "Cold Email Lead Gen Agency [BUSINESS MODEL]"
  position_in_module: 33
  title: "WORKFLOW: Daily Campaign Reports, Health Metrics & Bounce Rate Alerts"
  duration: "4:36"
  duration_seconds: 276
  video_host: "wistia"
  media_id: "nwpppuds3w"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158376210/posts/2189335277"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[297 - WORKFLOW Booked Meeting Notification + Prospect Research Doc Creator]]"
  - "[[299 - 1 - The Automation Agency Model In A Nutshell]]"
display_name: "WORKFLOW: Daily Campaign Reports, Health Metrics & Bounce Rate Alerts"
summary: Lucas walks through a workflow that pulls SmartLead campaign and domain data on a daily schedule, logs it to Google Sheets, posts a Slack summary, and fires a critical Slack alert whenever bounce rate crosses 10%.
module_dir: "08 - Cold Email Lead Gen Agency [BUSINESS MODEL]"
prev: "[[297 - WORKFLOW Booked Meeting Notification + Prospect Research Doc Creator]]"
next: "[[299 - 1 - The Automation Agency Model In A Nutshell]]"
concepts: ["[[Cold Email]]", "[[Google Sheets]]", "[[Slack]]", "[[Smartlead]]"]
tags: [ai-assisted-agency, client-ascension, cold-email, deliverability, automation, reporting]
---

# 298 - WORKFLOW Daily Campaign Reports, Health Metrics & Bounce Rate Alerts

## TL;DR

Lucas walks through a workflow that pulls SmartLead campaign and domain data on a daily
schedule, logs it to Google Sheets, posts a Slack summary, and fires a critical Slack alert
whenever bounce rate crosses 10%. Short, mostly a screen-share of an already-built workflow
rather than a build-along.

## What This Lesson Teaches

After watching, you can stand up a reporting layer that removes the need to log into SmartLead
to check on client campaigns: a running Google Sheet history of both domain health and campaign
performance, a daily Slack digest, and an automatic warning the moment deliverability starts to
slip — at both the domain and the campaign level.

## The Play

1. Connect Google Sheets and Slack to the workflow — its two output destinations.
2. Grab a SmartLead API key: account icon → Settings → Copy Key.
3. Paste that key into every HTTP Request node (marked with a globe icon) in the workflow.
4. Domain branch: a split-out node pulls lifetime per-domain stats (sent, replied, bounced,
   unsubscribed, etc.) and writes them to a Google Sheet.
5. Campaign branch: the same category of stats, rolled up per campaign instead of per domain,
   written to its own Google Sheet.
6. A 24-hour trigger runs both branches daily and posts a Slack message per campaign: date,
   campaign name, sent, opened, replied, bounced.
7. A domain-health check tallies bounces per domain and logs full metrics to a Google Sheet.
8. If total bounce rate across domains passes 10%, the workflow sends a "critical bounce rate"
   Slack alert with the metrics behind it and recommended immediate actions.
9. The same threshold check and alert fire again at the campaign level, so one bad campaign
   surfaces even when the domain-wide average still looks fine.

## Tools & Stack

- **SmartLead** — cold email platform; its API is the source for both the domain-level and
  campaign-level metrics this workflow logs.
- **Google Sheets** — destination for the daily domain-health log and the daily campaign-report
  log (two separate sheets).
- **Slack** — receives the daily per-campaign digest and the critical bounce-rate alerts; Lucas
  suggests posting it into a client-facing channel for transparent reporting.
- The workflow builder itself is never named on screen — only referred to by node type (split-out
  node, HTTP Request nodes, a 24-hour trigger).

## Numbers & Benchmarks

- **10% bounce rate** — threshold that fires the critical alert, checked independently for
  domains and for campaigns.
- **24 hours** — the trigger interval for the whole report-and-check cycle.
- **~9–10 domains, 2 campaigns** ("hero section" and "welcome flow") — the size of Lucas's demo
  account, shown for illustration, not a target.
- **293 items** — rows returned by the domain split-out node in the demo, i.e. the accumulated
  history since that campaign launched, not a fixed count.
- **4:36** — lesson runtime.

## Pitfalls

- **A zero in the "opened" field isn't a bug** — Lucas isn't tracking opens on the demo account,
  so it reports zero; don't read that as a broken metric on your own setup.
- **Bounce alerts assume a fast response** — the alert text itself calls for pausing sends on the
  affected domain, checking blacklist status, and verifying authentication records; sitting on it
  costs domain reputation.
- **Domain-wide averages can hide one bad campaign** — that's the reason the threshold is checked
  at both domain and campaign level instead of domain only.

## Related Lessons

- [[297 - WORKFLOW Booked Meeting Notification + Prospect Research Doc Creator]] — the workflow
  immediately preceding this one in the same automation sequence.
- [[299 - 1 - The Automation Agency Model In A Nutshell]] — next lesson, zooms out to the business
  model this workflow supports.

## Resources / Links

**Links**
- [https://drive.google.com/file/d/168quIIeTvAJ6kqpgoCo0V3h5iAgjIWtU/view?usp=drive_link](https://drive.google.com/file/d/168quIIeTvAJ6kqpgoCo0V3h5iAgjIWtU/view?usp=drive_link)
- [https://ai.clientascension.com](https://ai.clientascension.com)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158376210/posts/2189335277._
