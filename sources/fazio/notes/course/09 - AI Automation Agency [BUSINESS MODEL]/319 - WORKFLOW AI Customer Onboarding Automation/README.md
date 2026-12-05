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
  lesson_number: 319
  module: "AI Automation Agency [BUSINESS MODEL]"
  position_in_module: 21
  title: "WORKFLOW: AI Customer Onboarding Automation"
  duration: "5:19"
  duration_seconds: 319
  video_host: "wistia"
  media_id: "nr31l11oxy"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158842981/posts/2189336010"
transcript: "[[transcript|Full transcript]]"
transcript_provenance: "machine-transcribed (mlx-whisper large-v3) — no host captions for this lesson"
references:
  - "[[318 - 20 - Product Design Underlying Principles]]"
  - "[[320 - Intro to Content Marketing]]"
display_name: "WORKFLOW: AI Customer Onboarding Automation"
summary: "Lucas walks through a screen recording of an n8n workflow that turns one client-onboarding form submission into four automated outcomes at once: a GoHighLevel contact plus a full task list, a renamed Google Drive client folder, a new Slack channel with a welcome post, and a personalized welcome email."
module_dir: "09 - AI Automation Agency [BUSINESS MODEL]"
prev: "[[318 - 20 - Product Design Underlying Principles]]"
next: "[[320 - Intro to Content Marketing]]"
concepts: ["[[Gmail]]", "[[GoHighLevel]]", "[[Google Drive]]", "[[OpenRouter]]", "[[Slack]]"]
tags: [ai-assisted-agency, client-ascension, model-ai-automation, n8n, client-onboarding-automation, gohighlevel, workflow-automation]
---

# 319 - WORKFLOW AI Customer Onboarding Automation

## TL;DR

Lucas walks through a screen recording of an n8n workflow that turns one client-onboarding form submission into four automated outcomes at once: a GoHighLevel contact plus a full task list, a renamed Google Drive client folder, a new Slack channel with a welcome post, and a personalized welcome email. It's a build-along demo of the live workflow rather than a conceptual lesson — watch it if you're replicating the exact node sequence, skim this note if you just need the shape of it.

## What This Lesson Teaches

After this lesson, the viewer can wire up (or evaluate an existing) n8n workflow that eliminates manual onboarding busywork: submit one form and the system independently touches four separate tools — CRM, file storage, team chat, and email — without the agency owner re-entering the client's details in each one.

## The Play

1. Confirm prerequisites are connected before building: GoHighLevel linked to n8n (per the separate n8n-course video on that connection, since it's the fiddliest one), Google Drive (OAuth if self-hosting n8n, plain Google login if on n8n Cloud), an OpenRouter API key to power the AI agent nodes, and both Slack and Gmail.
2. Client fills out the onboarding form: name, email, company name, website, then either uploads a PDF proposal/scope document or manually types client info and the task list.
3. Workflow branches on whether a PDF was uploaded — if yes, it extracts client info from the PDF; if no, it uses the manually entered fields.
4. It locates the client's folder inside the master Clients folder in Google Drive and renames it, storing the folder ID as a variable for later steps.
5. It creates the contact in the GoHighLevel CRM.
6. It branches again on PDF/CSV vs. manual input, routing to whichever AI agent is built to parse that source.
7. That agent generates the full onboarding task list from the source data (in the demo run: things like collecting the payment schedule, requesting Google account access, kicking off the website project, a product analysis review, a script outline, an initial copy framework, and a wireframe design).
8. The task list is split and piped into a loop agent, which creates each task individually inside GoHighLevel so the agency's internal team can track delivery per client.
9. Outputs are aggregated back into a single item so Slack doesn't get flooded with one message per task.
10. n8n creates a Slack channel named `<client_name>_channel`.
11. It posts a short welcome message into that channel, with the client's name as the only inserted variable.
12. It sends a welcome email via Gmail to the address from the intake form, referencing the client's name, the Drive folder, the Slack channel, and a prompt to book the onboarding call.
13. Before going live, several placeholders must be hand-edited: the agency name and signature block, the calendar link for booking the call, and the Slack invite URL.

## Tools & Stack

- **n8n** — hosts and orchestrates the entire workflow end to end.
- **GoHighLevel (GHL)** — CRM that receives the new client contact and every generated onboarding task, used as the agency's internal project tracker.
- **Google Drive** — holds each client's folder, located and renamed automatically during onboarding.
- **OpenRouter** — supplies the API key behind the AI agent nodes that parse the intake data and generate tasks.
- **Slack** — gets a new per-client channel and an automated welcome post.
- **Gmail** — sends the automated welcome email.

## Scripts / Templates / Prompts

Two message templates appear on screen mid-workflow rather than being read verbatim as copy to reuse as-is. The Slack post follows a "big welcome" opener naming the client, frames the channel as the team's single place for updates through the engagement, and closes on an energetic note ("let's crush it"). The welcome email has two parts: a short subject-line-style confirmation that onboarding is complete, followed by a longer body pointing the client to Slack and Drive, asking them to book the onboarding call, and signing off with the sender's name, agency, title, and site. In both templates the client's name is the only inserted variable — everything else is static copy the operator is expected to rewrite for their own agency before use.
_(Transcribed from speech describing on-screen node content — verify exact wording against the source video before reusing.)_

## Numbers & Benchmarks

- **~25–26 tasks** — the size of the onboarding task list the AI agent generated in Lucas's demo run; he later confirms the loop step actually created 25 of them inside GoHighLevel. This is a count from one example client, not a stated target.
- **$10,000 starting fee, 50% deposit** — example data Lucas typed into the manual-entry fields to demonstrate the form, not a pricing benchmark for the workflow itself.
- **5:19** — total runtime of this walkthrough.

## Pitfalls

- **Connecting GoHighLevel to n8n is the hardest setup step** — Lucas calls it "a little bit complicated" and points to a dedicated video in the n8n module; skipping that prep before attempting this workflow will stall the build.
- **The client folder structure in Google Drive must already exist** — the workflow looks up and renames an existing folder, it doesn't build the client's whole Drive hierarchy from nothing.
- **Self-hosted n8n vs. n8n Cloud need different Google auth paths** — OAuth for self-hosted, simple Google login for Cloud; using the wrong one blocks the Drive steps.
- **Leaving placeholder copy untouched** — the calendar link, Slack invite URL, and agency name/signature in the email and Slack templates are demo values and will go out broken or generic to real clients if not edited first.

## Related Lessons

- [[318 - 20 - Product Design Underlying Principles]] — the lesson just before this one in sequence
- [[320 - Intro to Content Marketing]] — the lesson just after this one in sequence

## Resources / Links

**Links**
- [https://drive.google.com/file/d/1W0bSkRy7B_MfYx6yV1B4nHnzgm4dVfiz/view?usp=sharing](https://drive.google.com/file/d/1W0bSkRy7B_MfYx6yV1B4nHnzgm4dVfiz/view?usp=sharing)
- [https://ai.clientascension.com](https://ai.clientascension.com/)

---

**Transcription corrections**: the transcript renders "GHL" phonetically as "Go high level," which is correctly GoHighLevel, the CRM platform — corrected throughout this note. One aside in the transcript ("go high level in the 鬼 level") is garbled STT noise around the phrase "GoHighLevel" and does not resolve to any distinct term; it has been treated as a repeated reference to GoHighLevel. The demo client name "Innovative" is used consistently and appears intentional, not a transcription artifact.

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158842981/posts/2189336010._
