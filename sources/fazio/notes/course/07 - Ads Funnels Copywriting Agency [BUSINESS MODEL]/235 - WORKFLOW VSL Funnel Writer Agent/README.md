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
  lesson_number: 235
  module: "Ads/Funnels/Copywriting Agency [BUSINESS MODEL]"
  position_in_module: 25
  title: "WORKFLOW: VSL Funnel Writer Agent"
  duration: "5:19"
  duration_seconds: 319
  video_host: wistia
  media_id: ovjau5oaqf
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158354620/posts/2189334704"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[234 - WORKFLOW Facebook Ad Library Analysis Automation]]"
  - "[[236 - WORKFLOW Dream 100 Instagram Personalized DM Automation]]"
display_name: "WORKFLOW: VSL Funnel Writer Agent"
summary: Lucas walks through an n8n automation that turns a filled-in intake form into a complete, ready-to-record VSL (video sales letter) script.
module_dir: "07 - Ads Funnels Copywriting Agency [BUSINESS MODEL]"
prev: "[[234 - WORKFLOW Facebook Ad Library Analysis Automation]]"
next: "[[236 - WORKFLOW Dream 100 Instagram Personalized DM Automation]]"
concepts: ["[[Google Docs]]", "[[Google Drive]]", "[[OpenRouter]]", "[[Slack]]"]
tags: [ai-assisted-agency, client-ascension, vsl-copywriting, funnel-automation, ai-agents, n8n]
---

# 235 - WORKFLOW VSL Funnel Writer Agent

## TL;DR

Lucas walks through an n8n automation that turns a filled-in intake form into a complete, ready-to-record VSL (video sales letter) script. A chain of four AI agents — hooks, story, objections, closing CTA — builds the script section by section, then a code node compiles it, drops it into a Google Doc, and files it in the client's folder with a Slack alert. Watch the video only if you need to see the actual node layout; this note captures the sequence and inputs.

## What This Lesson Teaches

After this lesson you can reproduce (or adapt) a workflow that turns a structured offer brief into a full VSL script without writing the copy by hand — using the same funnel-strategy document and agent-chaining pattern used elsewhere in the course, so the VSL stays consistent with the rest of a client's funnel build.

## The Play

1. Client fills out the VSL intake form (see field list below).
2. Workflow searches for and pulls the client's existing funnel strategy document — the same one produced by the Funnel Strategy Creation workflow — to ground everything downstream in that context.
3. A code node sets the Google Doc ID so the workflow can fetch the strategy doc.
4. A second code node prepares the strategy context and generates a session ID so the AI agents share a memory module.
5. **Hook agent** reads the research doc plus the form and writes three opening hook variations.
6. **Story architecture agent** takes the hooks plus form details and builds the emotional story arc meant to drive purchase.
7. **Objection handling agent** writes the section addressing likely objections (price, time investment, etc.).
8. **Closing CTA agent** writes the closing call-to-action and wrap-up section.
9. A code node stitches all four pieces into one VSL script, tagged with client name and product name.
10. Script is pushed into a new Google Doc, named with client name + date.
11. Workflow checks the client's folder in Drive — creates it if missing, otherwise moves the doc straight in.
12. Workflow posts a Slack notification with a summary and a link to the finished doc.

## Tools & Stack

- **n8n** — hosts the whole node chain (form intake, code nodes, chained AI agents, file routing).
- **Google Docs / Google Drive** — destination for the generated script and the client folder structure; needs its own auth connection.
- **OpenRouter** — the LLM routing layer behind the four writer agents; needs its own auth connection.
- **MD2 Docs** — converts the agents' markdown output into the formatted Google Doc; only needs the Google Docs auth to run.
- **Slack** — receives the completion notification with the doc link.
- **ClickFunnels** — where the finished script/pages still need to be assembled and recorded by a human afterward (not part of this automation).

## Scripts / Templates / Prompts

VSL intake form fields (some dropdown, most manual entry):

```text
Client name, product/service name, price point, payment options,
target audience, main pain points, unique mechanism, transformation
promise, client results, core offer details, bonus stack, total value,
VSL style (dropdown), VSL length (dropdown), urgency element, guarantee
```
_(Field list reconstructed from spoken description — verify exact labels against the live form before reuse.)_

## Numbers & Benchmarks

- **44 pages** — total length of the VSL script this workflow generated in the demo run; instructor calls it "very, very large."
- **3 hook variations** — number of opening hooks the hook agent produces per run.
- **5 story parts** — the main story section is broken into parts one through five before objection handling and the CTA.

## Related Lessons

- [[234 - WORKFLOW Facebook Ad Library Analysis Automation]] — the lesson just before this one in sequence.
- [[236 - WORKFLOW Dream 100 Instagram Personalized DM Automation]] — the lesson just after this one in sequence.

## Resources / Links

**Links**
- [https://drive.google.com/file/d/1NWWpyx5ssLcbHF0KOgTdk48HMycCQVcL/view?usp=drive_link](https://drive.google.com/file/d/1NWWpyx5ssLcbHF0KOgTdk48HMycCQVcL/view?usp=drive_link)
- [https://ai.clientascension.com](https://ai.clientascension.com)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158354620/posts/2189334704._
