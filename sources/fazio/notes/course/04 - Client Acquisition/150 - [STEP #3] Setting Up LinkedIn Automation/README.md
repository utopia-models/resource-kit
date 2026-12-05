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
  lesson_number: 150
  module: "Client Acquisition"
  position_in_module: 88
  title: "[STEP #3] Setting Up LinkedIn Automation"
  duration: "9:24"
  duration_seconds: 564
  video_host: "wistia"
  media_id: "rkypf0v7at"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158623512/posts/2191624854"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[149 - [STEP #2] Building a leads list in Sales Nav in 5 minutes]]"
  - "[[151 - [STEP #4] How to Write a Good LinkedIn Automation Campaign]]"
display_name: "[STEP #3] Setting Up LinkedIn Automation"
summary: "A fast screen-share walkthrough of configuring Expandi.io to run LinkedIn outreach: create the account, connect LinkedIn, import a Sales Navigator search, and stand up both a desktop and a mobile connector campaign."
module_dir: 04 - Client Acquisition
prev: "[[149 - [STEP #2] Building a leads list in Sales Nav in 5 minutes]]"
next: "[[151 - [STEP #4] How to Write a Good LinkedIn Automation Campaign]]"
concepts: ["[[LinkedIn Sales Navigator]]"]
tags: [ai-assisted-agency, client-ascension, linkedin-automation, expandi, sales-navigator]
---

# 150 - [STEP #3] Setting Up LinkedIn Automation

## TL;DR

A fast screen-share walkthrough of configuring Expandi.io to run LinkedIn outreach: create the account, connect LinkedIn, import a Sales Navigator search, and stand up both a desktop and a mobile connector campaign. It's a click-by-click setup lesson, not a strategy lesson — copywriting for the actual outreach messages is deferred to the next video.

## What This Lesson Teaches

After this lesson the viewer can go from a blank Expandi.io account to a live, contact-loaded LinkedIn connector campaign (desktop and mobile) without external help, using a previously-built Sales Navigator search as the lead source.

## The Play

1. Sign up at expandi.io with name/email/password, select "I was expanding for my company," submit.
2. Verify via the confirmation email (check spam if needed), then sign in.
3. Connect LinkedIn: email + password, country, skip custom proxy, company info, monthly plan, payment.
4. If Expandi flags a conflict, go to LinkedIn → Settings → Data Privacy → Permitted Services and disconnect other LinkedIn automation tools (non-automation integrations can stay).
5. In profile settings, if this LinkedIn account has never run automation before, turn on Account Warm-Up.
6. After two weeks, turn warm-up off and set Limit Ranges to Expandi's suggested defaults.
7. Set Active Time Settings: pick the correct timezone (Expandi defaults to Europe) and click Apply.
8. Under Search → Add New Search → Sales Navigator Search: name it, paste the Sales Nav URL from the prior lesson, click Search.
9. Create a Connector Campaign: name it (suggested: name it after the target audience), Next, "Create without template."
10. Write the connection note and follow-up messages (actual copy deferred to the next lesson).
11. In campaign Settings, leave the follow-up count at the default 30, set the other limit field to 50, turn it on.
12. Add leads: open the saved search, "add all filtered contacts to campaign."
13. Create a Mobile Connector Campaign the same way — no connection-note field, so reuse the desktop follow-up message. Set the two limit fields to 20 and 50, turn it on, add contacts the same way.

## Tools & Stack

- **Expandi.io** — LinkedIn automation platform for warm-up, connection limits, and both campaign types. Chosen, per the instructor, for longevity, feature velocity, and higher send volume than rivals.
- **LinkedIn Sales Navigator** — source of the saved search URL each campaign pulls contacts from.

## Scripts / Templates / Prompts

The instructor gives only a rough, illustrative shape for messaging — not the actual script (that's covered in the next lesson):

```text
Connection note: hi, [thing we have in common], would love to connect
Follow-up: could you use the service? do you know anybody who could use this service?
```

_(Transcribed from speech; presented explicitly as a placeholder example, not the real copy — see [[151 - [STEP #4] How to Write a Good LinkedIn Automation Campaign]] for the actual script.)_

## Numbers & Benchmarks

- **9:24** — actual runtime (the instructor calls it a "five minute" setup in the intro).
- **Two weeks** — how long to run Account Warm-Up on a LinkedIn account new to automation before turning it off.
- **30** — default follow-up message limit, left unchanged on the desktop connector campaign.
- **50** — the second limit field, set on both the desktop and mobile connector campaigns.
- **20** — the first limit field on the mobile connector campaign, lower than the desktop equivalent.
- **~1 hour** — estimate for how long setup should take if stuck, using Expandi's help docs or support.

## Pitfalls

- **Overthinking the setup** — called out twice; lean on Expandi's help docs or support instead of stalling.
- **Leaving old automation tools connected** — Expandi may block the connection until other LinkedIn automation integrations are removed under Data Privacy → Permitted Services.
- **Trusting the default timezone** — Active Time Settings defaults to Europe regardless of actual location; must be corrected manually.
- **Assuming the mobile campaign has a connection note** — it doesn't; only the desktop connector campaign does, so mobile relies on the follow-up message alone.

## Related Lessons

- [[149 - [STEP #2] Building a leads list in Sales Nav in 5 minutes]] — builds the Sales Navigator search URL this lesson imports into Expandi.
- [[151 - [STEP #4] How to Write a Good LinkedIn Automation Campaign]] — covers the actual connection-note and follow-up copy this lesson's campaigns need.

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158623512/posts/2191624854._
