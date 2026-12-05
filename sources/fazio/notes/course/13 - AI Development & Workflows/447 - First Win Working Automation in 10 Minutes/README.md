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
  lesson_number: 447
  module: "AI Development & Workflows"
  position_in_module: 21
  title: "First Win: Working Automation in 10 Minutes"
  duration: "21:04"
  duration_seconds: 1264
  video_host: wistia
  media_id: "902a4qv09o"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2159184306/posts/2189330614"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[446 - Error Handling & Alerting]]"
  - "[[448 - Where to Find More N8N Templates]]"
display_name: "First Win: Working Automation in 10 Minutes"
summary: "Lucas builds a five-node n8n workflow live, from a blank canvas, for a fictional productized design agency: a client fills out a form, an AI agent categorizes the request, a Trello card gets created with the parsed details, and a Slack DM confirms it happened."
module_dir: 13 - AI Development & Workflows
prev: "[[446 - Error Handling & Alerting]]"
next: "[[448 - Where to Find More N8N Templates]]"
concepts: ["[[Claude]]", "[[OpenRouter]]", "[[Slack]]", "[[Trello]]"]
tags: [ai-assisted-agency, client-ascension, ai-development-workflows, n8n, workflow-automation, ai-agent]
---

# 447 - First Win Working Automation in 10 Minutes

## TL;DR

Lucas builds a five-node n8n workflow live, from a blank canvas, for a fictional productized design agency: a client fills out a form, an AI agent categorizes the request, a Trello card gets created with the parsed details, and a Slack DM confirms it happened. A hands-on build-along, not new theory — worth watching in full if you haven't set up Trello credentials or an output parser in n8n before; this note gives the sequence and the traps.

## What This Lesson Teaches

After this lesson the viewer can wire n8n's form trigger into an AI Agent node backed by OpenRouter, force that agent's output into separate structured fields with an output parser, push those fields into a new Trello card, and fire a Slack notification on completion — including generating Trello API credentials from scratch and locating a Trello list ID that n8n's UI doesn't expose directly.

## The Play

1. Sign up for n8n (covered earlier) and create a new workflow.
2. Add a Form node as the trigger. Title it, add fields — name, email, a priority dropdown (high/medium/low), a due-date calendar field, request details — and drag fields into order.
3. Add an AI Agent node. Override its default of pulling the raw prompt from the trigger, and instead define a separate system message and user message.
4. Attach a chat model via OpenRouter rather than a single provider directly, and select GPT-4.1 mini.
5. Turn on "require specific output format," add a Structured Output Parser node, and define its schema so the reply returns as separate fields instead of one text blob.
6. Add a Trello "Create a Card" node. Set up a new credential with an API key plus a generated token (not the client secret) via n8n's docs and Trello's Power-Up admin portal.
7. Find the target list's ID by creating a throwaway test card on the board, appending `.json` to the board's URL, and reading off the `listId` beside the matching list name.
8. Map the card's title and description to the parsed AI output: client name, email, request details, priority, due date.
9. Add a Slack "Send a Message" node, connect via OAuth, and format a DM (bold header, card details, link to the card).
10. Run the workflow end to end, submitting the test form and checking each node's output.
11. Flip the workflow to Active and hand out the production form URL to go live.

## Tools & Stack

- **n8n** — hosts the whole build: its native form builder, AI Agent node, and node canvas.
- **OpenRouter** — model-routing layer used instead of wiring a single provider directly, so the model can be swapped without redoing credentials.
- **GPT-4.1 mini** — the chat model chosen for the agent step; called adequate since categorizing a request doesn't need a top-tier model.
- **Trello** — destination for the structured request, via an API key + token credential pair.
- **Slack** — completion notification, connected by OAuth.
- **Claude** — used outside the n8n canvas to generate the JSON schema fed into the structured output parser.

## Scripts / Templates / Prompts

The AI Agent's system message casts the model as a request categorizer whose job is to read the raw form submission and produce everything a detailed Trello card needs: client name, email, request details, priority, and due date. Lucas's first pass under-delivered — a bare card with no expanded detail — until he added an explicit instruction to expand the client's request into requirements, inspiration, timeline suggestions, and detailed task instructions. The user message is a short one-liner asking the agent to categorize and build the card "for the following request," followed by the form's fields dragged in as variables.

_(Described rather than quoted — the transcript is host-captioned prose, not on-screen text, and the exact phrasing shifted between Lucas's first and revised pass.)_

## Pitfalls

- **Grabbing the Trello client secret instead of the token** — the instinctive move; the credential needs the API key plus a generated *token*, not the secret next to it.
- **Leaving the AI Agent on its default prompt source** — it tries to pull the raw trigger output as the prompt unless manually overridden to define the prompt below.
- **Skipping the output parser** — without it the agent returns one text string, which can't be mapped field-by-field into Trello or Slack.
- **Writing too thin a system prompt** — the first pass produced a bare-bones card; only adding "expand the request" instructions got a useful card body.

## Related Lessons

- [[446 - Error Handling & Alerting]] — the lesson just before this one
- [[448 - Where to Find More N8N Templates]] — the lesson just after this one

## Resources / Links

**Links**
- [https://whimsical.com/n8n-example-JdABq9xcFdTfsTLW5PDvE8](https://whimsical.com/n8n-example-JdABq9xcFdTfsTLW5PDvE8)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2159184306/posts/2189330614._
