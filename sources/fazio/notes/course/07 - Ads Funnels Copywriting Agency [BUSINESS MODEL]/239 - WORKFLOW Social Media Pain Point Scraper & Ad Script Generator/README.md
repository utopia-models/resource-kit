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
  lesson_number: 239
  module: "Ads/Funnels/Copywriting Agency [BUSINESS MODEL]"
  position_in_module: 29
  title: "WORKFLOW: Social Media Pain Point Scraper & Ad Script Generator"
  duration: "7:15"
  duration_seconds: 435
  video_host: wistia
  media_id: uye3of3dzy
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158354620/posts/2189335071"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[238 - WORKFLOW Static Ad Generator Automation]]"
  - "[[240 - WORKFLOW Landing Page CRO Analyzer]]"
display_name: "WORKFLOW: Social Media Pain Point Scraper & Ad Script Generator"
summary: "Lucas walks through an n8n build that takes a client's product info plus a subreddit, has an AI agent pull real Reddit discussion via a Reddit-API tool, distills the pain points, and hands that off to a second agent that writes three ad scripts in three different frameworks — dropped straight into a client's Google Drive folder with a Slack ping."
module_dir: "07 - Ads Funnels Copywriting Agency [BUSINESS MODEL]"
prev: "[[238 - WORKFLOW Static Ad Generator Automation]]"
next: "[[240 - WORKFLOW Landing Page CRO Analyzer]]"
concepts: ["[[Google Docs]]", "[[Google Drive]]", "[[OpenRouter]]", "[[Perplexity]]", "[[Slack]]"]
tags: [ai-assisted-agency, client-ascension, n8n-workflow, reddit-research, ad-script-generation, ai-agent-chaining]
---

# 239 - WORKFLOW Social Media Pain Point Scraper & Ad Script Generator

## TL;DR

Lucas walks through an n8n build that takes a client's product info plus a subreddit, has an AI agent pull real Reddit discussion via a Reddit-API tool, distills the pain points, and hands that off to a second agent that writes three ad scripts in three different frameworks — dropped straight into a client's Google Drive folder with a Slack ping. The only non-routine setup step is registering a Reddit developer app for OAuth2; everything else reuses patterns from earlier workflow lessons.

## What This Lesson Teaches

After this lesson you can build a pipeline that turns unstructured Reddit chatter into client-ready ad copy: research agent gathers real audience language, analysis agent turns it into a pain-point brief, and a copywriting agent renders that brief into three finished ad scripts — without a human reading a single Reddit thread.

## The Play

1. Form intake collects: topic/product name, client name, returning-client flag, product description, target audience, and content source (the subreddit URL).
2. A code node generates a session ID so the agent has persistent memory for this run.
3. A research agent (chat model + simple memory of the 5 most recent messages) is given two tools: Perplexity and a Reddit search tool — both configured so the model itself decides what to query, using the small "star" input toggle in n8n.
4. The Reddit tool searches across all of Reddit (not just the given subreddit) for the model-generated keyword, capped at 10 results, filtered to the past 3 months, and returns structured JSON: engagement, subreddit, primary pain, pain frequency, top emotional triggers, and solution must-haves.
5. That JSON goes to an analysis agent, which produces a detailed analysis and executive summary.
6. The summary goes to an ad-scripting agent, which writes three ads — one per copywriting framework.
7. The three scripts are pushed to Google Docs via the MD2Docs node (Google OAuth2).
8. The workflow checks whether the client already has a Drive folder — reuses it if yes, creates one if no — and files the doc there.
9. A Slack message notifies the operator with a link to the finished ad scripts.

## Tools & Stack

- **n8n** — orchestrates the whole pipeline.
- **OpenRouter** — serves the primary chat model, **GPT-o3 Pro**, for both agents.
- **Google Gemini 2.5 Pro** — configured as the agent's fallback model (larger context window) for when long Reddit threads blow past the primary model's token limit.
- **Perplexity** — research tool, queried automatically by the agent.
- **Reddit API (OAuth2)** — search tool; requires a self-registered Reddit developer app.
- **SERP API** — web search backing the analysis step.
- **Google Docs / MD2Docs** — renders the final scripts as a doc.
- **Google Drive** — client-folder storage and lookup.
- **Slack** — delivery notification.

## Scripts / Templates / Prompts

The ad-scripting agent outputs three ads, each labeled by framework: **Villain-Hero**, **PAS** (Problem-Agitate-Solve, called "past" in the transcript's captions), and **BAB** (Before-After-Bridge). Sample hook line from the demo Villain-Hero output (for an AI-coding-tool client):

> "AI models that charge with token are silently draining your wallet."

_(Captured from host captions of spoken narration — verify exact phrasing against the source video before reusing.)_

## Numbers & Benchmarks

- **10 posts** — cap on Reddit search results per run, to control context length fed to the agent.
- **Past 3 months** — time window the Reddit search is scoped to.
- **5 messages** — size of the agent's simple memory window across the two-agent handoff.
- **1 app per account** — Reddit only allows registering one developer app per Reddit account.

## Pitfalls

- **Token-limit blowouts** — a subreddit with long, high-volume threads can exceed the primary model's context window; the fallback model (Gemini 2.5 Pro) exists specifically to catch this failure.
- **Reddit OAuth setup is the one non-reusable step** — you must create a Reddit account, go to Preferences → Apps → Create App, select "web app," and paste in the exact OAuth redirect URL n8n gives you, or the credential connection fails.
- **One Reddit app per account** — plan ahead if you're setting this up for multiple client workspaces; you can't spin up a second app on the same account.

## Related Lessons

- [[238 - WORKFLOW Static Ad Generator Automation]] — the ad-generation workflow immediately before this one in the module.
- [[240 - WORKFLOW Landing Page CRO Analyzer]] — the next workflow in the module.

## Resources / Links

**Links**
- [https://drive.google.com/file/d/1HQ_IR5g8fFiptUmYQ2UkJFhuwMYYrokB/view?usp=drive_link](https://drive.google.com/file/d/1HQ_IR5g8fFiptUmYQ2UkJFhuwMYYrokB/view?usp=drive_link)
- [https://ai.clientascension.com](https://ai.clientascension.com)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158354620/posts/2189335071._
