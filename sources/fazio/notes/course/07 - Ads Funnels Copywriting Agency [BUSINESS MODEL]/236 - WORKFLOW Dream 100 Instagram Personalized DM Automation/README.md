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
  lesson_number: 236
  module: "Ads/Funnels/Copywriting Agency [BUSINESS MODEL]"
  position_in_module: 26
  title: "WORKFLOW: Dream 100 Instagram Personalized DM Automation"
  duration: "5:03"
  duration_seconds: 303
  video_host: wistia
  media_id: a6kcbws98v
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158354620/posts/2189334740"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[235 - WORKFLOW VSL Funnel Writer Agent]]"
  - "[[237 - WORKFLOW Webinar Funnel Generator Agent]]"
display_name: "WORKFLOW: Dream 100 Instagram Personalized DM Automation"
summary: "A short walkthrough of an automated build that turns a manually-curated list of Dream 100 Instagram accounts into ready-to-send, personalized DM drafts — pulling each account's latest post, having AI read the image or caption, and writing a tailored opener back into a Google Sheet."
module_dir: "07 - Ads Funnels Copywriting Agency [BUSINESS MODEL]"
prev: "[[235 - WORKFLOW VSL Funnel Writer Agent]]"
next: "[[237 - WORKFLOW Webinar Funnel Generator Agent]]"
concepts: ["[[Apify]]", "[[ChatGPT]]", "[[Google Sheets]]"]
tags: [ai-assisted-agency, client-ascension, dream-100, automation, instagram-outreach]
---

# 236 - WORKFLOW Dream 100 Instagram Personalized DM Automation

## TL;DR

A short walkthrough of an automated build that turns a manually-curated list of Dream 100 Instagram accounts into ready-to-send, personalized DM drafts — pulling each account's latest post, having AI read the image or caption, and writing a tailored opener back into a Google Sheet. Watch the video if you want to see the node-by-node build; this note covers the setup order and what to edit before running it.

## What This Lesson Teaches

After this lesson you can stand up a workflow that takes a hand-picked list of Instagram prospects and outputs a personalized outreach message for each one, ready for manual review and sending — without writing each DM yourself.

## The Play

1. Copy the provided Google Sheet template (columns: account, full name, biography, message) into your own Drive.
2. Manually fill in the account list — up to 100 Dream 100 creators you've already qualified and built deliverables for. The instructor stresses this must stay manual, not bulk-imported.
3. Connect the sheet and your Apify account to their respective nodes; confirm the correct document and sheet name are selected.
4. Run the workflow — either manually or via the schedule trigger (default: every 24 hours, adjustable or removable).
5. The workflow scrapes each account's Instagram profile and most recent post via an Apify actor.
6. It aggregates the profile and post data, then branches by post type: an image post is downloaded and sent to ChatGPT for a visual description; a video/other post uses its caption text instead.
7. That description or caption feeds a DM-writing AI step configured by a JSON system message.
8. Before running for real, edit the JSON: your booking link (replacing the cal.com placeholder), your primary service, and your sign-off name — the sign-off must be changed in two places, including "sentence five" of the system message.
9. The finished personalized DM is written back into the Message column for manual review and sending.

## Tools & Stack

- **Google Sheets** — holds the Dream 100 input list and receives each generated DM.
- **Apify** — runs an actor that scrapes each account's Instagram profile and recent post data.
- **ChatGPT** — describes downloaded images from image posts, and writes the personalized DM from a JSON-configured system prompt.
- **cal.com** — the placeholder booking-link service in the DM template; swap in your own scheduling link.

## Numbers & Benchmarks

- **~100 accounts** — the Dream 100 list size the sheet and workflow are sized for.
- **Every 24 hours** — the default schedule-trigger interval; can be changed or bypassed for manual runs.
- **"Sentence five"** — where the sign-off name must be edited inside the AI agent's system message (a second edit, separate from the general settings field).

## Pitfalls

- **Skipping manual curation** — the account list must be people you've deliberately chosen and already prepared deliverables for, not a scraped or bulk-imported list; treating it as a numbers game defeats the point of Dream 100 outreach.
- **Leaving the default sign-off** — the system message ships with the instructor's own name ("Lucas"); missing either edit location sends drafts signed with the wrong name.
- **Not reconnecting accounts before running** — Google Sheets and Apify nodes need their own account connections and the right document/sheet selected, or the workflow has nothing to read from or write to.

## Related Lessons

- [[235 - WORKFLOW VSL Funnel Writer Agent]] — previous lesson in the WORKFLOW automation sequence.
- [[237 - WORKFLOW Webinar Funnel Generator Agent]] — next lesson in the WORKFLOW automation sequence.
- [[080 - Creating a Dream 100 Lead List]] — the lesson on building the target list this automation consumes.

## Resources / Links

**Links**
- [https://drive.google.com/file/d/1ee4R95QKNGArQAsA75f6QiirOaLayVEv/view?usp=drive_link](https://drive.google.com/file/d/1ee4R95QKNGArQAsA75f6QiirOaLayVEv/view?usp=drive_link)
- [https://ai.clientascension.com](https://ai.clientascension.com)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158354620/posts/2189334740._
