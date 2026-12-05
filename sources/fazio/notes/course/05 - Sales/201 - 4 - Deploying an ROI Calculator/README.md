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
  lesson_number: 201
  module: "Sales"
  position_in_module: 35
  title: "4 - Deploying an ROI Calculator"
  duration: "11:18"
  duration_seconds: 678
  video_host: wistia
  media_id: "s38cy28yij"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158433201/posts/2190844655"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[200 - 3 - Prompt Engineering ROI Calculators]]"
  - "[[202 - 5 - ROI Calculators Simplified by Daniel]]"
display_name: 4 - Deploying an ROI Calculator
summary: "Fourth video of the ROI-calculator series: the instructor takes the Claude-built prompts from the prior lesson, pastes them into v0.app, and shows the finished calculators live for three funnels (email cold outreach, VSL-to-booked-call, LinkedIn lead gen)."
module_dir: 05 - Sales
prev: "[[200 - 3 - Prompt Engineering ROI Calculators]]"
next: "[[202 - 5 - ROI Calculators Simplified by Daniel]]"
concepts: ["[[Claude]]", "[[Gamma]]", "[[Google Sheets]]"]
tags: [ai-assisted-agency, client-ascension, sales, roi-calculator, v0-app, vercel]
---

# 201 - 4 - Deploying an ROI Calculator

## TL;DR

Fourth video of the ROI-calculator series: the instructor takes the Claude-built prompts from the prior lesson, pastes them into v0.app, and shows the finished calculators live for three funnels (email cold outreach, VSL-to-booked-call, LinkedIn lead gen). The actual technique is short — build the prompt with Claude, paste into v0.app, done — so most of the runtime is a walkthrough of the generated calculators' outputs.

## What This Lesson Teaches

After this lesson you can take a Claude-generated calculator prompt and turn it into a live, interactive web calculator without writing code, using v0.app on Vercel, and you understand why Vercel was chosen over other AI app builders for this specific job.

## The Play

1. Start from the Google Sheet that already encodes the ROI logic (built in the prior lesson).
2. Screenshot that sheet and hand it to Claude along with the formulas, so Claude understands the logic visually, not just as raw formula text.
3. Have Claude write a structured build prompt for each calculator: overall layout/section structure, step-by-step input fields, calculated output fields, explicit technical requirements (so the AI can't quietly substitute its own assumptions), visual design requirements, and any extra features.
4. Copy the entire generated prompt (the examples shown run ~76 lines).
5. Paste it directly into the v0.app input field and submit.
6. v0.app generates the calculator as a React component styled with Tailwind CSS.
7. Adjust inputs live in the generated tool to sanity-check the math, then deploy via Vercel.

## Tools & Stack

- **Claude** — writes the structured build prompt from the Google Sheet's formulas plus a screenshot of the sheet.
- **v0.app** — the tool that actually builds the interactive calculator from the pasted prompt; described as "an LLM that helps you build interactive websites, landing pages, sales assets."
- **Vercel** — the cloud platform v0.app deploys to; chosen for simplicity of hosting/deployment.
- **Google Sheets** — source of truth for the calculator's formulas before they're handed to Claude.
- **Lovable** and **Bolt** — mentioned as alternative AI-assisted coding tools that can build the same kind of calculator, but passed over because deploying and hosting through them is more complex than through Vercel.

## Scripts / Templates / Prompts

No full prompt text is dictated on-screen in this lesson (the prompts themselves were built in the prior lesson, "200 - 3 - Prompt Engineering ROI Calculators"). One line is worth keeping verbatim as the instructor's framing for why prompt quality matters:

> "If your inputs are shit, your outputs are dog shit."

## Numbers & Benchmarks

These are the instructor's own example inputs, used live to demonstrate each calculator's math — not industry benchmarks:

- **Email cold-outreach calculator** — at a 2.1% reply rate and a ~12% positive-reply rate, a 29% call-booking rate and 21% close rate, the demo produced 36 calls booked → 7 clients closed → $70,000 net-new monthly revenue. Cost basis: $1,000 flat tech fee + 36 calls × $350 = $13,600 total monthly investment, yielding an ROI the instructor calls "about five" (≈5x).
- **VSL-to-booked-call funnel** — demo inputs of $110 CPM, 1.6% CTR, 1,900 page visits, 550 applications, 120 calls, 100 live calls, 25 closed deals, and a $5,000 ASP produced $125,000 total revenue against $20,000 ad spend — a ROAS of 125K ÷ 20K = 6.25x.
- **LinkedIn lead-gen calculator** — at a 40% call-booking rate and 20% close rate, 480 connections accepted and 192 replies (77 positive) produced 31 calls booked → 6 clients closed → $30,000 in new monthly revenue.
- All three calculators round counts down (floor function), a rule the instructor says must be stated explicitly to Claude or the AI will substitute its own rounding behavior.

## Pitfalls

- **Vague prompt inputs produce unusable calculators** — the instructor is explicit that sloppy inputs into the Claude prompt-building step directly degrade the calculator v0.app generates.
- **Leaving math behavior unstated lets the AI guess** — e.g. not specifying the floor/round-down function by name risks the AI picking its own rounding logic, since it interprets literally rather than inferring intent.
- **Choosing Lovable or Bolt over Vercel** adds deployment/hosting complexity the instructor says isn't worth it for this use case.

## Related Lessons

- [[200 - 3 - Prompt Engineering ROI Calculators]] — the lesson just before this one, where the Claude prompts used here were actually built.
- [[202 - 5 - ROI Calculators Simplified by Daniel]] — the lesson just after this one in sequence.

## Resources / Links

**Links**
- [https://gamma.app/docs/AIAA-ROI-Calculators-ilzu084jkdfyz87](https://gamma.app/docs/AIAA-ROI-Calculators-ilzu084jkdfyz87)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158433201/posts/2190844655._
