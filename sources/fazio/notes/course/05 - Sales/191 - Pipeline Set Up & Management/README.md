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
  lesson_number: 191
  module: "Sales"
  position_in_module: 25
  title: "Pipeline Set Up & Management"
  duration: "5:56"
  duration_seconds: 356
  video_host: "wistia"
  media_id: "60dopkz2vz"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158348394/posts/2189330870"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[190 - Installing the GoHighLevel Snapshot]]"
  - "[[192 - Edit Snapshot Workflows]]"
display_name: Pipeline Set Up & Management
summary: "A short screen-share on customizing the sales pipeline that ships pre-built inside the GoHighLevel snapshot: editing stages, moving opportunities through them, reshaping what shows on each opportunity card, and adding custom opportunity fields."
module_dir: 05 - Sales
prev: "[[190 - Installing the GoHighLevel Snapshot]]"
next: "[[192 - Edit Snapshot Workflows]]"
concepts: ["[[GoHighLevel]]", "[[Stripe]]"]
tags: [ai-assisted-agency, client-ascension, sales, gohighlevel, pipeline-management, crm-setup]
---

# 191 - Pipeline Set Up & Management

## TL;DR

A short screen-share on customizing the sales pipeline that ships pre-built inside the GoHighLevel snapshot: editing stages, moving opportunities through them, reshaping what shows on each opportunity card, and adding custom opportunity fields. Skippable if you're already comfortable inside GoHighLevel's pipeline UI.

## What This Lesson Teaches

After this lesson you can take the snapshot's default pipeline and make it your own: rename or add/remove stages, manually advance leads as they progress, log notes/tasks/appointments/invoices against an opportunity, control which fields display on the pipeline card, and create a custom dropdown field (e.g. which product a prospect is interested in) that surfaces directly on the card.

## The Play

1. Open **Pipelines**. The snapshot comes preloaded with a pipeline whose stages cover discovery booked, demo booked, no-show, canceled, follow-up, deal closed, and deal lost.
2. Click the pencil icon on the pipeline to rename it or its stages, or click **Add Stage** to create a new one. Click **Save** to apply changes.
3. Move opportunities between stages as leads progress. Booking a discovery or demo call auto-moves the record into that stage, but every other transition — no-show, follow-up booked, closed, lost — has to be moved manually.
4. Open an opportunity card to add notes, add tasks, book appointments, manage payments, and (once Stripe is connected) create an estimate or invoice. Add tags and other details, then click **Update**.
5. Go to **Manage Fields** to control what displays on the card itself — add or remove fields like source, value, last status change, business name, or owner, or switch to a compact/unlabeled layout.
6. To add a custom field: **Settings → Custom Fields → Add Field**, choose a type (e.g. dropdown), set the **Object** to "Opportunity," group it (e.g. "Opportunity Details"), and save.
7. Go back to **Manage Fields** and enable the new custom field so it appears on the pipeline card. Refresh if it doesn't show up right away.
8. Optionally switch the pipeline to a list view, or add an opportunity manually via **Add Opportunity**.

## Tools & Stack

- **GoHighLevel** — the CRM housing the pipeline; all setup in this lesson happens here.
- **Stripe** — must be connected before you can generate an estimate or invoice from an opportunity card.

## Pitfalls

- **GoHighLevel can be buggy about refreshing UI state** — after adding and enabling a custom field, it may not appear on the card until you manually refresh the page.
- **Stage moves aren't automatic beyond the first booking** — only booking a discovery/demo call auto-advances a lead; no-show, follow-up, closed, and lost all require you to drag/move the opportunity yourself, so a pipeline left un-updated will misrepresent your actual lead status.

## Related Lessons

- [[190 - Installing the GoHighLevel Snapshot]] — the lesson just before this one, which installs the snapshot this pipeline ships inside
- [[192 - Edit Snapshot Workflows]] — the lesson just after this one in sequence

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158348394/posts/2189330870._
