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
  lesson_number: 234
  module: "Ads/Funnels/Copywriting Agency [BUSINESS MODEL]"
  position_in_module: 24
  title: "WORKFLOW: Facebook Ad Library Analysis Automation"
  duration: "8:28"
  duration_seconds: 508
  video_host: "wistia"
  media_id: "gak8bs0y9q"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158354620/posts/2189334984"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[233 - WORKFLOW Funnel Copywriter]]"
  - "[[235 - WORKFLOW VSL Funnel Writer Agent]]"
display_name: "WORKFLOW: Facebook Ad Library Analysis Automation"
summary: A keyword-driven workflow scrapes the Facebook Ad Library via Apify, filters out small advertisers, routes each ad by type (video/image/text) into Gemini or ChatGPT to be rewritten for your own product, and logs it all to a Google Sheet.
module_dir: "07 - Ads Funnels Copywriting Agency [BUSINESS MODEL]"
prev: "[[233 - WORKFLOW Funnel Copywriter]]"
next: "[[235 - WORKFLOW VSL Funnel Writer Agent]]"
concepts: ["[[Apify]]", "[[Google Drive]]", "[[Google Sheets]]"]
tags: [ai-assisted-agency, client-ascension, facebook-ads, ad-library, automation, competitor-research]
---

# 234 - WORKFLOW Facebook Ad Library Analysis Automation

## TL;DR

A keyword-driven workflow scrapes the Facebook Ad Library via Apify, filters out small advertisers, routes each ad by type (video/image/text) into Gemini or ChatGPT to be rewritten for your own product, and logs it all to a Google Sheet. Watch in full to replicate the node config; this covers the sequence and API setup.

## What This Lesson Teaches

After this lesson you can build a pipeline that turns one keyword into a batch of competitor Facebook ads currently running (and getting traction), returning both raw ad data and AI-rewritten copy adapted to your product — ready for a copywriter or your own campaigns.

## The Play

1. Create an apify.com account (single sign-on) — the scraper behind the workflow.
2. Copy the "Facebook Ads Library Analyzer DB" Google Sheet template, keeping its headers.
3. An on-form-submission node collects a search keyword (example: "athletic greens").
4. Configure the Apify Ad Library Scraper node: build the query on Apify's scraper page (countries, language, platforms, active/inactive status, category, media type, from-date, result cap), generate JSON via "Manual" > JSON, paste into the node's input JSON.
5. In that JSON, delete the hardcoded keyword and swap in the dynamic keyword field from the form — otherwise every run repeats the same fixed search.
6. Run the scrape; a Wait node pauses ~10 seconds for Apify's dataset to save.
7. A "get dataset" node pulls the results (ad URL, text, image, etc.).
8. A filter node drops ads from pages with fewer than 1,000 likes, cutting noise from small advertisers.
9. A switch node branches remaining ads by type: video, image, or text.
10. Video: download from Facebook, upload to Google Drive, open a Gemini upload session, re-download from Drive and upload to Gemini, wait, then have Gemini describe the video against a detail prompt.
11. Image: download from Facebook, send straight to ChatGPT with a "describe the image, be comprehensive" instruction.
12. Text: send the ad text directly to the AI for analysis.
13. Every branch feeds the same rewrite step, then appends the result — page type/ID, name, URL, summary, rewritten copy, plus media-specific fields — to the sheet.
14. Loop until every filtered ad is processed; the sheet becomes your swipe file.

## Tools & Stack

- **Apify** — Facebook Ad Library scraper; source of raw ad data (apify.com).
- **Google Sheets** — destination database ("Facebook Ads Library Analyzer DB") for raw and rewritten ad data.
- **Google Drive** — holds the downloaded video as a hop between Facebook and Gemini's upload API.
- **Google Gemini** — analyzes/describes video ads; needs an API key from Google AI Studio.
- **Google AI Studio** — where the Gemini key is generated (Dashboard > API Keys > Create API Key).
- **ChatGPT (API)** — analyzes/describes image ads.

## Scripts / Templates / Prompts

The rewrite prompt, as the instructor describes its on-screen contents:

> "Your task is take an input as a script — JavaScript object — from an advertisement of the Facebook ad library and then summarize it and spin, repurpose, re-write the ad copy. You're doing this for [a] Siege Intelligence [context] — we're always looking at what our competitor advertisers are doing."

Image-analysis instruction sent to ChatGPT: *"what is in the image, be comprehensive."*

A further rule set sits below that line — extend it with your product/service details so rewrites target your brand. _(From captions of narration describing an on-screen prompt; verify exact wording against the video.)_

## Numbers & Benchmarks

- **100 ads** — default max-results-per-page on the Apify query; instructor's example run.
- **~10 seconds** — Wait-node delay for the Apify dataset to finish saving.
- **50 items** — ads returned for "athletic greens" (no country restriction, 100-result cap).
- **1,000+ page likes** — filter threshold to exclude small/low-credibility advertisers.
- **50 → 13** — ads remaining after the like-count filter, in the example run.
- **500 ads** — suggested cap if narrowing the search to one country (e.g. United States).

## Pitfalls

- **Leaving the Apify JSON's keyword hardcoded** — skip the swap and the workflow re-searches the same fixed term regardless of input.
- **Not filtering by page likes** — every matching ad includes noise from small pages with no signal of a winning ad.
- **Forgetting the API key on each Gemini/ChatGPT node** — upload session, video upload, and analysis each need their own key field filled in, or that branch fails.
- **Reusing default filters unmodified** — the example (all countries, 100 results) is a starting point; tune country, result count, and active/inactive status to your own use case.

## Related Lessons

- [[233 - WORKFLOW Funnel Copywriter]] — the lesson just before this one in sequence
- [[235 - WORKFLOW VSL Funnel Writer Agent]] — the lesson just after this one in sequence

## Resources / Links

**Links**
- [https://drive.google.com/file/d/1P_gsWRobab6740nYaYL5kbJ15KYGwBgJ/view?usp=drive_link](https://drive.google.com/file/d/1P_gsWRobab6740nYaYL5kbJ15KYGwBgJ/view?usp=drive_link)
- [https://ai.clientascension.com](https://ai.clientascension.com)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158354620/posts/2189334984._
