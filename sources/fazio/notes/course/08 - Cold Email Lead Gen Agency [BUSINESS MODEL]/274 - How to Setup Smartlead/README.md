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
  lesson_number: 274
  module: "Cold Email Lead Gen Agency [BUSINESS MODEL]"
  position_in_module: 9
  title: "How to Setup Smartlead"
  duration: "12:25"
  duration_seconds: 745
  video_host: wistia
  media_id: "8rv1tm7i7g"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158376159/posts/2190379389"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[273 - Writing Cold Email Scripts Using AI]]"
  - "[[275 - Inbox Management & Response Handling]]"
display_name: How to Setup Smartlead
summary: "A button-by-button walkthrough of building one cold email campaign in Smartlead: import leads, map fields, write the sequence with Spintax, then set sending/deliverability options before launch."
module_dir: "08 - Cold Email Lead Gen Agency [BUSINESS MODEL]"
prev: "[[273 - Writing Cold Email Scripts Using AI]]"
next: "[[275 - Inbox Management & Response Handling]]"
concepts: ["[[Cold Email]]", "[[GoHighLevel]]", "[[Google Sheets]]", "[[Inbox Management]]", "[[Smartlead]]"]
tags: [ai-assisted-agency, client-ascension, cold-email, smartlead, deliverability, campaign-setup]
---

# 274 - How to Setup Smartlead

## TL;DR

A button-by-button walkthrough of building one cold email campaign in Smartlead: import leads, map fields, write the sequence with Spintax, then set sending/deliverability options before launch. Watch if you've never used Smartlead's builder; skip if you already know the platform — this is setup, not strategy.

## What This Lesson Teaches

After this lesson you can take a raw lead list to a launched Smartlead campaign: import and field-map leads, write a sequence with merge variables and Spintax, and configure the sender, scheduling, and deliverability settings the instructor uses on his own campaigns.

## The Play

1. Go to the campaign section, click **Create Campaign**, and import leads by dragging in your list.
2. During import, exclude leads on the global block/unsubscribed lists; leave off Smartlead's built-in bounce list (called unreliable in his experience); optionally exclude leads already in other campaigns.
3. Name the campaign by audience + date (e.g. "Hormozy followers, 12.15.24").
4. Map spreadsheet columns to Smartlead fields (first/last name, company, email, custom fields like LinkedIn or follower count) and upload. Don't validate emails inside Smartlead — validate the list externally first.
5. In Sequences, write subject/body and insert merge variables via the variable button (watch for an "undefined" glitch if Enter is pressed right after a variable). Add A/B variants for split-testing, and add follow-up steps via **Add Step > Add Email**. Avoid images/links in the body — flagged as hurting deliverability almost always.
6. Add Spintax for micro-randomization within one message (distinct from A/B testing): wrap alternatives in braces separated by a pipe, e.g. `{hi|hello} {first_name}`, so sends split roughly evenly between variants.
7. In Setup, add all relevant sender accounts — Smartlead automatically respects each account's own daily send cap, so bulk-adding accounts is safe.
8. Schedule: pick time zone, send days (weekends optional), and a send window; set "email sent every X minutes" high enough to cover your per-account daily limit; set "max new leads/day" deliberately very high since account-level caps do the real limiting.
9. In Campaign Settings: keep "optimize deliverability" on; leave open/link tracking off (hurts deliverability); leave "force plain text" off by default but test it; set the new-lead vs. follow-up send ratio; turn off company-level auto-pause (one no shouldn't silence a colleague); leave "enhanced sending" (provider-matched routing) off by default; use "isolated provider matching" only to deliberately exclude a provider.
10. Turn on AI reply tagging (do-not-contact, out-of-office, interested, not interested, meeting request); count out-of-office replies in the reply rate; enable auto-restart so out-of-office leads resume after their return date; enable high-bounce auto-protection to self-pause the campaign.
11. In Final Review, check the rendered Spintax variants, then send yourself a live test email before launch — the only way to confirm inbox rendering and that the signature (invisible in the preview) appears correctly. Launch once sender accounts are confirmed.

## Tools & Stack

- **Smartlead** — the platform this lesson covers: lead import, sequence builder, Spintax, sender rotation, AI reply tagging, scheduling/analytics.
- **Google Sheets** (implied) — source of the lead list dragged into Smartlead's importer.
- An unnamed external validator — used instead of Smartlead's built-in list validation.

## Numbers & Benchmarks

- **4% bounce rate** — the auto-pause threshold he sets to protect sender reputation.
- **15 emails/account/day** — example limit used to size the "send every X minutes" interval.
- **10 accounts × 15/day = 150/day** — how Smartlead computes real send volume regardless of a higher "max leads/day" setting.
- **~1,000** — the artificially high "max new leads/day" value he sets, relying on account limits as the true cap.
- **7am–2pm** — his preferred sender-local send window, so mail lands during the recipient's workday.
- **50/50** — default new-lead vs. follow-up send split; adjustable toward new leads for faster results.
- **~3,800 accounts** — scale of his own sender pool, cited only while demonstrating bulk account selection.
- Outlook inboxes reportedly rejected mail at a higher rate "as of December 2024," per his stated experience — no exact percentage given.

## Pitfalls

- **Trusting Smartlead's built-in bounce list** — called inaccurate; he ignores it during import instead.
- **Leaving company-level auto-pause on** — one contact's "no" would silence outreach to a colleague at the same company.
- **Enabling open/link tracking** — directly reduces deliverability, so he leaves it off despite the visibility it offers.
- **Adding images or links in body copy** — flagged as a deliverability risk in almost all cases.
- **Skipping the test send before launch** — Spintax rendering and the signature only confirm correctly in an actual test send, not the Final Review preview.

## Related Lessons

- [[273 - Writing Cold Email Scripts Using AI]] — produces the copy pasted into this campaign's sequences
- [[275 - Inbox Management & Response Handling]] — what happens once this campaign launches and replies arrive

## Resources / Links

**Links**
- [https://www.smartlead.ai/?via=43ab79](https://www.smartlead.ai/?via=43ab79)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158376159/posts/2190379389._
