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
  lesson_number: 453
  module: "AI Development & Workflows"
  position_in_module: 27
  title: "5 - Basic Flow Connections & Gmail Setup"
  duration: "10:56"
  duration_seconds: 656
  video_host: "wistia"
  media_id: "rjj9xur4wm"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843104/posts/2192469520"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[452 - 4 - Trigger Types & Setup]]"
  - "[[454 - 6 - Form Creation & Basic AI Agent Setup]]"
display_name: 5 - Basic Flow Connections & Gmail Setup
summary: "Walks through wiring Gmail into n8n: authenticating (cloud vs."
module_dir: 13 - AI Development & Workflows
prev: "[[452 - 4 - Trigger Types & Setup]]"
next: "[[454 - 6 - Form Creation & Basic AI Agent Setup]]"
tags: [ai-assisted-agency, client-ascension, ai-development-workflows, n8n, gmail-automation, ai-agent]
---

# 453 - 5 - Basic Flow Connections & Gmail Setup

## TL;DR

Walks through wiring Gmail into n8n: authenticating (cloud vs. self-hosted), sending plain-text and HTML emails, stripping the "sent via n8n" footer, handling node errors, replying to a specific message, and finally chaining a Gmail trigger into an AI agent that auto-drafts replies. Watch the full video if you need to see the exact node clicks; this note covers the setup logic and gotchas.

## What This Lesson Teaches

After this lesson you can connect a Gmail account to n8n on either hosting tier, send both plain-text and richly formatted HTML emails that don't look automated, build in basic error handling, reply within an existing email thread using its message ID, and assemble a minimal "AI inbox monitor" that reads a filtered inbox, drafts a response with an LLM, and sends it back automatically.

## The Play

1. Pick your auth path: self-hosted n8n needs a full Google Cloud Console OAuth setup (client ID + client secret) — covered separately in the "n8n Enough to Be Dangerous" course. n8n Cloud skips that entirely with a built-in "Sign in with Google" button.
2. To connect on Cloud: create new credential → OAuth2 → Sign in with Google → pick the account → select all → continue.
3. Build the base flow: a manual trigger feeding a Gmail "Send" node, type set to plain text, addressed to a burner test account.
4. Under the node's Options, add "Append n8n attribution" and then immediately turn it off — it isn't present by default, so you have to add the toggle before you can disable it. Leaving it on stamps the email as automated.
5. Switch to a formatted email by changing the Email Type field from text to HTML and pasting an HTML body — this is what gives you bold text, bullet lists, and italics in the received email.
6. In node Settings, enable "On Error, Continue Using Error Output" so a failed send routes to a fallback path instead of halting the workflow; the instructor flags rate limits, invalid addresses, and expired authentication as the likely failure modes.
7. To reply inside an existing thread, add a second Gmail node, set operation to Reply, and pass in the message ID captured from the first send.
8. Gmail can also act as a trigger: "On Message Received," filtered by sender address or label, polling on an interval (set to every minute in the demo).
9. Chain it into an agent: Gmail trigger (filtered to one sender) → AI Agent node with a system prompt defining its role and who it's allowed to respond to → a Set node to capture the agent's text output → a second Gmail node (Reply, using the trigger's message ID) to send that output back automatically.

## Tools & Stack

- **n8n** — the automation platform; behavior differs meaningfully between Cloud and self-hosted for this specific integration.
- **Gmail node (n8n)** — used here as both an action node (send, reply, label, draft) and a trigger (on message received).
- **Google Cloud Console / OAuth2** — only needed for self-hosted credential setup, not for Cloud.
- **AI Agent node with a chat model** — powers the auto-reply demo; the instructor picks a small/fast model for the quick reply use case.

## Numbers & Benchmarks

- **10:56 / 656 seconds** — total lesson runtime.
- **Every minute** — the polling interval the instructor sets on the Gmail "on message received" trigger in the demo (illustrative, not a stated platform limit).

## Pitfalls

- **Leaving attribution on** — n8n appends a "sent via n8n" line to outgoing mail by default once the option exists; skipping the add-then-disable step leaves a visible automation tell on every email.
- **Assuming Cloud and self-hosted auth are the same** — self-hosted requires the full Google Cloud OAuth client setup; trying to just "sign in with Google" only works on Cloud.
- **Skipping error handling** — without "On Error, Continue Using Error Output," a rate limit, bad address, or expired token can silently stop the whole workflow rather than routing to a recoverable path.

## Related Lessons

- [[452 - 4 - Trigger Types & Setup]] — the lesson just before this one, covering trigger types this Gmail flow builds on.
- [[454 - 6 - Form Creation & Basic AI Agent Setup]] — the lesson just after this one, extending into form-driven agent setup.

## Resources / Links

**Links**
- [https://drive.google.com/drive/folders/1gjP9a7GeIg0FtlItF1mvqOiXnpa072QR?usp=sharing](https://drive.google.com/drive/folders/1gjP9a7GeIg0FtlItF1mvqOiXnpa072QR?usp=sharing)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843104/posts/2192469520._
