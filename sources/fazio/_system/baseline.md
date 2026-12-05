---
artifact_type: note
role: gate_baseline
display_name: Gate baseline — accepted warnings
status: active
version: 1.0
tenant: personal
created: 2026-09-11
updated: 2026-09-11
summary: "Every warning this corpus's gate emits, named and justified, so an accepted state never becomes an unexplained one."
tags: [ai-assisted-agency, client-ascension, pipeline, gate]
---

# Gate baseline — the 24 warnings this corpus accepts

`11_validate.py` passes with **0 errors** in both default and `--strict` mode. It also emits 24
warnings, every run, deliberately. This page says what each one is and why it is not being fixed.

**Why write this down.** A baseline nobody named becomes an exemption nobody can explain. Two passes
from now, someone reads "24 warnings, gate passes" and cannot tell an accepted trade-off from a
forgotten defect — at which point the honest move (leave a known-good warning visible) is
indistinguishable from the dishonest one (stop looking). Naming them keeps the count meaningful:
**if this number changes, something changed.**

None of these are `--strict`-promotable. That is a property of the warning class, not a switch
anyone flipped — see `Problem.strictable` in `11_validate.py`.

## The register

| Count | Warning | Why it stays |
|---|---|---|
| 6 | `external link type=… is not in the recommended vocabulary` | `type` names third-party products, so the vocabulary grows with the world rather than with this codebase. The six here (`course-app`, `gamma`, and similar) are accurate names; flattening them to `other` would lose information, and erroring would make the gate red on a correct manifest for every future course. Adding a genuinely new product to `x-recommended` in `manifest.schema.json` is the fix when one is worth naming. |
| 6 | `synthesis body is N words, over the band` | All six are short lessons (under ~600 source words) whose synthesis runs 520–680 words. That is a real observation — a 570-word note on a 573-word transcript is a paraphrase, not a distillation — but it is a judgement call about six specific notes, not a conformance failure. Kept visible rather than silenced. |
| 5 | `synthesis is missing N of 9 template sections` | Four are the wordless Klaviyo screen recordings, which genuinely have no Play, Scripts or Numbers to record; one is a bonus entry whose whole content is a link to a gated document. A template section list is a contract for lessons that have content to put in it. |
| 6 | `orphan wikilink` in `_system/` | Instructional substrate showing the *shape* of a link — a bare `Concept`, an `NNN - Title` slug, the word `wikilink` — written in double-bracket syntax in runbooks and templates. These cannot resolve and are not supposed to. Confined to `_system/` by `INSTRUCTIONAL_PATH_PREFIXES`; the same link anywhere in `notes/` is a hard error. |
| 1 | `transcript is 1760 words at 100 wpm` | Lesson `088 - BONUS Dream 100 Claude Project Setup`. A 17-minute demo that is largely silent typing, so its rate sits between the corpus median (207) and the error floor (103). Verified by listening, not by assumption. This is exactly the band the two-tier check exists to surface rather than block. |

## A check that was wrong, and how it was caught

The `reproduction` check originally counted **all** verbatim overlap, including explicitly marked
blockquotes. On this corpus that changed nothing — its synthesis variant has no quotes section, so
the quoted-word share is a median of 0%. On the sibling corpus, whose template requires a
`## Notable Quotes` section, it flagged five notes whose prose reproduction was under 1.5%.

The check now measures prose only and bounds quote volume separately. Recorded here because the
failure was invisible from inside this corpus: a check can be correct against every note you have
and wrong about the rule it claims to enforce.

## What is NOT in this baseline, and why that matters

Two things that were warnings before Pass 02 are now gone, because they were defects rather than
accepted states:

- **`media.video_dir` unmounted.** Coverage used to report `media 465/465` while zero video files
  were reachable — `has_media` was satisfied by the audio file alone. It now resolves the real
  destination and says so when the volume is absent. The warning disappears when the drive is
  mounted, which is the point: it reports a fact about the world, not a permanent state.
- **16 undeclared manifest keys.** Real fields the schema had never declared (`post_id`,
  `renditions[].size`, `sub_section`, …). Declaring them is strictly better than tolerating them:
  `additionalProperties: true` means an undeclared key and a *misspelled* one are indistinguishable,
  and that is precisely how a rendition size spelled `size` instead of `size_bytes` once made the
  disk forecast read 0 GB across 465 lessons.

## Re-derive this, do not trust it

```bash
_system/pipeline.sh                      # the driver; cannot finish without the gate passing
.venv/bin/python _system/scripts/11_validate.py --verbose
```
