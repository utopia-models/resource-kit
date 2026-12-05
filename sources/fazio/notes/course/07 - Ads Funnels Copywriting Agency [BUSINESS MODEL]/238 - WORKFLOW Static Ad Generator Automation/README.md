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
  lesson_number: 238
  module: "Ads/Funnels/Copywriting Agency [BUSINESS MODEL]"
  position_in_module: 28
  title: "WORKFLOW: Static Ad Generator Automation"
  duration: "3:54"
  duration_seconds: 234
  video_host: wistia
  media_id: "8oatewtc4i"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158354620/posts/2189334976"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[237 - WORKFLOW Webinar Funnel Generator Agent]]"
  - "[[239 - WORKFLOW Social Media Pain Point Scraper & Ad Script Generator]]"
display_name: "WORKFLOW: Static Ad Generator Automation"
summary: Lucas walks through a short, ready-to-use automation that turns a client intake form into three finished static ad images.
module_dir: "07 - Ads Funnels Copywriting Agency [BUSINESS MODEL]"
prev: "[[237 - WORKFLOW Webinar Funnel Generator Agent]]"
next: "[[239 - WORKFLOW Social Media Pain Point Scraper & Ad Script Generator]]"
concepts: ["[[Google Drive]]", "[[Slack]]"]
tags: [ai-assisted-agency, client-ascension, static-ads, ad-generation, gpt-image-1, workflow-automation]
---

# 238 - WORKFLOW Static Ad Generator Automation

## TL;DR

Lucas walks through a short, ready-to-use automation that turns a client intake form into three finished static ad images. An AI agent researches the client and drafts three ad concepts (psychology framework, headline, subheadline, body copy, CTA each), and an image model renders each concept into a static ad that lands in the client's Google Drive folder. This is a demo/walkthrough, not a build tutorial — watch it if you want to see the workflow run end to end; this note is enough if you just need the shape of it.

## What This Lesson Teaches

How to turn a handful of client-supplied brand facts into three ready-to-post static ad creatives with no manual copywriting or design work, using one linked automation run.

## The Play

1. Collect client inputs through a form: business name, service description, website, target audience, key benefits, brand style, primary brand colors (hex codes or plain color names both work), and a returning-client yes/no flag.
2. Pass that form data to an AI agent that drafts ad concepts. The agent has SERP API access so it can pull in live Google search context about the client's business and website.
3. The agent returns one JSON object containing three separate ad prompts, each carrying a psychology framework, headline, subheadline, body copy, and CTA.
4. Split the JSON into three items and aggregate them.
5. Feed each item's image prompt into an image-generation step — one per prompt (image prompt 0, 1, 2) — to produce three distinct ad-image variations.
6. Run final setup: check the returning-client flag from the original form.
7. Branch on that flag — search for the existing client folder or create a new one — then upload the finished ads to that client's Google Drive folder.
8. Send a success response; optionally fire a Slack notification at the end.

## Tools & Stack

- **SERP API** (serpapi.com) — Google Search API the ad-concept agent uses to pull real context on the client's business and site; register on the site and add the API key to use it.
- **GPT Image 1** — the image-generation model used to render each ad. Lucas calls it currently the best option for following detailed, prompted variants and rendering text accurately on the image.
- **Google Drive** — output destination; ads are filed into a per-client folder, created fresh for new clients or reused for returning ones.
- **Slack** — optional end-of-run notification.

## Numbers & Benchmarks

- **3 ad variations per run** — the workflow always produces three distinct concepts/images from a single form submission, one per split prompt.
- **8 form inputs** — business name, service description, website, target audience, key benefits, brand style, primary brand colors, returning-client flag; this is the entire data surface driving the output.
- **3:54 runtime** — length of this walkthrough lesson itself, reflecting how short the underlying workflow is compared to others in the module.

## Related Lessons

- [[237 - WORKFLOW Webinar Funnel Generator Agent]] — the lesson just before this one in sequence
- [[239 - WORKFLOW Social Media Pain Point Scraper & Ad Script Generator]] — the lesson just after this one in sequence

## Resources / Links

**Links**
- [https://drive.google.com/file/d/1EJHdN8zkZ_Sv8WmoWRRaS7Y2gm_-_5bO/view?usp=sharing](https://drive.google.com/file/d/1EJHdN8zkZ_Sv8WmoWRRaS7Y2gm_-_5bO/view?usp=sharing)
- [https://ai.clientascension.com](https://ai.clientascension.com)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158354620/posts/2189334976._
