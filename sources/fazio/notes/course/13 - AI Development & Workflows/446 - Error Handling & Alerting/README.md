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
  lesson_number: 446
  module: "AI Development & Workflows"
  position_in_module: 20
  title: "Error Handling & Alerting"
  duration: "6:08"
  duration_seconds: 368
  video_host: "wistia"
  media_id: "5n91yh1484"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2159184306/posts/2189330715"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[445 - Triggers, Agents, HTTP Request, Authorization (LIVE Walkthrough)]]"
  - "[[447 - First Win Working Automation in 10 Minutes]]"
display_name: Error Handling & Alerting
summary: "n8n's default behavior is to kill an entire workflow the moment any node throws an error, and give you no notice."
module_dir: 13 - AI Development & Workflows
prev: "[[445 - Triggers, Agents, HTTP Request, Authorization (LIVE Walkthrough)]]"
next: "[[447 - First Win Working Automation in 10 Minutes]]"
concepts: ["[[Client Ascension]]", "[[Slack]]"]
tags: [ai-assisted-agency, client-ascension, ai-development-workflows, error-handling, n8n, alerting]
---

# 446 - Error Handling & Alerting

## TL;DR

n8n's default behavior is to kill an entire workflow the moment any node throws an error, and give you no notice. Lucas shows how to flip that off for failure-prone nodes, route the failure down its own branch, and page yourself in Slack with the workflow name and the exact error text. Short, concrete, worth watching in full if you haven't wired an error branch before — otherwise this note covers the whole procedure.

## What This Lesson Teaches

You come out of this able to take any node that depends on an outside service — the running example is an AI Agent calling Claude — and make its failures visible instead of silent. That means knowing which nodes are actually likely to break, how to flip a node's error behavior from "stop everything" to "route to an error branch," how to build an alert message that names the workflow and the failure, and how to deliberately force a fake failure so you can confirm the alert actually fires before you trust it in production.

## The Play

1. Identify the risky node. A Set node you've already tested repeatedly is unlikely to fail; a node that calls an external API — Lucas's example is an AI Agent whose chat model is Claude — can fail any time that API is unavailable.
2. Open that node, go to its Settings tab, and change **On Error** from the default **Stop Workflow** to **Continue Using Error Output**. This splits the node's output into a success branch and a separate error branch.
3. Force a real test failure before trusting the branch: temporarily disconnect a required sub-component (here, the chat model sub-node feeding the AI Agent) so the node fails every time you run it, then click Run and confirm the error branch actually lights up.
4. Off the error branch, add a Set node (Lucas names the field "error") and populate it with the incoming error text.
5. From that Set node, connect to a notification node — Lucas picks Slack's "Send a Message," targeted at a specific user (himself, for the demo).
6. Build the alert body as an expression: literal text naming the failure, the workflow's own name pulled in via `{{ }}` → autocomplete down to `workflow.name`, and the captured error value dragged in from the Set node.
7. Reconnect the sub-node you disconnected for testing, then repeat steps 2–6 for every other node in the workflow that talks to an outside service.
8. Test the finished workflow multiple times — including workflows Client Ascension hands you already built — and adapt the alert destination to whatever tool you actually run on (Slack, Telegram, WhatsApp, ClickUp, etc.) rather than assuming Slack.

## Tools & Stack

- **n8n** — the workflow builder this whole lesson lives in: the node Settings panel, the On Error toggle, and `{{ }}` expressions are all n8n's own interface.
- **Claude (Anthropic)** — cited as the chat-model API an AI Agent node depends on, and therefore a realistic source of failure if that API is down.
- **Slack** — the alert destination in the demo, via a "Send a Message" node DMing a specific user.

## Scripts / Templates / Prompts

The alert message is assembled, not typed as one static string — reconstructed from the steps above:

```text
Error detected workflow {{ workflow.name }} error {{ <captured error field> }}
```

The error text itself is n8n's own node-level error string, shown in the demo as:

> "a chat model sub node must be connected and enabled"

## Pitfalls

- **Leaving On Error at "Stop Workflow"** — the default. A failure kills the run silently; nobody finds out until someone notices the output never arrived.
- **Assuming only "unstable" nodes can fail** — a Set node tested repeatedly is low-risk, but any node hitting an external API (an AI Agent's model, in this case) can fail whenever that service has an outage, however solid your workflow logic is.
- **Trusting an error branch you never actually triggered** — Lucas deliberately disconnects the chat model sub-node to force a failure and prove the branch and the Slack alert both work, rather than assuming the wiring is correct.
- **Assuming everyone's alert channel is Slack** — some operators run on Telegram, WhatsApp, or ClickUp instead, and the error-routing pattern needs to be pointed at whatever you actually use.

## Related Lessons

- [[445 - Triggers, Agents, HTTP Request, Authorization (LIVE Walkthrough)]] — the lesson just before this one, covering the trigger/agent/HTTP building blocks this error-handling layer sits on top of.
- [[447 - First Win Working Automation in 10 Minutes]] — the lesson just after this one.

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2159184306/posts/2189330715._
