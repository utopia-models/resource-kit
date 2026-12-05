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
  lesson_number: 433
  module: "AI Development & Workflows"
  position_in_module: 7
  title: "3 - Connecting API Keys + Ad Creation Workflow"
  duration: "10:32"
  duration_seconds: 632
  video_host: wistia
  media_id: rvyqp95wsc
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2159641070/posts/2195708745"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[432 - 2 - Claude Code Workspace Setup]]"
  - "[[434 - 4 - Claude Code & Meta Ads]]"
display_name: 3 - Connecting API Keys + Ad Creation Workflow
summary: This lesson walks through connecting an external API (fal.ai) to Claude Code via an API key, running a pre-built prompt that scrapes a client site and generates static ad creatives, then converting that one-off run into a reusable Claude Code skill invoked with a slash command.
module_dir: 13 - AI Development & Workflows
prev: "[[432 - 2 - Claude Code Workspace Setup]]"
next: "[[434 - 4 - Claude Code & Meta Ads]]"
concepts: ["[[Claude Code]]", "[[Meta Ads]]"]
tags: [ai-assisted-agency, client-ascension, api-integration, fal-ai, claude-code-skills, ad-creative-generation]
---

# 433 - 3 - Connecting API Keys + Ad Creation Workflow

## TL;DR

This lesson walks through connecting an external API (fal.ai) to Claude Code via an API key, running a pre-built prompt that scrapes a client site and generates static ad creatives, then converting that one-off run into a reusable Claude Code skill invoked with a slash command. Watch it if you haven't yet turned a Claude Code prompt into a repeatable skill — the mechanics matter more than the specific tool.

## What This Lesson Teaches

After this lesson, the viewer can take any external API, wire the key into Claude Code's environment once, run a prompt that produces a concrete deliverable (here: five ad creatives with copy, targeting notes, and UTM suggestions), and then ask Claude Code to package that workflow into a named skill so it can be rerun for any brand with a single slash command instead of re-pasting the full prompt each time.

## The Play

1. Sign up at fal.ai (GitHub or Google login works) — this is the image/video generation platform used for the demo.
2. In fal.ai settings, go to API Keys, click "Add Key," label it (e.g. "Claude Code test"), scope it to API, and generate the key.
3. Add billing credits to the fal.ai account — the instructor suggests about $5 to start.
4. Open the course's saved prompt library and pull "prompt number three, the static ads generator." Paste in the fal.ai API key and copy the full prompt.
5. In OpenCode, start a new session (`/new`), paste the prompt, and approve the permissions it requests.
6. Let Claude Code run unattended: it scrapes the target site (demo used RiseSubs.com) for product images, sends them to fal.ai using the Nano Banana 2 model to generate ad concepts, downloads the results, and builds an HTML gallery — the API key gets written to the project's `.env` file so it's never requested again.
7. Open the generated `ad-creatives.html` file to review the ads; each image can be saved individually, and the output includes suggested Meta Ads Manager setup notes and UTM parameter templates.
8. To make it reusable, ask Claude Code directly (in plain language) to turn the image-generation portion into a repeatable skill — callable as `/ad creation` with a client's brand/prompt details — that skips the HTML gallery and just saves images locally.
9. Claude Code researches its own skill-building docs, references an existing skill, then generates the skill's directory structure, a `SKILL.md` with workflow instructions, and a reference doc with the fal.ai API details and prompt templates.
10. Start a new session so the new skill appears in slash-command autocomplete, then invoke `/ad creation` with a new brand (demo used Gymshark) and a short instruction (e.g. "three ads for their three top featured products").

## Tools & Stack

- **fal.ai** — image/video generation platform; source of the API key and the Nano Banana 2 model used to render ad creatives.
- **OpenCode** — the coding-agent interface running the Claude Code sessions in this demo.
- **Claude Code** — executes the prompt, manages the `.env` file for the API key, deploys a sub-agent to extract brand info, and authors the reusable skill.

## Numbers & Benchmarks

- **~$5 in fal.ai credits** — the instructor's suggested minimum to fund initial testing.
- **5 static ad creatives** — output of the first prompt run against RiseSubs.com.
- **3 ad creatives** — output of the second run (skill-based) against Gymshark, one per top featured product.
- **20-second polling wait** — the skill's interval for checking whether fal.ai has finished generating requested images.
- **10:32** — total lesson runtime.

## Pitfalls

- **Shopify JSON endpoint blocked** — the Gymshark scrape hit a blocked `get initial` JSON endpoint; Claude Code worked around it by switching to a web fetch of the product pages instead. Expect target sites to occasionally resist scraping and plan for a fallback path.
- **New skills don't show up mid-session** — after Claude Code finishes building a skill, you must start a *new* session before the slash command (e.g. `/ad creation`) appears in autocomplete.
- **Agent may call bad URLs while researching** — while building the skill, Claude Code hit some invalid documentation URLs; the instructor let it self-correct rather than intervening, which worked but is worth watching for.

## Related Lessons

- [[432 - 2 - Claude Code Workspace Setup]] — the lesson just before this one; sets up the GitHub login and Claude Code workspace this lesson builds on.
- [[434 - 4 - Claude Code & Meta Ads]] — the lesson just after this one; extends the API-connection pattern to a Facebook/Meta Ads dashboard using a Facebook Ads API key.

## Resources / Links

**Links**
- [https://docs.google.com/document/d/17n-1RObHemPusv2lXf3EaZp9RH98OEmNPX3sStewBYQ/edit?usp=sharing](https://docs.google.com/document/d/17n-1RObHemPusv2lXf3EaZp9RH98OEmNPX3sStewBYQ/edit?usp=sharing)
- [https://drive.google.com/file/d/1uuXpEIUX0vo1tK4D01pH03GJHkxbCZkj/view?usp=sharing](https://drive.google.com/file/d/1uuXpEIUX0vo1tK4D01pH03GJHkxbCZkj/view?usp=sharing)
- [https://opencode.ai/download](https://opencode.ai/download)
- [https://fal.ai/](https://fal.ai/)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2159641070/posts/2195708745._
