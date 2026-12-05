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
  lesson_number: 435
  module: "AI Development & Workflows"
  position_in_module: 9
  title: "5 - MCP Servers, CLI Tools, & Email Marketing Design"
  duration: "20:51"
  duration_seconds: 1251
  video_host: wistia
  media_id: "d4wgoyv018"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2159641070/posts/2195742751"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[434 - 4 - Claude Code & Meta Ads]]"
  - "[[436 - 6 - Skills Workflows]]"
display_name: 5 - MCP Servers, CLI Tools, & Email Marketing Design
summary: MCPs let Claude Code talk to outside apps, but every MCP loaded eats context window at session start — so the instructor is selective, converts API-style MCPs into lightweight CLI tools, and demonstrates a design MCP called Paper that has Claude build a fully editable eight-email welcome flow from one prompt.
module_dir: 13 - AI Development & Workflows
prev: "[[434 - 4 - Claude Code & Meta Ads]]"
next: "[[436 - 6 - Skills Workflows]]"
concepts: ["[[Claude Code]]", "[[GoHighLevel]]", "[[Meta Ads]]"]
tags: [ai-assisted-agency, client-ascension, ai-development-workflows, mcp, cli-tools, email-design]
---

# 435 - 5 - MCP Servers, CLI Tools, & Email Marketing Design

## TL;DR

MCPs let Claude Code talk to outside apps, but every MCP loaded eats context window at session start — so the instructor is selective, converts API-style MCPs into lightweight CLI tools, and demonstrates a design MCP called Paper that has Claude build a fully editable eight-email welcome flow from one prompt. Watch the middle section live to see Paper run; the mechanics are captured below.

## What This Lesson Teaches

After this lesson the viewer can judge when an MCP is worth its context-window cost versus rewriting it as a CLI tool, connect Paper to OpenCode/Claude Code, and generate editable, on-brand email designs (or other UI) without hand-coding HTML.

## The Play

1. Every loaded MCP announces its full instructions at session start, burning 60-80k tokens of the 200k context window before real work begins — so keep only MCPs tied to an actual desktop app.
2. For API-style access, ask Claude to convert the MCP into a CLI tool instead, or have it write a one-off script for occasional needs.
3. To connect Paper (a Figma-style design tool with its own MCP): download the desktop app, open its MCP page, copy the OpenCode setup snippet, paste it into a fresh session, then fully quit and relaunch OpenCode so the MCP loads (verify under status/MCP).
4. Feed Claude a pre-written prompt asking it to design an eight-email welcome flow in Paper, inserting the target brand's site (demoed with RiseSupps.com).
5. Claude runs the sequence itself: research the brand, define a matching design system, generate hero images via File AI, build each email as an artboard in Paper, then screenshot each to self-check quality.
6. Edit the output by hand in Paper just like Figma — resize, swap images, rewrite copy — since it stays fully editable, unlike raw generated HTML.
7. Export a finished design as PNG (ads/social) or as React, CSS, or Tailwind (for a page Claude can deploy elsewhere).
8. To improve results further: build a "skills" folder from real email-marketing training transcripts and a project context folder with brand voice/market research, then have Claude use both when writing copy and choosing layout.
9. For an MCP you'll use occasionally (demoed with a YouTube-transcript MCP), install it the same way, then immediately ask Claude to convert it into a standalone CLI tool and disable the MCP — Claude researches the source, writes a single Python script, installs it (e.g. `resources/tools`), and tests every command; "use the CLI" then triggers reliably, where MCP autouse sometimes doesn't fire.

## Tools & Stack

- **Claude Code (via OpenCode)** — orchestrates every MCP/CLI interaction.
- **Paper (paper.design)** — Figma-alternative with its own MCP; generates and hand-edits the email flow and other UI (a portfolio page, a music-player UI) from a single prompt.
- **File AI (fal.ai)** — image-generation API Paper's workflow calls for hero images; reused an API key set up in an earlier lesson.
- **Figma MCP** — comparison point only; instructor calls results with it mixed.
- **YouTube transcript MCP** — demoed, then converted into a CLI tool to avoid its context cost.

## Numbers & Benchmarks

- **200,000 tokens** — standard Claude Code context window per session; exceeding it triggers "compacting," which can lose key details.
- **60,000-80,000 tokens** — context the instructor has seen burned instantly by users running 10-20 MCPs at once.
- **$20/month** — Paper's subscription after the free tier's MCP tool-call allowance runs out (roughly three email designs' worth free, in his experience).
- **~89%** — his estimate of how far one Paper prompt gets a client-ready email flow.
- **~10 minutes** — time from prompt to all eight emails finished in Paper.

## Pitfalls

- **Loading too many MCPs** — shrinks usable context and shortens how long you can productively work with the AI in one session.
- **Relying on MCP autouse** — Claude doesn't always reach for an installed MCP; a converted CLI tool triggers reliably when you just say "use the CLI."
- **Expecting one prompt to be final** — the demo had cut-off text, rough image placement, and generic copy with no brand voice fed in; treat it as a strong first draft needing a cleanup pass.
- **Coding raw HTML for AI designs** — hard to edit and burns tokens on every revision; a real design tool keeps output editable like a Figma file.

## Related Lessons

- [[434 - 4 - Claude Code & Meta Ads]] — the lesson just before this one in sequence
- [[436 - 6 - Skills Workflows]] — the lesson just after this one in sequence, on building Claude "skills" (referenced in this lesson as the next step for email-copy training)

## Resources / Links

**Links**
- [https://docs.google.com/document/d/17n-1RObHemPusv2lXf3EaZp9RH98OEmNPX3sStewBYQ/edit?usp=sharing](https://docs.google.com/document/d/17n-1RObHemPusv2lXf3EaZp9RH98OEmNPX3sStewBYQ/edit?usp=sharing)
- [https://drive.google.com/file/d/1uuXpEIUX0vo1tK4D01pH03GJHkxbCZkj/view?usp=sharing](https://drive.google.com/file/d/1uuXpEIUX0vo1tK4D01pH03GJHkxbCZkj/view?usp=sharing)
- [https://opencode.ai/download](https://opencode.ai/download)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2159641070/posts/2195742751._
