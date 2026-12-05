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
  lesson_number: 450
  module: "AI Development & Workflows"
  position_in_module: 24
  title: "2 - N8N Interface"
  duration: "15:26"
  duration_seconds: 926
  media_id: n55j00g3e7
  video_host: wistia
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843104/posts/2192469509"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[449 - 1 - Intro to N8N]]"
  - "[[451 - 3 - Basic Data & Logic]]"
display_name: 2 - N8N Interface
summary: "Lucas tours the n8n screen: top-level pages (overview, credentials, executions, data tables), the project/personal sidebar split, the seven trigger types, and editor controls (tidy up, workflow history, sticky notes, the AI panel)."
module_dir: 13 - AI Development & Workflows
prev: "[[449 - 1 - Intro to N8N]]"
next: "[[451 - 3 - Basic Data & Logic]]"
concepts: ["[[Airtable]]", "[[GoHighLevel]]", "[[Google Sheets]]", "[[Typeform]]"]
tags: [ai-assisted-agency, client-ascension, ai-development-workflows, n8n, automation, workflow-triggers]
---

# 450 - 2 - N8N Interface

## TL;DR

Lucas tours the n8n screen: top-level pages (overview, credentials, executions, data tables), the project/personal sidebar split, the seven trigger types, and editor controls (tidy up, workflow history, sticky notes, the AI panel). He closes by opening an imported workflow to show a configured AI agent node and a "set" node up close. Pure orientation — nothing is built from scratch yet.

## What This Lesson Teaches

After watching, you can open n8n cold and know what each panel does: where credentials and past runs live, how to start and name a workflow, which trigger type fits a given use case, and how to keep a growing canvas organized without losing work.

## The Play

1. Top nav: **Overview** (all workflows), **Credentials** (click "create credential," pick the app, authenticate), **Executions** (past runs), **Data Tables** (newer feature for storing/sharing data between workflows, covered later).
2. Sidebar: **Overview** (whole instance) vs. **Personal** (your workflows); use **Projects** to group work — each gets its own credentials, executions, variables, and workflows, private unless shared.
3. Click **Create workflow**. Skip the beta "Build with AI" option for now (describe a flow, it drafts it) — the course builds manually first. Reuse an existing flow by importing its JSON file or pasting the JSON text straight onto the canvas.
4. Rename the workflow and add tags.
5. Add a trigger via **+** — required before anything runs. Types, as shown: manual (Execute button), schedule (interval in seconds/minutes/hours/days), webhook (e.g. from GoHighLevel), form submission (Typeform-style), executed by another workflow (splits a large flow into linked sub-flows), on chat message, and on app event (Zapier-style, e.g. Airtable or Google Sheets, polled on an interval).
6. Toggle the workflow **active** once built — the equivalent of turning a Zap on. Active runs land under Executions, not the live editor.
7. Use **Evaluations** to test across multiple sample inputs, and the **Logs** panel to inspect each node's output after a run.
8. Keep the canvas clean: zoom to fit/in/out, **tidy up** (whole workflow or a selection) to auto-arrange, and drop **sticky notes** (markdown-formatted, recolorable) to label sections.
9. Save constantly — the editor does not reliably autosave, and a refresh can silently revert unsaved changes.
10. Use **workflow history** to restore, clone, open, or download a prior version.
11. Click a node to edit it in the **focus panel**; on n8n Cloud (or self-host with it enabled), the **n8n AI** panel answers questions about the workflow or its errors and can auto-build sections.

## Tools & Stack

- **n8n** (Cloud or self-hosted) — the builder this lesson tours.
- **Typeform** — recommended once a native form field exceeds ~250 characters.
- **GoHighLevel** — cited as a typical webhook source.
- **Airtable** — example app-event trigger (polls a base/table/field on an interval).
- **Google Sheets** — example app-event trigger (polls for rows added/updated).
- **Supabase** — vector-store backend in Lucas's save-mishap story.

## Numbers & Benchmarks

- **~250 characters** — practical limit on a form-trigger text box before execution issues; switch to Typeform past that.
- **Max iterations: 6** — sample AI agent node's iteration cap, used to bound how long the agent loops on its response.

## Pitfalls

- **Forgetting to save** — Lucas repointed a copied vector-store workflow to a different Supabase instance, refreshed before saving, and it reverted to the original instance — silently writing files into the wrong vector store, which he had to clean up by hand.
- **Overloading a form field** — text over ~250 characters on the native form trigger can fail to execute.
- **One giant workflow** — makes debugging harder; split into linked sub-flows via the "executed by another workflow" trigger to isolate failures.
- **Fixed vs. expression fields** — an expression (e.g. `json.industryType`) pulls live data from an earlier node; treating it as literal text breaks the data flow.

## Related Lessons

- [[449 - 1 - Intro to N8N]] — the lesson just before this one in sequence.
- [[451 - 3 - Basic Data & Logic]] — the lesson just after this one in sequence.

## Resources / Links

**Links**
- [https://drive.google.com/drive/folders/1gjP9a7GeIg0FtlItF1mvqOiXnpa072QR?usp=sharing](https://drive.google.com/drive/folders/1gjP9a7GeIg0FtlItF1mvqOiXnpa072QR?usp=sharing)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843104/posts/2192469509._
