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
  lesson_number: 293
  module: "Cold Email Lead Gen Agency [BUSINESS MODEL]"
  position_in_module: 28
  title: "WORKFLOW: AI Client Onboarding Automation"
  duration: "5:19"
  duration_seconds: 319
  video_host: "wistia"
  media_id: "7nacjft3zh"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158376210/posts/2189335438"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[292 - WORKFLOW Domain Health Analyzer & Alerting Tool]]"
  - "[[294 - WORKFLOW Automated Prospecting GHL CRM]]"
display_name: "WORKFLOW: AI Client Onboarding Automation"
summary: "An n8n build that turns one onboarding form submission into a fully set-up new client: a Drive folder, a GHL contact and task list, a dedicated Slack channel, and a welcome email — all triggered automatically."
module_dir: "08 - Cold Email Lead Gen Agency [BUSINESS MODEL]"
prev: "[[292 - WORKFLOW Domain Health Analyzer & Alerting Tool]]"
next: "[[294 - WORKFLOW Automated Prospecting GHL CRM]]"
concepts: ["[[Cold Email]]", "[[Gmail]]", "[[GoHighLevel]]", "[[Google Drive]]", "[[OpenRouter]]", "[[Slack]]"]
tags: [ai-assisted-agency, client-ascension, n8n-automation, client-onboarding, gohighlevel, workflow-automation]
---

# 293 - WORKFLOW AI Client Onboarding Automation

## TL;DR

An n8n build that turns one onboarding form submission into a fully set-up new client: a Drive folder, a GHL contact and task list, a dedicated Slack channel, and a welcome email — all triggered automatically. Watch the full video if rebuilding node-by-node; this note covers what it does and how to reuse the shape.

## What This Lesson Teaches

After this lesson you can assemble an automation that converts a short client-intake form into the onboarding checklist an agency normally does by hand — CRM contact, project folder, task breakdown, team notification channel, and client-facing welcome message — without touching each tool individually.

## The Play

1. Client (or the agency) submits a short onboarding form: name, email, company, website, plus either an uploaded PDF proposal/scope doc, or manually typed client info and a task list.
2. The workflow branches on whether a PDF was attached — if yes, it extracts info from the document; if no, it reads the typed fields directly.
3. It locates the client's folder inside the agency's master Google Drive clients folder, then captures that folder's ID for later steps.
4. It creates the client as a new contact inside Go High Level (GHL).
5. An AI agent converts the submitted proposal/task text into a discrete task list — the demo produced roughly two dozen items (payment schedule, Google account access request, website brief, product review, script outline, copy framework, wireframe, etc.). A near-identical agent runs on either branch.
6. The task list is split and fed through a loop node that creates each task individually inside GHL for per-client project tracking.
7. Output is aggregated into one item (to avoid spamming Slack), and a new Slack channel is created named after the client's company.
8. A welcome message is posted into that channel.
9. A welcome email goes out via Gmail to the client's address, pointing them to Slack, their Drive folder, and a call-booking link.

## Tools & Stack

- **n8n** — orchestrates the entire flow end to end.
- **Go High Level (GHL)** — CRM for the new contact and the internal task list/PM tracking.
- **Google Drive** — client folder lookup/creation; OAuth for self-hosted n8n, native Google login on n8n Cloud.
- **OpenRouter** — supplies the API key powering the AI agent nodes (task generation).
- **Slack** — auto-created client channel plus the welcome post.
- **Gmail** — sends the client-facing welcome email.

## Scripts / Templates / Prompts

- **Intake form**: four top-line fields (name, email, company, website) plus a choice — upload a PDF proposal, or type client info and a task list directly.
- **Task-generation agent**: takes whatever proposal/task text it's given and decomposes it into GHL-ready task items covering setup, deliverables, and access requests.
- **Slack welcome post**: short, upbeat, names the client, frames the channel as the shared home for updates and next steps, closing on an energetic line — the instructor's own wording is "Let's crush it."
- **Welcome email**: greets the client by name, confirms onboarding is live, lists what to expect next (Slack invite, Drive folder link, scheduling link), closing with the operator's name, agency, and title. Three placeholders must be swapped before use: the calendar link, the Slack invite URL, and the agency/sender details.

_(Both templates were shown live in the n8n canvas rather than read from a document — described here, not transcribed; check the source video for exact copy before reuse.)_

## Numbers & Benchmarks

- **5:19** — total runtime of this lesson.
- **$10,000 starting fee, 50% deposit** — the instructor's own example data typed into the demo form, not a stated pricing recommendation.
- **~25–26 tasks** — the instructor first estimates "26 or so" tasks for the example client, then the on-screen result after the loop finishes shows 25 created; treat this as the size of one illustrative example, not a fixed count the workflow always produces.

## Pitfalls

- **GHL-to-n8n connection is non-trivial** — the instructor explicitly defers this setup to a separate n8n-module video; skipping that step means the nodes here won't authenticate.
- **The master "clients" Drive folder must already exist** — the folder-lookup step assumes it's there; nothing in this flow creates that top-level folder for you.
- **Hard-coded placeholders in Slack/email nodes** — calendar link, Slack invite URL, and agency name are demo values; forgetting to replace them sends broken links to real clients.
- **Shared OpenRouter dependency** — the task-generation agent won't run without a valid OpenRouter API key already configured, as covered in earlier lessons.

## Related Lessons

- [[292 - WORKFLOW Domain Health Analyzer & Alerting Tool]] — the lesson just before this one in sequence.
- [[294 - WORKFLOW Automated Prospecting GHL CRM]] — the lesson just after this one in sequence.

## Resources / Links

**Links**
- [https://drive.google.com/file/d/1Sns74dIHPalN-d6n-VAu_ABYwwbIgTdC/view?usp=drive_link](https://drive.google.com/file/d/1Sns74dIHPalN-d6n-VAu_ABYwwbIgTdC/view?usp=drive_link)
- [https://ai.clientascension.com](https://ai.clientascension.com)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158376210/posts/2189335438._
