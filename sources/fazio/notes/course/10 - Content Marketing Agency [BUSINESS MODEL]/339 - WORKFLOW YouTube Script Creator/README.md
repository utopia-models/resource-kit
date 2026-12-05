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
  lesson_number: 339
  module: "Content Marketing Agency [BUSINESS MODEL]"
  position_in_module: 20
  title: "WORKFLOW: YouTube Script Creator"
  duration: "10:02"
  duration_seconds: 602
  video_host: wistia
  media_id: "1uk4jrapk7"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158376226/posts/2189331183"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[338 - WORKFLOW Zoom Call Multi Content Copywriter + Scheduler]]"
  - "[[340 - WORKFLOW RSS-to-Content Pipeline]]"
display_name: "WORKFLOW: YouTube Script Creator"
summary: Walkthrough of an n8n automation that takes a short client-intake form and runs it through a chain of AI agents — research, persona-building, strategy, drafting, review, revision — to produce a finished YouTube script and SEO package, delivered as a Google Doc with an email and Slack alert.
module_dir: "10 - Content Marketing Agency [BUSINESS MODEL]"
prev: "[[338 - WORKFLOW Zoom Call Multi Content Copywriter + Scheduler]]"
next: "[[340 - WORKFLOW RSS-to-Content Pipeline]]"
concepts: ["[[Apify]]", "[[Gmail]]", "[[Google Docs]]", "[[Google Drive]]", "[[OpenRouter]]", "[[Perplexity]]", "[[Slack]]"]
tags: [ai-assisted-agency, client-ascension, n8n, youtube, content-marketing, ai-agent-workflow]
---

# 339 - WORKFLOW YouTube Script Creator

## TL;DR

Walkthrough of an n8n automation that takes a short client-intake form and runs it through a chain of AI agents — research, persona-building, strategy, drafting, review, revision — to produce a finished YouTube script and SEO package, delivered as a Google Doc with an email and Slack alert. Watch it once if you plan to deploy this workflow; the synthesis captures the node sequence, not the exact prompts.

## What This Lesson Teaches

After this lesson you can stand up an n8n flow that turns a form submission into a fully researched, drafted, reviewed, and delivered YouTube script for a client, without writing the research or the script by hand.

## The Play

1. Build an n8n form collecting: client name, email, niche, channel URL, returning-client flag, social profiles, extra context.
2. Create a "clients" folder in Google Drive — the flow reads/writes to it, so it must exist before anything runs.
3. A parser branches the intake three ways in parallel: scrape recent videos via Apify if a channel URL is present; search the clients folder for the last generated script if returning; always run a Perplexity research agent that produces a market-intelligence report (creator/business profile, channel deep-dive, content strategy, competitive landscape).
4. Merge those outputs into a data-intelligence agent that surfaces content opportunities, competitor insights, and audience behavior.
5. A YouTube-category agent classifies the likely video category with a confidence score.
6. An audience-persona agent builds a demographic profile (age band, gender, location, education, income).
7. A content-strategy agent turns that into content pillars, formats, publishing schedule, video concept, SEO strategy.
8. The script-writer agent drafts the script, fed the client's most recent prior AI script with instructions not to repeat it, plus other clients' scripts as references if none exist yet.
9. A separate pass generates the SEO package: titles, description, tags, related metadata.
10. A quality-review agent critiques the draft for retention and click-through, with a stated confidence score.
11. A script-improver agent applies the reviewer's edits to produce the final draft.
12. An aggregator formats everything, converts it to markdown, and a markdown-to-Google-Docs service creates the document.
13. A file-router step moves the doc into the client's existing folder (returning) or creates a new one (new client).
14. The flow emails a notice with links to the doc — editable to send to the operator or the client — and posts a Slack alert.

## Tools & Stack

- **n8n** — hosts the multi-agent workflow, including its built-in form builder for intake.
- **Apify** — scrapes a client's recent YouTube videos when a channel URL is supplied.
- **Perplexity** — powers the deep-research agent behind the market-intelligence report.
- **OpenRouter** — model routing/authentication for the AI agent nodes.
- **Google Drive** — stores per-client folders and the prior scripts the flow searches against.
- **Google Docs** (via a markdown-to-doc service) — final script and SEO package delivered as a formatted doc.
- **Gmail** — sends the completion email with links to the doc.
- **Slack** — posts a notification (to a person or channel) when the script is ready.

## Scripts / Templates / Prompts

Agent prompts (market-intelligence research, script-writer) appear on screen rather than being read aloud, so they aren't transcribable from captions. The delivery email is shown as a rendered template with an editable sign-off name. Copy the underlying n8n workflow file linked below to reuse exact prompt wording.

## Numbers & Benchmarks

- **95% confidence** — the YouTube-category agent's classification (example run categorized the test video as "business and entrepreneurship").
- **78% confidence** — the quality-review agent's assessment that the draft had "a strong foundation" and was ready for high-impact edits to improve retention, watch-through, and CTR.
- **10:02** — total runtime of this lesson, covering the full node-by-node walkthrough.

## Pitfalls

- **Skipping the Drive "clients" folder setup** — the returning-client branch depends on that folder existing and being named correctly; without it the search-for-prior-script step has nothing to find.
- **Leaving nodes unauthenticated after copying the workflow** — OpenRouter, Apify, Google Drive, Google Docs, Gmail, and Slack all need fresh authentication in a new account; unauthenticated nodes show up red.
- **Not passing the client's last script to the writer agent** — since the research inputs largely repeat run to run, skipping this step risks near-duplicate scripts each cycle.
- **Forgetting to redirect delivery** — the email defaults to the operator; sending it to the client requires manually pulling their email from the parser output into the send node.

## Related Lessons

- [[338 - WORKFLOW Zoom Call Multi Content Copywriter + Scheduler]] — the lesson just before this one in sequence.
- [[340 - WORKFLOW RSS-to-Content Pipeline]] — the lesson just after this one in sequence.

## Resources / Links

**Links**
- [https://drive.google.com/file/d/1wByqkGDVABQLWGBA0GtGp9Sm_K3pL22Y/view?usp=drive_link](https://drive.google.com/file/d/1wByqkGDVABQLWGBA0GtGp9Sm_K3pL22Y/view?usp=drive_link)
- [https://ai.clientascension.com](https://ai.clientascension.com)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158376226/posts/2189331183._
