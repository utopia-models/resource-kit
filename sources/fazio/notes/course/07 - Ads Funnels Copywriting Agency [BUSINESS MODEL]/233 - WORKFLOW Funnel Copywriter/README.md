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
  lesson_number: 233
  module: "Ads/Funnels/Copywriting Agency [BUSINESS MODEL]"
  position_in_module: 23
  title: "WORKFLOW: Funnel Copywriter"
  duration: "5:39"
  duration_seconds: 339
  video_host: wistia
  media_id: x1248rgvu7
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158354620/posts/2189334692"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[232 - WORKFLOW Funnel Outline & Strategy Agent]]"
  - "[[234 - WORKFLOW Facebook Ad Library Analysis Automation]]"
display_name: "WORKFLOW: Funnel Copywriter"
summary: "Lucas demos a multi-agent automation that turns a short client-intake form into a complete funnel package — market research, funnel strategy, sales page, and email flows — delivered as a formatted Google Doc and filed into the client's Drive folder, with a Slack ping when it's done."
module_dir: "07 - Ads Funnels Copywriting Agency [BUSINESS MODEL]"
prev: "[[232 - WORKFLOW Funnel Outline & Strategy Agent]]"
next: "[[234 - WORKFLOW Facebook Ad Library Analysis Automation]]"
concepts: ["[[Google Docs]]", "[[Google Drive]]", "[[OpenRouter]]", "[[Slack]]"]
tags: [ai-assisted-agency, client-ascension, funnel-copywriting, multi-agent-automation, google-drive-integration]
---

# 233 - WORKFLOW Funnel Copywriter

## TL;DR

Lucas demos a multi-agent automation that turns a short client-intake form into a complete funnel package — market research, funnel strategy, sales page, and email flows — delivered as a formatted Google Doc and filed into the client's Drive folder, with a Slack ping when it's done. Watch the video if you want to see the actual output document; this note covers the pipeline architecture and setup.

## What This Lesson Teaches

After this lesson, the viewer can run (or replicate) a workflow that converts a few minutes of form input about a client into a full funnel copywriting package — research, strategy, sales page, and emails — in about five minutes of automated run time, without personally researching the market or drafting the copy.

## The Play

1. Fill out the intake form: business description, target audience, primary funnel type (e.g. landing page to free trial), campaign goal, top 3 product benefits, top 3 pain points, unique value propositions, special offers, an existing copy sample, success metrics to track, and a flag for whether this is a returning client.
2. Market research agent (ChatGPT 5 + SERP API for live web search) produces an executive summary and audience personas.
3. Funnel strategist agent builds a full strategy from that research: foundation, architecture, confirmation-page strategy, email-sequence architecture.
4. Sales page agent takes the strategy and research and writes a full sales page, based on practices from established funnel/sales-page experts.
5. Email flow agent writes the email strategy and the actual email copy.
6. Everything compiles into one package and converts from markdown into a formatted Google Doc.
7. Workflow checks the returning-client flag: if yes, it finds that client's existing folder in Drive by name and files the doc there; if no, it creates a new folder named for the client and moves the doc in.
8. Sends a Slack notification that the doc is ready, with the Drive link.

## Tools & Stack

- **ChatGPT 5** — drives the market research, strategy, sales page, and email-writing agents.
- **SERP API** — gives the agents live internet search for market research; get a key at serpapi.com and paste it into the credential.
- **OpenRouter** — AI auth layer referenced from earlier lessons in the course (captions render this as "open editor" / "OpenWriter" — almost certainly a mis-transcription of OpenRouter, corrected here from context).
- **Google Drive** — stores the finished Google Doc in per-client folders; requires a Drive login connected as a credential.
- **Slack** — delivers the completion notification; requires a Slack login connected as a credential.

## Scripts / Templates / Prompts

Not captured — the agent prompts are shown on screen in the demo but not read aloud in enough detail to transcribe verbatim.

## Numbers & Benchmarks

- **~20,000 words** — length of the full funnel strategy document in Lucas's demo output (strategy + sales page + emails combined).
- **~5 minutes** — end-to-end automation run time once the form is submitted, which Lucas contrasts with "hours" of manual research and copywriting for the same deliverable.

## Pitfalls

- **Skipping client research up front** — the form still needs real inputs (benefits, brand voice, pain points); the automation doesn't replace actually talking to the client.
- **Treating the sales page as final** — Lucas notes you'll still need to edit it depending on what the specific client does.
- **Missing client folder setup** — if a returning client doesn't already have a folder in your Drive client folder, the auto-file step won't be able to place the doc correctly.

## Related Lessons

- [[232 - WORKFLOW Funnel Outline & Strategy Agent]] — the lesson just before this one in sequence
- [[234 - WORKFLOW Facebook Ad Library Analysis Automation]] — the lesson just after this one in sequence

## Resources / Links

**Links**
- [https://drive.google.com/file/d/1pgjwA-UdEW6t3xZuEYcq5UNFRmf9Hi_H/view?usp=drive_link](https://drive.google.com/file/d/1pgjwA-UdEW6t3xZuEYcq5UNFRmf9Hi_H/view?usp=drive_link)
- [https://ai.clientascension.com](https://ai.clientascension.com)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158354620/posts/2189334692._
