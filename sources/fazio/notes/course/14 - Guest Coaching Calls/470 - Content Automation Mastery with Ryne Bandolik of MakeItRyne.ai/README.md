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
  lesson_number: 470
  module: "Guest Coaching Calls"
  position_in_module: 3
  title: "\"Content Automation Mastery\" with Ryne Bandolik of MakeItRyne.ai"
  duration: "52:14"
  duration_seconds: 3134
  video_host: wistia
  media_id: "1sz0wzdfw1"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2160244832/posts/2199713089"
transcript: "[[transcript|Full transcript]]"
transcript_provenance: "machine-transcribed (mlx-whisper large-v3) — no host captions for this lesson"
references:
  - "[[469 - The D100 Machine with Jake Mamrak]]"
display_name: "\"Content Automation Mastery\" with Ryne Bandolik of MakeItRyne.ai"
summary: "Guest operator Ryne Bandolik shows a coaching call the \"content studio\" he built by talking his vision through with Claude and app-builder Fable — one dashboard that turns an idea into a script and cloned-creator-style B-roll, walks him through a teleprompter recording, edits the clip, writes platform captions, and feeds a ManyChat funnel."
module_dir: 14 - Guest Coaching Calls
prev: "[[469 - The D100 Machine with Jake Mamrak]]"
concepts: ["[[Claude]]", "[[GoHighLevel]]", "[[Google Drive]]", "[[OpenRouter]]"]
tags: [ai-assisted-agency, client-ascension, guest-coaching-calls, content-automation, ai-video-generation, vibe-coding]
---

# 470 - Content Automation Mastery with Ryne Bandolik of MakeItRyne.ai

## TL;DR

Guest operator Ryne Bandolik shows a coaching call the "content studio" he built by talking his vision through with Claude and app-builder Fable — one dashboard that turns an idea into a script and cloned-creator-style B-roll, walks him through a teleprompter recording, edits the clip, writes platform captions, and feeds a ManyChat funnel. The value is the build process and stack, not a script to copy — watch the recording for the UI walkthrough.

## What This Lesson Teaches

A viewer can plan their own semi-automated content pipeline: how to scope a build by interviewing an AI architect instead of spec'ing every feature themselves, which tools cover each stage (ideation, script, B-roll, recording, editing, captions, distribution), how to keep AI spend down by routing cheap tasks to cheap models, and which parts of a build like this are genuinely worth borrowing existing code for.

## The Play

1. Provision an always-on server — nothing else works without a host that never sleeps.
2. Open a conversation with an AI build partner (Claude plus Fable) and describe the end-state vision in plain terms, not a spec.
3. Ask the AI to interview you back — what matters (analytics, branding, workflow) rather than you dictating requirements. The host names this "reverse prompting": state the goal, let the model ask what it needs, build from the answers.
4. Let the AI draft the full scope, then sort features into must-have, nice-to-have, later.
5. Ship the core loop (idea in, video out) before layering funnels or analytics.
6. Pick each supporting tool by what accounts you already hold — Ryne wired in Higgsfield, ManyChat, YouTube because he already had those accounts, not from benchmarking.
7. Use the most trusted model for architecture and the first build, then delegate later feature work to cheaper models once scope is locked.
8. Run a daily agent that reports AI spend by platform each morning and recommends cheaper swaps (e.g., DeepSeek); approve swaps one at a time.
9. Launch on the cheapest available host to validate, then migrate to a scalable host as usage and complexity outgrow it.
10. To clone a creator's style, feed the AI real examples of their posts and have it replicate structure and branding in your own voice.
11. For one-off assets the studio doesn't template (his example: an 8-minute VSL), prompt the coding agent directly in a terminal and let the output drop into the same library.

## Tools & Stack

- **Claude** — scopes the build via clarifying questions; generates one-off video assets from a terminal prompt.
- **Fable** — app-builder trusted most for full architecture and big builds; paired with cheaper LLMs for routine coding after scoping.
- **Kimi K2** — lower-cost LLM some build/content tasks route to.
- **DeepSeek** — cheaper job substitute, suggested by his cost-monitoring agent.
- **OpenRouter** — routes between multiple LLMs.
- **Hermes CLI** — agent-orchestration tool for delegating build tasks.
- **Whisper CLI** — generates teleprompter/caption copy from speech.
- **Higgsfield** — footage featuring his own AI avatar/likeness.
- **Runway** — the rest of the B-roll and motion graphics.
- **ManyChat** — auto-replies to keyword Instagram comments, collects email, adds to newsletter.
- **Plausible** + **YouTube API** — real-time analytics; Instagram/TikTok not yet wired in.
- **Google Drive** — optional handoff for finished clips.
- **ngrok** — free initial hosting, being migrated toward AWS for speed.
- **ChatCode.io** — open-source editor another operator suggested as a faster starting point than building from scratch, and to auto-trim dead air from long uncut takes.

## Numbers & Benchmarks

- **2–3 weeks** — time to build the first working studio with Fable, including nights until 3am.
- **~90%** — his estimate of how much of a finished video is shot and edited by the studio without manual touch-up.
- **1–2 hours/week** — his target time to batch a full week of content once the studio was running, versus daily shooting.
- **67 posts / 460 followers** — his own Instagram after roughly two-plus weeks posting AI-assisted content.

## Pitfalls

- **Building the video editor from scratch** — the most time-consuming part of the build; he'd rather have started from an existing open-source editor repo.
- **Cheap hosting doesn't scale** — ngrok validated the idea fine, but analytics and rendering slowed as complexity grew, forcing an AWS migration.
- **Long-form breaks the single-take workflow** — a 60-second clip is one take; an 8-minute video with flubbed takes has no clean stitching solution yet, so he records straight through and cuts mistakes out after, rather than re-shooting segments.
- **Under-tuned B-roll and teleprompter read as fake** — nailing both took longest, since generic output reads as obviously AI-made.
- **Going all-in on SaaS** — he avoids pure SaaS since anyone can build a similar tool now; he leans toward done-for-you/done-with-you offers instead.

## Related Lessons

- [[469 - The D100 Machine with Jake Mamrak]] — the guest coaching call immediately before this one.
- This is the final lesson in the "Guest Coaching Calls" module (position 3 of 3) — there is no next lesson.

## Resources / Links

**Links**
- [https://www.instagram.com/makeitryne.ai/](https://www.instagram.com/makeitryne.ai/)
- [https://www.youtube.com/@makeitryne](https://www.youtube.com/@makeitryne)
- [https://makeitryne.ai/](https://makeitryne.ai/)

---

_Corrections: the machine transcript renders the presenter's name as "Ryan" throughout; the official lesson title spells it "Ryne Bandolik," used here. "Kimmy K three" is corrected to "Kimi K2"; "Higgs field" to "Higgsfield." One name did not resolve: a creator Ryne cites as a benchmark ("MavGBT," ~3M views) is unclear from context and omitted above rather than guessed._

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2160244832/posts/2199713089._
