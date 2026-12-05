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
  lesson_number: 399
  module: "E-Com Email Marketing Agency [BUSINESS MODEL]"
  position_in_module: 50
  title: "WORKFLOW: AI Content Calendar Generator"
  duration: "2:59"
  duration_seconds: 179
  video_host: "wistia"
  media_id: "hgvjp9ci78"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158294141/posts/2189335510"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[398 - WORKFLOW Email Campaign Generator]]"
  - "[[400 - WORKFLOW AI Product Photoshoot Generator]]"
display_name: "WORKFLOW: AI Content Calendar Generator"
summary: "Lucas walks through a short automation that turns a brand-details form into a finished email marketing content calendar: an AI agent drafts the calendar, a workflow writes it into a two-tab Google Sheet, files it in the right Drive folder, and pings Slack when it's ready."
module_dir: "11 - E-Com Email Marketing Agency [BUSINESS MODEL]"
prev: "[[398 - WORKFLOW Email Campaign Generator]]"
next: "[[400 - WORKFLOW AI Product Photoshoot Generator]]"
concepts: ["[[Google Drive]]", "[[Google Sheets]]", "[[OpenRouter]]", "[[Slack]]"]
tags: [ai-assisted-agency, client-ascension, e-com-email-marketing, content-calendar, workflow-automation, google-sheets]
---

# 399 - WORKFLOW AI Content Calendar Generator

## TL;DR

Lucas walks through a short automation that turns a brand-details form into a finished email marketing content calendar: an AI agent drafts the calendar, a workflow writes it into a two-tab Google Sheet, files it in the right Drive folder, and pings Slack when it's ready. It's a quick demo, not a build tutorial — watch the full video only if you need to see the sheet layout on screen.

## What This Lesson Teaches

After this lesson you can operate (not build) a tool that replaces manual campaign-calendar planning: fill in a brand's basics, submit, and get a client-ready, fully detailed email content calendar in a shared Google Sheet within seconds instead of hours of manual work.

## The Play

1. Have prerequisite accounts/keys ready before use: a Perplexity API key, an OpenRouter API key, a Google login (for Sheets and Drive), and Slack — all covered in earlier setup lessons.
2. Fill out the campaign request form with brand name, brand website, industry and niche, whether it's an existing client, personalization notes (e.g. an upcoming product launch), and upcoming key dates.
3. Submit the form — the AI agent generates a full content calendar automatically.
4. Code nodes in the workflow format and parse the agent's output.
5. The workflow creates a new spreadsheet containing two sheets: "calendar" and "summary."
6. It splits and prepares the generated rows, then writes them onto the calendar sheet, and aggregates the results back together.
7. It checks whether the brand is a returning client: if yes, it finds their existing Drive folder and moves the sheet there; if no, it creates a new folder first.
8. It sends a Slack notification with a link to the finished calendar.
9. To go live, grab the production URL from the workflow and flip it to live status.

## Tools & Stack

- **Perplexity API** — key required for the agent step that researches/generates calendar content.
- **OpenRouter** — API key providing the model access behind the AI agent.
- **Google Sheets** — output destination; the workflow builds a "calendar" and a "summary" sheet per brand.
- **Google Drive** — stores each generated calendar in a per-client folder, reusing an existing folder for returning clients.
- **Slack** — sends the completion notification with a link to the calendar.

## Numbers & Benchmarks

- **2:59** — total runtime of this demo video.
- No conversion, pricing, or output-volume figures were cited in this lesson.

## Related Lessons

- [[398 - WORKFLOW Email Campaign Generator]] — the lesson just before this one in sequence
- [[400 - WORKFLOW AI Product Photoshoot Generator]] — the lesson just after this one in sequence

## Resources / Links

**Links**
- [https://drive.google.com/file/d/1hh8zgvHts64yWj30VcwPhP6QOlos_DVd/view?usp=drive_link](https://drive.google.com/file/d/1hh8zgvHts64yWj30VcwPhP6QOlos_DVd/view?usp=drive_link)
- [https://ai.clientascension.com](https://ai.clientascension.com)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158294141/posts/2189335510._
