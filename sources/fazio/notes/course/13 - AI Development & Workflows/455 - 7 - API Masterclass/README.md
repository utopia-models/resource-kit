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
  lesson_number: 455
  module: "AI Development & Workflows"
  position_in_module: 29
  title: "7 - API Masterclass"
  duration: "19:28"
  duration_seconds: 1168
  video_host: wistia
  media_id: vkdob4gok7
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843104/posts/2192469540"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[454 - 6 - Form Creation & Basic AI Agent Setup]]"
  - "[[456 - 8 - Webhooks & Flow Control]]"
display_name: 7 - API Masterclass
summary: "A walkthrough of a companion n8n workflow built as a self-contained API reference: what an API is, when to reach for the built-in n8n node instead of a raw HTTP Request node, and how to configure GET/POST calls, auth, headers, and query params by hand."
module_dir: 13 - AI Development & Workflows
prev: "[[454 - 6 - Form Creation & Basic AI Agent Setup]]"
next: "[[456 - 8 - Webhooks & Flow Control]]"
concepts: ["[[ChatGPT Claude]]", "[[Google Sheets]]"]
tags: [ai-assisted-agency, client-ascension, ai-development-workflows, api, http-request, n8n]
---

# 455 - 7 - API Masterclass

## TL;DR

A walkthrough of a companion n8n workflow built as a self-contained API reference: what an API is, when to reach for the built-in n8n node instead of a raw HTTP Request node, and how to configure GET/POST calls, auth, headers, and query params by hand. It closes with a faster path — importing a vendor's curl example straight into the HTTP Request node and having ChatGPT rewrite it. Anyone who already understands REST basics can skip to the curl-import section; anyone new to APIs should watch the full thing once.

## What This Lesson Teaches

After this lesson the viewer can decide, for any n8n step, whether to use a built-in node or a manual HTTP Request node, and can configure that HTTP Request node from scratch — method, auth, headers, query parameters, and JSON body — using a live test API and a live example (the Manus API) as reference.

## The Play

1. Understand the API as the "waiter" between your workflow (the diner) and a database or service (the kitchen) — it retrieves or sends data on your behalf.
2. Default to a built-in n8n node whenever one exists (Gmail, Slack, Airtable, Google Sheets, the newer Google Gemini node) — no API key needed, parameters are pre-mapped, error handling is built in.
3. Fall back to the HTTP Request node only when no built-in node exists, you need a custom endpoint, or you're integrating an internal/niche tool (custom CRM, niche SaaS, webhook receiver).
4. Pick the method: GET to retrieve data, POST to send data — the two used "ninety nine percent of the time."
5. Set auth on the credential: Basic, Bearer (paste the key after the word "bearer"), or Header auth (usually a custom `Authorization` header) — the exact scheme comes from the target API's docs.
6. Add headers to frame the request (e.g. a `User-Agent` string).
7. For GET, add query parameters (e.g. `userId`, `limit`) to filter or paginate.
8. For POST, set content type to `application/json` and supply the body via the node's fields, or as a raw JSON string for nested payloads (metadata, tags, etc.).
9. Read the response status code to diagnose the call: 200 success, 400 bad request, 401 unauthorized, 404 not found, 500 server error.
10. To integrate a new API fast, copy the curl example from the provider's docs, click "Import curl" in a new HTTP Request node, paste it in, and add your API key — method, URL, headers, and body auto-fill.
11. Save a reusable credential (e.g. header auth) once instead of pasting the API key into every node.
12. To adjust an imported curl request, paste it into ChatGPT or Claude with the docs' list of query parameters and describe the filter you want; the model returns the modified request.

## Tools & Stack

- **n8n** — automation platform hosting the demo HTTP Request nodes and the reference workflow.
- **JSONPlaceholder** (`jsonplaceholder.typicode.com`) — free fake-data API used to demo GET/POST.
- **http.cat** — returns a cat image per HTTP status code, used to illustrate 200/400/401/404/500.
- **Manus API** — real-world example walked through via its docs, curl import, and query filtering.
- **ChatGPT / Claude** — rewrites a pasted curl request with new query parameters (e.g. converting a date to Unix time) instead of doing it by hand.

## Scripts / Templates / Prompts

The curl-modification technique: paste the original curl request into ChatGPT or Claude, paste in the API's list of available query parameters, then state the filter in plain language (e.g. only tasks completed and created before a given date). The instructor's tuned assistant returned the parameters as plain URL additions and quipped back to "stop overthinking it." Wording varies per API and filter — this is a technique, not a fixed script.

## Numbers & Benchmarks

- **GET and POST cover ~99%** of method usage in practice, per the instructor, versus DELETE/HEAD/OPTIONS/PATCH/PUT.
- **HTTP status codes**: 200 success, 400 bad request, 401 unauthorized (bad credentials), 404 not found, 500 internal server error.
- **19:28** total runtime, one continuous workflow walkthrough.

## Pitfalls

- **Using HTTP Request when a built-in node already exists** — forfeits free error handling and pre-mapped parameters for no benefit (the instructor's own Gemini video-analysis workflow became obsolete once Google shipped a native node).
- **Manually retyping a provider's curl example** instead of using the curl-import button — slower and more error-prone.
- **Pasting an API key into every node's headers** instead of saving it once as a named credential.

## Related Lessons

- [[454 - 6 - Form Creation & Basic AI Agent Setup]] — the lesson just before this one in sequence
- [[456 - 8 - Webhooks & Flow Control]] — the lesson just after this one in sequence

## Resources / Links

**Links**
- [https://drive.google.com/drive/folders/1gjP9a7GeIg0FtlItF1mvqOiXnpa072QR?usp=sharing](https://drive.google.com/drive/folders/1gjP9a7GeIg0FtlItF1mvqOiXnpa072QR?usp=sharing)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843104/posts/2192469540._
