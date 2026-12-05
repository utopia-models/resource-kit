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
  lesson_number: 445
  module: "AI Development & Workflows"
  position_in_module: 19
  title: "Triggers, Agents, HTTP Request, Authorization (LIVE Walkthrough)"
  duration: "14:32"
  duration_seconds: 872
  video_host: wistia
  media_id: wbiungejjt
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2159184306/posts/2189330713"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[444 - How to Import & Modify Workflows]]"
  - "[[446 - Error Handling & Alerting]]"
display_name: Triggers, Agents, HTTP Request, Authorization (LIVE Walkthrough)
summary: Lucas walks through a live, already-built n8n workflow — a Telegram idea in, an AI-drafted LinkedIn post out — to show how triggers, AI agent nodes, HTTP requests, and third-party credentials fit together.
module_dir: 13 - AI Development & Workflows
prev: "[[444 - How to Import & Modify Workflows]]"
next: "[[446 - Error Handling & Alerting]]"
concepts: ["[[Google Docs]]", "[[Google Drive]]"]
tags: [ai-assisted-agency, client-ascension, n8n, ai-agents, linkedin-automation, workflow-authentication]
---

# 445 - Triggers, Agents, HTTP Request, Authorization (LIVE Walkthrough)

## TL;DR

Lucas walks through a live, already-built n8n workflow — a Telegram idea in, an AI-drafted LinkedIn post out — to show how triggers, AI agent nodes, HTTP requests, and third-party credentials fit together. The real lesson isn't this specific automation; it's the repeatable move of reading a platform's docs, wiring a fresh credential, and testing node-by-node before going live. Watch the full video for the exact node layout; this note covers the sequence and reasoning.

## What This Lesson Teaches

After this lesson, the viewer can take an unfamiliar n8n workflow with broken, uncredentialed (red) nodes and get it running end to end: wiring new credentials per platform, reading an AI agent node's system-vs-user message split, and building a human approval gate in front of a live external action (posting to LinkedIn).

## The Play

1. Scan the workflow for red nodes — they mark missing credentials and are the first fix.
2. For the Telegram trigger, open BotFather, run "new bot," name it, give it a username, and paste the generated access token into a new Telegram credential in n8n.
3. Start a chat with the new bot in Telegram so it can send and receive messages.
4. Open the LinkedIn-writing agent node and switch its message field to "expression" view to read the full system and user prompts.
5. Note the split: the system message carries persona, background, and a reference doc on high-converting LinkedIn structure; the user message carries the task plus the live idea text dragged in from the Telegram trigger.
6. Run a test message (an idea about AI cutting agency overhead) to confirm the agent drafts a post.
7. Check the smaller agent node that turns the post into a document title, run on a free model since the task is low-stakes.
8. Follow the HTTP Request node sending the post's markdown to third-party service md2doc.n8n, which returns a formatted Google Doc instead of raw markdown symbols.
9. Use the Google Drive "move file by ID" node to relocate the doc into the correct folder — refresh the folder list if it still shows an older automation's options.
10. Send a Telegram message with the doc link plus Approve/Decline options, then wait for the response.
11. Branch on the returned "approved" boolean: false ends the run; true continues to posting.
12. Create a LinkedIn credential, toggling off organization support, and authorize via the OAuth popup.
13. Fire the LinkedIn "create post" node as the connected person, then copy the live post URL.
14. Send a final Telegram message confirming the post is live, with the URL appended.

## Tools & Stack

- **n8n** — hosts and runs the workflow.
- **Telegram (Bot API / BotFather)** — trigger for new ideas and the approval/confirmation channel.
- **OpenRouter + Claude 3.7 Sonnet** — powers the agent that drafts the LinkedIn post copy.
- **DeepSeek R1 (free)** — powers the title-generation agent; chosen because that task doesn't need a strong model.
- **md2doc.n8n** — third-party tool converting markdown text into a formatted Google Doc.
- **Google Docs / Google Drive** — stores the post and files it into a "LinkedIn posts" folder.
- **LinkedIn (native n8n node)** — publishes the approved post to the connected personal profile.

## Scripts / Templates / Prompts

The writing agent's system message defines it as a persuasive LinkedIn content strategist and loads two reference documents: background on Lucas Sennett, and a swipe-file-style doc on high-converting LinkedIn structure. The user message tells it to turn a submitted idea into a first-person post in Lucas's voice, following a defined framework — hook, clear structure, engaging close — plain text only, no commentary outside the post itself. The title agent's instruction is stricter: reduce the finished post to a short title, nothing else. _(Described from the on-screen prompt review, not quoted verbatim — exact wording lives inside the workflow.)_

## Numbers & Benchmarks

- **3–7 words** — length constraint given to the title-writing agent for the generated Google Doc's name.

## Pitfalls

- **Red nodes mean missing credentials** — the workflow won't run correctly until every connected platform has a credential configured.
- **Raw markdown pasted into a doc looks broken** — hashtags and asterisks show up literally; that's why the md2doc.n8n conversion step exists first.
- **Stale resource lists in linked nodes** — the Drive folder picker can show options left over from an older automation; refresh it before picking a destination.
- **LinkedIn needs organization support turned off** — to post as a person rather than a company page, that toggle must be disabled when the credential is created.

## Related Lessons

- [[444 - How to Import & Modify Workflows]] — the lesson just before this one in sequence.
- [[446 - Error Handling & Alerting]] — the lesson just after this one in sequence.

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2159184306/posts/2189330713._
