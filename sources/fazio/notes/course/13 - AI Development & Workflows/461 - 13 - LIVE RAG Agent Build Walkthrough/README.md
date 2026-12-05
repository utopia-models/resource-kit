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
  lesson_number: 461
  module: "AI Development & Workflows"
  position_in_module: 35
  title: "13 - LIVE RAG Agent Build Walkthrough"
  duration: "18:25"
  duration_seconds: 1105
  video_host: "wistia"
  media_id: "05oagokdag"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843104/posts/2192566671"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[460 - 12 - Vector Stores For Agent Personalization & Data Retrieval]]"
  - "[[462 - Poppy.ai Overview]]"
display_name: 13 - LIVE RAG Agent Build Walkthrough
summary: "An unscripted, start-from-zero build of a RAG agent in n8n: load a JSON export of tweets into a Supabase vector store, then wire a chat agent to retrieve from it so its writing mimics a specific voice."
module_dir: 13 - AI Development & Workflows
prev: "[[460 - 12 - Vector Stores For Agent Personalization & Data Retrieval]]"
next: "[[462 - Poppy.ai Overview]]"
concepts: ["[[Apify]]", "[[Claude]]", "[[OpenRouter]]"]
tags: [ai-assisted-agency, client-ascension, n8n, rag, supabase, vector-store]
---

# 461 - 13 - LIVE RAG Agent Build Walkthrough

## TL;DR

An unscripted, start-from-zero build of a RAG agent in n8n: load a JSON export of tweets into a
Supabase vector store, then wire a chat agent to retrieve from it so its writing mimics a specific
voice. The real value is the live debugging — a file-size failure and a retrieval-function
mismatch both get diagnosed on screen — more than any single step being novel.

## What This Lesson Teaches

After this lesson, a viewer can stand up a working retrieval-augmented chat agent from nothing:
provision a vector database, load a real dataset into it with working embeddings, attach that
store to an agent as a callable tool, and rewrite the agent's system prompt until its output
actually sounds like the source material — while knowing the two failure modes (oversized
payloads, mismatched retrieval function names) that non-toy RAG builds hit.

## The Play

1. n8n workflow #1: **Form Submission** trigger, file-upload field restricted to JSON, required.
2. Route the upload to a **Supabase Vector Store — Add Documents** node.
3. Provision Supabase: new project, copy URL and service-role secret into an n8n credential, wait
   for the project to finish setting up, then test the connection.
4. Run a pre-written (Claude-generated) SQL script in Supabase's SQL editor to create the vector
   table — `tweet_examples` here.
5. Outside n8n, run an Apify tweet-scraper actor against a target account (Daniel Fazio's) and
   export as JSON.
6. Point Add Documents at `tweet_examples`; embedding batch size 200; embeddings via OpenAI
   `text-embedding-3-small`; default data loader.
7. Submit the JSON — fails on a stack-size limit (4.98 MB, every field included). Fix with a JSON
   Pointer (`/full_text`) so only tweet text loads, then delete the stray metadata rows added
   before the fix.
8. n8n workflow #2: **Chat Message** trigger into an **AI Agent** node.
9. Pick the model via OpenRouter (Claude); add the same Supabase store as a **Retrieve Documents**
   tool capped at a 100-result limit, described as a style-reference source.
10. Write a system prompt: agent is a tweet writer that must consult the vector store heavily and
    mirror its style, structure, and tone.
11. Test — retrieval errors because the node's default query name doesn't match the real Supabase
    function; rename it to `match_tweet_examples`. Re-run — works, ~50 tweets pulled per query.
12. Judge the first output too generic; revise to name the specific voice to imitate, require
    fidelity to the user's original idea, and force output-only (no commentary) replies. Re-run
    and accept the result.

## Tools & Stack

- **n8n** — workflow builder for the ingestion pipeline and the chat agent.
- **Supabase** — vector store/Postgres backend; SQL editor creates the retrieval table+function.
- **Apify** — tweet-scraping actor sourcing the raw training data.
- **OpenAI** — `text-embedding-3-small` for ingestion- and query-time embedding.
- **OpenRouter** — model routing behind the AI Agent node.
- **Claude** — model driving the writing agent (instructor's stated default).

## Scripts / Templates / Prompts

The system prompt is built and revised live, twice. Draft one casts the agent as a professional
tweet writer, tells it to query the vector store heavily, and to study the examples for style,
structure, language, and tone before writing. That draft reads generic, so draft two adds naming a
specific target voice, requiring the output stay true to the user's original idea, and a strict
formatting rule: reply with the tweet text only, no analysis or self-reference.

_(Transcribed from host captions of live speech — exact prompt wording may contain minor
transcription artifacts; verify against the source video before reusing verbatim.)_

## Numbers & Benchmarks

- **4.98 MB** — raw Apify JSON export (~1,000 tweets, all fields) that exceeded n8n's stack limit.
- **766 items** — documents added after filtering to just `/full_text` via JSON Pointer.
- **16 rows** — stray metadata rows deleted after the first, unfiltered load.
- **200** — embedding batch size on the Add Documents node.
- **100** — result limit on the agent's Retrieve Documents tool; actual pulls ran ~50 per query.

## Pitfalls

- **Unfiltered raw export** — full multi-field JSON blew the stack limit at under 5 MB; load only
  the needed field via a JSON Pointer or a narrower export.
- **Default query/function name left unchanged** — retrieval failed with a "could not find
  function" error until the query name was set to match the real Supabase table name.
- **Shipping the first prompt draft** — "sound like the examples" alone reads generic; a
  distinctive voice needed a named target style plus a locked output format.

## Related Lessons

- [[460 - 12 - Vector Stores For Agent Personalization & Data Retrieval]] — the lesson just before
  this one; covers the vector-store concepts this walkthrough puts into practice.
- [[462 - Poppy.ai Overview]] — the lesson just after this one in sequence.

## Resources / Links

**Links**
- [https://drive.google.com/drive/folders/1gjP9a7GeIg0FtlItF1mvqOiXnpa072QR?usp=sharing](https://drive.google.com/drive/folders/1gjP9a7GeIg0FtlItF1mvqOiXnpa072QR?usp=sharing)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843104/posts/2192566671._
