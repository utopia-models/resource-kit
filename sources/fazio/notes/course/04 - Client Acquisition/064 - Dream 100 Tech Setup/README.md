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
  lesson_number: 64
  module: "Client Acquisition"
  position_in_module: 2
  title: "Dream 100 Tech Setup"
  duration: "19:15"
  duration_seconds: 1155
  video_host: wistia
  media_id: "ja7w838fwy"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158957593/posts/2194674556"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[063 - Full D100 Masterclass (90 Minutes)]]"
  - "[[065 - How to Pick Your Dream 100 Tool]]"
display_name: Dream 100 Tech Setup
summary: "Sending Dream 100 outreach from your personal inbox works until it doesn't, so the instructor builds a small multi-domain, multi-inbox sending infrastructure instead — mirroring what mass cold-email senders do, minus the links they avoid and Dream 100 relies on."
module_dir: 04 - Client Acquisition
prev: "[[063 - Full D100 Masterclass (90 Minutes)]]"
next: "[[065 - How to Pick Your Dream 100 Tool]]"
concepts: ["[[Cold Email]]", "[[Gamma]]"]
tags: [ai-assisted-agency, client-ascension, client-acquisition, dream-100, cold-email, deliverability]
---

# 064 - Dream 100 Tech Setup

## TL;DR

Sending Dream 100 outreach from your personal inbox works until it doesn't, so the instructor builds a small multi-domain, multi-inbox sending infrastructure instead — mirroring what mass cold-email senders do, minus the links they avoid and Dream 100 relies on. This is a screen-recorded walkthrough of buying domains and standing up Google Workspace inboxes; watch it if you need the click-by-click, rely on this note if you just need the setup rules.

## What This Lesson Teaches

After this lesson you can stand up a deliverability-safe sending stack for Dream 100 email outreach from scratch: which domain extensions to buy, how many inboxes per domain, how to connect a domain to Google Workspace, and how to warm inboxes before sending.

## The Play

1. Decide daily send volume, then work backward to inbox count using ~30 emails/day/inbox as the conservative ceiling per inbox.
2. Buy domains on GoDaddy or Porkbun — never the domain you send Dream 100 links from directly to protect brand reputation.
3. Only buy `.com`, `.co`, or `.io` extensions — copy the TLD choices mass cold-email senders use, since their livelihood depends on inbox placement.
4. Optionally set up domain forwarding from a purchased domain to your main website.
5. Create a Google Workspace account, add each purchased domain, and verify it via CNAME/DNS records in the registrar (GoDaddy → Edit DNS).
6. Add users (inboxes) under each verified domain — cap it at 2–3 inboxes per domain, never more.
7. Warm every new inbox for at least two weeks using a tool like SmartLead or Instantly (Google OAuth connect, enable warm-up) before sending any real outreach.
8. Repeat the domain-and-inbox cycle to scale total send volume; outsource DNS setup or warm-up to Fiverr if you don't want to do it manually.

## Tools & Stack

- **GoDaddy / Porkbun** — domain registration; Porkbun used as a cheaper alternative to GoDaddy.
- **Google Workspace** — primary inbox provider in this walkthrough; domain verification, user (inbox) creation.
- **Outlook, Zoho** — mentioned as alternative inbox providers other senders blend in, not personally used by the instructor.
- **SmartLead / Instantly** — inbox warm-up (OAuth connect, "enable warm up").
- **Premium Inboxes (reseller)** — an inbox reseller service the instructor tried once and dropped after a deliverability drop; still used by many cold-email operators.
- **Fiverr** — outsourcing DNS setup or inbox warm-up (instructor cited a $20 offer for warm-up work).

## Numbers & Benchmarks

- **~30 emails/day per inbox** — conservative sending ceiling used for capacity math.
- **10,000 emails/day → ~334 inboxes, ~250–300+ domains** — instructor's own worked example (figures given twice, ~250 and ~300 domains, treat as rough order-of-magnitude, not exact).
- **2–3 inboxes per domain (hard cap of 3)** — matches what "all the cold email guys" do.
- **At least 3 domains, 6+ inboxes** — minimum starter setup instructor calls "more than enough" for most people.
- **New inbox warm-up: 15–21 days**, starting at **5–10 emails/day**, before scaling to full volume; domains ideally **30+ days old** before heavy sending.
- **Minimum 2-week warm-up** before real sending, per the instructor's own practice.
- **13 of 15 paid Google Workspace licenses in active use** — anecdote on over-buying an annual plan.

## Pitfalls

- **Sending Dream 100 from a personal inbox** — can work short-term, but one deliverability hit takes down your only channel; the instructor treats deliverability failure as inevitable (his "Murphy's Law" framing) and designs around it with redundancy.
- **Buying non-standard TLDs** (`.info`, `.xyz`, `.tech`, `.lol`, etc.) — cited by peers as correlated with bounce spikes; stick to `.com`/`.co`/`.io`.
- **Using inbox resellers** — convenient, but the instructor's own reseller use led to a deliverability drop; he now uses Google Workspace directly for peace of mind, despite it being slower to set up.
- **Exceeding 3 inboxes on one domain** — breaks from cold-email best practice and risks the whole domain's reputation.

## Related Lessons

- [[063 - Full D100 Masterclass (90 Minutes)]] — the full-length Dream 100 strategy session this tech setup supports.
- [[065 - How to Pick Your Dream 100 Tool]] — next lesson, choosing the sending/outreach tool itself.

## Resources / Links

**Links**
- [https://gamma.app/docs/D100-Email-Tech-Setup-6otwxg88icylpfc?mode=doc](https://gamma.app/docs/D100-Email-Tech-Setup-6otwxg88icylpfc?mode=doc)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158957593/posts/2194674556._
