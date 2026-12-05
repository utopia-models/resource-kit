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
  lesson_number: 196
  module: "Sales"
  position_in_module: 30
  title: "Email & Newsletter Set Up"
  duration: "6:59"
  duration_seconds: 419
  video_host: "wistia"
  media_id: "48ega3tdbw"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158348394/posts/2190132186"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[195 - Connect Email Service to GHL]]"
  - "[[197 - Customizing Website & Funnels]]"
display_name: Email & Newsletter Set Up
summary: "Short walkthrough of building and scheduling a newsletter email in GoHighLevel: create a campaign, write the email, target it to a tag-based smart list, and turn on UTM tracking."
module_dir: 05 - Sales
prev: "[[195 - Connect Email Service to GHL]]"
next: "[[197 - Customizing Website & Funnels]]"
concepts: ["[[GoHighLevel]]"]
tags: [ai-assisted-agency, client-ascension, gohighlevel, email-marketing, crm-setup, sales]
---

# 196 - Email & Newsletter Set Up

## TL;DR

Short walkthrough of building and scheduling a newsletter email in GoHighLevel: create a campaign, write the email, target it to a tag-based smart list, and turn on UTM tracking. Also covers building the underlying "email list" tag/smart list and saving reusable templates. Fully actionable from this synthesis alone.

## What This Lesson Teaches

After this lesson you can build a complete, repeatable email-send workflow in GHL: a tagged smart list that auto-updates as new leads come in, a scheduled campaign that targets that list (including future additions), and a saved template so later emails don't start from a blank page.

## The Play

1. In GHL, go to Marketing > Emails to see existing campaigns.
2. Create a new campaign, naming it by year or topic (e.g., "Newsletter 2025") to keep sends organized.
3. Click Create Campaign and choose the Blank/plain-text option over the design editor — the instructor's default for simplicity.
4. Write the email body, using the "Contact First Name" merge field for personalization, then Save.
5. Name the email, then choose Send or Schedule.
6. Fill in the from-name, subject line, and an optional pre-header (preview text shown before the body).
7. Before building the send list, create an "email list" tag under Settings > Tags.
8. Build a smart list: Contacts > More Filters > filter by tag "email list" > Save as Smart List.
9. Open the "New Lead" workflow and add an action — Add Contact Tag > "email list" — so every new lead is auto-tagged and pulled into the smart list.
10. Back in the campaign, set "Send to" as the smart list, enable Schedule, and under Advanced Conditions choose to include contacts added between now and the send date.
11. Turn on UTM tracking so link clicks are attributed back to the specific email.
12. Click Review and Schedule to confirm the send date.
13. Optionally save any email as a Template (with boilerplate like a closing offer line) so future campaigns start from it instead of blank.

## Tools & Stack

- **GoHighLevel (GHL)** — the CRM/marketing platform used for the whole workflow: campaigns, tag-based smart lists, workflows, UTM tracking, and templates. GHL also has a built-in social-post scheduler the instructor mentions but doesn't use here.

## Scripts / Templates / Prompts

Example closing-offer line the instructor suggests saving inside a reusable email template:

```text
How I can help you get an extra 25 to 30 qualified leads in 30 days.
```
_(Followed by a link placeholder in the actual template.)_

## Pitfalls

- **Skipping the auto-tag workflow step** — if the "email list" tag isn't added automatically via the New Lead workflow, new contacts never join the smart list and silently never receive scheduled emails.
- **Leaving the "include future contacts" advanced condition off** — the send only reaches whoever was on the smart list at scheduling time, missing everyone added before the actual send.

## Related Lessons

- [[195 - Connect Email Service to GHL]] — the lesson just before this one in sequence
- [[197 - Customizing Website & Funnels]] — the lesson just after this one in sequence
- [[192 - Edit Snapshot Workflows]] — same GHL workflow-editing mechanic (adding an action) used here to auto-tag new leads

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158348394/posts/2190132186._
