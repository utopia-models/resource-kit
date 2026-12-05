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
  lesson_number: 107
  module: "Client Acquisition"
  position_in_module: 45
  title: "Setting Up A Campaign From Scratch (Scripts + Leads)"
  duration: "15:53"
  duration_seconds: 953
  video_host: "wistia"
  media_id: "9ye5j1o13x"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2160266579/posts/2194599608"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[106 - Claude Skills For Cold Email]]"
  - "[[108 - Inbox Management & Booking Sales Calls from Cold Email]]"
display_name: Setting Up A Campaign From Scratch (Scripts + Leads)
summary: "A live, start-to-finish cold email campaign build in SmartLead: a filtered ListKit list, a four-variant three-step sequence, LLM spin syntax to dodge duplicate-content detection, and the sending-account and volume settings that decide whether it actually delivers."
module_dir: 04 - Client Acquisition
prev: "[[106 - Claude Skills For Cold Email]]"
next: "[[108 - Inbox Management & Booking Sales Calls from Cold Email]]"
concepts: ["[[Cold Email]]", "[[Inbox Management]]", "[[ListKit]]", "[[Smartlead]]"]
tags: [ai-assisted-agency, client-ascension, cold-email, listkit, smartlead, campaign-launch]
---

# 107 - Setting Up A Campaign From Scratch (Scripts + Leads)

## TL;DR

A live, start-to-finish cold email campaign build in SmartLead: a filtered ListKit list, a four-variant three-step sequence, LLM spin syntax to dodge duplicate-content detection, and the sending-account and volume settings that decide whether it actually delivers. Watch for the full build; rely on this note for the settings and thresholds.

## What This Lesson Teaches

After this lesson you can take a campaign from a blank SmartLead screen to "live" in the ~13 minutes shown on camera: pull a filtered ListKit list, write and spin-tax a 3-step sequence, upload it with mapped fields, and set sending accounts, daily volume, and tracking so the campaign isn't throttled or flagged.

## The Play

1. Click "Create Campaign" in SmartLead and name it (his example: "Agencies 2-2-26").
2. In ListKit, filter by industry ("marketing and advertising"), a niche keyword ("social media marketing"), target countries (US, UK, Canada), and job titles (CEO, owner, founder, CMO). The filter returned 7,600 matches; he pulls 1,000 and exports.
3. While the list verifies, go to Sequences and write email 1 as four separate hook/subject-line variations pitching the same offer and proof point.
4. Add a step-2 follow-up 4 days later, reusing the strongest hook plus one B-variant.
5. Add a step-3 follow-up 3 days later, reusing the proof line again.
6. Run every variation through an LLM with a "light spin tax" prompt so no two sent emails read identically to Gmail/Outlook.
7. Once ListKit finishes verifying, download the CSV and upload it into the campaign, mapping fields (company name, business email, first name, last name) to SmartLead's fields.
8. Attach the campaign to the client dashboard — this is what lets you later dump fresh leads on top of a proven campaign instead of rebuilding it.
9. Select sending accounts (explicitly checking none belong to a client's own inbox) and set the sending time zone.
10. Raise "max new leads reached out to per day" off SmartLead's default, and turn off open- and link-click tracking.
11. Set the new-lead vs. follow-up send ratio and save.
12. Preview the merge-field replacements, then click "Schedule campaign" to go live.

## Tools & Stack

- **ListKit** — his preferred lead database; filtered by industry, keyword, country, and title to build the export.
- **SmartLead** — the sending platform hosting the campaign, sequence builder, and delivery settings.
- **An LLM (he references Claude)** — used only to apply spin syntax to each written email variation.

## Scripts / Templates / Prompts

Spin-tax prompt, repeated for each variation: `Please add light spin tax here.` / `Please spin text this.`

Reusable lines from the sequence itself:

> "If we can get you in touch with fifteen to twenty businesses that need social media content all from cold email, would that be worth learning more about?"

> "We helped our SMMA client generate sixty three leads from a single social media campaign."

> "Mind if I share the video here?" — recurring closer across nearly every variation and follow-up.

_(Captured from host captions of spoken delivery — verify exact wording against the video before reusing.)_

## Numbers & Benchmarks

- **7,600** — total ListKit matches for social-media marketing agencies (US/UK/Canada, CEO/owner/founder/CMO titles) before he narrowed to this campaign's list.
- **1,000** — leads actually pulled and exported for this specific campaign.
- **4** — email-1 hook variations written before spin-tax.
- **Day 4 / Day 7** — follow-up 2 sent 4 days after email 1; follow-up 3 sent 3 days after follow-up 2.
- **100 (default) → far higher** — SmartLead's default daily new-lead cap; he raises it toward 10,000–1,000,000 since the default throttles sending to ~100 emails/day.
- **70% new / 30% follow-ups** — his standing send-ratio setting.
- **75 unique positive replies from ~20,000 contacted** — a separate, already-running web-design campaign he cites as proof that a proven sequence keeps converting once new leads are layered on top.
- **~13 minutes** — elapsed build time he cites reaching the sending-accounts step (excluding ListKit's wait time).

## Pitfalls

- **Leaving the daily-send cap at SmartLead's default (100)** — throttles the whole campaign.
- **Leaving open- and link-click tracking on** — flagged as a deliverability risk, not just noise.
- **Selecting a client's own inbox as a sending account** — an easy mistake managing "a few hundred" campaigns at once; he checks explicitly before scheduling.
- **Skipping spin syntax** — identical repeated copy reads as spam to inbox providers.

## Related Lessons

- [[106 - Claude Skills For Cold Email]] — the lesson just before this one in sequence.
- [[108 - Inbox Management & Booking Sales Calls from Cold Email]] — the lesson just after this one, covering what happens once replies start coming in.
- [[105 - EXAMPLES of Winning Cold Email Scripts]] — the script patterns this lesson applies live.

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2160266579/posts/2194599608._
