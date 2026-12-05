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
  lesson_number: 441
  module: "AI Development & Workflows"
  position_in_module: 15
  title: "N8N Hosting: Cloud vs Self Host Setup Guide"
  duration: "9:47"
  duration_seconds: 587
  video_host: "wistia"
  media_id: "rj0nlrq136"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2159184306/posts/2189330711"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[440 - Core Workflow Building Blocks]]"
  - "[[442 - N8N Self Hosted Google oAuth Setup]]"
display_name: "N8N Hosting: Cloud vs Self Host Setup Guide"
summary: Compares self-hosting n8n (community edition, on your own VPS) against paying for n8n Cloud, then walks through actually deploying a self-hosted instance on Railway, with Hostinger and the official n8n.io cloud shown as alternatives.
module_dir: 13 - AI Development & Workflows
prev: "[[440 - Core Workflow Building Blocks]]"
next: "[[442 - N8N Self Hosted Google oAuth Setup]]"
concepts: ["[[GoHighLevel]]"]
tags: [ai-assisted-agency, client-ascension, ai-development-workflows, n8n, self-hosting, railway]
---

# 441 - N8N Hosting Cloud vs Self Host Setup Guide

## TL;DR

Compares self-hosting n8n (community edition, on your own VPS) against paying for n8n Cloud, then walks through actually deploying a self-hosted instance on Railway, with Hostinger and the official n8n.io cloud shown as alternatives. Watch in full if you haven't deployed n8n yet; the synthesis covers the decision and the steps if you already know Railway is the plan.

## What This Lesson Teaches

After this lesson you can choose a hosting path for n8n with real pricing in hand, and you can stand up a working self-hosted n8n instance on Railway in a couple of minutes without prior server experience.

## The Play

1. Compare self-hosted (community edition): unlimited workflows and executions, cost bounded only by your server, full data/infra control, custom nodes and API integrations — against the tradeoffs of setup time, troubleshooting, and no official support beyond the community forum.
2. Compare n8n Cloud: fully managed, predictable monthly pricing, official email support and a developer-backed paid forum — against capped workflows/executions per tier and a materially higher price.
3. Pick a default: the instructor recommends self-hosting for most viewers, with team collaboration as the one scenario where Cloud's built-in multi-user support wins.
4. Optional hybrid: prototype new workflows on Cloud, then migrate the ones that stick to self-hosted once execution volume would get expensive.
5. To self-host on Railway (the instructor's pick): create a Railway account, go to Templates, find the "N8N with workers" template, click Deploy, wait about two minutes for provisioning, then open the "primary" link to reach the instance and complete onboarding.
6. To update a Railway-hosted instance: select primary, click redeploy — it pulls the latest n8n release in roughly one to two minutes.
7. Alternative: deploy on a Hostinger VPS — pick a plan, choose the server location, select n8n as the install target, sign in, and pay; the server provisions automatically.
8. Alternative: sign up directly for n8n Cloud at n8n.io's pricing page via "Start Free Trial," entering account details and card to begin the trial.

## Tools & Stack

- **n8n** — the automation platform itself; compared in its self-hosted community edition versus its paid Cloud/Pro/Enterprise tiers.
- **Railway** (railway.com) — instructor's preferred host for self-hosting n8n via a one-click deploy template.
- **Hostinger** — VPS provider offered as an alternative self-hosting route.
- **n8n.io** — official site for the managed Cloud signup and pricing.

## Numbers & Benchmarks

- **Self-hosted VPS**: roughly $5–$20/month, the only real cost of the community edition.
- **Railway**: $5 minimum account cost then usage-based billing; instructor's own account, running "thousands of executions across hundreds of workflows," totaled about $26/month.
- **n8n Cloud Starter**: ~24 EUR/~$26 per month for 5 workflows and 2,500 executions/month.
- **n8n Cloud Pro**: ~$50–$65/month for 15 workflows and 10,000 executions/month.
- **n8n Cloud Enterprise**: unlimited workflows/executions, custom quote pricing, adds SSO, environments, and log streaming.
- **Concurrent executions**: self-hosted is limited only by the server; Cloud caps at 5–20 depending on tier, enterprise higher.
- **Hostinger VPS**: about $6.99/month on longer prepaid terms, closer to $10/month if paying month to month; optional daily auto-backup add-on is about $6/month.
- **Railway deploy time**: roughly two minutes to fully provision; a redeploy/update takes about one to two minutes.

## Pitfalls

- **Execution caps drain faster than expected** — the instructor notes that 2,500 monthly executions on Cloud's Starter plan sound like a lot but disappear quickly during testing or when a workflow errors out repeatedly.
- **Self-hosted has no official support** — only the community forum, versus Cloud's email support and a paid, developer-staffed forum.
- **Team collaboration is weak on self-hosted** — multi-user access is much harder to set up than on Cloud, which the instructor calls the one real drawback of self-hosting.
- **The VPS sticker price hides setup cost** — self-hosting's real cost includes the hours spent installing, configuring, and troubleshooting, not just the $5–$20/month server bill.

## Related Lessons

- [[440 - Core Workflow Building Blocks]] — the lesson just before this one in sequence.
- [[442 - N8N Self Hosted Google oAuth Setup]] — the lesson just after this one, continuing the self-hosted setup with OAuth configuration.

## Resources / Links

**Links**
- [https://n8n.io/](https://n8n.io/)
- [https://railway.com/](https://railway.com/)
- [https://www.hostinger.com/](https://www.hostinger.com/)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2159184306/posts/2189330711._
