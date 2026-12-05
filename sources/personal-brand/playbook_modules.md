# Playbook: modules (fleet modules, open-source kits, course modules), copied from the publishers who made it pay

Research pass 2026-12-01; stars from the GitHub API, Hugging Face counts from the HF API (30-day downloads), same day.
"Self-reported" = from the person's own page.

## The publishers

| Publisher | What they publish | Proof (as read 2026-12-01) | What we copy |
|---|---|---|---|
| **Unsloth** (github.com/unslothai/unsloth, huggingface.co/unsloth, docs.unsloth.ai) | re-uploads of every major model (GGUF/4-bit) + a free Colab notebook to fine-tune it, the day the model lands | 80,575 stars; HF 41,510 followers, 1,500 models, top model 8.5M downloads/30 d; YC S24, 12 staff; free single-GPU, paid Pro/Enterprise for scale | ship on the news; a docs guide per module linked in the card's first line; free tier + paid scale |
| **TheBloke / bartowski** (huggingface.co/TheBloke, /bartowski) | quantized models with one generated card template | TheBloke 3,863 models (a16z open-source AI grant, secondary source only); bartowski 2,616 models, "official model curator for lmstudio.ai" | one card template with section markers; "Which file should I choose?" |
| **Simon Willison** (github.com/simonw/llm, /datasette, tools.simonwillison.net) | many small tools and `llm-*` plugins | llm 12,872 stars, datasette 11,708; ~184 GitHub sponsors; Fly.io funds a Datasette contractor | issue → one commit with tests+docs+code "closes #N" → semver → release notes linking issues → GitHub release publishes → tweet (small) or blog post (big) → TIL; "if a feature isn't documented it doesn't exist" |
| **shadcn/ui** (github.com/shadcn-ui/ui) | copy-into-your-code components + an open registry format | 129,570 stars; joined Vercel shortly after the Jan 2023 launch (vercel.com/i/what-is-shadcn) | copy-in, not install; an open registry others publish into |
| **Instructor / Jason Liu** (github.com/567-labs/instructor, jxnl.co) | one library, docs site | 14,158 stars; "6M+ monthly downloads"; consulting clients Zapier, HubSpot, Weights & Biases, Modal (self-reported) | promise + code in the first screen; "Used in production by"; consulting page |
| **Anthropic skills** (github.com/anthropics/skills) | folder per skill, one SKILL.md manifest | 202,897 stars | folder-per-module + one manifest + a partner section |
| **Nous Research** (huggingface.co/NousResearch) | open models, datasets, Hermes Agent | 127 models; $50M Series A (Paradigm, Apr 2025, theblock.co) | open agent product → funding |

## README / model-card template (copy this order for every module)
1. **Title + one-line promise** (Instructor: "Structured LLM outputs in Python with Instructor").
2. **Link to the guide**: the docs page first (Unsloth: "Read our How to Run X Guide!") and the 100 Seconds video.
3. **Quick start**: install and first result in ONE code block that works in under 60 seconds (+ Colab, HF Space or live demo).
4. **Why**: before/after or a benchmark table, real numbers only.
5. **What's included**: a table of files or variants with size, needs and use (TheBloke's "Provided files").
6. **Which one should I choose?** (bartowski).
7. **Works with**: runtimes and providers, one snippet each.
8. **Usage / examples**.
9. **Used in production by**: our fleet first, with its own numbers.
10. **What's new**: the changelog headline.
11. **Community**: issues, Discord or X, contributing, Sponsors button.
12. **Citation, License, Credits.**

## Launch checklist (every module)
1. Ship on the news: a release within hours of its trigger when one exists (Unsloth, bartowski).
2. Card or README generated from the one template above.
3. Willison's release flow: issue → tests+docs+code in one commit → version → release notes → GitHub release publishes the package.
4. A runnable demo in the first screen.
5. A docs page per module (docs.utopiamodels.ai), linked first.
6. The 100 Seconds video the same day; a Report mention that week; post to Show HN or r/LocalLLaMA for the big ones.
7. An open format others can publish into (a `fleet-*` module directory, like `llm-*` plugins and SKILL.md).
8. Ways to get paid: Sponsors button, "Used in production by", the Utopia Models services link, paid hosted tier (Unsloth's free/paid split).
9. Grants: apply with download numbers (a16z Open Source AI Grant batches).

## Course modules
One module = one lesson: the 100 Seconds video (free) + the docs page (free) + a longer build walkthrough and exercise
(paid, Fireship Pro's model; Hamel's cohort as the high tier). The free layer must stand alone.
