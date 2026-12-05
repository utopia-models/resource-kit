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
  lesson_number: 443
  module: "AI Development & Workflows"
  position_in_module: 17
  title: "N8N GoHighLevel Setup"
  duration: "5:39"
  duration_seconds: 339
  video_host: wistia
  media_id: mog0q9dj0b
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2159184306/posts/2190828501"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[442 - N8N Self Hosted Google oAuth Setup]]"
  - "[[444 - How to Import & Modify Workflows]]"
display_name: N8N GoHighLevel Setup
summary: A click-through walkthrough of connecting GoHighLevel to n8n as an OAuth2 credential.
module_dir: 13 - AI Development & Workflows
prev: "[[442 - N8N Self Hosted Google oAuth Setup]]"
next: "[[444 - How to Import & Modify Workflows]]"
concepts: ["[[GoHighLevel]]"]
tags: [ai-assisted-agency, client-ascension, ai-development-workflows, n8n, gohighlevel, oauth]
---

# 443 - N8N GoHighLevel Setup

## TL;DR

A click-through walkthrough of connecting GoHighLevel to n8n as an OAuth2 credential. Because GHL requires its own developer app (unlike simpler n8n integrations), the lesson is worth watching once for the exact screens, but the sequence and gotchas below are enough to replicate it without the video.

## What This Lesson Teaches

After this lesson, the viewer can register a GoHighLevel developer app, wire its OAuth2 credentials into n8n, and get a working, connected GoHighLevel node — the prerequisite for any later automation that reads or writes GHL contacts, opportunities, or locations.

## The Play

1. In n8n, add a GoHighLevel node and open "Create new credential."
2. Check n8n's own docs for the GoHighLevel node first, and build against the OAuth2 API — Lucas notes GHL's older V1 API is being deprecated.
3. Create a GoHighLevel *developer* account at developers.gohighlevel.com — this is a separate login from a normal GHL account — and sign in.
4. From "My Apps," click "Create App," name it, and set it Private, with target user "Sub-Account" and listing type "White Label."
5. Fill in Basic Info: app logo (400px minimum), category, tagline, company name.
6. Fill in Profile Details: a short description plus at least three screenshots/images.
7. Fill in Support Details: support email and phone number.
8. Skip Pricing Details entirely — leaving it blank auto-marks the app as free.
9. Under Advanced Settings → Auth → Scopes, add: `locations.readonly`, `contacts.readonly`, `contacts.write`, `opportunities.readonly`, `opportunities.write`, `users.write`, `users.readonly`.
10. Copy the OAuth Redirect URL shown on the n8n credential screen, paste it into the app's redirect-URL field, and click Add.
11. Generate Client Keys inside the GHL app, then copy the resulting Client ID and Client Secret into the matching fields on the n8n credential.
12. Paste the same scope string into n8n's scopes field — n8n's docs are pre-formatted for copy/paste here.
13. Before connecting, switch the app's Authorization URL setting from "White Label" to "Standard," or the login screen misbehaves.
14. Click "Connect my account" in n8n, pick the correct sub-account, and confirm the credential now shows as connected.

## Tools & Stack

- **N8N** — the automation platform hosting the GoHighLevel node and OAuth2 credential being configured.
- **GoHighLevel (GHL)** — the CRM being connected; requires a registered developer app rather than a plain API key.
- **GoHighLevel Developer Portal (developers.gohighlevel.com)** — where the app, its scopes, redirect URL, and client keys are created; login is separate from a standard GHL account.

## Numbers & Benchmarks

- **400px minimum** — required minimum size for the app logo uploaded on the Basic Info tab of the GHL developer app.
- **3 images minimum** — required minimum number of screenshots/images on the Profile Details tab.
- **7 scopes** — the exact scope set needed for this integration: `locations.readonly`, `contacts.readonly`, `contacts.write`, `opportunities.readonly`, `opportunities.write`, `users.write`, `users.readonly`.

## Pitfalls

- **Building against the V1 API** — Lucas flags it as being deprecated; use the OAuth2 API instead, even though it requires more setup.
- **Forgetting to click Save after adding the redirect URL and generating the client key** — this was the actual cause of his own "no client value" error mid-demo; the fields looked filled in but the app hadn't persisted them.
- **Leaving the Authorization URL set to "White Label"** — it must be switched to "Standard," or the connect flow breaks at the CRM login step.
- **Trying to create the app from a regular GoHighLevel login** — app creation only happens through the separate developers.gohighlevel.com account.

## Related Lessons

- [[442 - N8N Self Hosted Google oAuth Setup]] — the same OAuth-credential pattern applied to Google, immediately before this lesson.
- [[444 - How to Import & Modify Workflows]] — the next lesson, once GoHighLevel exists as a working n8n credential.

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2159184306/posts/2190828501._
