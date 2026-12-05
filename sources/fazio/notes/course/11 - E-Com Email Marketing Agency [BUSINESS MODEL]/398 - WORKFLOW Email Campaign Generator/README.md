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
  lesson_number: 398
  module: "E-Com Email Marketing Agency [BUSINESS MODEL]"
  position_in_module: 49
  title: "WORKFLOW: Email Campaign Generator"
  duration: "4:27"
  duration_seconds: 267
  video_host: "wistia"
  media_id: "3kg2cql50s"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158294141/posts/2189335951"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[397 - WORKFLOW Email Flow Writer]]"
  - "[[399 - WORKFLOW AI Content Calendar Generator]]"
display_name: "WORKFLOW: Email Campaign Generator"
summary: Lucas walks through a form-triggered automation that turns a brand name and a few inputs into a full slate of ready-to-send email campaigns.
module_dir: "11 - E-Com Email Marketing Agency [BUSINESS MODEL]"
prev: "[[397 - WORKFLOW Email Flow Writer]]"
next: "[[399 - WORKFLOW AI Content Calendar Generator]]"
concepts: ["[[Google Docs]]", "[[Google Drive]]", "[[OpenRouter]]", "[[Perplexity]]", "[[Slack]]"]
tags: [ai-assisted-agency, client-ascension, ecom-email-marketing, workflow-automation, ai-agent-stack, campaign-generation]
---

# 398 - WORKFLOW Email Campaign Generator

## TL;DR

Lucas walks through a form-triggered automation that turns a brand name and a few inputs into a full slate of ready-to-send email campaigns. A chain of AI agents researches the brand, invents campaign concepts, writes each one out in detail, and drops the finished document into Google Drive with a Slack ping. It's short and mostly a screen-share tour rather than a build tutorial, so it's most useful as a look at what the finished workflow does and produces.

## What This Lesson Teaches

After this lesson, the viewer understands the shape of an "input form to finished campaign document" pipeline they can deploy for e-commerce email clients: what fields the intake form needs, which AI agents run in sequence and what each one is responsible for, and what the final deliverable looks like so they know what to expect before building or reusing this workflow themselves.

## The Play

1. Client or team member fills out an intake form: brand name, brand website, industry/niche, whether this is an existing client, optional personalization notes (e.g. an upcoming product launch), and a checkbox list of which campaign types to generate.
2. A brand research agent runs, pulling information about the brand using Perplexity.
3. A campaign idea agent takes the form inputs plus the research and generates five campaign concepts.
4. Five separate writer-agent calls each take one concept and write it out in full detail (subject line, preview text, headline, body copy, CTA).
5. A code node aggregates the five written campaigns into one dataset.
6. The aggregated content is converted into a formatted Google Doc.
7. The workflow checks whether this is an existing client; if yes, it finds that client's existing folder rather than creating a new one, and files the doc there.
8. A Slack notification fires confirming the campaigns are ready, naming the client and campaign focus.

## Tools & Stack

- **Perplexity** — powers the brand research agent's lookup step; requires an API key configured before running.
- **OpenRouter** (heard in the captions as "open writer") — the LLM routing layer behind the writer agents; needs to be set up for the campaign-writing steps to run.
- **Google Drive** — destination for the finished campaign document; existing-client runs search for and file into that client's existing folder.
- **Google Docs / doc-conversion node** (heard as "MD2 Docs") — turns the aggregated campaign text into a formatted Google Doc.
- **Slack** — sends the completion notification once the document is ready.

## Scripts / Templates / Prompts

The lesson doesn't read a full script on screen, but Lucas points out that the writer agents' system prompt explicitly invokes a named methodology, instructing the model to produce high-converting emails per a framework credited to "Max" and built around what he describes as a "micro topic mastery education positioning" approach. He doesn't display the full prompt text, just confirms every agent's output is anchored to that same methodology so campaigns stay consistent across runs.

_(Prompt wording described, not shown on screen — transcribed from speech, so exact phrasing of the methodology name may not be precise; verify against the source video before quoting it elsewhere.)_

## Numbers & Benchmarks

- **4:27** — total runtime of this walkthrough lesson.
- **5 campaigns per run** — the workflow always generates five campaign concepts, each written out by its own writer-agent call.
- **7 pages** — length of the finished Google Doc for the example brand run shown in the demo.
- **"$40 million" methodology** — the name Lucas gives the copywriting framework baked into the writer agents' system prompt (attributed to "Max"); cited as the basis for campaign quality, not as a measured result from this specific run.

## Pitfalls

- **Skipping the integration setup breaks the run silently downstream** — Perplexity, OpenRouter, Google Drive, and Slack all need working credentials before the form is submitted; Lucas calls out each one by name as a precondition.
- **Leaving out the brand website weakens the research step** — he notes that supplying the website "helps a lot," implying research quality (and therefore campaign quality) degrades without it.

## Related Lessons

- [[397 - WORKFLOW Email Flow Writer]] — the previous lesson in this module's workflow sequence.
- [[399 - WORKFLOW AI Content Calendar Generator]] — the next automation in the sequence.

## Resources / Links

**Links**
- [https://drive.google.com/file/d/15cz8ItPTrOPAYk8ZWomINmw3zuC9Ncqn/view?usp=drive_link](https://drive.google.com/file/d/15cz8ItPTrOPAYk8ZWomINmw3zuC9Ncqn/view?usp=drive_link)
- [https://ai.clientascension.com](https://ai.clientascension.com)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158294141/posts/2189335951._
