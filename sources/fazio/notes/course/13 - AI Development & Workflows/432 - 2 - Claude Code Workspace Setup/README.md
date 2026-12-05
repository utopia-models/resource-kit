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
  lesson_number: 432
  module: "AI Development & Workflows"
  position_in_module: 6
  title: "2 - Claude Code Workspace Setup"
  duration: "6:58"
  duration_seconds: 418
  video_host: "wistia"
  media_id: "dglqpenpz3"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2159641070/posts/2195708738"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[431 - 1 - Intro + Claude Code Setup]]"
  - "[[433 - 3 - Connecting API Keys + Ad Creation Workflow]]"
display_name: 2 - Claude Code Workspace Setup
summary: "Having already installed OpenCode/Claude Code and connected GitHub in the prior lesson, the viewer now downloads a pre-built \"Claude workspace\" starter kit — a folder structure plus a `CLAUDE.md` instruction file and hooks — and runs a single initialization prompt inside OpenCode to stand it up as their permanent base for all client work."
module_dir: 13 - AI Development & Workflows
prev: "[[431 - 1 - Intro + Claude Code Setup]]"
next: "[[433 - 3 - Connecting API Keys + Ad Creation Workflow]]"
concepts: ["[[Claude Code]]"]
tags: [ai-assisted-agency, client-ascension, claude-code, workspace-setup, para-method, hooks]
---

# 432 - 2 - Claude Code Workspace Setup

## TL;DR

Having already installed OpenCode/Claude Code and connected GitHub in the prior lesson, the viewer now downloads a pre-built "Claude workspace" starter kit — a folder structure plus a `CLAUDE.md` instruction file and hooks — and runs a single initialization prompt inside OpenCode to stand it up as their permanent base for all client work. Short, mechanical, worth watching once if you've never run the init prompt before; otherwise this note covers the sequence.

## What This Lesson Teaches

After this lesson the viewer can install the starter workspace, initialize it with one prompt run inside OpenCode, and understand — without reading the internals — why `CLAUDE.md` and the accompanying hooks exist: hooks backstop the instructions so the agent reliably follows the folder conventions even when it would otherwise drift.

## The Play

1. Confirm OpenCode/Claude Code and GitHub are already installed and connected (covered in the prior lesson).
2. Open the Claude Code prompt stack doc (linked in the lesson) and go to tab 8, "Claude workspace," to get the starter zip.
3. Download the zip into Documents (or wherever work files normally live).
4. Extract it — double-click on Mac, or right-click and "Extract All" on Windows.
5. In OpenCode, click the sidebar plus button (or "Open Project") and select the extracted workspace folder.
6. Open the workspace's own `README.md`, copy its initialization prompt, paste it into OpenCode, and run it.
7. While it runs, open `CLAUDE.md` to see the operating instructions the agent will follow — not required reading, but useful context.
8. The init run installs any tools the hooks depend on, creates a `.env` for API keys, creates a `.gitignore` so `.env` is never pushed to GitHub, logs into GitHub, and creates a new repo to back the workspace up.
9. From that point on, do all client work from inside this folder — Claude Code loads `CLAUDE.md` fresh every session and organizes files into it automatically.

## Tools & Stack

- **OpenCode** — the environment the workspace is opened and initialized in; where the init prompt is pasted and run.
- **Claude Code** — the agent that operates inside the workspace going forward, governed by `CLAUDE.md` and enforced by hooks.
- **GitHub** — a repo is created during init to back up the workspace automatically.
- **Claude workspace starter pack (zip)** — the deliverable itself: pre-built folders, `CLAUDE.md`, hooks, `.claude/` settings, and a `README.md` carrying the init prompt.

## Scripts / Templates / Prompts

The initialization prompt itself lives inside the downloaded workspace's own `README.md`, not in this video — the instructor has the viewer copy and paste it as-is rather than reading it aloud, so no verbatim text is available to capture here. Per the transcript, running it triggers: a dependency check for the hooks, `.env` creation for API keys, `.gitignore` creation, and GitHub login plus a new backup repo. Get the exact wording from the workspace zip itself.

## Pitfalls

- **Hidden files stay hidden by default** — `.claude/` and `.gitignore` won't show in Finder until you press Cmd+Shift+. on Mac; mistaking this for a failed setup is an easy false alarm.
- **Agents don't always follow `CLAUDE.md` perfectly** — that's the stated reason hooks exist: they enforce behavior (like how API keys and file moves are handled) that plain instructions alone don't guarantee.
- **Never delete finished client work** — completed or inactive projects move to the `archives` folder; the instructor is explicit that archiving, not deleting, is the correct move.
- **Don't let `.env` reach GitHub** — it holds API keys; the init prompt's `.gitignore` step exists specifically to keep it out of the repo.

## Related Lessons

- [[431 - 1 - Intro + Claude Code Setup]] — the prior lesson, where OpenCode/Claude Code and GitHub are installed and connected before this workspace is built on top of them
- [[433 - 3 - Connecting API Keys + Ad Creation Workflow]] — the next lesson, which wires real API keys into the `.env` file created here and builds a repeatable workflow on top of this structure

## Resources / Links

**Links**
- [https://docs.google.com/document/d/17n-1RObHemPusv2lXf3EaZp9RH98OEmNPX3sStewBYQ/edit?usp=sharing](https://docs.google.com/document/d/17n-1RObHemPusv2lXf3EaZp9RH98OEmNPX3sStewBYQ/edit?usp=sharing)
- [https://drive.google.com/file/d/1uuXpEIUX0vo1tK4D01pH03GJHkxbCZkj/view?usp=sharing](https://drive.google.com/file/d/1uuXpEIUX0vo1tK4D01pH03GJHkxbCZkj/view?usp=sharing)
- [https://opencode.ai/download](https://opencode.ai/download)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2159641070/posts/2195708738._
