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
  lesson_number: 338
  module: "Content Marketing Agency [BUSINESS MODEL]"
  position_in_module: 19
  title: "WORKFLOW: Zoom Call > Multi Content Copywriter + Scheduler"
  duration: "9:15"
  duration_seconds: 555
  video_host: wistia
  media_id: u9n49u7kbf
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158376226/posts/2189336406"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[337 - Seedance 2.0 UGC Example Final Result]]"
  - "[[339 - WORKFLOW YouTube Script Creator]]"
display_name: "WORKFLOW: Zoom Call > Multi Content Copywriter + Scheduler"
summary: Walkthrough of an n8n build that turns one call transcript into four pieces of content — a YouTube script, a LinkedIn post, a Twitter/X post, and an email newsletter — each drafted, filed to Google Drive, sent to Slack for approval, and (once approved) queued for posting via Blotato or drafted in ConvertKit.
module_dir: "10 - Content Marketing Agency [BUSINESS MODEL]"
prev: "[[337 - Seedance 2.0 UGC Example Final Result]]"
next: "[[339 - WORKFLOW YouTube Script Creator]]"
concepts: ["[[Google Docs]]", "[[Google Drive]]", "[[Google Sheets]]", "[[OpenRouter]]", "[[Slack]]", "[[Zapier]]"]
tags: [ai-assisted-agency, client-ascension, n8n, workflow-automation, content-repurposing, social-scheduling]
---

# 338 - WORKFLOW Zoom Call Multi Content Copywriter + Scheduler

## TL;DR

Walkthrough of an n8n build that turns one call transcript into four pieces of content — a YouTube script, a LinkedIn post, a Twitter/X post, and an email newsletter — each drafted, filed to Google Drive, sent to Slack for approval, and (once approved) queued for posting via Blotato or drafted in ConvertKit. Watch it if you're wiring up this exact workflow; the synthesis below is enough if you just want the shape of the system.

## What This Lesson Teaches

After this lesson, the viewer can assemble an n8n pipeline that ingests a raw call transcript — either automatically from a Zoom/Fathom call or pasted in manually — and fans it out into four platform-specific drafts with a human approval gate before anything gets scheduled, instead of retyping the same call into four different content formats by hand.

## The Play

1. Trigger from two nodes: a **webhook** (automatic delivery) or **"when chat message received"** (pasting a transcript into n8n's chat panel manually).
2. For automation, bridge Fathom in with a two-step Zap: "new transcript created in Fathom" triggers "webhook by Zapier," which POSTs to your n8n webhook URL (production URL) with the transcript.
3. No Zapier budget? Just paste the transcript into n8n chat — same output, not hands-off.
4. A YouTube-script agent drafts the script (built on other creators' scripting know-how) using **Claude 3.7 Sonnet** via OpenRouter; a lighter node titles it with free **DeepSeek R1**.
5. **MD2Doc** converts the draft into a formatted Google Doc, filed into a dedicated Drive folder ("YouTube Scripts").
6. Slack notifies you it's ready — YouTube isn't auto-scheduled since the video still needs recording.
7. The run logs to a **Content Calendar** Google Sheet (columns: Platform, Date, Link).
8. Same chain for LinkedIn: draft, title, doc, "LinkedIn Posts" folder, Slack preview — this branch **waits for your approval**.
9. Approve and the post queues in **Blotato** for scheduling; decline and the run stops there.
10. Twitter/X follows the identical pattern: draft, title, doc, folder, approval, Blotato queue.
11. The newsletter agent writes copy, files it to "Newsletters," and asks for approval — but approval only creates a **draft in ConvertKit**, not a live send.
12. Setup checklist: four Drive folders (YouTube Scripts, LinkedIn Posts, Twitter Posts, Newsletters), a "Content Calendar" sheet, and authenticated OpenRouter, Google Docs/Drive, Slack, Blotato, and ConvertKit.

## Tools & Stack

- **n8n** — hosts and orchestrates the whole pipeline (webhook/chat triggers through to scheduling).
- **Fathom** — the instructor's call-recording/transcript tool; can't push transcripts directly, so it needs a Zapier bridge.
- **Zapier** — two-step zap connecting Fathom's "new transcript" event to the n8n webhook.
- **OpenRouter** — routes the model calls (Claude, DeepSeek) into n8n; must be authenticated same as other workflows.
- **Claude 3.7 Sonnet** — writes the YouTube script.
- **DeepSeek R1 (free tier)** — generates the video title, a lighter task that doesn't need a paid model.
- **MD2Doc** — converts the AI's markdown output into a formatted Google Doc.
- **Google Drive** — houses the four platform-specific output folders.
- **Google Sheets** — the "Content Calendar" log of platform, date, and doc link.
- **Slack** — delivers notifications and approval prompts.
- **Blotato** — third-party scheduling/posting service (community n8n node); supports Twitter, LinkedIn, Facebook, TikTok, Instagram, and Threads. Free tier exists; API access is described as affordable.
- **ConvertKit** — email platform; the newsletter is pushed into ConvertKit's drafts via an API key generated under Settings > API, not sent automatically.

## Pitfalls

- **Skipping the Fathom-to-Zapier bridge kills full automation.** Without it, you have to remember to paste each transcript in manually — it still works, just isn't hands-off.
- **YouTube output is never auto-scheduled.** Because the script still has to be recorded, that branch only notifies you in Slack rather than queuing anything.
- **A "no" in Slack silently ends the run.** LinkedIn, Twitter, and newsletter drafts wait for your approval before touching Blotato or ConvertKit — decline and nothing gets queued, no error, no retry.
- **The newsletter never actually sends.** Approval only creates a draft inside ConvertKit; you still have to go in and send it yourself.
- **Blotato and ConvertKit each need their own separate login/API key**, on top of OpenRouter, Google, and Slack — easy to forget one and have a silent failure partway through the chain.

## Related Lessons

- [[337 - Seedance 2.0 UGC Example Final Result]] — the lesson just before this one in sequence
- [[339 - WORKFLOW YouTube Script Creator]] — the lesson just after this one in sequence

## Resources / Links

**Links**
- [https://drive.google.com/file/d/1xoYPUPbS-GkShu55XblOK8IWKLV8sjsx/view?usp=drive_link](https://drive.google.com/file/d/1xoYPUPbS-GkShu55XblOK8IWKLV8sjsx/view?usp=drive_link)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158376226/posts/2189336406._
