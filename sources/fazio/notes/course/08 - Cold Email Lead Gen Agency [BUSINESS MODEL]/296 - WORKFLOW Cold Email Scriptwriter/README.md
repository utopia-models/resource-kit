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
  lesson_number: 296
  module: "Cold Email Lead Gen Agency [BUSINESS MODEL]"
  position_in_module: 31
  title: "WORKFLOW: Cold Email Scriptwriter"
  duration: "8:29"
  duration_seconds: 509
  video_host: "wistia"
  media_id: "qsf8jmwli3"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158376210/posts/2189335086"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[295 - WORKFLOW Cold Email Mass Personalizer Workflow]]"
  - "[[297 - WORKFLOW Booked Meeting Notification + Prospect Research Doc Creator]]"
display_name: "WORKFLOW: Cold Email Scriptwriter"
summary: Lucas walks through an importable workflow that turns a CSV of leads into a personalized, multi-email cold outreach sequence per prospect, at scale.
module_dir: "08 - Cold Email Lead Gen Agency [BUSINESS MODEL]"
prev: "[[295 - WORKFLOW Cold Email Mass Personalizer Workflow]]"
next: "[[297 - WORKFLOW Booked Meeting Notification + Prospect Research Doc Creator]]"
concepts: ["[[Cold Email]]", "[[Google Sheets]]", "[[OpenRouter]]", "[[Perplexity]]", "[[Slack]]"]
tags: [ai-assisted-agency, client-ascension, cold-email, workflow-automation, lead-personalization, n8n]
---

# 296 - WORKFLOW Cold Email Scriptwriter

## TL;DR

Lucas walks through an importable workflow that turns a CSV of leads into a personalized, multi-email cold outreach sequence per prospect, at scale. It's the "mass personalization" counterpart to the simpler Client Ascension AI Dashboard template tool — use this one for large lead lists, not for one generic template.

## What This Lesson Teaches

After this lesson, the viewer can deploy a workflow that takes a lead-list CSV plus a short offer brief and returns a spreadsheet where every prospect gets their own researched, three-email A/B/C-tested sequence, without writing each email by hand.

## The Play

1. Connect the four required accounts: Google Sheets, OpenRouter, Perplexity (its own API key), and Slack.
2. Flip the workflow's "Active" toggle so submitting the campaign-request form triggers the run.
3. Fill out the form: name, title, product/service description, value proposition, company website, and the lead-list CSV upload.
4. The workflow normalizes the CSV, merges it with the form data, and creates a fresh spreadsheet named "Cold Email Campaigns" plus the run's date/time.
5. It generates the base email sequence from a bank of 30 of Christian's prior cold-email scripts plus a written breakdown of what makes a cold email good. An output parser splits the result into structured fields: email number, timing, subject suggestion, body, CTA framework, key elements, personalization.
6. A prospect-research agent uses Perplexity to research each prospect (demo case: a law firm), pulling conversation starters, a personalization angle, and likely objections tied to the service being pitched.
7. A first-line writer agent turns that research into a personalized opening line per prospect.
8. The workflow generates three A/B/C variants of the sequence per prospect.
9. Everything is formatted into the output CSV: prospect name, email, company, and the personalized copy for each sequence step and variant.
10. It loops this sequence once per CSV row, so a hundred-lead list produces a hundred personalized sequences.
11. On completion, it posts a Slack notification with a link to the finished document.
12. To deploy: import the workflow JSON, connect all four integrations, set it live, and test with a one-contact CSV through the form's production URL before running a real list.

## Tools & Stack

- **n8n** — the workflow platform (JSON import/export, node build, "Active" toggle, production form URL).
- **Google Sheets** — destination for the generated campaign spreadsheet.
- **OpenRouter** — model routing for the generation/parsing steps.
- **Perplexity** — powers the prospect-research agent; needs its own API key.
- **Slack** — completion notification with a link to the finished sheet.
- **Client Ascension AI Dashboard** — simpler alternative (separate video, Christian) for one non-personalized template rather than mass-personalizing a full list.

## Scripts / Templates / Prompts

No prompt text is shown or read verbatim; the instructions live inside the imported workflow (the 30-script bank and the "how to write a good cold email" breakdown are referenced, not displayed). The one generated example shown is a law-firm opening line that leads with a specific researched stat before a curiosity-driven pivot to the pitch — e.g. citing a finding on attorneys' billable-time split. The rest of the generated CSV is visually garbled in the walkthrough and unreliable to quote further; treat this as illustrative of structure, not a copyable script.

## Numbers & Benchmarks

- **30 example scripts** — size of the reference library the email-generation step draws its style from, authored by Christian.
- **3 variants (A/B/C)** — sequence variants generated per prospect for split-testing.
- **1-contact test CSV** — Lucas's recommended smoke-test size before a full list run.
- The "hundred hours saved per month" content-repurposing pitch and the attorney billable-time stat in the demo both belong to the illustrative example run (placeholder service, non-real prospects) — not validated outcomes of the workflow itself.

## Pitfalls

- **Skipping the single-contact test** — running a full list untested risks a broken step surfacing only after real leads are already processed.
- **Using this for small, non-personalized runs** — overkill for one template and a handful of sends; use the CA AI Dashboard instead.
- **Missing integration setup** — Google, Slack, Perplexity, and OpenRouter must be connected first or the relevant nodes error out (shown in red).
- **Treating the demo CSV as real data** — the walkthrough's lead list is example data, not real prospects; its output shouldn't be reused as-is.

## Related Lessons

- [[295 - WORKFLOW Cold Email Mass Personalizer Workflow]] — the lesson just before this one in sequence.
- [[297 - WORKFLOW Booked Meeting Notification + Prospect Research Doc Creator]] — the lesson just after this one in sequence.

## Resources / Links

**Links**
- [https://drive.google.com/file/d/1QERDPljOzHTEI-NJjxmpjokTiwVUX142/view?usp=drive_link](https://drive.google.com/file/d/1QERDPljOzHTEI-NJjxmpjokTiwVUX142/view?usp=drive_link)
- [https://ai.clientascension.com](https://ai.clientascension.com)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158376210/posts/2189335086._
