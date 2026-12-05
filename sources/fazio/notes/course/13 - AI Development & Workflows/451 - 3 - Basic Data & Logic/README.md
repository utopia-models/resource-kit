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
  lesson_number: 451
  module: "AI Development & Workflows"
  position_in_module: 25
  title: "3 - Basic Data & Logic"
  duration: "13:39"
  duration_seconds: 819
  video_host: "wistia"
  media_id: "4wzra3kfz2"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843104/posts/2192469512"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[450 - 2 - N8N Interface]]"
  - "[[452 - 4 - Trigger Types & Setup]]"
display_name: 3 - Basic Data & Logic
summary: "Lucas walks through a purpose-built n8n demo workflow (no real automation, just teaching nodes) to show how data behaves inside n8n: field types, referencing values between nodes, arrays, nested objects, and IF-node branching."
module_dir: 13 - AI Development & Workflows
prev: "[[450 - 2 - N8N Interface]]"
next: "[[452 - 4 - Trigger Types & Setup]]"
concepts: ["[[Claude Code]]"]
tags: [ai-assisted-agency, client-ascension, ai-development-workflows, n8n, data-types, workflow-logic]
---

# 451 - 3 - Basic Data & Logic

## TL;DR

Lucas walks through a purpose-built n8n demo workflow (no real automation, just teaching nodes) to show how data behaves inside n8n: field types, referencing values between nodes, arrays, nested objects, and IF-node branching. If you already know n8n's `$json` expression syntax, node-referencing, array indexing, and IF branches, this synthesis covers the ground; otherwise the video's drag-and-drop demo is worth watching directly.

## What This Lesson Teaches

After this lesson, the viewer can correctly type n8n fields (string, number, boolean vs. their string look-alikes), pull data from *any* upstream node — not just the one directly before the current step — using drag-and-drop expressions, index into arrays with bracket notation, merge nested object data into an existing item set, and use an IF node to split a workflow into true/false paths based on a condition. This is the baseline literacy needed before building any non-trivial n8n automation.

## The Play

1. Build a "Create Sample Data" Set node in manual mapping mode with mixed-type fields (name/string, age/number, email/string, is-active/boolean) to see how each type renders.
2. Execute and compare the three output views: Schema (default, one item at a time), Table (Excel-style, best for many fields or multiple items), and JSON (raw payload).
3. Add a node contrasting real types with string look-alikes: a "string number" (digits typed as text) vs. an actual number, and a "string boolean" (typed "true") vs. a real boolean set via dropdown — both can pass an IF check, but only the real types support math.
4. Drag a field (e.g., age) from an earlier node into an expression box to auto-generate its `$json.` reference, then append an operator (`+ 1`) to prove number fields support inline calculation.
5. Toggle "Ignore Type Conversion Errors" so a string-typed number still gets treated as numeric downstream.
6. Reference a node other than the immediately preceding one by explicitly naming it (e.g., "Create Sample Data") when dragging a field over — confirming any upstream node is addressable, not just the last one.
7. Create array fields (products: laptop/mouse/keyboard/monitor; matching prices and stock-status arrays) and reference a specific element by index, e.g. `products[2]` for "keyboard."
8. Use a Code node — JavaScript generated with Claude Code, not hand-written — to loop over the parallel arrays and output one structured item per array position (four items total).
9. Add nested object fields (customer name/ID, contact email/phone) in a Set node; because "Include Other Input Fields" is on, this merges into the four items produced by the prior Code node rather than replacing them.
10. Insert an IF node testing order total > 1000; items satisfying it flow down the true branch, others down false.
11. Close with a type-handling example computing a discount and final total as real numbers, confirming types stay correct through a full calculation chain.

## Tools & Stack

- **n8n** — the workflow builder; Set node (create/consolidate data), Code node (custom JS logic), IF node (conditional branching).
- **Claude Code** — used to write the Code node's JavaScript; the instructor describes feeding it the previous node's output shape and a plain-language description of the desired transform, planned as a topic for a later video.

## Numbers & Benchmarks

- **Order total: $1,049** — the demo record's value, tested against the IF node's ">$1,000" condition, which resolves true.
- **Discount: $104.90** — order total × 0.1 (10%), from the type-handling example.
- **Final total: $944.10** — order total minus discount, demonstrating type-safe subtraction.
- **4 array items** (laptop, mouse, keyboard, monitor) — used to show the Code node splitting one array field into four discrete output items.

## Pitfalls

- **Treating a string-typed number or boolean as equivalent to the real type** — it may still pass an IF condition, but won't reliably support math or type comparisons; use an actual number field or boolean dropdown instead of typed-in text that merely looks right.
- **Assuming you can only reference the node right before the current one** — n8n lets you name and pull from any earlier node in the flow, which the instructor calls one of the most important things to internalize.
- **Missing why upstream fields keep appearing in later nodes' output** — it's the "Include Other Input Fields" setting on the Set node; disabling it unexpectedly would silently drop earlier data.
- **Relying on Schema view alone with multi-item outputs** — Schema shows one item at a time, so a step producing several items (like the four array-derived products) needs Table view to see them all together.

## Related Lessons

- [[450 - 2 - N8N Interface]] — the prior lesson, covering the n8n canvas and trigger setup this one builds on.
- [[452 - 4 - Trigger Types & Setup]] — the next lesson in the foundational n8n series.

## Resources / Links

**Links**
- [https://drive.google.com/drive/folders/1gjP9a7GeIg0FtlItF1mvqOiXnpa072QR?usp=sharing](https://drive.google.com/drive/folders/1gjP9a7GeIg0FtlItF1mvqOiXnpa072QR?usp=sharing)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843104/posts/2192469512._
