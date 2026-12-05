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
  lesson_number: 202
  module: "Sales"
  position_in_module: 36
  title: "5 - ROI Calculators Simplified by Daniel"
  duration: "6:17"
  duration_seconds: 377
  video_host: "wistia"
  media_id: "6tszw5ks8u"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158433201/posts/2190857040"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[201 - 4 - Deploying an ROI Calculator]]"
  - "[[203 - AI Dashboard Overview]]"
display_name: 5 - ROI Calculators Simplified by Daniel
summary: Daniel builds a shareable ROI calculator for sales calls by describing it to Claude in plain English, answering its clarifying questions, then editing it in natural language until the numbers make sense to show a prospect.
module_dir: 05 - Sales
prev: "[[201 - 4 - Deploying an ROI Calculator]]"
next: "[[203 - AI Dashboard Overview]]"
tags: [ai-assisted-agency, client-ascension, sales, roi-calculator, claude-artifacts, prompting]
---

# 202 - 5 - ROI Calculators Simplified by Daniel

## TL;DR

Daniel builds a shareable ROI calculator for sales calls by describing it to Claude in plain English, answering its clarifying questions, then editing it in natural language until the numbers make sense to show a prospect. No coding — the output is a publishable link he uses live on calls.

## What This Lesson Teaches

After this lesson you can produce, in one sitting, a client-facing ROI calculator on a public Claude Artifacts link — tunable before publishing (defaults, fields, calculated outputs) and again live on a call (spend, cost per call, close rate) to walk a prospect from a conservative scenario to an aggressive one.

## The Play

1. Describe the calculator to Claude: who it's for (prospects), where it's shown (VSL, sales calls), what it must prove (dollar results from working with you), your service, and your real pricing range.
2. When Claude returns clarifying questions before building, answer them one at a time rather than skipping ahead.
3. Check the first draft against reality. Daniel's initial version showed a negative net profit in month one, still a loss by month three — unusable in front of a client.
4. Fix it entirely through natural-language edit requests, no code touched:
   - Drop "cost per lead" and "lead-to-call booking rate" as visible inputs; show only cost per booked call, the only ad metric he tracks even when buying his own media.
   - Turn "call booked" into a fixed, non-adjustable label.
   - Add two calculated outputs — clients closed and revenue generated — driven off the other inputs.
   - Reset defaults to a realistic scenario: $30,000 monthly ad spend, $10,000 package price.
5. Do this on the top-tier model available — Daniel specifically calls out Claude Opus 4.1.
6. Publish (Publish → Copy Link) for a standalone URL that opens in any browser.
7. Use the live link on calls: adjust ad spend, cost per call, close rate, and show-up rate in front of the prospect to move from their real numbers to a conservative case to an optimistic one.

## Tools & Stack

- **Claude (Opus 4.1)** — builds and iteratively edits the calculator from plain-English prompts; Daniel is explicit about using the highest available model for this.
- **Claude Artifacts (Publish → Copy Link)** — turns the calculator into a standalone, shareable public link for calls and VSLs.

## Scripts / Templates / Prompts

Daniel reads his prompts aloud but the captions don't give clean, reusable wording, so this is paraphrased — check [[transcript|the full transcript]] before reusing verbatim:

- **Build prompt**: audience, where it's shown, what it must prove, your service, your real price range, then ask Claude to question anything it's unsure about before building.
- **Edit prompt**: one message covering several changes at once — fields to remove, relabel, new calculated fields, new defaults — sent as a single follow-up.

## Numbers & Benchmarks

- **Broken first draft**: net profit negative $500 in month one, still a loss by month three — the output that triggered the revision pass.
- **Revised defaults**: $30,000 default monthly ad spend, $10,000 default package price.
- **Demo scenario 1**: $30,000/month ad spend, $300 cost per booked call → 3-month net profit $222,000 after Daniel's fees.
- **Demo scenario 2**: ad spend doubled from $1,000/day to $2,000/day ($60,000/month) → 3-month net profit $456,000; his own fee take over that period, $84,000.
- **Conservative case**: $350 cost per call, 18% close rate, $8,000 price → still $196,000 profit — used to reassure a skeptical prospect the downside case still works.
- **Optimized trajectory**: as he layers in a better close rate, more ad volume, and an improved show-up rate, the 3-month projection climbs to $280,000, then $540,000, with a claimed $2.1 million over 12 months. (The intermediate inputs are garbled in the caption text; these endpoint figures are the clearly-stated ones.)

## Pitfalls

- **Shipping the AI's first draft unchecked** — it showed a client losing money by month three; presenting that live would kill the pitch. Sanity-check output before using it on a call.
- **Showing metrics you don't use** — Daniel strips cost-per-lead and lead-to-call-booking-rate because he never tracks them personally; the calculator should mirror the numbers that actually run your business.
- **Defaulting to a weaker model** — Daniel treats the highest-tier model (Opus 4.1) as a deliberate requirement here, not an afterthought.

## Related Lessons

- [[201 - 4 - Deploying an ROI Calculator]] — the lesson just before this one in sequence
- [[203 - AI Dashboard Overview]] — the lesson just after this one in sequence

## Resources / Links

**Links**
- [https://claude.ai/public/artifacts/f30e0b02-9888-4d12-be0a-2642f8502d71](https://claude.ai/public/artifacts/f30e0b02-9888-4d12-be0a-2642f8502d71)
- [https://claude.ai/public/artifacts/2abfc18e-3406-48dc-ae5c-52799104e76f](https://claude.ai/public/artifacts/2abfc18e-3406-48dc-ae5c-52799104e76f)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158433201/posts/2190857040._
