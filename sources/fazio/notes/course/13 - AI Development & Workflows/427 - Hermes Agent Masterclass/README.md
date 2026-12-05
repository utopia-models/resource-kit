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
  lesson_number: 427
  module: "AI Development & Workflows"
  position_in_module: 1
  title: "Hermes Agent Masterclass"
  duration: "1:15:07"
  duration_seconds: 4507
  video_host: "wistia"
  media_id: "c9c846kmv0"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2159184305/posts/2198129445"
transcript: "[[transcript|Full transcript]]"
transcript_provenance: "machine-transcribed (mlx-whisper large-v3) — no host captions for this lesson"
references:
  - "[[426 - CEO Dashboard]]"
  - "[[428 - BONUS AI Dream 100 Machine]]"
display_name: Hermes Agent Masterclass
summary: "Live Q&A masterclass on Hermes, a self-hosted \"AI coworker\" that runs continuously on a VPS or spare machine, unlike a chat tab such as Claude Code or Codex."
module_dir: 13 - AI Development & Workflows
prev: "[[426 - CEO Dashboard]]"
next: "[[428 - BONUS AI Dream 100 Machine]]"
concepts: ["[[Claude Code]]", "[[Gamma]]", "[[GoHighLevel]]"]
tags: [ai-assisted-agency, client-ascension, ai-development-workflows, ai-agents, agent-orchestration, vps-deployment]
---

# 427 - Hermes Agent Masterclass

*Transcription note: STT garbled several names, corrected below — "cloud code"→**Claude Code**, "deep sync"→**DeepSeek**, "Hester"→**Hetzner**, "played"→**Plaid**, "posties"→likely **Postiz**, "blow tato"→likely **Blotato**, "camo fox"→**Camoufox**. A screenshot tool called "screen cap" did not resolve to a known product name.*

## TL;DR

Live Q&A masterclass on Hermes, a self-hosted "AI coworker" that runs continuously on a VPS or spare machine, unlike a chat tab such as Claude Code or Codex. Covers setup paths, provider economics, its persistent memory and self-authoring skills, safe account access via Composio, and a live multi-agent demo. This note covers every concrete step, tool, and number; watch in full for the troubleshooting texture.

## What This Lesson Teaches

After this lesson, the viewer can stand up a Hermes agent on a VPS or desktop, connect it to a cheap provider instead of full API rates, give it safe account access through Composio, and turn it into a standing "operator" that runs scheduled work, retains context indefinitely, and delegates tasks to Claude Code, Codex, and other named profiles — the fulfillment layer under an agency, not a chat window someone prompts manually.

## The Play

1. Install Hermes — desktop app (easiest) on a spare machine, or the CLI for direct control.
2. Pick a provider first: Codex subscriptions work natively; Claude Code needs a workaround repo he built; OpenCode Go is cheapest.
3. Verify the base layer — run `hermes doctor`, ask one real business question.
4. Connect a messaging gateway (Telegram via BotFather is fastest; Slack needs an app from a Hermes-generated manifest).
5. Give it an identity — name it, set its voice, feed it business context so it acts like a hire.
6. Connect accounts through Composio, never by pasting API keys into Hermes directly.
7. Hand it one skill or SOP; it auto-creates a reusable skill after one run, merging related skills over time.
8. Set one recurring scheduled job so it produces value unprompted.
9. Build one client deliverable, then package the workflow into an offer — sell the outcome, not the AI.
10. For serious use, run it on a VPS, lock down with Tailscale, add allow-lists.

## Tools & Stack

- **Hermes** — desktop app, CLI, or VPS install; persistent memory, self-authoring skills, cron scheduling, 20+ messaging integrations, ~60 tools built in.
- **Composio** — free connector authenticating Hermes (or Claude Code/Codex) to Slack, Gmail, Sheets, Notion, GitHub, GoHighLevel, etc. without exposing keys.
- **Hostinger / Hetzner** — one-click VPS deploy ($9/mo) vs. his preferred provider, two-line install.
- **OpenCode Go** — $5 then $10/mo; native provider for high-volume DeepSeek V4 Flash/Pro access.
- **Claude Code & Codex** — coding tools Hermes delegates to (backend to Codex, frontend to Claude Code).
- **Tailscale** — free VPN privately networking the VPS/computer/phone; top security step.
- **Honcho (honcho.dev)** — optional memory layer injecting stored facts before replies.
- **Obsidian + Sync (~$1/mo)** — folder/markdown viewer where Hermes writes daily reports.
- **Firecrawl** — preferred scraper (1,000 free credits); alternatives: Camoufox, paid Browser Use.
- **n8n (via its MCP)** — Hermes builds n8n workflows from a description.
- **Postiz / Blotato** — schedulers it posts through.

## Scripts / Templates / Prompts

No single copyable script is handed out; the instructor demonstrates prompt *patterns*. A cold-outreach pattern: give Hermes an ICP and offer, have it research companies and pain points, and output a CSV of company, source URL, pain hypothesis, and opener, daily or on demand. A content-repurposing pattern: feed it one long-form asset and have it produce derivative posts (LinkedIn, thread, newsletter, blog outline, video hooks) from that source. Live on the call, he told his lead agent to do something valuable in Slack; it spun up a Kanban board, split work across four agent profiles with dependency gating, and returned a QA'd summary of a packaged offer — described rather than quoted since the output garbled in transcription.

## Numbers & Benchmarks

- **178 tasks** — completed by his multi-agent "CTO" fleet to build a full internal dashboard.
- **5 of 5 tasks** — done live on the call by a four-agent team (research, packaging, copy, QA) assembling a demo offer, hallucination-checked first.
- **$9/mo** — Hostinger one-click VPS deploy; **$5 then $10/mo** — OpenCode Go, ~31,000 requests/5hrs to DeepSeek V4 Flash.
- **~60 tools** preinstalled; **80% weekly usage** — his ceiling on a $200/mo Codex plan hammering Hermes on GPT-5.5.
- **71,000-word book** — written by five agents from five chapters he supplied.
- **~4–6 months** — how long he's run Hermes unsupervised ("YOLO" mode) incident-free, credited partly to instructing it to cite sources first.

## Pitfalls

- **Configuring everything at once** — messaging, Docker, every integration before the base agent works; verify one model first.
- **Pasting API keys directly into Hermes** — bypasses Composio's auth layer; route access through Composio instead.
- **Treating it as a copy-paste chatbot** — the value is in standing, proactive goals, not manual back-and-forth.
- **Skipping human approval gates** — sign-off is required before high-stakes actions like public posts or cold-email sends.
- **Leaving a VPS open** — without Tailscale and allow-lists, anyone who finds the bot's channel could reach it.

## Related Lessons

- [[426 - CEO Dashboard]] — the lesson just before this one.
- [[428 - BONUS AI Dream 100 Machine]] — the lesson just after this one.

## Resources / Links

**Links**
- [https://gamma.app/docs/Hermes-Agent-AI-That-Works-For-You-wy2n0qcleazfo98](https://gamma.app/docs/Hermes-Agent-AI-That-Works-For-You-wy2n0qcleazfo98)
- [https://docs.google.com/document/d/1iw_cCbGQNsbmJVCctoSPrRZycJCEBufyRANGK9AR58k/edit?usp=sharing](https://docs.google.com/document/d/1iw_cCbGQNsbmJVCctoSPrRZycJCEBufyRANGK9AR58k/edit?usp=sharing)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2159184305/posts/2198129445._
