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
  lesson_number: 434
  module: "AI Development & Workflows"
  position_in_module: 8
  title: "4 - Claude Code & Meta Ads"
  duration: "14:35"
  duration_seconds: 875
  video_host: "wistia"
  media_id: "i9xs2lhuu4"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2159641070/posts/2195727779"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[433 - 3 - Connecting API Keys + Ad Creation Workflow]]"
  - "[[435 - 5 - MCP Servers, CLI Tools, & Email Marketing Design]]"
display_name: 4 - Claude Code & Meta Ads
summary: "A screen-recorded walkthrough of wiring Claude Code directly into a Facebook Ads account through Meta's own Marketing API, then using natural-language prompts to pull ad data and publish a paused ad set."
module_dir: 13 - AI Development & Workflows
prev: "[[433 - 3 - Connecting API Keys + Ad Creation Workflow]]"
next: "[[435 - 5 - MCP Servers, CLI Tools, & Email Marketing Design]]"
concepts: ["[[Claude Code]]", "[[Google Docs]]", "[[Manus]]", "[[Meta Ads]]"]
tags: [ai-assisted-agency, client-ascension, claude-code, meta-ads, facebook-marketing-api, automation]
---

# 434 - 4 - Claude Code & Meta Ads

## TL;DR

A screen-recorded walkthrough of wiring Claude Code directly into a Facebook Ads account through Meta's own Marketing API, then using natural-language prompts to pull ad data and publish a paused ad set. It closes with a hard warning: doing this through a third-party MCP connector instead of Meta's official API is what gets accounts banned.

## What This Lesson Teaches

After this lesson you can set up the full credential chain Claude Code needs to read and write to a live Meta Ads account — app, system user, access token, ad account ID — and then drive real campaign creation (uploading creatives, building ad sets, launching paused campaigns) from plain-English prompts instead of the Ads Manager UI.

## The Play

1. At developers.facebook.com, create a new app; grant it Marketing API and Ads Manager access, and attach your Facebook Page.
2. In App Settings → Basic, copy the App ID and App Secret.
3. Add any URL as the privacy policy field and save.
4. Publish the app so it goes live.
5. In Business Manager (business.facebook.com/settings), create a System User (a bot account, not your login) with Admin role.
6. Assign assets to it: the app, "Manage ad accounts and apps," and page access (Instagram optional); set its role to Finance Editor.
7. Generate a system user token: choose expiration (60 days or Never) and select permissions.
8. Copy the Ad Account ID from Ads Manager — the fourth and final credential.
9. In a fresh Claude Code session, paste a prompt with all four credentials asking it to connect and pull recent ad details; Claude saves them to `.env` and writes its own fetch script to confirm the connection.
10. Point Claude at a local folder of prepared creatives and ask it to build a new ad set and campaign from them, publishing **paused** for manual review.
11. Optionally, hand Claude the URL of a GitHub skills repo and ask it to install itself, adding ad-specific skills/agents (audits, competitor research, planning) that surface as slash commands once copied into the project's `.claude` folder.

## Tools & Stack

- **Claude Code** — runs the connection and ad-creation flow from natural-language prompts.
- **Facebook Developer Portal** — where the Meta app, App ID, and App Secret are created.
- **Meta Business Manager** — where the system user, asset permissions, and token are generated.
- **Meta Marketing API / Ads Manager** — the account Claude Code reads from and publishes to.
- **A GitHub-hosted skills repo** (URL shown on screen, not named aloud) — installable ad-focused skills/agents.
- **Manus** — the official, paid one-click alternative for connecting Facebook Ads without manual API setup.
- **TextEdit** — used only to temporarily hold the credentials during setup.

## Scripts / Templates / Prompts

No prompt is read verbatim; the instructor narrates two prompt purposes rather than showing exact text: a connection prompt supplying the four credentials and asking Claude to "pull recent ad details," and a build prompt telling Claude to find a named local creatives folder and assemble a paused ad set and campaign from it. Both live in the companion Google Doc linked below, not spoken on screen.

## Numbers & Benchmarks

- **4 credentials required** — App ID, App Secret, system user token, Ad Account ID — to authenticate Claude Code against the Marketing API.
- **Token expiration: 60 days or Never** — the instructor recommends Never to skip re-authenticating later.

## Pitfalls

- **Third-party MCP servers for Facebook Ads violate Meta's Terms of Service** — the instructor links this directly to a viral case of an ad account getting banned; use the official API with your own app and tokens instead.
- **System users can't be deleted once created** — get the role and asset assignments right the first time.
- **An unpublished app or a system user missing asset assignments leaves Claude without real access** — both steps are required before the token is usable.

## Related Lessons

- [[433 - 3 - Connecting API Keys + Ad Creation Workflow]] — the lesson immediately before this one in the same setup sequence.
- [[435 - 5 - MCP Servers, CLI Tools, & Email Marketing Design]] — the next lesson, which covers MCP servers directly, the same technology this lesson warns not to use for Facebook Ads.

## Resources / Links

**Links**
- [https://docs.google.com/document/d/17n-1RObHemPusv2lXf3EaZp9RH98OEmNPX3sStewBYQ/edit?usp=sharing](https://docs.google.com/document/d/17n-1RObHemPusv2lXf3EaZp9RH98OEmNPX3sStewBYQ/edit?usp=sharing)
- [https://drive.google.com/file/d/1uuXpEIUX0vo1tK4D01pH03GJHkxbCZkj/view?usp=sharing](https://drive.google.com/file/d/1uuXpEIUX0vo1tK4D01pH03GJHkxbCZkj/view?usp=sharing)
- [https://opencode.ai/download](https://opencode.ai/download)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2159641070/posts/2195727779._
