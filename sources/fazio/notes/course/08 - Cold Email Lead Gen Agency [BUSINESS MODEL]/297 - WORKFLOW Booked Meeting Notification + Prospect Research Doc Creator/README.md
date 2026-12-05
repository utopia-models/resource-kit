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
  lesson_number: 297
  module: "Cold Email Lead Gen Agency [BUSINESS MODEL]"
  position_in_module: 32
  title: "WORKFLOW: Booked Meeting Notification + Prospect Research Doc Creator"
  duration: "7:52"
  duration_seconds: 472
  video_host: wistia
  media_id: "4zq4ee2hoz"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158376210/posts/2189335142"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[296 - WORKFLOW Cold Email Scriptwriter]]"
  - "[[298 - WORKFLOW Daily Campaign Reports, Health Metrics & Bounce Rate Alerts]]"
display_name: "WORKFLOW: Booked Meeting Notification + Prospect Research Doc Creator"
summary: "Lucas walks through an n8n workflow that fires whenever a prospect books a call on Calendly: it updates the lead in GoHighLevel, pulls an enriched profile via Explorium, hands that profile to an AI agent to draft a meeting-prep brief, then delivers it as an emailed HTML doc, a saved Google Doc, and a Slack alert."
module_dir: "08 - Cold Email Lead Gen Agency [BUSINESS MODEL]"
prev: "[[296 - WORKFLOW Cold Email Scriptwriter]]"
next: "[[298 - WORKFLOW Daily Campaign Reports, Health Metrics & Bounce Rate Alerts]]"
concepts: ["[[Calendly]]", "[[Cold Email]]", "[[Gmail]]", "[[GoHighLevel]]", "[[Google Docs]]", "[[Google Drive]]", "[[OpenRouter]]", "[[Perplexity]]", "[[Slack]]"]
tags: [ai-assisted-agency, client-ascension, model-cold-email-leadgen, n8n-workflow, calendly-integration, prospect-enrichment]
---

# 297 - WORKFLOW Booked Meeting Notification + Prospect Research Doc Creator

## TL;DR

Lucas walks through an n8n workflow that fires whenever a prospect books a call on Calendly: it updates the lead in GoHighLevel, pulls an enriched profile via Explorium, hands that profile to an AI agent to draft a meeting-prep brief, then delivers it as an emailed HTML doc, a saved Google Doc, and a Slack alert. Most of the runtime is credential setup, not workflow logic — worth watching in full if you haven't wired up Explorium or Calendly's OAuth app before.

## What This Lesson Teaches

After this lesson you can stand up an automation that turns every booked sales call into a ready-made research packet for whoever is taking the meeting — CRM updated, prospect background pulled from public data, and a written briefing delivered automatically, with no manual lookup before the call.

## The Play

1. Create a Google Drive folder named "Prospect Research" to hold generated docs.
2. Sign up for Explorium; in the n8n node, create a header-auth credential named exactly "Authorization" (capital A) and paste in the API key.
3. Set up Calendly's OAuth2 credential: Integrations & Apps → API and Webhooks → OAuth, register a developer app at developer.calendly.com, copy n8n's OAuth redirect URL into the app, then copy the app's client ID and secret back into n8n and connect.
4. Connect GoHighLevel (per the earlier GHL-to-n8n lesson), OpenRouter (AI agent), Perplexity (API key), Google Docs/Drive OAuth2, Gmail, and Slack.
5. On trigger (new Calendly booking), search GoHighLevel for the prospect: update status to "meeting booked" if found, else create a new contact and opportunity.
6. Query Explorium to match the prospect by email, extract the matched ID, then enrich it for extra emails, LinkedIn, work history, and company.
7. Merge the enriched fields into one bio object (name, city, country, position, company, prior experience as JSON, LinkedIn URL, education).
8. Pass the bio to an AI agent framed as a meeting-prep specialist that synthesizes the LinkedIn data into insights, calling Perplexity for extra research before writing.
9. Render the agent's output as HTML and email it, to the client or yourself, with the prospect's name and booking date.
10. Generate a matching Google Doc and move it into the Prospect Research folder.
11. Post a Slack message with call date, call title, prospect name, company, email, and a link to the doc.
12. Set the workflow to active so it runs on every new booking.

## Tools & Stack

- **n8n** — hosts and runs the workflow end to end.
- **Calendly** — trigger source; fires the workflow on a new booked meeting.
- **GoHighLevel** — CRM; lead lookup, contact/opportunity creation, status updates.
- **Explorium** — prospect data enrichment by email match (LinkedIn, employer, work history).
- **OpenRouter** — LLM access for the AI agent that drafts the briefing.
- **Perplexity** — supplementary web research the agent calls during drafting.
- **Google Docs / Drive** — generates and stores the formatted research doc.
- **Gmail** — delivers the HTML briefing email.
- **Slack** — posts the booked-call notification.

## Scripts / Templates / Prompts

The AI agent's system framing casts it as an assistant "specializing in generating meeting preparation documents for business professionals," told to take the enriched LinkedIn-derived JSON and turn it into a synthesized briefing rather than a raw data dump. The transcript only gives fragments of the full instruction, not the complete prompt text — check the n8n canvas via the linked Google Drive file below for the exact wording before reusing it.

_(Transcript source is host captions of spoken narration describing the prompt on screen — verify exact wording against the source video.)_

## Pitfalls

- **Calendly's OAuth setup is more involved than it looks** — it requires registering a developer app and manually pairing redirect URL, client ID, and client secret rather than a one-click connect, and skipping a step breaks the credential silently.
- **The Explorium credential name must be exact** — "Authorization" with a capital A — or the enrichment calls fail.
- **Forgetting to set the workflow to active** means no booking ever triggers it, even though setup otherwise looks complete.

## Related Lessons

- [[296 - WORKFLOW Cold Email Scriptwriter]] — the lesson just before this one in sequence
- [[298 - WORKFLOW Daily Campaign Reports, Health Metrics & Bounce Rate Alerts]] — the lesson just after this one in sequence

## Resources / Links

**Links**
- [https://drive.google.com/file/d/1m6O65o0dh9Cm1Zk2mzQDtCU6aEZzWii7/view?usp=drive_link](https://drive.google.com/file/d/1m6O65o0dh9Cm1Zk2mzQDtCU6aEZzWii7/view?usp=drive_link)
- [https://ai.clientascension.com](https://ai.clientascension.com)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158376210/posts/2189335142._
