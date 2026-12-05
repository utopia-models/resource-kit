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
  lesson_number: 430
  module: "AI Development & Workflows"
  position_in_module: 4
  title: "[DO NOT SKIP] VSCode Setup - OpenCode Claude Access Removed"
  duration: "8:20"
  duration_seconds: 500
  video_host: wistia
  media_id: 8p76tmtqdv
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2159641070/posts/2195972876"
transcript: "[[transcript|Full transcript]]"
transcript_provenance: "machine-transcribed (mlx-whisper large-v3) — no host captions for this lesson"
references:
  - "[[429 - START HERE How To Use AI Agents To Capitalize On Sales Velocity]]"
  - "[[431 - 1 - Intro + Claude Code Setup]]"
display_name: "[DO NOT SKIP] VSCode Setup - OpenCode Claude Access Removed"
summary: About 48 hours before recording this, Anthropic cut off subscription-based Claude access inside the OpenCode IDE, which the course had used as its main driver up to this point.
module_dir: 13 - AI Development & Workflows
prev: "[[429 - START HERE How To Use AI Agents To Capitalize On Sales Velocity]]"
next: "[[431 - 1 - Intro + Claude Code Setup]]"
concepts: ["[[Claude Code]]", "[[GoHighLevel]]"]
tags: [ai-assisted-agency, client-ascension, ai-development-workflows, vscode, claude-code, tool-setup]
---

# 430 - [DO NOT SKIP] VSCode Setup - OpenCode Claude Access Removed

> _Transcript corrections: "Cloud"/"Cloud Code" → "Claude"/"Claude Code" and "Kimmy" → "Kimi" throughout — both are clear STT mishearings of homophones/near-homophones and are corrected below._

## TL;DR

About 48 hours before recording this, Anthropic cut off subscription-based Claude access inside the OpenCode IDE, which the course had used as its main driver up to this point. Rather than re-record everything, the instructor swaps the IDE to Visual Studio Code with Anthropic's own Claude Code extension and walks through the install, login, and two settings needed to reproduce the exact same workflow. Watch this before continuing if your OpenCode setup has stopped authenticating.

## What This Lesson Teaches

After this lesson, the viewer can restore working Claude Code access by installing VS Code and Anthropic's official extension, logging in with a normal Claude.ai subscription instead of the far pricier API key, and configuring the non-interactive (no constant approval prompts) mode the rest of the course depends on — so every subsequent workflow lesson transfers over unchanged, just inside a different editor.

## The Play

1. Go to code.visualstudio.com and download VS Code for your OS (Mac shown, Windows also supported).
2. Install it — on Mac, drag it into Applications — then open it.
3. Open the Extensions panel (the bottom icon of the five on the left rail), search "Claude," and install "Claude Code for VS Code," published by Anthropic itself. Trust the publisher.
4. Open Settings and turn on the one option needed: "Allow dangerously skipped permissions," so Claude doesn't stop to ask approval for every action.
5. Click the new Claude Code icon, run `/login`, pick the Claude.ai subscription option, and authorize in the browser tab that opens. Send a test message to confirm you're logged in.
6. Use File > Open Folder to open your Claude workspace project folder (set up later in the course) and accept "trust the authors."
7. Inside the Claude Code panel, click "bypass permissions" (a separate toggle from step 4) so it stays non-interactive, and set the thinking/effort level to Max or High.
8. Optional: install an alternative model the same way — search "Kimi" in Extensions to add Kimi Code, from Moonshot AI, as a cheaper alternative to Claude.
9. From here, follow the rest of the course exactly as taught for OpenCode — open folders and run Claude Code (or an alternative) the same way; only the editor chrome changes.

## Tools & Stack

- **Visual Studio Code** — new primary IDE, replacing OpenCode; made by Microsoft and broadly supported by AI coding tools, which is why the instructor trusts it won't lose provider access the way OpenCode just did.
- **Claude Code extension (Anthropic)** — the official VS Code extension used to access Claude; because Anthropic publishes it directly, cutting it off would mean cutting off their own product.
- **OpenCode** — the IDE used earlier in the course; still usable in general, but its subscription-based route into Claude stopped working roughly two days before this recording. Its API-key route to Claude still works but costs significantly more.
- **Kimi Code (Moonshot AI)** — an alternate, cheaper coding-model extension, installed the same way as Claude Code; used elsewhere in the course alongside Claude.

## Numbers & Benchmarks

- **~48 hours ("over the weekend or so")** — how recently before this recording Anthropic removed Claude subscription access from OpenCode, per the instructor's own estimate.
- **8:20 (500 seconds)** — total runtime of this lesson.
No pricing or performance figures were given with usable context beyond the general note that API-key access is "significantly more expensive" than a Claude subscription.

## Pitfalls

- **Assuming an existing OpenCode setup still works** — subscription-based Claude access inside it was cut off; only the much costlier API key still connects.
- **Skipping "Allow dangerously skipped permissions" in Settings** — without it, Claude Code interrupts to approve every action instead of running a workflow end-to-end.
- **Missing the separate "bypass permissions" toggle inside the Claude Code panel** — it's distinct from the settings-panel option in step 4 and is also required for non-interactive runs.
- **Expecting the rest of the course's screenshots to literally match VS Code** — the instructor isn't re-recording remaining lessons; the viewer has to reproduce the same OpenCode steps inside VS Code themselves.

## Related Lessons

- [[429 - START HERE How To Use AI Agents To Capitalize On Sales Velocity]] — the lesson just before this one in sequence
- [[431 - 1 - Intro + Claude Code Setup]] — the lesson just after this one in sequence

## Resources / Links

**Links**
- [https://code.visualstudio.com/](https://code.visualstudio.com/)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2159641070/posts/2195972876._
