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
  lesson_number: 397
  module: "E-Com Email Marketing Agency [BUSINESS MODEL]"
  position_in_module: 48
  title: "WORKFLOW: Email Flow Writer"
  duration: "4:28"
  duration_seconds: 268
  video_host: wistia
  media_id: qmlu2kd914
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158294141/posts/2189335482"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[396 - Different Types of Segmentation]]"
  - "[[398 - WORKFLOW Email Campaign Generator]]"
display_name: "WORKFLOW: Email Flow Writer"
summary: Lucas walks through a done-for-you automation that turns a single intake form into a full set of written e-com email flows for a client — researched, drafted, and filed in Google Drive without a human copywriter touching it.
module_dir: "11 - E-Com Email Marketing Agency [BUSINESS MODEL]"
prev: "[[396 - Different Types of Segmentation]]"
next: "[[398 - WORKFLOW Email Campaign Generator]]"
concepts: ["[[Google Docs]]", "[[Google Drive]]", "[[OpenRouter]]", "[[Perplexity]]", "[[Slack]]"]
tags: [ai-assisted-agency, client-ascension, email-flows, ecommerce-email-marketing, workflow-automation]
---

# 397 - WORKFLOW Email Flow Writer

## TL;DR

Lucas walks through a done-for-you automation that turns a single intake form into a full set of written e-com email flows for a client — researched, drafted, and filed in Google Drive without a human copywriter touching it. It's a short demo/walkthrough lesson, not a build tutorial: watch the full video if you need to see the actual n8n canvas, this note is enough if you just need the shape of the workflow and its inputs/outputs.

## What This Lesson Teaches

After this lesson you can operate (not build) a workflow that takes basic client info and returns seven complete, ready-to-send email flow drafts in Google Docs, organized into that client's Drive folder, with a Slack ping when it's done — replacing the need to hire or brief a flow copywriter for a new e-com email client.

## The Play

1. Submit the intake form: brand name, website, industry/niche, whether they're an existing client, and any personalization notes.
2. A research agent (Perplexity) pulls detailed brand research; Lucas notes you should sanity-check this output against what you already know about the brand.
3. An AI writer drafts seven flows from that research, built on Max Durovic's copywriting frameworks: welcome, cart abandon, checkout abandon, browse abandon, post-purchase, site abandon, and win-back.
4. Each flow is converted from markdown into its own Google Doc.
5. Code nodes aggregate the resulting Doc IDs.
6. The workflow branches on the "existing client?" answer: yes routes to that client's existing folder (found inside a Drive folder that must be named `clients`); no creates a new folder for them.
7. Further code-node processing preps the IDs/docs, then all seven files are moved into the correct client folder.
8. A formatted Slack message fires, confirming setup is complete with a link to the new folder (named after the brand).
9. To run it live: fill in your own account credentials, flip the workflow to active, and grab the form's production URL — from then on, every new client is just a form submission away from a finished flow set.

## Tools & Stack

- **OpenRouter** — LLM access powering the research and writing agents.
- **Perplexity** — dedicated brand-research step before any copy is written.
- **Markdown-to-Google-Docs step ("MD2 Docs")** — converts each generated flow into a formatted Google Doc.
- **Google Drive** (OAuth) — client folder structure; requires a top-level folder literally named `clients`.
- **Slack** — completion notification with a link to the finished folder.

## Numbers & Benchmarks

- **7 flows per client** — welcome, cart abandon, checkout abandon, browse abandon, post-purchase, site abandon, win-back; generated in one run.
- **6–8 emails** — length Lucas gives specifically for the cart-abandon sequence within that set.
- **A few minutes** — turnaround time from form submission to all seven flows sitting finished in Drive.
- **"90% of the way there"** — Lucas's own estimate of how much of flow creation/setup this automation handles; design and final copy placement are left as the remaining human step.

## Pitfalls

- **Skipping the research check** — Lucas explicitly verified the Perplexity brand research against what he already knew before trusting it; treat the AI research step as a draft to confirm, not a fact.
- **Wrong Drive structure** — the existing-client branch depends on a Drive folder named exactly `clients`; without it the folder-matching logic has nothing to search.

## Related Lessons

- [[396 - Different Types of Segmentation]] — the lesson just before this one in sequence
- [[398 - WORKFLOW Email Campaign Generator]] — the lesson just after this one; Lucas flags it directly as "what we're working on next"

## Resources / Links

**Links**
- [https://drive.google.com/file/d/1z7JYvmulvVx9ooJiLzsuN7eZXOfxUY36/view?usp=drive_link](https://drive.google.com/file/d/1z7JYvmulvVx9ooJiLzsuN7eZXOfxUY36/view?usp=drive_link)
- [https://ai.clientascension.com](https://ai.clientascension.com)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158294141/posts/2189335482._
