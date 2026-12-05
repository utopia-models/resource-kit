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
  lesson_number: 192
  module: "Sales"
  position_in_module: 26
  title: "Edit Snapshot Workflows"
  duration: "14:10"
  duration_seconds: 850
  video_host: "wistia"
  media_id: "kr64v0lcwd"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158348394/posts/2189330873"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[191 - Pipeline Set Up & Management]]"
  - "[[193 - A2P Registration & A2P Wizard]]"
display_name: Edit Snapshot Workflows
summary: "A screen-share walkthrough of the two default GoHighLevel snapshot workflows a new agency needs at launch: **new-lead nurture** (opt-in through follow-up texts) and **demo-booked** (booking confirmation through same-day reminders)."
module_dir: 05 - Sales
prev: "[[191 - Pipeline Set Up & Management]]"
next: "[[193 - A2P Registration & A2P Wizard]]"
concepts: ["[[GoHighLevel]]"]
tags: [ai-assisted-agency, client-ascension, gohighlevel, workflows, automation, lead-nurture]
---

# 192 - Edit Snapshot Workflows

## TL;DR

A screen-share walkthrough of the two default GoHighLevel snapshot workflows a new agency needs at launch: **new-lead nurture** (opt-in through follow-up texts) and **demo-booked** (booking confirmation through same-day reminders). Kept to just these two deliberately, to avoid overwhelming a beginner with GHL's full automation surface.

## What This Lesson Teaches

After this lesson, the viewer can open their GHL snapshot and confidently edit both delivered workflows — swapping triggers, wait times, tags, and copy — without breaking the pipeline mapping or tag-based segmentation the snapshot depends on.

## The Play

**Workflow 1 — New Lead / Opt-In**
1. Trigger: Form Submitted or Survey Submitted; pick the specific form/survey.
2. Opportunity created — re-check this if you've edited pipeline stages; GHL tends to clear that mapping.
3. Set opportunity value manually, or via a custom value field if price varies.
4. Send training-access email, then matching SMS (merge: first name, business name).
5. Wait 1 hour → if/else "Contact Reply" branch.
6. If false: SMS follow-up #1 → wait 2 days → recheck → if still false, SMS follow-up #2 referencing a client result.
7. Optional: route replies to an AI booking bot / ChatGPT step instead of a canned response — available but unused here, to keep it simple.

**Workflow 2 — Demo Booked**
1. Triggers: lead self-books, or a team member books manually.
2. Auto-assign to rep, tag "demo call," move opportunity to Demo Booked stage, filter by booking method.
3. Wait 1 min → confirmation text + email ("reply YES"); wait until business hours (8 AM–8 PM) before anything further.
4. Wait 4 hours → check confirmation reply; if none, second confirmation-request text.
5. Separately: if the booking form flagged the lead unwilling/unable to invest, auto-cancellation text → wait 1 day → auto-cancel if no reply.
6. Reminders at 2 days, 3 hours, and 5 minutes before (meeting link); remove "demo today" tag 1 hour after.

**Filtering by tag**: Contacts → More Filters → Tag → `demo upcoming` / `demo today` → save as a Smart List.

## Tools & Stack

- **GoHighLevel (GHL)** — the platform hosting the snapshot: workflows, pipeline/opportunities, tags, custom values, and Smart Lists.
- **AI booking bot / ChatGPT** — mentioned as a pluggable step for handling replies contextually instead of a fixed auto-response; not implemented in this lesson.

## Scripts / Templates / Prompts

```text
Training SMS: "Hey [Name], this is [Your Name] with [Business Name]. Just saw you
got access to our [topic] training. Let me know if there's any questions I can
answer on how to [achieve outcome]."

Follow-up #1 (1 hr no reply): "Think it's worth a quick convo or is [outcome] not
really a priority right now?"

Follow-up #2 (2 days no reply): "...are you still looking to get more/better leads?
It's helped a client in [location] get [result] in [timeframe] — worth a quick chat?"

Demo confirmation: "Hey, I have you booked for [date/time]. Reply YES to confirm."
4-hr reminder: "Need to confirm you can make our appointment on [date/time].
Please reply yes to confirm."
Unwilling-to-invest text: "Notice you put down [unwilling/unable] to invest on
your application. I'll go ahead and cancel the call — let me know if it was an
accident."
Reminder: "Hey, just a good reminder for the appointment." 5-min-before: "I see
you in 5."
```
_(Read off the workflow builder screen; captions render the instructor's own name inconsistently as "Penry" once and "Henry" twice — same name, doesn't resolve confidently, so kept here as [Your Name].)_

## Numbers & Benchmarks

- **$4,500** — example manual opportunity value on the new-lead workflow; illustrative, not a stated benchmark.
- **1 hour, then 2 days** — reply-check waits on the new-lead workflow's two SMS follow-ups.
- **8 AM–8 PM** — business-hours window gating all demo-workflow messages.
- **4 hours** — wait before a second confirmation-request attempt.
- **1 day** — grace period after the "unwilling to invest" text before auto-cancel.
- **2 days / 3 hours / 5 minutes before, 1 hour after** — reminder cadence around the appointment.

## Pitfalls

- **Editing the pipeline without re-checking the "move stage" step** — GHL tends to clear that mapping, so the opportunity silently stops advancing until refilled.
- **Auto-sending a booking link on any reply** — avoided here since replies carry different context; better routed to a human or an AI step.
- **Skipping the investment-readiness filter** — booking demos with self-flagged unwilling/unable leads wastes both sides' time; the workflow auto-cancels these instead.
- **Turning on every available trigger up front** — GHL exposes many; only two workflows ship here so a new operator isn't overwhelmed at launch.

## Related Lessons

- [[191 - Pipeline Set Up & Management]] — sets up the pipeline stages this workflow's "move opportunity" step depends on.
- [[193 - A2P Registration & A2P Wizard]] — the SMS compliance registration required before these text steps can actually send.

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158348394/posts/2189330873._
