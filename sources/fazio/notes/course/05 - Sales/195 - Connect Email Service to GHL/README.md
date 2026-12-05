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
  lesson_number: 195
  module: "Sales"
  position_in_module: 29
  title: "Connect Email Service to GHL"
  duration: "2:41"
  duration_seconds: 161
  video_host: "wistia"
  media_id: "snc7spjkm1"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158348394/posts/2190379834"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[194 - Conversations Tab Breakdown]]"
  - "[[196 - Email & Newsletter Set Up]]"
display_name: Connect Email Service to GHL
summary: Quick walkthrough of connecting an email sender to a Go High Level (GHL) sub-account so it can send to lists, prospects, or clients.
module_dir: 05 - Sales
prev: "[[194 - Conversations Tab Breakdown]]"
next: "[[196 - Email & Newsletter Set Up]]"
concepts: ["[[Gmail]]", "[[GoHighLevel]]"]
tags: [ai-assisted-agency, client-ascension, ghl, email-setup, dns]
---

# 195 - Connect Email Service to GHL

## TL;DR

Quick walkthrough of connecting an email sender to a Go High Level (GHL) sub-account so it can send to lists, prospects, or clients. Two paths: GHL's own Lead Connector domain (DNS verification) or a third-party inbox like Gmail (via an app password). Short and mechanical enough that this synthesis likely covers everything you need.

## What This Lesson Teaches

After this lesson, the viewer can connect an email-sending identity to their GHL account through either of two routes — GHL's built-in Lead Connector domain or an existing Gmail/Yahoo/SendGrid account — so campaigns and one-off sends actually go out under a verified sender.

## The Play

1. Go to **Settings > Email Services** in GHL.
2. Pick a path: GHL's own domain, or an existing email provider.

**Path A — Lead Connector domain:**
1. Click **Create Dedicated Domain**.
2. Enter your domain (e.g. `lc.company.com`).
3. Click **Add and Verify** — GHL generates a set of DNS records.
4. Skip "Continue" (it just spins) and click **Add Record Manually** instead.
5. Copy each DNS record into your domain registrar, double-checking the record type matches.
6. Click **Verify Records** and wait for it to process.

**Path B — Third-party service (Gmail shown):**
1. From Email Services, click **Add Service** and select the provider.
2. Enter your email address.
3. In the password field, do not use your normal login password — generate a Google **app password**: Google Account → Security → Two-Step Verification → scroll to App Passwords → create a new app (name it something like "High Level") → Create.
4. Copy the generated app password and paste it into the GHL field.
5. Click **Save** — the service is now connected.

## Tools & Stack

- **Go High Level (GHL)** — the CRM/marketing platform; email sender setup lives under Settings > Email Services.
- **Lead Connector** — GHL's native email-sending system, tied to a dedicated domain you verify via DNS.
- **Gmail** (used as the example) — connects via a Google-generated app password rather than the account password; the instructor notes Yahoo and SendGrid work the same way.

## Numbers & Benchmarks

- **~5 minutes** — the instructor's estimate for the whole setup ("should not take you more than five minutes tops"), for either connection path.

## Pitfalls

- **Wrong DNS record type or a mis-copied value** — the instructor stresses selecting the correct record type and pasting exactly; get it wrong and verification just won't work.
- **Clicking "Continue" instead of adding records manually** — the instructor says Continue "is going to have it think" and that you'll likely end up doing it manually anyway, so go straight to **Add Record Manually**.
- **Using your real email password instead of an app password** — GHL's third-party connection requires a Google-generated app password; your normal login password won't authenticate.

## Related Lessons

- [[194 - Conversations Tab Breakdown]] — the lesson just before this one in sequence
- [[196 - Email & Newsletter Set Up]] — the lesson just after this one, continuing email configuration in GHL

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158348394/posts/2190379834._
