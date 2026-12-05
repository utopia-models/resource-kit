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
  lesson_number: 340
  module: "Content Marketing Agency [BUSINESS MODEL]"
  position_in_module: 21
  title: "WORKFLOW: RSS-to-Content Pipeline"
  duration: "8:06"
  duration_seconds: 486
  video_host: wistia
  media_id: sm83bn79w6
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158376226/posts/2189331218"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[339 - WORKFLOW YouTube Script Creator]]"
  - "[[341 - Introduction]]"
display_name: "WORKFLOW: RSS-to-Content Pipeline"
summary: Lucas walks through an automation that pulls from curated RSS feeds every four hours, has an AI agent turn the latest items into a LinkedIn post in his own voice, and routes the draft to Slack for a one-click approve/decline before Blotato schedules it.
module_dir: "10 - Content Marketing Agency [BUSINESS MODEL]"
prev: "[[339 - WORKFLOW YouTube Script Creator]]"
next: "[[341 - Introduction]]"
concepts: ["[[ChatGPT]]", "[[OpenRouter]]", "[[Perplexity]]", "[[Slack]]"]
tags: [ai-assisted-agency, client-ascension, content-marketing, automation, rss, linkedin-content]
---

# 340 - WORKFLOW RSS-to-Content Pipeline

## TL;DR

Lucas walks through an automation that pulls from curated RSS feeds every four hours, has an AI agent turn the latest items into a LinkedIn post in his own voice, and routes the draft to Slack for a one-click approve/decline before Blotato schedules it. The real teaching moment is building a custom multi-source RSS bundle at rss.app and wiring the AI agent's system prompt to your own background — watch the segment on the two "reference documents" if you're setting this up yourself.

## What This Lesson Teaches

After this lesson you can build a hands-off content pipeline that monitors any mix of news outlets, YouTube channels, Twitter/X accounts, or topics, filters them down to your niche, and hands you a ready-to-approve LinkedIn post on a recurring schedule — instead of manually scanning feeds and writing posts from scratch.

## The Play

1. Pick RSS sources: use built-in outlet feeds (Lucas runs TechCrunch, Hacker News, Crunchbase, AI Trends, and Wired's AI business section) or build custom ones.
2. At rss.app, click "add feed" and generate a feed from almost any source — a webpage, Instagram, Twitter/X, TikTok, Reddit, or just a topic keyword.
3. Group multiple rss.app feeds into a single "bundle," then copy that bundle's URL.
4. Paste the bundle URL into the workflow's RSS node.
5. Set a keyword filter so only on-topic items pass through (Lucas filters for "AI"; anything without that word is dropped).
6. The workflow merges the filtered items from every source into one aggregated item, waits for all sources to finish, then re-aggregates before the AI step.
7. An AI agent converts the aggregated news into a 1,500–2,000 character LinkedIn post, guided by two system-prompt "reference documents": doc 1 holds your personal background, niche, and offer; doc 2 holds the rules for writing a high-converting LinkedIn post.
8. The draft posts to Slack with Approve/Decline buttons so you can review before anything goes live.
9. Approve → Blotato schedules it to LinkedIn (LinkedIn must already be connected in Blotato). Decline → the workflow just ends.
10. Once switched to active, the whole pipeline re-runs automatically on its own schedule.

## Tools & Stack

- **rss.app** — builds individual feeds from social accounts, webpages, or topics, and merges several into one bundle URL.
- **Slack** — connected via an in-workflow "Connect to Slack" button; used both to deliver the draft post and to capture the Approve/Decline click.
- **Blotato** — holds the API key used for scheduling; posts the approved draft to LinkedIn once connected.
- **Perplexity** — optional, for extra research; Lucas notes it isn't required.
- **OpenRouter** — supplies the API key that powers the AI agent step. (The host captions render this as "open writer" and render Blotato as "bloatato" — corrected here based on context.)
- **ChatGPT** — used offline, one time, to rewrite reference document 1 into your own background/voice before pasting it into the AI agent's system prompt.

## Numbers & Benchmarks

- **Every 4 hours** — the pipeline's run cadence once set to active; it re-pulls all RSS sources and can generate a new post each cycle.
- **1,500–2,000 characters** — the target length Lucas sets in the user prompt for each generated LinkedIn post.

## Pitfalls

- **Leaving reference document 1 as Lucas's own info** — the AI agent will write posts in his voice and background, not yours. He suggests copying it into ChatGPT and asking it to rewrite the doc around your own name, niche, and offer.
- **Not changing the keyword filter** — it defaults to "AI"; if your topic is different, nothing relevant will pass through and the pipeline will produce little or nothing.
- **Editing reference document 2** — this is the "how to write a high-converting LinkedIn post" ruleset and should be left alone; changing it risks breaking the output quality.
- **Skipping the LinkedIn connection inside Blotato** — approving a post in Slack does nothing if Blotato isn't actually linked to your LinkedIn account.

## Related Lessons

- [[339 - WORKFLOW YouTube Script Creator]] — the lesson just before this one in sequence
- [[341 - Introduction]] — the lesson just after this one in sequence

## Resources / Links

**Links**
- [https://drive.google.com/file/d/1Y94n_K9soj-lQeR2VrIit4mJuDQ4_ANo/view?usp=drive_link](https://drive.google.com/file/d/1Y94n_K9soj-lQeR2VrIit4mJuDQ4_ANo/view?usp=drive_link)
- [https://ai.clientascension.com](https://ai.clientascension.com)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158376226/posts/2189331218._
