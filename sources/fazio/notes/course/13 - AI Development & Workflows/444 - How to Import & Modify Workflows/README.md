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
  lesson_number: 444
  module: "AI Development & Workflows"
  position_in_module: 18
  title: "How to Import & Modify Workflows"
  duration: "8:04"
  duration_seconds: 484
  video_host: "wistia"
  media_id: "5c2zzl70gx"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2159184306/posts/2189330716"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[443 - N8N GoHighLevel Setup]]"
  - "[[445 - Triggers, Agents, HTTP Request, Authorization (LIVE Walkthrough)]]"
display_name: How to Import & Modify Workflows
summary: "Lucas walks through the mechanics of getting a prebuilt n8n workflow (in this case, the course's YouTube script-writer automation) out of one n8n workspace and into another, then reconnecting the accounts it needs to run."
module_dir: 13 - AI Development & Workflows
prev: "[[443 - N8N GoHighLevel Setup]]"
next: "[[445 - Triggers, Agents, HTTP Request, Authorization (LIVE Walkthrough)]]"
concepts: ["[[Claude]]", "[[Gmail]]", "[[GoHighLevel]]", "[[OpenRouter]]", "[[Slack]]"]
tags: [ai-assisted-agency, client-ascension, n8n, workflow-automation, credential-setup]
---

# 444 - How to Import & Modify Workflows

## TL;DR

Lucas walks through the mechanics of getting a prebuilt n8n workflow (in this case, the course's YouTube script-writer automation) out of one n8n workspace and into another, then reconnecting the accounts it needs to run. It's a short, purely procedural lesson — worth watching once if you've never imported a workflow JSON before, otherwise this note covers the sequence.

## What This Lesson Teaches

After this lesson, the viewer can take any n8n workflow — one of the course's own, or a template found elsewhere — and get it running in their own workspace: importing the file, reconnecting every service credential that doesn't carry over, and swapping individual nodes (e.g. Slack for Gmail or Telegram) to match their own tool stack.

## The Play

1. On the source workflow, open the three-dot menu and choose **Download** to export it as a JSON file.
2. In the target n8n instance, click the **+** button (or "Create workflow" from the personal workspace) to open a blank workflow.
3. Choose **Import from file**, select the downloaded JSON, and the workflow loads in.
4. Expect a cluster of red nodes — these are nodes with no credential attached, because credentials never travel with the exported file.
5. Double-click each red node and select **Create new credential**, then authenticate (e.g. connect a Slack workspace, or for a model provider like OpenRouter, paste in an API key generated from that provider's site).
6. For chat/notification nodes, reselect the destination (user, channel, or bot chat) since the saved selection won't resolve to your account.
7. Click **Save** — n8n does not autosave. Lucas notes he's lost built-out workflows before by forgetting this step.
8. If the workflow is trigger-driven (webhook, schedule, form submission), toggle it to **Active** once setup is done, or it won't fire.
9. Alternative import path: open the downloaded JSON in a text editor (or copy text output from a tool like Claude), select all, copy, and paste directly into a blank n8n canvas — same result as file import.
10. To modify a workflow: edit the AI agent's system message node to change tone/format of its output; delete a node (e.g. an email-send step) and replace it with a different service's equivalent node (e.g. swap Slack for Gmail's "send a message," or for Telegram's "send a chat/text message"), rewiring the same expression-based fields (subject, body, recipient) into the new node.

## Tools & Stack

- **n8n** — the workflow platform itself; import/export, credential management, activation.
- **Slack** — default notification/approval channel in the course's example workflow.
- **OpenRouter** — model provider for the AI agent node; requires an API key pasted into a new credential.
- **Gmail** — shown as a drop-in replacement for Slack when the deliverable needs to go to a client by email.
- **Telegram** — shown as a second alternative notification channel, using a bot and chat ID set up in an earlier lesson.
- **Claude** — mentioned as a tool some viewers may use to help build/output workflow JSON, which can be pasted straight into n8n.

## Pitfalls

- **Forgetting to click Save** — n8n does not autosave changes; Lucas says he's personally lost finished workflow builds this way.
- **Leaving a trigger-based workflow inactive** — a workflow driven by a webhook, schedule, or form submission won't run until it's explicitly set to Active.
- **Assuming an imported workflow is ready to run** — every node tied to an external account (chat apps, model providers) arrives disconnected and must be re-authenticated individually before the workflow is live.

## Related Lessons

- [[443 - N8N GoHighLevel Setup]] — the lesson just before this one in sequence
- [[445 - Triggers, Agents, HTTP Request, Authorization (LIVE Walkthrough)]] — the lesson just after this one in sequence

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2159184306/posts/2189330716._
