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
  lesson_number: 200
  module: "Sales"
  position_in_module: 34
  title: "3 - Prompt Engineering ROI Calculators"
  duration: "8:34"
  duration_seconds: 514
  video_host: "wistia"
  media_id: "lzv6v2blxf"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158433201/posts/2190844496"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[199 - 2 - ROI Calculator Logic]]"
  - "[[201 - 4 - Deploying an ROI Calculator]]"
display_name: 3 - Prompt Engineering ROI Calculators
summary: Before building the ROI calculators, this lesson teaches a five-part prompting structure (SCAPE) for getting Claude to generate calculator code without guessing at your intent.
module_dir: 05 - Sales
prev: "[[199 - 2 - ROI Calculator Logic]]"
next: "[[201 - 4 - Deploying an ROI Calculator]]"
concepts: ["[[Claude]]", "[[Cold Email]]", "[[Gamma]]", "[[Google Sheets]]"]
tags: [ai-assisted-agency, client-ascension, sales, prompt-engineering, roi-calculator, claude]
---

# 200 - 3 - Prompt Engineering ROI Calculators

## TL;DR

Before building the ROI calculators, this lesson teaches a five-part prompting structure (SCAPE) for getting Claude to generate calculator code without guessing at your intent. Watch in full to see the framework applied live to real calculator examples; this synthesis carries the structure and the numeric benchmarks.

## What This Lesson Teaches

The viewer learns to write a Claude prompt that produces a working, business-ready ROI calculator on the first pass, rather than a generic tool the AI had to guess the details of. Core claim: output quality is a direct function of input quality, so the lesson is entirely about what goes into the prompt before touching the tool.

## The Play

1. Pick Claude over ChatGPT — instructor's stated reason: Claude is the stronger tool here; use one LLM to help write the prompt for another.
2. Structure the prompt around **SCAPE**, five sections in order:
   - **S — Situation and Context**: set the scene the calculator lives in (e.g., a VSL, a booked call).
   - **C — Components and Structure**: break the request into logical pieces so the AI doesn't invent its own organization.
   - **A — Actionable Requirements**: give specific, measurable requirements (e.g., which React hooks to use) — no room for interpretation.
   - **P — Prevention and Edge Cases**: define extreme/invalid inputs the calculator must reject or handle.
   - **E — Experience and Polish**: finishing details — hover/focus states, a summary dashboard of key metrics.
3. Layer in five supporting techniques:
   - Assumption elimination — replace vague asks ("make it look professional") with explicit direction.
   - Formula transparency — hand the AI exact formulas (instructor references a companion Google Sheet) so nothing is inferred.
   - Realistic defaults — pre-populate every field from a successful campaign so the calculator proves value immediately, instead of shipping empty.
   - Edge-case prevention — reason through technical, UX, and business-logic edge cases (realistic reply rate, realistic CPM) before the AI has to.
   - Incremental specificity — start broad, then narrow, like a funnel.
4. Apply the framework per calculator (cold email, LinkedIn, ad performance), each with its own realistic ranges and defaults.

## Tools & Stack

- **Claude** — Anthropic's LLM; used to generate the calculator's code directly from the SCAPE-structured prompt.
- **Google Sheets** — referenced as the source of truth for the underlying formulas fed into the prompt.
- **"Versell"** (as captioned — likely Vercel, given the next lesson covers deployment) — where the instructor says he later pastes the Claude-generated prompt/output.

## Scripts / Templates / Prompts

No full prompt is given verbatim — the instructor defers the pasted prompt to the next video. Illustrative fragments used to demonstrate technique:

- Components/Structure: a "clean professional two-step calculator" with a "modern card-based layout."
- Actionable Requirements: specify React hooks explicitly rather than leaving implementation open.
- Realistic defaults: pre-populate fields to reflect "a successful ad campaign," "a successful LinkedIn outbound campaign," "a successful cold email campaign."

## Numbers & Benchmarks

- **Cold email tech-fee tiers** — $500/mo = 50,000 emails; $1,000/mo = 100,000 emails; $2,000/mo = 200,000 emails; dropdown options in the cold email calculator.
- **$300 cost per call** — the other input variable in that same calculator.
- **Reply-rate cap: 0.05%–5%** — valid range for the cold email calculator; instructor calls 5% "massive," an effective ceiling.
- **LinkedIn reply rate: 20%–60%, default 40%** — valid range and default.
- **LinkedIn positive reply rate: 20%–60%, default 40%** — separate metric, genuinely interested replies vs. polite rejections.
- **Rejected as unrealistic**: a $2 CPM and a 99% reply rate — examples of values the calculator's validation should block.

## Pitfalls

- **Garbage inputs, garbage outputs** — in the instructor's words, "your inputs are shit your outputs will be dog shit." Skipping SCAPE and prompting vaguely is the root failure mode here.
- **Leaving gaps for the AI to fill** — any unstated requirement gets interpreted by the model, often wrong; why Actionable Requirements and formula transparency matter.
- **Shipping an empty calculator** — no default values means nothing demonstrates value to a prospect; defaults must reflect a successful campaign.
- **Not bounding inputs** — without edge-case rules, users can enter impossible values, e.g. contacting "negative 36 000 people in a month," undermining credibility.

## Related Lessons

- [[199 - 2 - ROI Calculator Logic]] — the lesson just before this one; covers the calculator logic this prompting technique is applied to.
- [[201 - 4 - Deploying an ROI Calculator]] — the lesson just after this one; picks up with the actual generated prompt and deployment.

## Resources / Links

**Links**
- [https://gamma.app/docs/AIAA-ROI-Calculators-ilzu084jkdfyz87](https://gamma.app/docs/AIAA-ROI-Calculators-ilzu084jkdfyz87)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158433201/posts/2190844496._
