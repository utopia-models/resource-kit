---
artifact_type: note
type: module
role: module_index
status: active
version: 1.0
tenant: personal
created: 2026-10-09
updated: 2026-10-09
display_name: AI Development & Workflows
module:
  number: 13
  title: AI Development & Workflows
  lesson_count: 41
  runtime: "11:51:34"
summary: "41 lessons, 11:51:34 of material."
access_basis: "Shared workspace seat on the publisher's own platform (two seat holders)"
tags: [ai-assisted-agency, client-ascension, ai-development-workflows, module-index]
---

# 13 — AI Development & Workflows

**41 lessons · 11:51:34 of material**

| Lesson | Length | What it covers |
|---|---|---|
| [[427 - Hermes Agent Masterclass]] | 1:15:07 | Live Q&A masterclass on Hermes, a self-hosted "AI coworker" that runs continuously on a VPS or spare machine, unlike a chat tab such as Claude Code or Codex. |
| [[428 - BONUS AI Dream 100 Machine]] | 6:42 | This is a demo, not a tutorial: the instructor screen-shares a homemade internal tool — his "Dream 100 Machine" — that turns a handful of prospect details into a live, personalized quiz funnel, a Gamma-style landing page, and ten ready ad drafts, deployed automatically. |
| [[429 - START HERE How To Use AI Agents To Capitalize On Sales Velocity]] | 2:47:42 | Live 2h47m Day-2 session of Client Ascension's AI Business Challenge. |
| [[430 - [DO NOT SKIP] VSCode Setup - OpenCode Claude Access Removed]] | 8:20 | About 48 hours before recording this, Anthropic cut off subscription-based Claude access inside the OpenCode IDE, which the course had used as its main driver up to this point. |
| [[431 - 1 - Intro + Claude Code Setup]] | 22:53 | Lucas (cofounder, AI Assisted Agency / head of AI at Client Ascension) opens the AI module with a warning — don't automate a fulfillment process you haven't run by hand — then walks through the actual setup: a private GitHub repo, the OpenCode desktop app as the interface to Claude Code, and connecting via a Claude subscription instead of an API key. |
| [[432 - 2 - Claude Code Workspace Setup]] | 6:58 | Having already installed OpenCode/Claude Code and connected GitHub in the prior lesson, the viewer now downloads a pre-built "Claude workspace" starter kit — a folder structure plus a `CLAUDE.md` instruction file and hooks — and runs a single initialization prompt inside OpenCode to stand it up as their permanent base for all client work. |
| [[433 - 3 - Connecting API Keys + Ad Creation Workflow]] | 10:32 | This lesson walks through connecting an external API (fal.ai) to Claude Code via an API key, running a pre-built prompt that scrapes a client site and generates static ad creatives, then converting that one-off run into a reusable Claude Code skill invoked with a slash command. |
| [[434 - 4 - Claude Code & Meta Ads]] | 14:35 | A screen-recorded walkthrough of wiring Claude Code directly into a Facebook Ads account through Meta's own Marketing API, then using natural-language prompts to pull ad data and publish a paused ad set. |
| [[435 - 5 - MCP Servers, CLI Tools, & Email Marketing Design]] | 20:51 | MCPs let Claude Code talk to outside apps, but every MCP loaded eats context window at session start — so the instructor is selective, converts API-style MCPs into lightweight CLI tools, and demonstrates a design MCP called Paper that has Claude build a fully editable eight-email welcome flow from one prompt. |
| [[436 - 6 - Skills Workflows]] | 11:01 | This lesson shows how to stitch a set of individually-built Claude Code (or Codex) skills into one automated pipeline, using the Dream 100 prospecting process as the worked example. |
| [[437 - 7 - Cheap Alternative AI Models]] | 13:06 | Claude subscriptions get expensive and rate-limited fast once you're running agentic coding workflows daily. |
| [[438 - Systems Thinking 101]] | 19:59 | Lucas Synnott (head of AI at Client Ascension) argues the trait that separates agencies that scale from ones that stay a "job" isn't tools or effort — it's whether the owner thinks like a technician (fixes symptoms, one broken thing at a time) or a systems thinker (fixes the relationship between parts so the problem can't recur). |
| [[439 - What is N8N]] | 9:40 | Lucas (Client Ascension's head of AI) introduces N8N, the open-source automation tool the rest of the course builds its templates on, and explains why it beats Zapier and Make.com for running an AI-assisted agency. |
| [[440 - Core Workflow Building Blocks]] | 10:03 | Lucas (head of AI at Client Ascension) gives a fast tour of N8N's node categories — triggers, actions, transformation nodes, logic nodes, and AI nodes — so that later in the course you can open the prebuilt workflows and recognize what each piece does. |
| [[441 - N8N Hosting Cloud vs Self Host Setup Guide]] | 9:47 | Compares self-hosting n8n (community edition, on your own VPS) against paying for n8n Cloud, then walks through actually deploying a self-hosted instance on Railway, with Hostinger and the official n8n.io cloud shown as alternatives. |
| [[442 - N8N Self Hosted Google oAuth Setup]] | 6:15 | A pure setup walkthrough: connecting a Google account (Sheets, Drive, Docs, Calendar) to a self-hosted N8N instance requires manually creating a Google Cloud project and OAuth client, something N8N Cloud handles automatically. |
| [[443 - N8N GoHighLevel Setup]] | 5:39 | A click-through walkthrough of connecting GoHighLevel to n8n as an OAuth2 credential. |
| [[444 - How to Import & Modify Workflows]] | 8:04 | Lucas walks through the mechanics of getting a prebuilt n8n workflow (in this case, the course's YouTube script-writer automation) out of one n8n workspace and into another, then reconnecting the accounts it needs to run. |
| [[445 - Triggers, Agents, HTTP Request, Authorization (LIVE Walkthrough)]] | 14:32 | Lucas walks through a live, already-built n8n workflow — a Telegram idea in, an AI-drafted LinkedIn post out — to show how triggers, AI agent nodes, HTTP requests, and third-party credentials fit together. |
| [[446 - Error Handling & Alerting]] | 6:08 | n8n's default behavior is to kill an entire workflow the moment any node throws an error, and give you no notice. |
| [[447 - First Win Working Automation in 10 Minutes]] | 21:04 | Lucas builds a five-node n8n workflow live, from a blank canvas, for a fictional productized design agency: a client fills out a form, an AI agent categorizes the request, a Trello card gets created with the parsed details, and a Slack DM confirms it happened. |
| [[448 - Where to Find More N8N Templates]] | 4:57 | Lucas closes out the automation section with a browsing tip: two sites where you can pull premade n8n workflows beyond what the course already gives you. |
| [[449 - 1 - Intro to N8N]] | 13:27 | Lucas (head of AI at Client Ascension) opens the N8N section with a plain-language pitch: N8N is a node-based, visual automation tool that behaves like Zapier or Make but with fewer limits on integrations and pricing, and it can also run autonomous AI agents rather than just static triggers. |
| [[450 - 2 - N8N Interface]] | 15:26 | Lucas tours the n8n screen: top-level pages (overview, credentials, executions, data tables), the project/personal sidebar split, the seven trigger types, and editor controls (tidy up, workflow history, sticky notes, the AI panel). |
| [[451 - 3 - Basic Data & Logic]] | 13:39 | Lucas walks through a purpose-built n8n demo workflow (no real automation, just teaching nodes) to show how data behaves inside n8n: field types, referencing values between nodes, arrays, nested objects, and IF-node branching. |
| [[452 - 4 - Trigger Types & Setup]] | 13:27 | A reference walkthrough of every trigger node n8n offers — Manual, App Event, Schedule, Webhook, Form, Chat, and Error — using a companion workflow with a written breakdown of each one's purpose, pros, cons, and mistakes. |
| [[453 - 5 - Basic Flow Connections & Gmail Setup]] | 10:56 | Walks through wiring Gmail into n8n: authenticating (cloud vs. |
| [[454 - 6 - Form Creation & Basic AI Agent Setup]] | 11:03 | Lucas builds one small live automation — a form triggers an AI agent that drafts a welcome email, a wait node pauses, then Gmail sends it — to teach the nodes recurring across most workflows in the course. |
| [[455 - 7 - API Masterclass]] | 19:28 | A walkthrough of a companion n8n workflow built as a self-contained API reference: what an API is, when to reach for the built-in n8n node instead of a raw HTTP Request node, and how to configure GET/POST calls, auth, headers, and query params by hand. |
| [[456 - 8 - Webhooks & Flow Control]] | 8:16 | A node-by-node walkthrough of n8n's webhook trigger and core flow-control nodes, built around one demo workflow that's tested live with Postman. |
| [[457 - 9 - Booking Automation Example]] | 11:26 | A live, node-by-node build of one n8n automation: a Cal.com/Calendly booking triggers a formatted welcome email, logs the prospect into a ClickUp CRM list with custom fields, and pings the builder on Slack. |
| [[458 - 10 - Data Processing & Google Sheet Setup]] | 13:55 | A walkthrough of an n8n workflow that reads three Google Sheets (sales, customers, inventory), merges and aggregates the rows, uses AI-written code to compute summary stats, and emails a daily HTML report — plus a shorter section on appending and updating rows in a sheet. |
| [[459 - 11 - Error Handling & Automation]] | 4:01 | Build one shared "error workflow" in n8n that catches failures from any other workflow and posts
the details to Slack, then point every workflow's settings at that single error workflow instead
of rebuilding error handling inside each one. |
| [[460 - 12 - Vector Stores For Agent Personalization & Data Retrieval]] | 15:53 | Lucas builds a retrieval-augmented-generation (RAG) agent in n8n on a Supabase vector store, using his "TweetWriter" workflow as the live example. |
| [[461 - 13 - LIVE RAG Agent Build Walkthrough]] | 18:25 | An unscripted, start-from-zero build of a RAG agent in n8n: load a JSON export of tweets into a
Supabase vector store, then wire a chat agent to retrieve from it so its writing mimics a specific
voice. |
| [[462 - Poppy.ai Overview]] | 10:23 | Poppy AI is a visual whiteboard where you drop in reference media — videos, docs, links, notes — group it so an attached AI chat understands what each cluster is for, and then prompt against the whole board. |
| [[463 - POPPY TEAM VIDEO Basics of Poppy AI]] | 11:23 | A Poppy team member gives a fast orientation to the Poppy AI workspace: boards, the AI chat panel, and the range of content you can feed in as context. |
| [[464 - Easy Sales Call Analysis & Improvements]] | 3:05 | A short demo of Poppy's built-in "Sales Call Analysis" template: feed it a call transcript plus your offer info and it returns a breakdown of what happened on the call and what to do differently. |
| [[465 - The Four-Group System For Content Creation]] | 13:13 | Lucas Sennett stops Poppy AI output from sounding "AI-generic" by building a reusable brand-voice profile, then folds it into a four-group content board (skill, about-you, voice, output rules) reused across every project. |
| [[466 - Supercharged Dream 100 Prospect Analysis]] | 6:42 | Lucas builds a Poppy AI board that turns a single prospect's social profile into a personalized Dream 100 opening DM line — then shows how one follow-up prompt fixes an overly formal first draft. |
| [[467 - Writing YouTube Scripts With Poppy AI]] | 23:31 | Lucas screen-records himself using Poppy AI's canvas-based prompt-chain system, loaded with a template from a creator named Brian, to draft a full YouTube script. |

---

← Previous module: [[12 - Onboarding, Operations & Systems]] · Next module: [[14 - Guest Coaching Calls]] →

Up: [[README|all modules]] · [[../../README|corpus home]]
