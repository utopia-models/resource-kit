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
  lesson_number: 242
  module: "Ads/Funnels/Copywriting Agency [BUSINESS MODEL]"
  position_in_module: 32
  title: "Automated Market Research (with & without sales call transcripts)"
  duration: "15:35"
  duration_seconds: 935
  video_host: wistia
  media_id: "aqe2t0edtw"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158495721/posts/2191127726"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[241 - Introduction to AI Copywriting]]"
  - "[[243 - AI Sales Page Copy]]"
display_name: Automated Market Research (with & without sales call transcripts)
summary: "A walkthrough of a Manus prompt that turns sales call transcripts — or, absent those, a written offer description — into one research document: pain points, audience segments, value proposition, unique benefits, and a full sales argument."
module_dir: "07 - Ads Funnels Copywriting Agency [BUSINESS MODEL]"
prev: "[[241 - Introduction to AI Copywriting]]"
next: "[[243 - AI Sales Page Copy]]"
concepts: ["[[Gamma]]", "[[GoHighLevel]]", "[[Google Docs]]", "[[Manus]]"]
tags: [ai-assisted-agency, client-ascension, automated-market-research, manus, ai-copywriting, offer-research]
---

# 242 - Automated Market Research (with & without sales call transcripts)

## TL;DR

A walkthrough of a Manus prompt that turns sales call transcripts — or, absent those, a written offer description — into one research document: pain points, audience segments, value proposition, unique benefits, and a full sales argument. That document becomes the base for every downstream funnel asset. Watch in full to reuse the prompt itself; this synthesis captures the structure, not the exact text.

## What This Lesson Teaches

After this lesson you can build a market-research prompt for an agent like Manus that reads sales call transcripts, separates salesperson framing from prospect language, and outputs a scored research document — or run the same process for an offer with no call recordings, using a written description instead.

## The Play

1. Collect sales call transcripts for the offer — ideally from calls that closed.
2. Paste them into Manus with the research prompt. A long paste may get saved as its own file rather than read inline — tell the agent explicitly to treat that file as its instructions before starting.
3. Let it read every transcript in full; a large batch (the instructor's cold-email-offer run) took roughly 15–20 minutes.
4. Have it track who said what — salesperson lines count as context, not customer voice, and must stay separate from prospect statements.
5. Direct it to produce four items: pain points, questions/concerns, audience categorization, inferred (unstated) desires — each with a confidence score.
6. Have it derive a value proposition, unique benefits, and a full sales argument from the same material, also scored for confidence.
7. Require it to flag content supplemented from its own knowledge, and explain why.
8. Export the result to Google Docs for easier reading (sometimes needs converting twice).
9. With no sales call transcripts: swap the input for a written offer description, and instruct the agent not to rely on it alone — it should research the gaps itself.
10. Use the resulting document as the shared foundation for every funnel asset, ideally in the same Manus thread so later prompts inherit the context.

## Tools & Stack

- **Manus** — the agent that ingests the transcripts (or offer description) and produces the research document; used for both variants of the prompt.
- **Google Docs** — export target for the Manus output, for readability.
- **Gamma** — hosts the reference doc for the no-transcripts prompt (linked below).

## Scripts / Templates / Prompts

The instructor free-handed the prompt rather than reading from a script, but walks through its structure line by line. Reconstructed logic (not verbatim):

- State explicitly that every file must be read, or the agent may skip files in a large batch.
- Track speaker identity (salesperson vs. prospect) throughout.
- Produce four deliverables: pain points, questions/concerns, audience categories, inferred desires.
- When transcript data is thin, reason from general knowledge to maximize conversion potential — but disclose which parts were invented and why.
- Score every item for confidence, including the value proposition, unique benefits, and full sales argument.
- Assign a persona — the instructor's own tested phrasing, called out as reliably effective across models:

  > "act as a direct response copywriter who is a professional human psychology marketing and sales and has generated billions of dollars of sales through advertising"

- Close with rules: no hallucinated internal facts, separate supported vs. inferred claims, a category-level competitor snapshot labeled "inferred" if no real competitor data exists, concise fluff-free style.

_(Reconstructed from the spoken walkthrough — full prompt text lives in the Gamma doc below. Transcript sourced from host captions, not machine STT.)_

## Numbers & Benchmarks

- **15–20 minutes** — time Manus took to read the full batch of pasted transcripts for the instructor's cold-email-offer example, before producing output.
- **~90%** — share of a professional copywriter's work the instructor says is research, cited to frame why compressing that into one AI pass is significant.

## Pitfalls

- **Not telling the agent to read every file** — Manus can silently skip files in a large batch otherwise.
- **Letting salesperson and prospect language blur together** — without an explicit split, sales framing can get treated as customer language.
- **Skipping confidence scores** — added specifically to force the model to justify itself and surface fabricated claims.
- **Not requiring disclosure of invented content** — without it, fabricated pain points look identical to transcript-derived ones.
- **Assuming a long pasted prompt stays inline** — Manus can convert it to a separate file; skipping the "confirm you've read this" step risks a wrong-context run.

## Related Lessons

- [[241 - Introduction to AI Copywriting]] — the previous lesson.
- [[243 - AI Sales Page Copy]] — the next lesson, which builds page copy from this research document.

## Resources / Links

**Links**
- [https://gamma.app/docs/AI-Copywriting-gwgsihlkdz9mmfv](https://gamma.app/docs/AI-Copywriting-gwgsihlkdz9mmfv)
- [https://manus.im/share/AgPSTtk3HseYLW49YhXENu?replay=1](https://manus.im/share/AgPSTtk3HseYLW49YhXENu?replay=1)
- [https://docs.google.com/document/d/1PzYNxKtyAA-tLfQBhT6515OToTBziowA0xtBNQ74_Gg/edit?usp=sharing](https://docs.google.com/document/d/1PzYNxKtyAA-tLfQBhT6515OToTBziowA0xtBNQ74_Gg/edit?usp=sharing)
- [https://manus.im/share/81o6nANasNVkIbgFWYxeiF?replay=1](https://manus.im/share/81o6nANasNVkIbgFWYxeiF?replay=1)
- [https://manus.im/share/81o6nANasNVkIbgFWYxeiF?replay=1](https://manus.im/share/81o6nANasNVkIbgFWYxeiF?replay=1)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158495721/posts/2191127726._
