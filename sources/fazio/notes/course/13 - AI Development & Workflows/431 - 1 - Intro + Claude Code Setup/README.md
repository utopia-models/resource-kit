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
  lesson_number: 431
  module: "AI Development & Workflows"
  position_in_module: 5
  title: "1 - Intro + Claude Code Setup"
  duration: "22:53"
  duration_seconds: 1373
  video_host: wistia
  media_id: vojigw3wxs
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2159641070/posts/2195707265"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[430 - [DO NOT SKIP] VSCode Setup - OpenCode Claude Access Removed]]"
  - "[[432 - 2 - Claude Code Workspace Setup]]"
display_name: 1 - Intro + Claude Code Setup
summary: "Lucas (cofounder, AI Assisted Agency / head of AI at Client Ascension) opens the AI module with a warning — don't automate a fulfillment process you haven't run by hand — then walks through the actual setup: a private GitHub repo, the OpenCode desktop app as the interface to Claude Code, and connecting via a Claude subscription instead of an API key."
module_dir: 13 - AI Development & Workflows
prev: "[[430 - [DO NOT SKIP] VSCode Setup - OpenCode Claude Access Removed]]"
next: "[[432 - 2 - Claude Code Workspace Setup]]"
concepts: ["[[Claude Code]]"]
tags: [ai-assisted-agency, client-ascension, claude-code, opencode, github, ai-development-workflows]
---

# 431 - 1 - Intro + Claude Code Setup

## TL;DR

Lucas (cofounder, AI Assisted Agency / head of AI at Client Ascension) opens the AI module with a warning — don't automate a fulfillment process you haven't run by hand — then walks through the actual setup: a private GitHub repo, the OpenCode desktop app as the interface to Claude Code, and connecting via a Claude subscription instead of an API key. He closes with two live demos (a dashboard, a landing page) to show what the setup can already do. Watch it if you're setting this up for the first time; skip to the next lesson if OpenCode and GitHub are already configured.

## What This Lesson Teaches

After this lesson you can go from zero to a working Claude Code setup: a private GitHub repo for backups, OpenCode installed and pointed at a local project folder, Claude Code authenticated through a Pro/Max subscription, and the handful of interface settings (model, mode, thinking level, auto-accept permissions) configured sensibly for agency work.

## The Play

1. Before automating anything, finish the relevant Agency Path modules and run fulfillment manually first — without knowing a good output, you can't brief the AI to produce one.
2. Create a GitHub account and a new **private** repo (Lucas names his "Claude Code Workspace") to store and back up every file the automations generate.
3. Download the OpenCode desktop app from opencode.ai (Mac/Windows/Linux) and open it against an empty local project folder.
4. Under "connect provider," choose **Anthropic**, then authenticate via your Claude Pro or Max subscription — copy the authorization code from the Claude sign-in tab into OpenCode, rather than using an API key.
5. Pick a model: **Claude Opus 4.6** for the best results (used in the demos), **Sonnet 4.6** as a higher-throughput default, or a free OpenCode model (e.g., MiniMax 2.5) for smaller tasks.
6. Leave mode on **Build** (Plan mode exists but isn't used here) and thinking level on default, raising it for larger tasks.
7. Turn on **auto accept permissions** so Claude stops prompting for approval on every tool call — but pair it with explicit written boundaries, since it removes the per-action confirmation.
8. Test the setup with a supplied prompt that builds a self-contained, single-file HTML client dashboard from mock ad metrics; open the result via OpenCode's file-open button to preview it in a browser.
9. Try a second, harder prompt: generate a client landing page from onboarding-form answers plus a sales-call transcript — or, at scale, from a CSV of prospects (name, details, website) dropped straight into Claude Code.
10. To back the project up, ask Claude Code in plain English to connect to GitHub and sync the folder to the named repo; it runs GitHub's device-login flow itself, then commits and pushes.
11. For anything unclear, open a new session and ask Claude Code to propose a step-by-step method plus the tools it would need — Lucas calls this his default move for most new automations.

## Tools & Stack

- **GitHub** — private repository used as backup/version control for every file the automations produce.
- **OpenCode** (opencode.ai) — free desktop app that acts as the working interface to Claude Code (and other coding models); provides the chat, file explorer, and file viewer panes used throughout.
- **Claude Code** — the underlying coding agent, reached through OpenCode via an Anthropic account.
- **Claude Opus 4.6 / Sonnet 4.6 / MiniMax 2.5** — models selectable inside OpenCode's model picker.

## Numbers & Benchmarks

- **Claude Pro (~$20/mo) and Claude Max ($100–$200/mo depending on tier)** — the subscription costs Lucas says to use instead of an API key.
- **~$5,000 worth of tokens** — Lucas's estimate of what the $200/mo Claude Max tier is worth at API token rates, his stated reason a subscription is "significantly cheaper" than paying per token.

## Pitfalls

- **Automating a process you've never done manually** — you won't recognize a good output or be able to describe the workflow accurately to the AI.
- **Connecting via an API key instead of a subscription** — per-token billing "racks up very, very quickly," even for light personal use, versus the fixed monthly plans.
- **Enabling auto-accept permissions with no explicit rules** — Lucas's own example: telling Claude to clean up a downloads folder without a "don't delete anything" instruction risks it deciding files are junk and removing them.

## Related Lessons

- [[430 - [DO NOT SKIP] VSCode Setup - OpenCode Claude Access Removed]] — the lesson just before this one in sequence
- [[432 - 2 - Claude Code Workspace Setup]] — the lesson just after this one in sequence

## Resources / Links

**Links**
- [https://docs.google.com/document/d/17n-1RObHemPusv2lXf3EaZp9RH98OEmNPX3sStewBYQ/edit?usp=sharing](https://docs.google.com/document/d/17n-1RObHemPusv2lXf3EaZp9RH98OEmNPX3sStewBYQ/edit?usp=sharing)
- [https://opencode.ai/download](https://opencode.ai/download)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2159641070/posts/2195707265._
