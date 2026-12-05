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
  lesson_number: 317
  module: "AI Automation Agency [BUSINESS MODEL]"
  position_in_module: 19
  title: "19 - Scoping Process Breakdown"
  duration: "21:49"
  duration_seconds: 1309
  video_host: wistia
  media_id: 598bxhfulx
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843062/posts/2192469327"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[316 - 18 - Project Scoping]]"
  - "[[318 - 20 - Product Design Underlying Principles]]"
display_name: 19 - Scoping Process Breakdown
summary: A screen-share walkthrough of turning a client goal into a real Lucidchart automation diagram, using a client-onboarding build (Stripe payment to Airtable/Drive/Gmail/Slack) as the worked example.
module_dir: "09 - AI Automation Agency [BUSINESS MODEL]"
prev: "[[316 - 18 - Project Scoping]]"
next: "[[318 - 20 - Product Design Underlying Principles]]"
concepts: ["[[Airtable]]", "[[Gmail]]", "[[GoHighLevel]]", "[[Google Drive]]", "[[Slack]]", "[[Stripe]]"]
tags: [ai-assisted-agency, client-ascension, scoping, automation-build, make, n8n]
---

# 317 - 19 - Scoping Process Breakdown

## TL;DR

A screen-share walkthrough of turning a client goal into a real Lucidchart automation diagram, using a client-onboarding build (Stripe payment to Airtable/Drive/Gmail/Slack) as the worked example. Watch the full video to see the research-in-real-time part — checking Make's and n8n's integration pages, digging into Stripe's raw API docs, and sanity-testing a module before trusting it.

## What This Lesson Teaches

A viewer can take a one-line goal plus a definition of done and reconstruct the node-by-node automation between them, including how to confirm exactly what data a trigger event actually returns before building on top of it.

## The Play

1. Nail the problem down first — pull from call notes/Fathom recordings until you can state a clear goal and definition of done. Skip this and you're building blind.
2. Write out the goal, the definition of done as a short checklist, and the client's current tech stack.
3. Treat the known trigger (start) and definition-of-done items (end) as fixed points; everything between is an unknown "black box" to fill in.
4. Find the trigger by opening the target app's integration page inside Make (or n8n) and scanning its listed triggers/actions/searches.
5. When a trigger's returned fields aren't obvious, search the app's own API documentation for the exact event name to see the full returned object.
6. If a docs page is too dense, print it (Ctrl+P) and feed it to an LLM to pull the specific field needed.
7. If the trigger doesn't directly return what's needed (e.g. a customer ID instead of an email), add a lookup step to bridge the gap.
8. Insert decision branches where the process actually forks — here, search the database for an existing record and only create a new one if none exists.
9. Work down the definition-of-done list item by item, adding whatever steps produce each one (folder creation, sub-folders, share links, HTML onboarding email, a sanitized Slack channel name before creation, then invites).
10. Before trusting an assumption, build one bare module in isolation and run it to see the real output fields.

## Tools & Stack

- **Lucidchart** — where the scope/flow diagram is drawn.
- **Make** — checked per-app integration pages to see available triggers/actions for the build.
- **n8n** — alternative automation tool; searching "Stripe" surfaced 149 distinct triggers to choose from.
- **Stripe** — payment trigger and API docs, queried directly for the "charge succeeded" event's returned object.
- **Claude / Manus / Gemini** — suggested for parsing a printed API doc page when it's too dense to read straight through.
- **Airtable** — client record store; queried to check if a record already exists before creating one.
- **Google Drive** — client folder hierarchy created, then shared via generated links.
- **Gmail** — sends the onboarding email; supports pasting raw HTML for the email body.
- **Slack** — channel created (name string sanitized first) and users invited.
- **GHL (GoHighLevel)** — named only in passing, as the tool that would pass user details in a chatbot-flow example.

## Numbers & Benchmarks

- **21:49** — total lesson runtime.
- **149 triggers** — Stripe-related triggers n8n surfaced from a plain "Stripe" search, illustrating why a targeted keyword search ("payment," "charge") beats scrolling the full list.
- **4-item definition of done** used in the example: new Airtable client record, new Drive folder hierarchy, onboarding forms sent, Slack channels built.
- Tech stack for the example was Stripe, Airtable, MailChimp, and Gmail — MailChimp is named as available infrastructure but the build actually uses Gmail for the onboarding email.

## Pitfalls

- **Diagramming before the problem is understood** — without a clear goal you're, in the instructor's words, "screwed"; go back to notes and recordings first.
- **Assuming a trigger returns the field you need** — the Stripe charge event returns a customer ID, not an email, so a lookup step has to bridge the gap.
- **Reading a full API reference top to bottom** — search for the exact event/field name instead, or offload a dense page to an LLM.
- **Building on an unverified assumption** — test a single module in isolation and check its real output before wiring the rest of the flow to it.
- **Ignoring platform naming constraints** — Slack channel names can't contain spaces or certain special characters, so generating a clean name string has to be its own step, not an afterthought.

## Related Lessons

- [[316 - 18 - Project Scoping]] — the theory half of this same topic; this lesson is the practical follow-through.
- [[318 - 20 - Product Design Underlying Principles]] — the lesson just after this one in sequence.

## Resources / Links

**Links**
- [https://drive.google.com/drive/folders/1vad8UYv-riNTITgrVELIcHEZN_1Yhvt4?usp=sharing](https://drive.google.com/drive/folders/1vad8UYv-riNTITgrVELIcHEZN_1Yhvt4?usp=sharing)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843062/posts/2192469327._
