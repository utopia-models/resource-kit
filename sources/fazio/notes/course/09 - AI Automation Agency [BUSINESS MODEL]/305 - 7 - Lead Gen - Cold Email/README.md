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
  lesson_number: 305
  module: "AI Automation Agency [BUSINESS MODEL]"
  position_in_module: 7
  title: "7 - Lead Gen - Cold Email"
  duration: "17:58"
  duration_seconds: 1078
  video_host: "wistia"
  media_id: "3ddlm6zsha"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843062/posts/2192469312"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[304 - 6 - Lead Gen - Ads]]"
  - "[[306 - 8 - Lead Gen - LinkedIn]]"
display_name: 7 - Lead Gen - Cold Email
summary: "Cold email is framed as a \"private ad network\" — cheap, scalable outreach aimed with precision because you own the contact data."
module_dir: "09 - AI Automation Agency [BUSINESS MODEL]"
prev: "[[304 - 6 - Lead Gen - Ads]]"
next: "[[306 - 8 - Lead Gen - LinkedIn]]"
concepts: ["[[Apify]]", "[[Apollo]]", "[[Clay]]", "[[Cold Email]]", "[[GoHighLevel]]", "[[Lead Gen]]", "[[LinkedIn Sales Navigator]]"]
tags: [ai-assisted-agency, client-ascension, cold-email, lead-generation, list-building, email-deliverability]
---

# 305 - 7 - Lead Gen - Cold Email

## TL;DR

Cold email is framed as a "private ad network" — cheap, scalable outreach aimed with precision because you own the contact data. The lesson covers the full loop: pick a selling angle, build and clean a scraped list, write a short problem-first email with light follow-up, then move every reply to a call fast.

## What This Lesson Teaches

The viewer can stand up a cold email pipeline end to end: a repeatable outreach angle, a verified decision-maker list via Apollo/Apify/Clay, copy that respects deliverability limits, and ready replies to the objections that stall a deal in the inbox.

## The Play

1. **Clarify your angle**: selling [solution] to [ICP] looking to solve [problem]/achieve [goal] so that they can focus on [X]. Write several angles per offer — the angle also drives copy, follow-ups, and list filters.
2. **Build your list.** Source decision-makers with Apollo, Findymail, ListKit, or LinkedIn Sales Navigator. Run an Apollo search URL through an Apollo scraper actor on Apify (up to 50,000 leads/run) into a spreadsheet (name, email, company, title, industry, city, state, country).
3. **Clean and verify** with NeverBounce, MillionVerifier, or Lead Magic. Status comes back valid/invalid/catch-all/unknown; send only to valid (cautiously, catch-all).
4. **Enrich for personalization** in Clay, pulling site/blog data and company signals via an AI scraping action the instructor calls "Collagent."
5. **Write a problem-focused email**: name a specific pain point, show proof you've solved it before, end with one clear next step (call or apply). Keep it short, about them not you, never say "AI agent" or "AI assistant."
6. **Write one to two follow-ups** — first at 3+ days, a second optionally at 5 days — instead of a long drip.
7. **Book calls, manage the inbox**: push every reply straight to a call, never negotiate over email, keep pre-written replies ready for repeat objections (price, "how does this work," commission-only, "how did you get my info," out-of-office, wrong person).

## Tools & Stack

- **Apollo** — primary source for decision-maker contact data by niche.
- **Findymail / ListKit** — alternative list-building tools.
- **LinkedIn Sales Navigator** — decision-maker sourcing.
- **Apify** — runs an Apollo scraper actor on a saved search URL, up to 50,000 leads/run.
- **NeverBounce / MillionVerifier** — email verification; instructor's older go-tos.
- **Lead Magic** — instructor's current preferred verifier; returns email status and mail provider.
- **Clay** — enrichment platform for personalization fields, including an AI scraping action the instructor calls "Collagent."

## Scripts / Templates / Prompts

The on-screen example email is explicitly not copy the instructor actually runs — a shape, not a swipe file. Structure: a short "question for [name/company]" subject line, an opener framing the prospect's likely pain point as a question, a one-line proof claim citing a similar client's before/after result, and a low-pressure close offering to explain how it was done. Objection replies follow the same logic — deflect the price question toward a call instead of a number, framing price as _"dependent on a number of different factors."_

_(Transcribed from host captions of spoken narration — verify exact wording against the source video before reusing.)_

## Numbers & Benchmarks

- **$200/month minimum** — floor for inboxes, domains, sending platform, and data to "run cold email with no issue."
- **$50–100/month** — achievable floor with optimized tool choices, per the instructor, though less capable.
- **~10 sends/day per inbox** — "safe limit" before an inbox risks getting burned (varies by Microsoft/Google/SMTP setup, not detailed further).
- **$1,000/month** — spend level tied to "consistent client flow," versus $200/month being enough only to generate leads.
- **20 inboxes (~$60/month)** reaches roughly **1,000 new contacts/week**, yielding about one booked call/week at that volume, per the instructor's historical average.
- **50–100+ inboxes** — recommended for treating cold email seriously; 20 is called "the low end."
- **2–3 max follow-up steps** recommended, versus 6–9-step sequences blamed for deliverability problems.

## Pitfalls

- **Naming "AI agent" or "AI assistant" in copy** — prospects have no reference point, so messages get ignored or rejected.
- **Over-sequencing follow-ups** — steps 6–9 of a campaign on a large list is called the usual real cause when deliverability "starts to falter."
- **Exceeding the per-inbox sending limit** — burns the inbox, forcing a replacement purchase.
- **Taking commission-only closer arrangements** — no way to verify skill or attribution, so your outcome sits in someone else's hands; the instructor says just decline.
- **Cold emailing before a proven offer** — called "the biggest mistake"; build proof first via network/LinkedIn/Upwork clients and a demo video.

## Related Lessons

- [[304 - 6 - Lead Gen - Ads]] — the lesson just before this one in sequence
- [[306 - 8 - Lead Gen - LinkedIn]] — the lesson just after this one in sequence

## Resources / Links

**Links**
- [https://drive.google.com/drive/folders/1vad8UYv-riNTITgrVELIcHEZN_1Yhvt4?usp=sharing](https://drive.google.com/drive/folders/1vad8UYv-riNTITgrVELIcHEZN_1Yhvt4?usp=sharing)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843062/posts/2192469312._
