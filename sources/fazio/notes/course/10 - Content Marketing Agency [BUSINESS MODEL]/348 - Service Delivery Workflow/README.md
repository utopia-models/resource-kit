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
  lesson_number: 348
  module: "Content Marketing Agency [BUSINESS MODEL]"
  position_in_module: 29
  title: "Service Delivery Workflow"
  duration: "4:07"
  duration_seconds: 247
  video_host: "wistia"
  media_id: "2fb382c06d"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158566382/posts/2190749336"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[347 - Selling Long Form vs Short Form Content]]"
  - "[[349 - How to Make Content That Gets Clients]]"
display_name: Service Delivery Workflow
summary: "A walkthrough of the exact chain of events from contract signature to a client's first live video, covering the automated backend (contract, payment, folder/channel creation) and the client-facing onboarding funnel."
module_dir: "10 - Content Marketing Agency [BUSINESS MODEL]"
prev: "[[347 - Selling Long Form vs Short Form Content]]"
next: "[[349 - How to Make Content That Gets Clients]]"
concepts: ["[[Google Drive]]", "[[PandaDoc]]", "[[Slack]]", "[[Stripe]]", "[[Zapier]]"]
tags: [ai-assisted-agency, client-ascension, service-delivery, client-onboarding, automation, content-marketing-agency]
---

# 348 - Service Delivery Workflow

## TL;DR

A walkthrough of the exact chain of events from contract signature to a client's first live video, covering the automated backend (contract, payment, folder/channel creation) and the client-facing onboarding funnel. It's a map of the machine, not a deep tactic — worth a full watch mainly if you're about to build the automation yourself.

## What This Lesson Teaches

After this lesson you can lay out a full content-agency onboarding pipeline: which event triggers which automation, what the client sees at each funnel step, and where the internal team (copywriter, strategist) picks up work in parallel with the client-facing steps. It's the operational skeleton for taking a signed client from zero to a scheduled first video without manual coordination at every step.

## The Play

1. Client signs the contract (Pandadoc) and pays immediately via Stripe, connected directly to Pandadoc so signing and payment happen in one motion.
2. Signature + payment fires a Zapier automation: creates the Slack channel, Google Drive folders, and Frame.io folders, and sends the welcome email.
3. The agency owner manually sends the Slack Connect invite — no reliable automated path for this exists yet.
4. Welcome email links to an onboarding funnel built in Go High Level. Step one is a ~5-minute welcome video resetting expectations, reinforcing why YouTube matters, and previewing the timeline.
5. Client fills out an onboarding form, guided by a short video on how to complete it correctly (a bad form fill makes the agency's job harder downstream).
6. Client books the onboarding call from the funnel, then is reminded to check email for the Slack invite.
7. A run of short instructional videos follows: grant YouTube channel access, set up OBS for screen recording, shoot HD thumbnail photos, upload footage to Google Drive, and approve/disapprove edits in Frame.io — closed out by a final "what happens next" and thank-you video.
8. In parallel, once the form lands, Zapier notifies the copywriter and strategist to start mapping the client's first 12 video ideas.
9. Onboarding call: present the 12 ideas for sign-off, fill any gaps the form left, and re-confirm the timeline.
10. Post-call, the team scripts the first two videos and sends them to the client to record.
11. Client records and returns footage; the agency edits, builds the thumbnail, and delivers via Frame.io for revisions/approval.
12. Video gets scheduled, and the cycle (script → record → edit → approve → schedule) repeats, with ongoing performance and strategy updates sent through Slack.

## Tools & Stack

- **Pandadoc** — contract signing; triggers the onboarding sequence once signed.
- **Stripe** — payment processor, connected to Pandadoc so payment lands the moment the contract is signed.
- **Zapier** — backend automation layer that fires off Slack, Drive, and Frame.io setup on signature/payment.
- **Slack** — client communication channel (manually invited) and ongoing performance/strategy updates.
- **Google Drive** — client asset storage, auto-created per client.
- **Frame.io** — video delivery and revision/approval workflow for both onboarding-stage practice content and ongoing deliverables.
- **Go High Level** — hosts the client-facing onboarding funnel (welcome video, form, call booking, instructional videos).
- **OBS** — screen recording software the agency has clients use to capture their own footage.

## Numbers & Benchmarks

- **100+ clients** — the instructor says this exact workflow has been used across over 100 clients.
- **~5 minutes** — length of the first onboarding funnel video (welcome/expectations reset).
- **12 video ideas** — batch of YouTube video concepts the agency preps before the onboarding call, kicked off automatically once the client's form is submitted.
- **2 videos** — number scripted and sent to the client immediately after the onboarding call, ahead of the rest of the batch.

## Pitfalls

- **Assuming the whole chain can be automated** — Slack Connect invites still require a manual send; the instructor flags this as the one gap in an otherwise fully automated trigger chain.
- **Skipping expectation-setting** — repeated twice in the lesson as "extremely important"; clients are described as still hesitant right after paying, and unclear timelines at any step compound that.
- **Treating onboarding as an afterthought** — the instructor credits the depth of this specific funnel with directly improving client LTV and trust because it visibly outclasses what clients have seen from other agencies.

## Related Lessons

- [[347 - Selling Long Form vs Short Form Content]] — the lesson just before this one in sequence
- [[349 - How to Make Content That Gets Clients]] — the lesson just after this one in sequence

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158566382/posts/2190749336._
