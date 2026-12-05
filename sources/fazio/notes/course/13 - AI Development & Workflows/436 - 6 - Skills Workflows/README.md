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
  lesson_number: 436
  module: "AI Development & Workflows"
  position_in_module: 10
  title: "6 - Skills > Workflows"
  duration: "11:01"
  duration_seconds: 661
  video_host: "wistia"
  media_id: "jndbqqx0oh"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2159641070/posts/2195831473"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[435 - 5 - MCP Servers, CLI Tools, & Email Marketing Design]]"
  - "[[437 - 7 - Cheap Alternative AI Models]]"
display_name: 6 - Skills > Workflows
summary: This lesson shows how to stitch a set of individually-built Claude Code (or Codex) skills into one automated pipeline, using the Dream 100 prospecting process as the worked example.
module_dir: 13 - AI Development & Workflows
prev: "[[435 - 5 - MCP Servers, CLI Tools, & Email Marketing Design]]"
next: "[[437 - 7 - Cheap Alternative AI Models]]"
concepts: ["[[Claude Code]]", "[[Gamma]]", "[[Perplexity]]"]
tags: [ai-assisted-agency, client-ascension, ai-development-workflows, claude-code-skills, automation, dream-100]
---

# 436 - 6 - Skills Workflows

## TL;DR

This lesson shows how to stitch a set of individually-built Claude Code (or Codex) skills into one automated pipeline, using the Dream 100 prospecting process as the worked example. Instead of one skill doing everything, each stage of a business process becomes its own skill, and a final "workflow" skill chains them so the whole thing runs from a single slash command.

## What This Lesson Teaches

After this lesson, the viewer can take any multi-stage process in their business, break it into discrete skills, build and refine each one until it performs reliably on its own, and then have the AI combine those separate skills into a single end-to-end pipeline — one that takes a raw input (like a CSV of leads) and carries it all the way through to a finished, delivered output without manual handoffs between stages.

## The Play

1. Map the target process on a whiteboard as a sequence of distinct stages. For Dream 100, the instructor lands on four: research, deliverable creation, presentation, and delivery.
2. For each stage, list what actually has to happen inside it. Research, for example, breaks further into market research (pain points, value-add angles), then per-prospect research, ending in a report with problems identified and deliverable suggestions.
3. Build one skill at a time — do not try to build the whole workflow in one sitting. Sit down with the AI, explain the exact process for that single stage, the desired end output, and any tools it needs (the instructor gives Perplexity, used via its API key, as the research tool).
4. Iterate on that one skill until it's reliable: correct its mistakes, give it examples, share screenshots, and keep refining before locking it in as a skill.
5. Repeat steps 3–4 for every remaining stage individually (deliverable, presentation, delivery), each becoming its own callable skill.
6. Once all stage-skills exist, tell the AI to combine them: list the skills, describe the trigger input (a CSV of leads), and specify that the skills should run one after another using each prior skill's output.
7. Have the AI turn that chained sequence into its own workflow skill, bound to a single custom slash command, so the entire multi-stage process runs unattended from one trigger.

## Tools & Stack

- **Claude Code** — used to build, refine, and save each individual process stage as a reusable skill, then to combine those skills into one chained workflow skill.
- **Codex** — mentioned alongside Claude Code as an equivalent tool for building skills; the same skill/workflow approach applies regardless of which is used.
- **Perplexity** — cited as the example research tool for the Dream 100 research skill, accessed via its API key.
- **Gamma** — referenced as the tool used to actually build the presentation deliverable sent to the prospect.

## Pitfalls

- **Trying to build the full multi-stage workflow in one pass** — the instructor is explicit that you build and perfect one skill at a time first, then combine; skipping straight to "do my whole Dream 100" produces something that doesn't reliably work.
- **Skipping the refinement loop on an individual skill** — a skill only becomes chainable once it's been corrected, shown examples, and tested until it does its one job perfectly; an unrefined skill breaks the workflow that depends on it.

## Related Lessons

- [[435 - 5 - MCP Servers, CLI Tools, & Email Marketing Design]] — the lesson just before this one in sequence
- [[437 - 7 - Cheap Alternative AI Models]] — the lesson just after this one in sequence

## Resources / Links

**Links**
- [https://docs.google.com/document/d/17n-1RObHemPusv2lXf3EaZp9RH98OEmNPX3sStewBYQ/edit?usp=sharing](https://docs.google.com/document/d/17n-1RObHemPusv2lXf3EaZp9RH98OEmNPX3sStewBYQ/edit?usp=sharing)
- [https://drive.google.com/file/d/1uuXpEIUX0vo1tK4D01pH03GJHkxbCZkj/view?usp=sharing](https://drive.google.com/file/d/1uuXpEIUX0vo1tK4D01pH03GJHkxbCZkj/view?usp=sharing)
- [https://opencode.ai/download](https://opencode.ai/download)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2159641070/posts/2195831473._
