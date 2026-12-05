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
  lesson_number: 457
  module: "AI Development & Workflows"
  position_in_module: 31
  title: "9 - Booking Automation Example"
  duration: "11:26"
  duration_seconds: 686
  video_host: "wistia"
  media_id: "nbgkjxils2"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843104/posts/2192469550"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[456 - 8 - Webhooks & Flow Control]]"
  - "[[458 - 10 - Data Processing & Google Sheet Setup]]"
display_name: 9 - Booking Automation Example
summary: "A live, node-by-node build of one n8n automation: a Cal.com/Calendly booking triggers a formatted welcome email, logs the prospect into a ClickUp CRM list with custom fields, and pings the builder on Slack."
module_dir: 13 - AI Development & Workflows
prev: "[[456 - 8 - Webhooks & Flow Control]]"
next: "[[458 - 10 - Data Processing & Google Sheet Setup]]"
concepts: ["[[Claude]]", "[[Claude Code]]", "[[Google Sheets]]", "[[Slack]]", "[[Zoom]]"]
tags: [ai-assisted-agency, client-ascension, n8n, automation, crm, booking-workflow]
---

# 457 - 9 - Booking Automation Example

## TL;DR

A live, node-by-node build of one n8n automation: a Cal.com/Calendly booking triggers a formatted welcome email, logs the prospect into a ClickUp CRM list with custom fields, and pings the builder on Slack. It recombines techniques from earlier automation lessons rather than teaching new concepts — skip it if you've already shipped a webhook-triggered n8n flow and just need the node order.

## What This Lesson Teaches

After this lesson you can assemble a booking-to-CRM pipeline in n8n: capture a calendar-booking event, reformat its data, send a branded confirmation email, write a structured lead record into ClickUp with JSON-encoded custom fields, and fire a Slack alert summarizing the new lead — all from one trigger.

## The Play

1. Trigger on a Cal.com "booking created" event (or Calendly "event created" if that's your calendar). The demo swaps in a mock data node in place of the real trigger.
2. Set node extracts only the needed fields — booking ID, event type, customer name, customer email — dropping the rest of the raw payload.
3. Reformat the raw datetime into the customer's local date, time, and day of week, using the timezone value in the booking payload.
4. Build the HTML welcome email (drafted with Claude): confirms the scheduled call and includes meeting details and a join link.
5. Send that email to the extracted customer address.
6. Pull the target ClickUp list's existing custom fields — seven in the demo list: client email, phone, revenue range, source, meeting day, company name, urgency.
7. Aggregate node folds those seven field items into one list item, so the next node sees a single record instead of re-running seven times.
8. Format the CRM payload: lead name, task description, status ("to do"), priority, meeting timestamp.
9. A Code node (written with Claude Code) assembles the final ClickUp task payload and converts the custom-fields object into the JSON string ClickUp's n8n node requires.
10. Create the ClickUp task in the target space/list, populated with name, description, custom-fields JSON, and due date.
11. Send a Slack DM summarizing the new lead — name, date added, company, meeting date, revenue range, urgency — pulled from the same record.

## Tools & Stack

- **n8n** — runs the whole pipeline (the captions render its name as "NADN"/"NADM"; it's n8n).
- **Cal.com / Calendly** — booking-event trigger; swap in whichever one is your live calendar.
- **ClickUp** — destination CRM: a list plus custom fields the lead record is written into.
- **Claude** — drafted the HTML welcome-email template.
- **Claude Code** — wrote the JavaScript Code node that assembles and serializes the ClickUp payload.
- **Slack** — delivers the final new-lead notification.
- **Zoom** — call link embedded in the welcome email (referenced, not built as its own node).

## Scripts / Templates / Prompts

No copy is read verbatim — both outputs are assembled live, not pasted in. The welcome email opens with a greeting, confirms the scheduled call and its length, lists meeting details, and closes with a join-meeting link to the Zoom room. The Slack alert opens with a "new lead/prospect added to CRM" line, then lists name, date, company, meeting date, revenue range, and urgency pulled from the ClickUp record. Rebuild the node sequence above rather than expecting an exact string to copy.

## Numbers & Benchmarks

- **7** — custom fields on the demo ClickUp list (client email, phone, revenue range, source, meeting day, company name, urgency).
- **30 minutes** — length of the call referenced in the welcome-email copy.
- **Revenue range, index 2** — a select field with options indexed 0/1/2; the demo lead used index 2. Captions don't give a clean label for that option — confirm your own list's option text before reuse.
- **Urgency, index 2 = "high"** — same indexed-select pattern; the demo lead's urgency resolved to option 2.

## Pitfalls

- **Skipping the Aggregate node** — without it, n8n reruns the downstream formatting node once per custom-field item (seven times) instead of once per lead.
- **Sending ClickUp custom fields as a plain object** — the ClickUp node expects a JSON string, not a JS object; the Code node exists specifically for that conversion.
- **Leaving the mock Cal.com node in production** — it's a demo stand-in only; a real build needs it swapped for an actual Cal.com or Calendly trigger first.
- **Reading select-field values as plain text** — ClickUp dropdowns return numeric option indexes, not labels, so you must map the index back to the field's option list.

## Related Lessons

- [[456 - 8 - Webhooks & Flow Control]] — the lesson just before this one in sequence.
- [[458 - 10 - Data Processing & Google Sheet Setup]] — the lesson just after this one in sequence.

## Resources / Links

**Links**
- [https://drive.google.com/drive/folders/1gjP9a7GeIg0FtlItF1mvqOiXnpa072QR?usp=sharing](https://drive.google.com/drive/folders/1gjP9a7GeIg0FtlItF1mvqOiXnpa072QR?usp=sharing)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843104/posts/2192469550._
