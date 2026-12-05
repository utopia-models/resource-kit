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
  lesson_number: 232
  module: "Ads/Funnels/Copywriting Agency [BUSINESS MODEL]"
  position_in_module: 22
  title: "WORKFLOW: Funnel Outline & Strategy Agent"
  duration: "4:38"
  duration_seconds: 278
  video_host: wistia
  media_id: rfpvjbhm91
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158354620/posts/2189334699"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[231 - Funnel Templates Adding in Optin Page to VSL Funnel]]"
  - "[[233 - WORKFLOW Funnel Copywriter]]"
display_name: "WORKFLOW: Funnel Outline & Strategy Agent"
summary: "This lesson walks through an automation that turns a client intake form into a 15-page funnel strategy document: a research agent digs up market and persuasion intel, an outline builder structures it, and the result is auto-formatted into a Google Doc and filed to the client's Drive folder."
module_dir: "07 - Ads Funnels Copywriting Agency [BUSINESS MODEL]"
prev: "[[231 - Funnel Templates Adding in Optin Page to VSL Funnel]]"
next: "[[233 - WORKFLOW Funnel Copywriter]]"
concepts: ["[[Google Docs]]", "[[Google Drive]]", "[[Perplexity]]", "[[Slack]]"]
tags: [ai-assisted-agency, client-ascension, n8n-workflow, funnel-strategy, ai-agents, google-docs-automation]
---

# 232 - WORKFLOW Funnel Outline & Strategy Agent

## TL;DR

This lesson walks through an automation that turns a client intake form into a 15-page funnel strategy document: a research agent digs up market and persuasion intel, an outline builder structures it, and the result is auto-formatted into a Google Doc and filed to the client's Drive folder. It produces strategy only, not funnel copy — watch it if you need the setup detail (folder naming, credentials); skip it if you just need the shape of the output.

## What This Lesson Teaches

After this lesson, the viewer can stand up a workflow that converts a short client questionnaire into a comprehensive, client-ready funnel strategy document — without writing any of the research or structuring by hand — and route that document automatically into the right Google Drive client folder with a Slack ping when it's done.

## The Play

1. Client (or the agency) fills out a detailed intake form: business/product name, business type, industry and niche, ideal customer, primary funnel objective, core offer price, business stage, top 3–5 customer pain points, differentiators, primary traffic sources, existing funnel elements (if any), successful competitors, preferred funnel type (if known), launch deadline, implementation budget, funnel history with this client, and any other notes.
2. Form output is passed to a research agent built on Perplexity, which produces: funnel architecture recommendation, competitor and market analysis, psychological triggers and persuasion tactics, detailed funnel stages, content strategy by stage, pricing and offer architecture, technology stack and tools, conversion benchmarks and KPIs, quick wins and advanced tactics, and a 90-day implementation roadmap.
3. A funnel outline builder combines that research with the form data to generate: funnel strategy overview, funnel architecture map, audience psychology profile, offer strategy framework, content strategy matrix, conversion optimization strategy, traffic and scaling roadmap, metrics/KPI framework, implementation roadmap, and strategic recommendations.
4. A markdown-formatter node converts the outline builder's output to clean markdown.
5. That markdown is pushed through MD2Docs (using a Google Docs OAuth2 connection) to produce a formatted Google Doc — described as cleaner output than n8n's native Google Docs node.
6. The workflow checks the form's "returning client" flag: if yes, it finds the client's existing Drive folder and moves the doc in; if no, it creates a new client folder first, then moves the doc.
7. A Slack notification fires with a link to the finished document.

## Tools & Stack

- **Perplexity** — powers the research agent's deep-research pass on the client and funnel (step 2).
- **Google Drive** — client files live under a required top-level folder literally named `clients`; the workflow creates/locates a per-client subfolder there.
- **Google Docs (OAuth2 API)** — required for MD2Docs to write the formatted strategy doc.
- **MD2Docs** — converts markdown into a properly formatted Google Doc (preferred over n8n's built-in Google Docs node for output quality).
- **Slack** — connected to receive the completion notification with the doc link.
- **"Open writer" (as captioned)** — an additional credential/setup the instructor says is required "as with the other workflows"; the source captions don't further identify this tool, so the name is reproduced as given rather than guessed.

## Numbers & Benchmarks

- **90-day implementation roadmap** — the fixed horizon the research agent is instructed to plan out as one of its deliverables.
- **15 pages** — length of the example output document (for a made-up client, "Scale with Confidence Coaching"), cited by the instructor as representative of how detailed the final strategy doc is.

## Pitfalls

- **Treating this as the copy generator** — the instructor explicitly flags that this workflow only produces the strategy document, not the funnel's actual copy; use the separate copywriter workflow ([[233 - WORKFLOW Funnel Copywriter]]) for that step.

## Related Lessons

- [[231 - Funnel Templates Adding in Optin Page to VSL Funnel]] — the lesson just before this one in sequence.
- [[233 - WORKFLOW Funnel Copywriter]] — the lesson just after this one; the instructor says this strategy doc feeds directly into it.

## Resources / Links

**Links**
- [https://drive.google.com/file/d/1-p2T35uPVGFYveCL8Dk1_hd4MACZWe5d/view?usp=drive_link](https://drive.google.com/file/d/1-p2T35uPVGFYveCL8Dk1_hd4MACZWe5d/view?usp=drive_link)
- [https://ai.clientascension.com](https://ai.clientascension.com)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158354620/posts/2189334699._
