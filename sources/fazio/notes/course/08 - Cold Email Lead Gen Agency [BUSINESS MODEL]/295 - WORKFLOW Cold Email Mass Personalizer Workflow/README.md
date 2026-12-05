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
  lesson_number: 295
  module: "Cold Email Lead Gen Agency [BUSINESS MODEL]"
  position_in_module: 30
  title: "WORKFLOW: Cold Email Mass Personalizer Workflow"
  duration: "4:14"
  duration_seconds: 254
  video_host: "wistia"
  media_id: "j7rpk57dz0"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158376210/posts/2189335272"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[294 - WORKFLOW Automated Prospecting GHL CRM]]"
  - "[[296 - WORKFLOW Cold Email Scriptwriter]]"
display_name: "WORKFLOW: Cold Email Mass Personalizer Workflow"
summary: "Lucas walks through an automation that takes a cold email body you've already written and generates a researched, personalized opening line for every prospect on a lead list, then hands off a ready-to-import CSV."
module_dir: "08 - Cold Email Lead Gen Agency [BUSINESS MODEL]"
prev: "[[294 - WORKFLOW Automated Prospecting GHL CRM]]"
next: "[[296 - WORKFLOW Cold Email Scriptwriter]]"
concepts: ["[[Cold Email]]", "[[GoHighLevel]]", "[[Google Sheets]]", "[[OpenRouter]]", "[[Perplexity]]", "[[Slack]]", "[[Smartlead]]"]
tags: [ai-assisted-agency, client-ascension, cold-email, automation-workflow, lead-personalization, n8n]
---

# 295 - WORKFLOW Cold Email Mass Personalizer Workflow

## TL;DR

Lucas walks through an automation that takes a cold email body you've already written and generates a researched, personalized opening line for every prospect on a lead list, then hands off a ready-to-import CSV. It's a companion to the full scriptwriter workflow, not a replacement — use this one only when the email body itself is already finished and you just need per-lead icebreakers.

## What This Lesson Teaches

After this lesson, the viewer can run a workflow that ingests a lead list CSV and a fixed cold email body, researches each prospect, writes a tailored first line for each, and outputs a spreadsheet formatted for direct upload into a sending platform — without touching the rest of the email copy.

## The Play

1. Set up the required accounts/integrations: Google Sheets, OpenRouter, Perplexity (research), and Slack (completion alert).
2. Submit the campaign request form: sender name, sender title, the existing cold email script body, and the lead list CSV upload.
3. The workflow processes and normalizes the CSV into structured lead data.
4. It creates a new blank Google Sheet, named for the campaign and the date.
5. A prospect research agent (guided by its own system prompt on what to look for) researches each lead individually and produces a report.
6. That report, plus the prospect's name, company, and the cold email body, is passed to an icebreaker-writing agent, which drafts an opening line built to flow into the existing email body.
7. The workflow formats the final row per prospect: name, email, company, icebreaker, the original email body, and the two merged into the complete personalized email.
8. A loop node repeats steps 5–7 for every prospect in the uploaded list.
9. On completion, Slack notifies you with a link to the finished Google Sheet.
10. Export the sheet as a CSV (File > Download > CSV).
11. Upload that CSV to your sending platform and map the icebreaker column as a custom field; the email template references that custom field alongside the lead's name to assemble the final send.

## Tools & Stack

- **Google Sheets** — destination for per-lead research output and the final formatted, personalized emails.
- **OpenRouter** — LLM routing for the research and icebreaker-writing agents, consistent with the other workflows in this module.
- **Perplexity** — performs the prospect research step.
- **Slack** — pings when the batch run finishes, with a link to the output sheet.
- **Smartlead** — the sending platform the finished CSV is uploaded to, with the icebreaker mapped in as a custom merge field.

## Scripts / Templates / Prompts

The research and icebreaker system prompts are shown on screen in the workflow builder but aren't read aloud, so their exact wording isn't available from the transcript. The one concrete output shown is the icebreaker the workflow generated for Lucas's own test lead — an example of the finished asset, not a template to reuse:

> "Just got your latest episode on the Sauce Podcast... seriously gold."

_(Captured from host captions — wording may not be exact; treat as illustrative of tone/length, not a script to copy.)_

## Pitfalls

- **Wrong tool for the job** — this workflow only personalizes the opening line of an email you've already finalized. If you don't have a working cold email script yet, use the Cold Email Scriptwriter workflow ([[296 - WORKFLOW Cold Email Scriptwriter]]) first, not this one.
- **Broken merge mapping** — the personalization only works end to end if the icebreaker column is mapped as a distinct custom field in Smartlead and the email template is built to insert it alongside the lead name; skipping that mapping step produces generic, unpersonalized sends despite the extra research work.
- **Placeholder lead for testing** — Lucas notes he put his own contact details as the first row of the lead list purely so the workflow had a valid record to run against; remember to strip test rows like that before a real campaign send.

## Related Lessons

- [[294 - WORKFLOW Automated Prospecting GHL CRM]] — the prospecting step that produces the lead lists this workflow consumes.
- [[296 - WORKFLOW Cold Email Scriptwriter]] — the companion workflow that writes the full email script from scratch, referenced directly in this lesson as the alternative when no script exists yet.

## Resources / Links

**Links**
- [https://drive.google.com/file/d/12JyVPJUDHntAm60tFj2_qyW8phBdUKzc/view?usp=drive_link](https://drive.google.com/file/d/12JyVPJUDHntAm60tFj2_qyW8phBdUKzc/view?usp=drive_link)
- [https://ai.clientascension.com](https://ai.clientascension.com)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158376210/posts/2189335272._
