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
  lesson_number: 460
  module: "AI Development & Workflows"
  position_in_module: 34
  title: "12 - Vector Stores For Agent Personalization & Data Retrieval"
  duration: "15:53"
  duration_seconds: 953
  video_host: "wistia"
  media_id: "pc61n3mp6o"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843104/posts/2192469561"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[459 - 11 - Error Handling & Automation]]"
  - "[[461 - 13 - LIVE RAG Agent Build Walkthrough]]"
display_name: 12 - Vector Stores For Agent Personalization & Data Retrieval
summary: "Lucas builds a retrieval-augmented-generation (RAG) agent in n8n on a Supabase vector store, using his \"TweetWriter\" workflow as the live example."
module_dir: 13 - AI Development & Workflows
prev: "[[459 - 11 - Error Handling & Automation]]"
next: "[[461 - 13 - LIVE RAG Agent Build Walkthrough]]"
concepts: ["[[ChatGPT Claude]]", "[[Google Drive]]"]
tags: [ai-assisted-agency, client-ascension, n8n, rag, vector-store, supabase]
---

# 460 - 12 - Vector Stores For Agent Personalization & Data Retrieval

## TL;DR

Lucas builds a retrieval-augmented-generation (RAG) agent in n8n on a Supabase vector store, using his "TweetWriter" workflow as the live example. One workflow loads examples into the store; a second queries it so an agent's output matches a target voice or dataset. Watch in full to follow the actual clicking; this note has the sequence and settings.

## What This Lesson Teaches

A viewer can stand up an n8n + Supabase RAG pipeline: load writing examples or company documents into a searchable vector table, then connect an agent to that table so output is grounded in real examples rather than generic model knowledge — for internal chatbots or for writing in a specific voice.

## The Play

1. Build an ingest workflow: an n8n form (file field, multiple files) or a Google Drive folder trigger.
2. If files aren't JSON, add an "Extract from File" node matching the source format first.
3. In Supabase, create a project, open the SQL editor, and run the vector-creation SQL (linked below) to enable the vector extension and create a named table.
4. To reuse the SQL for a new topic, paste it into ChatGPT or Claude and ask for a renamed table — essentially find-and-replace.
5. In n8n, add a Supabase credential using the project's service role key and host URL (Project Settings → API).
6. Set the vector store node to insert mode: pick the table, embeddings batch size 200.
7. Attach an OpenAI embeddings node on `text-embedding-3-small`.
8. Add a default data loader: binary type, load all input data, JSON format, simple text splitting.
9. Build a second workflow for the agent: system prompt that states the agent has vector store access and must query it with varied search terms before answering.
10. Connect an LLM (Claude Sonnet 4.5 here) plus a retrieval-mode vector store node on the same table, with a short description of its contents and a result limit.
11. Attach the same embeddings model to the retrieval node so query and stored vectors match.
12. Trigger the agent (chat input, Telegram, or transcript) and confirm output reflects retrieved examples, not generic phrasing.

## Tools & Stack

- **n8n** — hosts both the ingest and retrieval-agent workflows.
- **Supabase** — Postgres vector store; SQL editor creates the pgvector table, project settings supply credentials.
- **OpenAI `text-embedding-3-small`** — embeddings for both insert and retrieval; Lucas's default over the larger variant.
- **Claude Sonnet 4.5** — LLM driving the demoed agent.
- **Telegram** — optional trigger/output for the demo; n8n's built-in chat also works.
- **ChatGPT / Claude** — used to rename the Supabase SQL script's table without hand-editing it.

## Scripts / Templates / Prompts

The on-screen system prompt casts the agent as writing in Lucas's own voice, names the vector store as primary source for ideas and style, and instructs 20–30 varied-term searches before judging the shared structural pattern (line breaks, tone, how the insight lands). The tweet version also caps length and sets a hook-insight-payoff structure. Lucas's one non-negotiable line, regardless of task: "you need to tell it that it has a vector store." The table-creation SQL is a linked file, not dictated on camera.

## Numbers & Benchmarks

- **Embeddings batch size: 200** — set in the vector store insert node for both examples shown.
- **Query iterations: 20–30** — varied-term searches the agent runs per response.
- **Output length: 150–280 characters** — target for the demoed tweet agent.
- **~919 pages** — size Lucas cites for his own "newsletter examples" table, as a scale reference.
- **15:53 (953 seconds)** — total lesson runtime.

## Pitfalls

- **Omitting the "you have a vector store" line** — without it the agent won't reliably query the store, regardless of task.
- **Format mismatch on ingest** — the loader here expects JSON; other formats need a matching "Extract from File" node first or ingest breaks.
- **Assuming the shared workflow "just works"** — the downloadable version has no Supabase connection attached; reusers must create their own project, run the SQL, and reconnect the service role key and host.

## Related Lessons

- [[459 - 11 - Error Handling & Automation]] — the lesson just before this one in sequence.
- [[461 - 13 - LIVE RAG Agent Build Walkthrough]] — the lesson just after this one, a live build of the same kind of agent.

## Resources / Links

**Links**
- [https://drive.google.com/drive/folders/1gjP9a7GeIg0FtlItF1mvqOiXnpa072QR?usp=sharing](https://drive.google.com/drive/folders/1gjP9a7GeIg0FtlItF1mvqOiXnpa072QR?usp=sharing)
- [https://pastebin.com/usN5i5JJ](https://pastebin.com/usN5i5JJ)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843104/posts/2192469561._
