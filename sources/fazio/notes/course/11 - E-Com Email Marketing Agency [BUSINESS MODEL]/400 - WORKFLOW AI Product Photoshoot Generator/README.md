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
  lesson_number: 400
  module: "E-Com Email Marketing Agency [BUSINESS MODEL]"
  position_in_module: 51
  title: "WORKFLOW: AI Product Photoshoot Generator"
  duration: "6:03"
  duration_seconds: 363
  video_host: "wistia"
  media_id: "887wd9js2m"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158294141/posts/2189335914"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[399 - WORKFLOW AI Content Calendar Generator]]"
  - "[[401 - Quick intro by Andre Haykal Jr]]"
display_name: "WORKFLOW: AI Product Photoshoot Generator"
summary: "Lucas walks through an automation that turns one uploaded product photo into a five-image AI photoshoot using Google's Nano Banana model, then auto-organizes the results into a client's Google Drive folder with a Slack alert."
module_dir: "11 - E-Com Email Marketing Agency [BUSINESS MODEL]"
prev: "[[399 - WORKFLOW AI Content Calendar Generator]]"
next: "[[401 - Quick intro by Andre Haykal Jr]]"
concepts: ["[[Google Drive]]", "[[Slack]]"]
tags: [ai-assisted-agency, client-ascension, ai-image-generation, workflow-automation, product-photography, ecom-email-marketing]
---

# 400 - WORKFLOW AI Product Photoshoot Generator

## TL;DR

Lucas walks through an automation that turns one uploaded product photo into a five-image AI photoshoot using Google's Nano Banana model, then auto-organizes the results into a client's Google Drive folder with a Slack alert. It's a build walkthrough, not a strategy lesson — watch the video if you're wiring the workflow yourself, since the exact node names and credential fields matter more than the prose here.

## What This Lesson Teaches

After this lesson a builder can assemble an end-to-end n8n-style workflow that takes a single product image plus a short brand brief and outputs five distinct, on-brand photoshoot scenes — fully AI-generated — ready to drop into ads or email campaigns, with zero manual photo editing.

## The Play

1. Create an ImgBB (imgbb.com) account and API key under the account/API page; paste it into the "Upload original image to ImgBB" node's credential field.
2. Create a fal.ai account (Google sign-in works) — the captions render the name as "file.ai," but the service is fal.ai. Under Account > API Keys, add a key, then build one Header Auth credential (name it "Authorization") holding that key and apply it to all three fal.ai calls in the workflow: Create Image, Get Status, and Get URL Image. The Get URL Image call is a plain GET request and needs no further setup.
3. Also connect Google Drive, Slack, Perplexity, and OpenRouter credentials, plus a separate OpenAI API key (from platform.openai.com > Settings > API Keys) for the image-analysis step.
4. Fill in the intake form: brand name, brand website, brand niche, photo shoot goals, any additional context, whether this is an existing client (yes/no), and the product photo itself (PNG preferred).
5. The workflow uploads the photo to ImgBB, then sends it to OpenAI to analyze and describe what's actually in the image.
6. A "photo shoot research agent" researches the brand and product, then proposes five distinct photoshoot scene concepts.
7. The five scenes are split apart and looped: each goes to fal.ai to generate an image, the workflow waits 60 seconds, then polls job status — if complete, it pulls the image URL; if not, it waits another 60 seconds and checks again.
8. Each finished image uploads to Google Drive, and the five results are aggregated into one batch.
9. The workflow checks whether the brand is a new or returning client — a new client gets a folder created first — then loops through moving all five files into that folder.
10. A Slack notification fires with a link to the Drive folder holding the finished photoshoot.
11. To go live: toggle the workflow Active and point the intake form at the generated production URL.

## Tools & Stack

- **ImgBB** — free image host; stores the uploaded product photo and each generated scene so later nodes can reference them by URL.
- **fal.ai** — hosts the Nano Banana model; its Create Image / Get Status / Get URL Image endpoints do the actual scene generation.
- **Google's Nano Banana** — the image-generation model itself, called out as excelling at preserving exact product dimensions, logos, and on-product text between input and output.
- **OpenAI API** — used only for the "analyze image" step, describing the uploaded product photo before scene generation begins.
- **Google Drive** — final storage, organized into a folder per client.
- **Slack** — delivers the completion notification with the Drive link.
- **Perplexity, OpenRouter** — connected as credentials for the workflow but not detailed step-by-step in this lesson.

## Numbers & Benchmarks

- **5** — photoshoot scene concepts the research agent generates and renders per run.
- **60 seconds** — the poll interval the loop waits before checking (and re-checking) fal.ai's image-generation job status.

## Related Lessons

- [[399 - WORKFLOW AI Content Calendar Generator]] — previous workflow lesson in this module's AI-automation run.
- [[401 - Quick intro by Andre Haykal Jr]] — next lesson.

## Resources / Links

**Links**
- [https://drive.google.com/file/d/1YT29l8dnGAtH_61chL8OiKxzqVs4uLnk/view?usp=drive_link](https://drive.google.com/file/d/1YT29l8dnGAtH_61chL8OiKxzqVs4uLnk/view?usp=drive_link)
- [https://ai.clientascension.com](https://ai.clientascension.com)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158294141/posts/2189335914._
