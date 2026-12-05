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
  lesson_number: 194
  module: "Sales"
  position_in_module: 28
  title: "Conversations Tab Breakdown"
  duration: "7:28"
  duration_seconds: 448
  video_host: wistia
  media_id: "d288jldoad"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158348394/posts/2190132083"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[193 - A2P Registration & A2P Wizard]]"
  - "[[195 - Connect Email Service to GHL]]"
display_name: Conversations Tab Breakdown
summary: "A tour of Go High Level's Conversations (Inbox) tab — the single place to text, email, and call every lead — plus a short detour into customizing the SMS opt-out message so it doesn't hurt your phone number's reputation, and a walkthrough of the per-contact panel (custom fields, activity timeline, documents, internal notes)."
module_dir: 05 - Sales
prev: "[[193 - A2P Registration & A2P Wizard]]"
next: "[[195 - Connect Email Service to GHL]]"
concepts: ["[[GoHighLevel]]"]
tags: [ai-assisted-agency, client-ascension, sales, gohighlevel, sms-compliance, crm]
---

# 194 - Conversations Tab Breakdown

## TL;DR

A tour of Go High Level's Conversations (Inbox) tab — the single place to text, email, and call every lead — plus a short detour into customizing the SMS opt-out message so it doesn't hurt your phone number's reputation, and a walkthrough of the per-contact panel (custom fields, activity timeline, documents, internal notes). Watch if you're setting up your GHL inbox for the first time; skip if you already know the CRM.

## What This Lesson Teaches

After this lesson, you can navigate to Conversations, message a lead over SMS, WhatsApp, or email from one thread, customize the required A2P opt-out language in Settings, use merge fields to auto-populate details like appointment dates, and read a contact's full activity history (page visits, ad source, payments) from the same panel.

## The Play

1. Open the **Conversations/Inbox** tab from the sidebar — this is where every lead gets texted, WhatsApp'd (extra cost), emailed, or called.
2. SMS sending requires prior **A2P approval**; without it, messages won't actually go through.
3. GHL auto-appends unsubscribe/compliance text to outgoing SMS because of A2P rules. Customize the wording in **Settings > Business Info > SMS Compliance Settings**.
4. Write your own opt-out line and set the **Sender ID** to your own name (example given: "Thanks, Henry") so messages feel more natural.
5. Back in the inbox, use **Unread / Recents / Starred** to triage; star important client threads for quick access.
6. Inside a thread, insert **custom/merge fields** (e.g., Appointment > Start Date) so the message auto-fills details like the client's actual appointment date or business name.
7. Assign the conversation to yourself and place calls directly from the thread.
8. Use the side panel's **Notes**, **Tasks**, and **Opportunity** update tools without leaving the conversation — e.g., logging discovery-call notes there instead of a separate notebook.
9. Open **Contact Details** for the full profile: contact info, lead info, additional info, tags, automation enrollment, opportunity status, and a **Do Not Disturb** toggle for anyone who wants off your list.
10. Check the **Activity** section — if GHL hosts your funnels/ads, it timestamps page visits, video views, calls, payments, and which ad the lead came from.
11. Use **Documents**, **Transactions**, and **Payments** to manage contracts, subscriptions, invoices, and card charges per contact.
12. Use **Associations** to link contacts who work at the same company (optional, rarely needed).
13. Leave **Internal Comments** — private, team-only notes (e.g., "interested, but low on funds — follow up") so you don't have to re-listen to a call recording to recall context.

## Tools & Stack

- **Go High Level (GHL)** — the CRM/inbox platform; central hub for SMS, email, calling, contact records, and funnel/ad attribution.
- **A2P registration (10DLC)** — carrier approval required before SMS actually sends; covered in the prior lesson.
- **WhatsApp** — available as a messaging channel inside Conversations, at added cost.

## Scripts / Templates / Prompts

Opt-out message the instructor substitutes for the default compliance text:

```text
If you want me to stop contacting you, just let me know.
```

The point of this phrasing: it still functionally contains a "stop" instruction (satisfying compliance) without literally inviting the reply "STOP," which the instructor treats as a black mark against the phone number's reputation with the carrier.

## Pitfalls

- **Literal "reply STOP" language invites opt-outs that hurt your number.** The instructor avoids the exact word "stop" in the compliance message because carriers penalize numbers with high opt-out rates and can revoke their ability to get new phone numbers.
- **SMS won't send without A2P approval.** Don't assume the channel is live just because it's configured — test sends will silently fail until approval lands.
- **Leaving the default Sender ID/compliance copy in place reads as impersonal.** The instructor calls it "weird" and recommends swapping the Sender ID to your own name.

## Related Lessons

- [[193 - A2P Registration & A2P Wizard]] — the approval step Conversations' SMS sending depends on
- [[195 - Connect Email Service to GHL]] — the next setup step, wiring email into the same inbox

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158348394/posts/2190132083._
