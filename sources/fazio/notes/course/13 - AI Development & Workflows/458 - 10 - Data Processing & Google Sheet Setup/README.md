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
  lesson_number: 458
  module: "AI Development & Workflows"
  position_in_module: 32
  title: "10 - Data Processing & Google Sheet Setup"
  duration: "13:55"
  duration_seconds: 835
  video_host: wistia
  media_id: hr59tntapx
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843104/posts/2192469551"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[457 - 9 - Booking Automation Example]]"
  - "[[459 - 11 - Error Handling & Automation]]"
display_name: 10 - Data Processing & Google Sheet Setup
summary: A walkthrough of an n8n workflow that reads three Google Sheets (sales, customers, inventory), merges and aggregates the rows, uses AI-written code to compute summary stats, and emails a daily HTML report — plus a shorter section on appending and updating rows in a sheet.
module_dir: 13 - AI Development & Workflows
prev: "[[457 - 9 - Booking Automation Example]]"
next: "[[459 - 11 - Error Handling & Automation]]"
concepts: ["[[Claude]]", "[[Google Sheets]]"]
tags: [ai-assisted-agency, client-ascension, ai-development-workflows, n8n, google-sheets, data-aggregation]
---

# 458 - 10 - Data Processing & Google Sheet Setup

## TL;DR

A walkthrough of an n8n workflow that reads three Google Sheets (sales, customers, inventory), merges and aggregates the rows, uses AI-written code to compute summary stats, and emails a daily HTML report — plus a shorter section on appending and updating rows in a sheet. Watch it for the exact node sequence; the logic is below.

## What This Lesson Teaches

You can wire together a daily automated business report in n8n that pulls from multiple Google Sheets, combines them into one dataset, hands that dataset to AI-generated code for both the statistics and the HTML formatting, and delivers it by email — plus perform targeted row appends and updates against a live sheet with reliable column matching.

## The Play

1. Build a "workflow configuration" Set node holding the three sheet IDs (sales, customer, inventory — copied from each sheet's URL between `/d/` and `/edit`), the report recipient email, and a formatted report date, so later nodes reference this instead of hardcoding IDs.
2. Add a Schedule node set to trigger daily at 8 AM.
3. Add one Google Sheets node per source sheet: resource "Sheet within document," operation "Get rows," document ID pulled from the config node.
4. Follow each read with a "Format [x] data" Set node that normalizes raw columns into a consistent shape (data source label, amount/count, date, category).
5. Merge the three formatted streams with a Merge node in **append** mode (each input output one after another), not "combine matching items" or SQL query mode.
6. Send the merged stream into an Aggregate node to collapse it into one list item — otherwise a downstream node treats the merged rows as separate executions instead of one dataset.
7. Feed that aggregated item to a Code node whose JavaScript was written by pasting the aggregate node's JSON into Claude and describing the summary stats needed (totals, counts, averages).
8. Feed the stats into a second Code node, again written by asking Claude to turn the data into a formatted HTML email report.
9. Send the HTML through a Gmail node, pulling recipient and date from the config node, message type HTML.
10. To append a record: a Set node whose field names match the sheet's header row exactly, then a Google Sheets node using "Append or update row," matched on a key column (client name).
11. To update a record: a Set node with the changed values (matched to the row's own identifier, e.g. product ID), then the same "Append or update row" operation, matched on that identifier so it updates in place instead of duplicating.

## Tools & Stack

- **n8n** — hosts the workflow: schedule trigger, Google Sheets nodes, Merge, Aggregate, Code, Gmail.
- **Google Sheets** — three source sheets (sales, customer, product inventory); test data generated with Google Gemini.
- **Claude** — used twice in Code nodes: writing the JavaScript for summary statistics, then generating the HTML report template.
- **Gmail node** — sends the finished HTML report from the connected Gmail account.

## Numbers & Benchmarks

- **8 AM** — daily trigger time for the reporting workflow.
- **7 items** — rows from the sales sheet's "Get rows" step (test data).
- **7 items / 7 customers** — rows from the customer sheet; count derived with an `input.all().length` expression, not a separate counter.
- **10 items** — rows from the product inventory sheet.
- **24 items total** (7 + 7 + 10) — Merge node output before aggregation; Aggregate then collapses these into one item.
- **Inventory update example** — quantity changed 10 → 50, reorder level changed 2 → 5.

## Pitfalls

- **Skipping the Aggregate node** — without it, a downstream node treats each of the 24 merged rows as a separate execution instead of the full dataset at once.
- **Not pinning output data** — the instructor lost a node's visible preview after running downstream nodes because it wasn't pinned first.
- **Using plain "append" when you mean "update"** — to guarantee an existing row updates rather than duplicates, use "Append or update row" matched on a real key column, not bare append.
- **Set-node fields that don't match the sheet header** — a new field ("sales representative") only landed correctly once its name matched the header row exactly.

## Related Lessons

- [[457 - 9 - Booking Automation Example]] — the lesson just before this one in sequence.
- [[459 - 11 - Error Handling & Automation]] — the lesson just after this one in sequence.

## Resources / Links

**Links**
- [https://drive.google.com/drive/folders/1gjP9a7GeIg0FtlItF1mvqOiXnpa072QR?usp=sharing](https://drive.google.com/drive/folders/1gjP9a7GeIg0FtlItF1mvqOiXnpa072QR?usp=sharing)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843104/posts/2192469551._
