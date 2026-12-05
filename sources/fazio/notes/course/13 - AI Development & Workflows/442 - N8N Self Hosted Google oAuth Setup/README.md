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
  lesson_number: 442
  module: "AI Development & Workflows"
  position_in_module: 16
  title: "N8N Self Hosted: Google oAuth Setup"
  duration: "6:15"
  duration_seconds: 375
  video_host: wistia
  media_id: xmujqg32q1
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2159184306/posts/2189330712"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[441 - N8N Hosting Cloud vs Self Host Setup Guide]]"
  - "[[443 - N8N GoHighLevel Setup]]"
display_name: "N8N Self Hosted: Google oAuth Setup"
summary: "A pure setup walkthrough: connecting a Google account (Sheets, Drive, Docs, Calendar) to a self-hosted N8N instance requires manually creating a Google Cloud project and OAuth client, something N8N Cloud handles automatically."
module_dir: 13 - AI Development & Workflows
prev: "[[441 - N8N Hosting Cloud vs Self Host Setup Guide]]"
next: "[[443 - N8N GoHighLevel Setup]]"
concepts: ["[[GoHighLevel]]", "[[Google Docs]]", "[[Google Sheets]]"]
tags: [ai-assisted-agency, client-ascension, n8n, google-oauth, self-hosting, google-cloud-console]
---

# 442 - N8N Self Hosted Google oAuth Setup

## TL;DR

A pure setup walkthrough: connecting a Google account (Sheets, Drive, Docs, Calendar) to a self-hosted N8N instance requires manually creating a Google Cloud project and OAuth client, something N8N Cloud handles automatically. Watch the full video if you're doing this live and want to follow along screen-by-screen; this note is enough to know the sequence and where people get stuck.

## What This Lesson Teaches

After this lesson you can register your self-hosted N8N instance as an OAuth client inside Google Cloud Console, so any Google-node credential in N8N (Sheets, Drive, Docs, Calendar) can authenticate against a real Google account instead of failing with the "no Google sign-in available" issue that self-hosted instances hit by default.

## The Play

1. Go to `console.google.com` and create a new Google Cloud project via the project picker.
2. Under APIs & Services → Enabled APIs & Services, enable the specific Google APIs your workflows need — the instructor enables Google Drive API and Google Sheets API live, and calls out Google Docs and Google Calendar as likely additions depending on which nodes you're using.
3. Go to APIs & Services → OAuth consent screen → Get started. Name the app (e.g. "N8N"), set a support email (your own), and set audience to **External** so the hosted server can be contacted.
4. Under Branding, scroll to Authorized Domains and add the domain hosting your N8N instance — the instructor uses `railway.app` since his instance runs on Railway; swap in your own host's domain (e.g. Hostinger's) if different.
5. Go to Credentials → Create Credentials → OAuth Client ID. Application type: **Web application**, name it "N8N", and paste N8N's own OAuth redirect URL into Authorized Redirect URLs.
6. Copy the generated Client ID and Client Secret out of Google Cloud and paste them into the matching fields on the N8N Google credential.
7. Before signing in, go to Audience and **publish the app** — this is what allows the server-side connection to actually succeed; leaving it unpublished is a common blocker.
8. Back in N8N, click Sign in with Google, choose the account, click through the "unverified app" warning via Advanced → Go to [your domain], grant access, and confirm.

Repeat the entire sequence once per additional Google account you need to connect.

## Tools & Stack

- **N8N (self-hosted)** — the automation platform whose Google-node credentials this setup unblocks.
- **Google Cloud Console** — where the project, enabled APIs, OAuth consent screen, and OAuth client are created.
- **Railway** — the instructor's own hosting provider; its domain (`railway.app`) is what gets entered as the authorized domain and redirect target. Any self-host provider's domain works the same way.
- **Google APIs** (Drive, Sheets, Docs, Calendar) — enabled individually per the nodes actually used in your workflows.

## Pitfalls

- **Skipping "publish app"** — the OAuth client works in Google Cloud but the sign-in will not succeed for the hosted server until the app is explicitly published under Audience.
- **The unverified-app warning looks alarming but is expected** — click Advanced, then "Go to [your domain]" to proceed; this isn't a sign something is broken.
- **Wrong or missing authorized domain** — it must match your actual hosting domain (Railway, Hostinger, etc.), not a placeholder.
- **This is a one-time-per-account setup, not one-time-per-instance** — connecting a second Google account means repeating the whole Cloud Console flow again.
- **N8N Cloud users don't need any of this** — it's exclusively a self-hosting tradeoff; the instructor frames it as one of self-hosting's downsides, weighed against its other upsides discussed in the prior lesson.

## Related Lessons

- [[441 - N8N Hosting Cloud vs Self Host Setup Guide]] — the lesson just before this one; explains why you'd choose self-hosting despite this extra OAuth overhead.
- [[443 - N8N GoHighLevel Setup]] — the lesson just after this one in sequence.

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2159184306/posts/2189330712._
