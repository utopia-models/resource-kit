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
  lesson_number: 292
  module: "Cold Email Lead Gen Agency [BUSINESS MODEL]"
  position_in_module: 27
  title: "WORKFLOW: Domain Health Analyzer & Alerting Tool"
  duration: "7:09"
  duration_seconds: 429
  video_host: wistia
  media_id: "36m5uz449f"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158376210/posts/2190432022"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[291 - Assets Pack]]"
  - "[[293 - WORKFLOW AI Client Onboarding Automation]]"
display_name: "WORKFLOW: Domain Health Analyzer & Alerting Tool"
summary: Lucas walks through a scheduled automation that checks sending-domain health through MX Toolbox, has an AI grade the results, logs everything to Airtable, and pings Slack — critically when the score drops below 70.
module_dir: "08 - Cold Email Lead Gen Agency [BUSINESS MODEL]"
prev: "[[291 - Assets Pack]]"
next: "[[293 - WORKFLOW AI Client Onboarding Automation]]"
concepts: ["[[Airtable]]", "[[Cold Email]]", "[[Google Sheets]]", "[[Slack]]"]
tags: [ai-assisted-agency, client-ascension, workflow-automation, domain-deliverability, cold-email, airtable]
---

# 292 - WORKFLOW Domain Health Analyzer & Alerting Tool

## TL;DR

Lucas walks through a scheduled automation that checks sending-domain health through MX Toolbox, has an AI grade the results, logs everything to Airtable, and pings Slack — critically when the score drops below 70. Watch it if you're setting this up for the first time; the synthesis below covers the node sequence and setup gotchas without needing the walkthrough.

## What This Lesson Teaches

After this lesson you can stand up a recurring deliverability check for any cold-email or e-commerce sending domain: one flow that pulls blacklist, SPF, DKIM, and DMARC status from MX Toolbox, has an AI turn that into a score and a remediation summary, records it for audit history, and alerts the team in Slack only when something actually needs attention.

## The Play

1. Create an MX Toolbox account (mxtoolbox.com), open account settings, go to the API tab, and generate an API key.
2. In the workflow tool, open **Variables** and add one named `MX Toolbox API`, pasting the key as its value — this lets every node reference the key instead of hardcoding it.
3. Choose a trigger: an email-provider event (e.g., a sending platform like Smartlead flags a disconnected or problem domain), a manual form submission, or a schedule — Lucas recommends a **weekly audit** schedule over continuous monitoring to control API spend.
4. On the manual-trigger form, capture: assessment type (e.g., "pre-campaign validation," run before a domain starts sending), domain name, IP address, email service provider, campaign volume, urgency level, and free-text notes.
5. Feed that into MX Toolbox: a blacklist check, SPF record check, DKIM record check, and DMARC policy check, each authenticated with `Bearer {{MX Toolbox API}}` in the Authorization header.
6. Pass all four results to an AI step that produces a score, a letter grade, a summary, a list of issues, and remediation/optimization suggestions.
7. Write the AI output to an Airtable base ("Domain Risk Manager," table "Deliverability Assessments") alongside a timestamp and status — or swap in a Google Sheets node for the same fields if you'd rather not use Airtable.
8. Branch on the alert threshold: if the domain score is **below 70**, send a critical-alert Slack message; otherwise send a routine status update. Either branch posts to a chosen Slack channel or a specific user.

## Tools & Stack

- **MX Toolbox** — source of the blacklist, SPF, DKIM, and DMARC checks that make up the domain health assessment.
- **Airtable** — stores each assessment (score, grade, summary, recommendations, timestamp, status) as a running audit log; Lucas shares a copyable base.
- **Google Sheets** — named as a drop-in substitute for Airtable if you'd rather log there.
- **Slack** — delivers the critical-alert or all-clear status message to a channel or a specific user.
- **AI/LLM step** (model unspecified) — turns the four raw MX Toolbox check results into a score, grade, summary, issues list, and remediation notes.

## Numbers & Benchmarks

- **Alert threshold: domain score < 70** — below this, the flow sends a critical Slack alert instead of a routine status update.
- **Recommended cadence: weekly audit** — Lucas's stated reason is keeping MX Toolbox API costs down versus continuous monitoring.
- **Runtime: 7:09** — total lesson length.

## Pitfalls

- **Running continuous monitoring instead of a weekly schedule** — racks up unnecessary MX Toolbox API usage; Lucas says a weekly audit should keep you on the free/cheap tier.
- **Naming the variable anything other than `MX Toolbox API`** — the Authorization field is pre-wired to that exact variable name, so a different name means you must manually rebuild the header.
- **Dropping the `Bearer` prefix and the space before the key** — MX Toolbox's auth requires `Bearer {key}` exactly; skipping the space breaks the request even with a valid key.

## Related Lessons

- [[291 - Assets Pack]] — the lesson just before this one in sequence
- [[293 - WORKFLOW AI Client Onboarding Automation]] — the lesson just after this one in sequence

## Resources / Links

**Links**
- [https://drive.google.com/file/d/1KwDIcQ3mAzIfG-Z92YK3ZtzMfkgkjrws/view?usp=drive_link](https://drive.google.com/file/d/1KwDIcQ3mAzIfG-Z92YK3ZtzMfkgkjrws/view?usp=drive_link)
- [https://ai.clientascension.com](https://ai.clientascension.com)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158376210/posts/2190432022._
