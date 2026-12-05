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
  lesson_number: 314
  module: "AI Automation Agency [BUSINESS MODEL]"
  position_in_module: 16
  title: "16 - Onboarding Process"
  duration: "40:56"
  duration_seconds: 2456
  video_host: wistia
  media_id: la0hpduqd0
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843062/posts/2192469323"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[313 - 15 - Sales - Example Scoping Call]]"
  - "[[315 - 17 - Client Management]]"
display_name: 16 - Onboarding Process
summary: "A signed client is onboarded through three linked pieces: a Make.com workflow firing on signature, a long structured intake form, and a 45–60 minute onboarding call."
module_dir: "09 - AI Automation Agency [BUSINESS MODEL]"
prev: "[[313 - 15 - Sales - Example Scoping Call]]"
next: "[[315 - 17 - Client Management]]"
concepts: ["[[Airtable]]", "[[GoHighLevel]]", "[[OpenRouter]]", "[[PandaDoc]]", "[[Slack]]"]
tags: [ai-assisted-agency, client-ascension, onboarding, automation, make-com, client-management]
---

# 314 - 16 - Onboarding Process

## TL;DR

A signed client is onboarded through three linked pieces: a Make.com workflow firing on signature, a long structured intake form, and a 45–60 minute onboarding call. The instructor walks his live Make scenario and Airtable form on screen, so watch the video for field-by-field layout; this note captures the sequence.

## What This Lesson Teaches

After this lesson you can build a repeatable onboarding pipeline: fires on signature, collects every credential and detail fulfillment needs in one form pass, and runs a structured call that locks in access, scope, and a timeline without chasing the client afterward.

## The Play

1. **Trigger on signature.** Make.com detects the signed contract, posts a Slack alert, creates the client record, sends the onboarding email.
2. **Onboarding email** asks three things — the form (warn it takes real time, not 15 minutes), the call, and the Slack channel — and attaches the signed agreement.
3. **Auto-provision the workspace**: a private Slack channel (agency × client), a Drive folder set (client, documentation, optional "rag" folder for later feeding transcripts to a vector store), and a CRM update to closed/customer.
4. **Form Parts 1–2**: basic details and teammate emails for Slack Connect, then offer specifics — package names/prices, setter/closer contacts, hours/time zone, and a branch on existing PandaDoc contract templates.
5. **Form Part 3 collects access**, tool by tool: Airtable team plan, Slack workspace admin (needed to build bots), Make or n8n account, CRM login, OpenRouter key ($10, auto top-up), ChatGPT key only if needed for GPT Assistants, the sales tech stack across nine categories, team Slack IDs via annotated screenshots, and a Loom-guided blueprint import linking Slack/Drive to Make.
6. **Close with a focusing question**, adapted from Gary Keller's *The One Thing*: the single outcome that, if hit, makes everything else easier or unnecessary — a hedge against losing what the client cares about between sales and fulfillment.
7. **Run the onboarding call.** Go line by line through the form, dig deeper into anything feeding a deliverable directly (target market for GTM, edge cases for chatbot prompts), clear two-factor access live, and record it (Fathom) to feed the transcript plus form answers into Claude/GPT for a first-draft prompt or brief.
8. **Scope in detail** — only for a new niche or unfamiliar software: split the operation into departments, map every activity, mark which steps become one automation each (shown as swim lanes in Lucidchart).
9. **Close with a week-by-week roadmap**, call cadence, finish date, and how hiccups get flagged.

## Tools & Stack

- **Make.com** — primary automation engine since 2021–2022; n8n as fallback.
- **Airtable** — onboarding form builder and record store.
- **Slack** — client channel; workspace admin needed to build bots.
- **PandaDoc** — contract templates and signing.
- **OpenRouter** — one key for most LLMs; $10 balance, auto top-up.
- **ChatGPT API** — only when the build uses GPT Assistants.
- **Close CRM / GoHighLevel** — depending on client's stack.
- **Fathom** — records/transcribes the onboarding call.
- **Lucidchart** — swim-lane diagrams for detailed scoping.
- **Frame.io** — content/video-review clients.
- **Skool** — webhook-added for coaching clients.

## Scripts / Templates / Prompts

The onboarding email is shown, not read verbatim: welcome, point-of-contact line, then three numbered asks, with an upfront warning that the form is long so the client doesn't quit partway. The Slack bot message repeats the same asks more briefly. The access section is meant to be copied near-verbatim, tool by tool — the exact phrasing is called out as what lowers resistance to a long ask list. Full text is in the transcript.

## Numbers & Benchmarks

- **45–60 min** — typical onboarding call, repeat niche/stack.
- **2–3 hours** — first call in a new niche or unfamiliar software, for detailed scoping.
- **45 min minimum** — time clients are told to set aside for the form (over-warned so no one rushes it).
- **$10** — OpenRouter starting balance, auto top-up on.
- **4 minimum automated actions** on signature (Slack, PM update, email, CRM), plus a 5th+ per extra tool workspace needed.
- **9 tool categories** in the sales-tech-stack question (payment, contracts, booking, transcription, texting, forms, email marketing, newsletters, funnels).

## Pitfalls

- **Not automating initial setup** — an agency onboarding manually has no skin in the game.
- **Vague form questions** ("tell me about your business") — produce unusable answers.
- **Skipping two-factor on the call** — means a second call within a week just for access.
- **No documented process or roadmap** — clients notice when you're winging it.
- **Building onboarding infra before a single client** — generate leads first.

## Related Lessons

- [[313 - 15 - Sales - Example Scoping Call]] — the sales-side scoping call preceding signature and onboarding.
- [[315 - 17 - Client Management]] — what follows onboarding once the engagement is running.

## Resources / Links

**Links**
- [https://drive.google.com/drive/folders/1vad8UYv-riNTITgrVELIcHEZN_1Yhvt4?usp=sharing](https://drive.google.com/drive/folders/1vad8UYv-riNTITgrVELIcHEZN_1Yhvt4?usp=sharing)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843062/posts/2192469323._
