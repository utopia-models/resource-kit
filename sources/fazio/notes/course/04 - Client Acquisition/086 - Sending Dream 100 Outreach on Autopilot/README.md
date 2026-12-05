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
  lesson_number: 86
  module: "Client Acquisition"
  position_in_module: 24
  title: "Sending Dream 100 Outreach on Autopilot"
  duration: "9:32"
  duration_seconds: 572
  video_host: "wistia"
  media_id: "20xcp1jlnu"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158957593/posts/2196512818"
transcript: "[[transcript|Full transcript]]"
transcript_provenance: "machine-transcribed (mlx-whisper large-v3) — no host captions for this lesson"
references:
  - "[[085 - Dream 100 Mentality (MUST WATCH)]]"
  - "[[087 - D100 Hall of Fame]]"
  - "[[101 - Leads List Building 101 Cleaning Your Lists]]"
display_name: Sending Dream 100 Outreach on Autopilot
summary: "A live screen-share, not a concept lesson: the instructor builds a Dream 100 follow-up sequence from a fresh cold-email account, importing a cleaned lead list and personalizing each message with a first-name variable and a per-lead Gamma doc link."
module_dir: 04 - Client Acquisition
prev: "[[085 - Dream 100 Mentality (MUST WATCH)]]"
next: "[[087 - D100 Hall of Fame]]"
concepts: ["[[Gamma]]", "[[Leads List Building]]", "[[Loom]]", "[[Smartlead]]"]
tags: [ai-assisted-agency, client-ascension, client-acquisition, dream-100, cold-email, automation]
---

# 086 - Sending Dream 100 Outreach on Autopilot

## TL;DR

A live screen-share, not a concept lesson: the instructor builds a Dream 100 follow-up sequence from a fresh cold-email account, importing a cleaned lead list and personalizing each message with a first-name variable and a per-lead Gamma doc link. Watch the full video if you need the exact click path in your chosen platform; this note gives you the reproducible sequence and the supporting stack.

## What This Lesson Teaches

After this lesson you can wire up an automated Dream 100 follow-up sequence end to end: buy and warm sending domains, pull a lead list out of a CRM, fix broken name fields before import, personalize each email with dynamic variables, and launch a campaign that keeps sending and logging opens/replies without you touching it daily.

## The Play

1. Pick a cold-email platform — demoed in Smartlead, but the instructor says the steps are the same in Instantly or similar tools.
2. Buy a batch of sending domains (GoDaddy, Porkbun, or Cloudflare named as options).
3. Stand up inboxes on those domains (Google Workspace or a premium inbox provider), warm them, then add them into the platform's Inbox section.
4. Create a new campaign inside the platform.
5. Export the Dream 100 list as a CSV from the CRM (Attio in the demo).
6. If first/last name aren't split in the export, run it through a small formula-based workflow tool first — needed once a list runs into the hundreds, since fixing it by hand stops being practical.
7. Import the cleaned CSV, mapping at minimum email, first name, and a custom variable for the personalized link.
8. Write the sequence with merge variables — the first-name token and a custom link token (a per-lead Gamma doc URL) in the email body.
9. Preview the rendered email to confirm the variables populate before saving.
10. Set sequence options: add follow-up steps, keep "stop on reply" on so a lead exits once they respond, and set a sending window in the recipient's timezone (demo shows Central/Eastern business hours).
11. Launch — the platform sends the full sequence and logs opens/replies without manual work.

## Tools & Stack

- **Smartlead** — cold-email sending platform used for the live demo.
- **Instantly** — named as an interchangeable alternative to Smartlead.
- **Attio** — CRM holding the Dream 100 list; source of the CSV export.
- **Gamma** — generates the personalized doc that each email links to via a custom variable.
- **Loom** — paired with the Gamma docs in his actual outreach cadence ("loom, gamma, loom, gamma"), though not demoed on screen in this lesson.
- **Google Workspace** — one option for creating inboxes on purchased domains.
- A small formula/workflow tool (heard as "pipekit.dev" — transcription uncertain, see note below) for splitting combined name fields prior to CSV import.

## Numbers & Benchmarks

- **~200 leads** — the rough list size the instructor cites as the point where manually fixing first/last-name fields stops being viable and you need the formula tool instead.
- **9–5, Central/Eastern time** — the sending-window example shown in the campaign schedule settings.

## Pitfalls

- **Importing a CSV with unsplit names** — if first and last name aren't separated before import, the personalization variable renders wrong and the email looks broken to the recipient.
- **Not enough sending inboxes** — his blanket fix for deliverability worries is simply to add more inboxes rather than diagnose further.
- **Launching before previewing** — he stops mid-demo to warn "please do not send this email," underscoring that you confirm merge fields render correctly before you hit launch.
- **Doing follow-ups manually at all** — the point of the setup is that once launched, it runs and logs replies while he sleeps (he's based in Asia, ahead of his U.S. leads); skipping the automation defeats the lesson.

## Related Lessons

- [[085 - Dream 100 Mentality (MUST WATCH)]] — the lesson just before this one in sequence
- [[087 - D100 Hall of Fame]] — the lesson just after this one in sequence
- [[101 - Leads List Building 101 Cleaning Your Lists]] — same problem (fixing a messy CSV export) from the list-building side of the course

---

_Names note: "atio" corrected to **Attio** (a CRM) and "Smart Lead" to **Smartlead**, both unambiguous from context. "pipekit.dev" (the name-splitting tool) did not resolve confidently to a known product and is left as heard — verify before treating it as a real URL. "Dickie Bush" is left as transcribed; it matches a real, findable person in this niche._

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158957593/posts/2196512818._
