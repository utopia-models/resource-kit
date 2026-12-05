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
  lesson_number: 294
  module: "Cold Email Lead Gen Agency [BUSINESS MODEL]"
  position_in_module: 29
  title: "WORKFLOW: Automated Prospecting > GHL CRM"
  duration: "6:23"
  duration_seconds: 383
  video_host: wistia
  media_id: hqra9fi4j9
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158376210/posts/2189335210"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[293 - WORKFLOW AI Client Onboarding Automation]]"
  - "[[295 - WORKFLOW Cold Email Mass Personalizer Workflow]]"
display_name: "WORKFLOW: Automated Prospecting > GHL CRM"
summary: "Lucas walks through a pre-built n8n automation that turns a target-customer profile into ready-to-contact leads sitting inside GoHighLevel: it queries Surfe's B2B database for companies matching an ICP, pulls the people at those companies, enriches them with emails and phone numbers, and drops the finished records into the CRM."
module_dir: "08 - Cold Email Lead Gen Agency [BUSINESS MODEL]"
prev: "[[293 - WORKFLOW AI Client Onboarding Automation]]"
next: "[[295 - WORKFLOW Cold Email Mass Personalizer Workflow]]"
concepts: ["[[Cold Email]]", "[[Gmail]]", "[[GoHighLevel]]"]
tags: [ai-assisted-agency, client-ascension, n8n, lead-enrichment, crm-automation, cold-email-leadgen]
---

# 294 - WORKFLOW Automated Prospecting GHL CRM

## TL;DR

Lucas walks through a pre-built n8n automation that turns a target-customer profile into ready-to-contact leads sitting inside GoHighLevel: it queries Surfe's B2B database for companies matching an ICP, pulls the people at those companies, enriches them with emails and phone numbers, and drops the finished records into the CRM. Watch it if you want the exact node sequence and credential setup; skim this if you just need the tool name and shape of the pipeline.

## What This Lesson Teaches

After this lesson, the viewer can stand up a no-code prospecting pipeline that goes from "industry + headcount + country" straight to enriched, CRM-ready contacts, without manually searching a database tool by hand — including how to wire up Surfe's API credentials and how to swap the one-off form trigger for a recurring schedule.

## The Play

1. Add a form trigger collecting four inputs: target industry, max employee count, country code, plus the operator's own name/email (used later for the completion notice).
2. Pass those into a "Set prospect data" node that standardizes them into the shape Surfe expects.
3. Call Surfe's company-search endpoint (`POST api.surfe.com/v2/company/search`) to pull companies matching that ICP.
4. Reformat the response into a lighter payload of just company names and domains.
5. Call Surfe again to list the people working at each of those companies.
6. Package that people list into an enrichment request and kick off the enrichment job.
7. Poll an "is enrichment complete" flag, waiting 3 seconds between checks, until it flips true.
8. Once complete, extract the finished list of enriched contacts (name, email, phone).
9. Push the enriched contacts into the GoHighLevel CRM.
10. Email the operator's own inbox to confirm the batch is ready to review.
11. Optional variant: replace the form trigger with a schedule trigger (e.g. daily at midnight) and hardcode the ICP values directly into "Set prospect data" for repeat runs against the same segment.

## Tools & Stack

- **n8n** — hosts and runs the whole workflow.
- **Surfe (surfe.com)** — the B2B data provider behind both the company-search and people-search/enrichment calls.
- **GoHighLevel (GHL)** — destination CRM for the enriched contacts; its own connection to n8n is covered in a separate, dedicated lesson rather than here.
- **Gmail** — sends the "enrichment finished" notification.

## Numbers & Benchmarks

- Surfe offers a free trial; the Essential plan runs about **$42/month**, Pro about **$84/month**.
- Essential includes roughly **150** lookup credits per month, Pro roughly **1,000** — both tiers include unlimited email validation.
- The enrichment-status check polls every **3 seconds** until the job reports complete.
- Lucas's live demo run returned **20** enriched contacts.
- Suggested schedule for the automated variant: once every **24 hours, at midnight**.

## Pitfalls

- **Surfe signup forces a Chrome extension install** — an unexpected extra step, but necessary to reach the API key page; don't abandon setup over it.
- **The auth header name is case-sensitive** — n8n's generic-credential/header-auth field must be typed exactly `Authorization` (capital A), or the API calls fail.
- **The schedule variant replaces the form trigger, it doesn't sit alongside it** — going recurring means deleting the form node and hardcoding ICP values into "Set prospect data," not just adding a second trigger.
- **GoHighLevel's n8n connection is nontrivial** — Lucas explicitly defers it to another video, so this lesson alone won't get GHL talking to n8n.

## Related Lessons

- [[293 - WORKFLOW AI Client Onboarding Automation]] — the lesson just before this one in sequence
- [[295 - WORKFLOW Cold Email Mass Personalizer Workflow]] — the lesson just after this one in sequence
- [[292 - WORKFLOW Domain Health Analyzer & Alerting Tool]] — same module's library of prebuilt n8n workflows for the cold-email lead-gen agency model

## Resources / Links

**Links**
- [https://drive.google.com/file/d/1r8kv81mAxeiSmMV7DGlwaLnr1wjnXJol/view?usp=drive_link](https://drive.google.com/file/d/1r8kv81mAxeiSmMV7DGlwaLnr1wjnXJol/view?usp=drive_link)
- [https://ai.clientascension.com](https://ai.clientascension.com)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158376210/posts/2189335210._
