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
  lesson_number: 240
  module: "Ads/Funnels/Copywriting Agency [BUSINESS MODEL]"
  position_in_module: 30
  title: "WORKFLOW: Landing Page CRO Analyzer"
  duration: "3:44"
  duration_seconds: 224
  video_host: "wistia"
  media_id: "bcuyahzykd"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158354620/posts/2189335041"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[239 - WORKFLOW Social Media Pain Point Scraper & Ad Script Generator]]"
  - "[[241 - Introduction to AI Copywriting]]"
display_name: "WORKFLOW: Landing Page CRO Analyzer"
summary: "Lucas walks through an automation that turns a landing-page URL into a delivered conversion-rate-optimization report: submit client details in a form, the workflow scrapes and converts the page, an AI agent audits it with live market research, and a formatted Google Doc lands in the client's Drive folder with a Slack ping."
module_dir: "07 - Ads Funnels Copywriting Agency [BUSINESS MODEL]"
prev: "[[239 - WORKFLOW Social Media Pain Point Scraper & Ad Script Generator]]"
next: "[[241 - Introduction to AI Copywriting]]"
concepts: ["[[Google Docs]]", "[[Google Drive]]", "[[OpenRouter]]", "[[Slack]]"]
tags: [ai-assisted-agency, client-ascension, cro-analysis, ai-workflow, landing-pages]
---

# 240 - WORKFLOW Landing Page CRO Analyzer

## TL;DR

Lucas walks through an automation that turns a landing-page URL into a delivered conversion-rate-optimization report: submit client details in a form, the workflow scrapes and converts the page, an AI agent audits it with live market research, and a formatted Google Doc lands in the client's Drive folder with a Slack ping. Short lesson, mostly a live click-through — this note covers the pipeline steps and setup requirements.

## What This Lesson Teaches

How to replace a manual CRO audit with a form-triggered pipeline: fill in client and funnel details, let the workflow fetch and convert the target page, hand it to an AI agent (with real-time research support) for a full breakdown, and get a client-ready document auto-filed and announced without touching Drive or Slack yourself.

## The Play

1. Fill out the intake form: client name, existing-client flag, landing page URL, funnel type, industry/niche, and current funnel metrics (type "unknown" or leave blank if you don't have baseline metrics yet).
2. Workflow downloads the full target webpage as HTML.
3. HTML is converted to Markdown so the AI agent can parse it more easily.
4. Agent receives client name, funnel type, niche, and the rest of the form data inside a detailed system prompt.
5. Agent generates its own research query and fires it to Perplexity for supporting market context (triggered via the three-star icon in the builder).
6. Agent produces the full analysis; a separate markdown-cleanup agent formats the output.
7. Cleaned markdown is sent to MD2Docs and converted into a Google Doc.
8. Workflow checks the existing-client flag: existing clients get the doc moved into their current Drive folder; new clients get a folder created first.
9. Slack notification fires once the doc is filed.

The demo document itself included: executive summary, critical insight, market context, and a top-five highest-impact improvements list (rewrite the headline, optimize the primary CTA button, inject a scarcity timer and badge, restructure social proof placement, tighten consent/privacy text in the form) — followed by an implementation roadmap, risk factors, post-implementation monitoring, and final notes.

## Tools & Stack

- **Google Docs OAuth** — required so MD2Docs can write the converted markdown into an actual Google Doc.
- **MD2Docs** — converts the agent's markdown analysis into Google Doc formatting.
- **Google Drive** — destination for the finished report; existing- vs. new-client folder logic branches here.
- **Slack** — notifies you once the report is filed.
- **OpenRouter** — model routing for the AI agent, same setup Lucas uses across his other workflows.
- **Perplexity (Sonar Deep Research)** — the agent's self-generated query goes here for live research; needs your own Perplexity API key connected.

## Related Lessons

- [[239 - WORKFLOW Social Media Pain Point Scraper & Ad Script Generator]] — prior lesson, same module, same build pattern (form intake → AI agent → MD2Docs → Drive → Slack).
- [[241 - Introduction to AI Copywriting]] — next lesson in sequence.

## Resources / Links

**Links**
- [https://drive.google.com/file/d/1C1zkhP8FR76lP1XB27_kHkq3FxBPHkA_/view?usp=drive_link](https://drive.google.com/file/d/1C1zkhP8FR76lP1XB27_kHkq3FxBPHkA_/view?usp=drive_link)
- [https://ai.clientascension.com](https://ai.clientascension.com)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158354620/posts/2189335041._
