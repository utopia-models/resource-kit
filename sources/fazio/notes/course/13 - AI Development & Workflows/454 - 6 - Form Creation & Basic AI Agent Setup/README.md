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
  lesson_number: 454
  module: "AI Development & Workflows"
  position_in_module: 28
  title: "6 - Form Creation & Basic AI Agent Setup"
  duration: "11:03"
  duration_seconds: 663
  video_host: "wistia"
  media_id: "u9dcjlsb3f"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843104/posts/2192469535"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[453 - 5 - Basic Flow Connections & Gmail Setup]]"
  - "[[455 - 7 - API Masterclass]]"
display_name: 6 - Form Creation & Basic AI Agent Setup
summary: Lucas builds one small live automation — a form triggers an AI agent that drafts a welcome email, a wait node pauses, then Gmail sends it — to teach the nodes recurring across most workflows in the course.
module_dir: 13 - AI Development & Workflows
prev: "[[453 - 5 - Basic Flow Connections & Gmail Setup]]"
next: "[[455 - 7 - API Masterclass]]"
concepts: ["[[OpenRouter]]", "[[Typeform]]"]
tags: [ai-assisted-agency, client-ascension, n8n, ai-agents, workflow-automation, forms]
---

# 454 - 6 - Form Creation & Basic AI Agent Setup

## TL;DR

Lucas builds one small live automation — a form triggers an AI agent that drafts a welcome email, a wait node pauses, then Gmail sends it — to teach the nodes recurring across most workflows in the course. Skip it if you already know how to wire form fields into a prompt and split an AI response into subject/body; watch it for the data flow and the OpenRouter reasoning.

## What This Lesson Teaches

The viewer learns to assemble a minimal automation chain in n8n (captioned "NAIDN"; identifiable from context): a form, an AI agent (model + system prompt + user prompt), a wait node, and a Gmail node — including referencing form fields inside a prompt and parsing a subject line from the AI's response.

## The Play

1. Build the form: title, description, optional authentication, typed fields — Full Name and Email Address (required), Company Name (optional text), Experience Level (dropdown). Other types available: checkbox, custom HTML, date, file upload, hidden, number, password, radio button, text, text area (area just allows longer input).
2. Set response mode to "when the form is submitted," not "when the workflow is finished," so submission feeds straight into the chain.
3. Add an AI agent node; connect its required Chat Model input (star icon) by dragging a model node onto it.
4. Route the chat model through OpenRouter rather than a single provider's key, so one credential reaches many providers' models.
5. Pick a model sized to the task — GPT-4.1 mini here, since a short email needs no larger model, saving tokens and credits.
6. Write the system message, fixing the agent's persistent role and behavior for every run.
7. Write the user message, referencing the form's captured fields (name, email, experience level, company) inline so output is personalized.
8. Add a wait node and set its delay — 3 seconds in the demo, adjustable to minutes, hours, or days.
9. Add a Gmail node; use an expression to split the agent's raw output into subject and body, trimming at the line break.
10. Test end to end: execute, submit the popped-up form, confirm the generated and sent email.

## Tools & Stack

- **n8n** — the builder; lesson covers its form, AI agent, wait, and Gmail nodes. (Captions render the name "NAIDN"; clearly n8n from context.)
- **OpenRouter** — one API key reaching models from Anthropic, Google, OpenAI, Perplexity, Qwen, Grok, Microsoft, DeepSeek, and others; backs the agent's chat model here.
- **GPT-4.1 mini** — chosen since the task is simple and a smaller model is cheaper on tokens.
- **Gmail node** — sends the agent's output to the form's captured address.
- **Typeform** (referenced, not used) — Lucas's pick for public-facing forms; n8n's own form suits internal data or testing.

## Scripts / Templates / Prompts

System prompt (described, not verbatim): casts the agent as a friendly course coordinator for "AI Assisted Agency," instructing it to write a warm, professional welcome email — thank the registrant, acknowledge their experience level, preview the course, open with a clear subject line, stay concise, sign off as a course co-founder.

User prompt (described, not verbatim): asks for a personalized welcome email, embedding the form's own fields — name, email, experience level, company — directly in the prompt text so the instruction changes with every submission.

Gmail subject-line expression (described, not verbatim): splits the agent's JSON output at the word "Subject," takes the first segment, splits again at the first line break, and trims it — isolating the subject from the rest of the email body.

## Numbers & Benchmarks

- **11:03 (663 seconds)** — total lesson runtime.
- **3 seconds** — the demo's wait-node delay before sending the email; called out as adjustable to minutes, hours, or days.
- **One API key** — what OpenRouter needs to reach "hundreds" of models, versus a separate key per provider.

## Pitfalls

- **Using n8n's native form for public-facing intake** — Lucas recommends Typeform instead; the built-in form suits internal or test data, not customer-facing collection.
- **Leaving response mode on "when workflow is finished"** — delays the response until the chain completes instead of firing on submission, defeating the point of feeding data straight to the agent.
- **Oversizing the model for a simple task** — a bigger model than needed burns tokens and credits with no quality gain.
- **Skipping the split-and-trim step** — without it, the response's embedded line breaks land unparsed instead of separated into subject and body.

## Related Lessons

- [[453 - 5 - Basic Flow Connections & Gmail Setup]] — just before this one; covers the Gmail connection this lesson's send step depends on.
- [[455 - 7 - API Masterclass]] — just after this one, going deeper into API usage.

## Resources / Links

**Links**
- [https://drive.google.com/drive/folders/1gjP9a7GeIg0FtlItF1mvqOiXnpa072QR?usp=sharing](https://drive.google.com/drive/folders/1gjP9a7GeIg0FtlItF1mvqOiXnpa072QR?usp=sharing)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843104/posts/2192469535._
