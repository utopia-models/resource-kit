---
artifact_type: note
role: pipeline_documentation
status: active
version: 0.1
tenant: personal
created: 2026-09-10
updated: 2026-09-10
tags: [pipeline, reproducibility, scripts]
---

# Pipeline Documentation

This document describes how this corpus is generated, so the process can be re-run, partially
re-run, or adapted. It is course-agnostic by construction: every number that would differ course to
course (lesson count, wall time, whether captions exist) is a question Phase 0/1 answers for *this*
corpus, not a fact baked into this file. See `course.config.json` for the actual answers once P0/P1
have run, and the framework's own `README.md` (one level up from this corpus, in `_framework/`) for
the design reasoning behind the pipeline as a whole.

## Phase overview

One actor, one output, per phase. The script's filename number equals the phase number; there are no
sub-phases and no decimals.

| Phase | Name | Actor | Input | Output | Resumable? | Script |
|---|---|---|---|---|---|---|
| **P0** | Genesis | Browser | The course's authenticated home/TOC URL (`course.source_url`) | `_system/course-structure-report.md` + `_system/PHASE-1-BROWSER-PROMPT.md` | No — re-running replaces both P0 outputs wholesale | — |
| **P1** | Manifest | Browser | The P0-authored prompt (`_system/PHASE-1-BROWSER-PROMPT.md`) | `_system/manifest.json` | No — single shot; re-running produces a fresh manifest, not a merge | — |
| **P2** | Scaffold | Claude Code | The framework skeleton + operator-supplied title/publisher/source URL | Corpus tree + seeded `course.config.json` | No — one-time; refuses to run onto an existing directory | `new-course.sh` |
| **P3** | Pilot | Code + human | `manifest.json` narrowed to one lesson (`--only <slug>`) | One lesson, end to end — **GATE** | N/A — a single human-reviewed run | — |
| **P4** | Media | Code | `manifest.json` | `_sources/<slug>/video.mp4` + `audio.m4a` | Yes — skip-if-exists, `--force` to redo | `04_download_media.py` |
| **P5** | Assets | Code | `manifest.json` + a live session cookie | `notes/course/<NN - Module>/<slug>/<files>` | Yes | `05_download_assets.py` |
| **P6** | Transcripts | Code | Host captions, or `audio.m4a` when none exist | `notes/course/<NN - Module>/<slug>/transcript.md` | Yes | `06_transcribe.py` |
| **P7** | Synthesis | Code (agentic) | `transcript.md` + the lesson's manifest entry | `notes/course/<NN - Module>/<slug>/README.md` | Yes — skip-if-exists per slug | `07_synthesize.py` — fallback only |
| **P8** | Concepts | Code | Every lesson's synthesis `README.md` | `notes/concepts/*.md` | Idempotent — full rewrite every run | `08_extract_concepts.py` |
| **P9** | Index | Code | `manifest.json` + every synthesis | Root `README.md` TOC region | Idempotent | `09_build_index.py` |
| **P10** | Resources | Code | Manifest `external_links` + every synthesis | `resources/link-appendix.md` + `resources/core-resources-to-localize.md` | Idempotent | `10_build_resources.py` |
| **P11** | Validate | Code | The whole corpus tree + manifest + config | Conformance report — **GATE** | Idempotent — read-only | `11_validate.py` |
| **P12** | Use | Human | The finished corpus | Obsidian, `zipwiki` | N/A — perpetual | — |

## The CLI contract

Every phase script (`04`–`11`) parses the same flags via `add_common_args()` in `_common.py`. No
script defines its own version of any of these — a flag that behaved differently script to script
would make "resume the run" and "redo one lesson" unreliable exactly where they matter most.

| Flag | Meaning | Default |
|---|---|---|
| `--manifest <path>` | Path to `manifest.json` | `_system/manifest.json` |
| `--config <path>` | Path to `course.config.json` | `course.config.json` at the corpus root |
| `--corpus-root <path>` | Root of the OCP corpus | Two directories above `_common.py` |
| `--only <slug>` | Operate on a single lesson slug (e.g. `"01 - Introduction"`) | All lessons |
| `--force` | Overwrite existing outputs | Off — skip-if-exists |
| `--dry-run` | Print what would happen without doing it | Off |
| `--verbose` / `-v` | Enable DEBUG-level logging | Off — INFO |

`--only` is what makes the P3 pilot possible without a separate pilot codepath: it is the exact same
script, narrowed to one lesson. `--force` is what makes iterating on one bad synthesis or one failed
download cheap without re-running the whole corpus.

## Why these design choices

### Why captions are tried before speech-to-text

Local speech-to-text is the single most expensive step in the whole pipeline — hours of CPU time
across a full course, against seconds for an HTTP fetch. Whether a host serves real captions varies
by platform and sometimes by lesson within a platform, so P6 always asks the host first
(`transcription.prefer_host_captions`) and only falls back to `transcription.stt_engine` when no
caption track exists. Reversing that order — running STT unconditionally and treating captions as an
optimization — has no upside and a large, avoidable downside, which is why P0's structure probe asks
"does the host already have captions" before anything else: the answer determines whether P6 costs
minutes or hours across the whole course.

Partial coverage is the normal case, not an edge case worth special-casing away — a real course has
shown a caption split as uneven as 79% present / 21% missing, with no clean pattern distinguishing the
two groups. P6 does not need to guess which lessons those are: the per-lesson
`lessons[].video.captions.available` flag that P1 records for every lesson yields the exact
speech-to-text worklist for free, by construction, with no extra probing required.

### Why video is downloaded once and audio derived locally

Media is fetched from the host exactly once per lesson. When `media.keep_video` is true, P4 downloads
the video and then extracts `audio.m4a` from it locally with an `ffmpeg` stream copy (no re-encode) —
it never requests a second, audio-only stream from the host. Fetching the same lesson's media twice
wastes wall time and, on courses sitting behind a bot-detection layer, doubles the number of requests
that could trip it. The video also has independent value: an operator who wants an offline rewatchable
copy gets one for free, at the cost of local disk `media.max_height` can cap.

### Why synthesis is agentic rather than scripted

P7's real output is written by the agent running the install directly — read the transcript, follow
`synthesis-template.md`, write the README. `07_synthesize.py` exists only for unattended or CI runs
where no agent is in the room. Calling an LLM API from inside an agent session to do writing the agent
can already do itself is redundant: the agent IS the model. This is also why the orchestrating session
should never read every transcript itself on a long course — batch with skip-if-exists resumption, or
fan a cheaper-tier subagent out per lesson, and keep the orchestrator's own context clean.

### Why the manifest carries metadata only, never short-lived URLs

`manifest.json` is the one thing that crosses from the browser runtime (P0/P1) to the local runtime
(P4 onward). A contract between two runtimes must not carry state scoped to either of them — a signed
or session-scoped URL captured during P1 is frequently expired by the time a P4/P5 script runs hours
or days later, especially on an unattended overnight pass.

So the rule is about **lifetime, not about URLs as such**, and P5 has two code paths:

- **`assets[].url` is `null`** — the default, and correct for anything short-lived, signed-per-click,
  or simply unverified. P5 re-visits the lesson at download time with a live session cookie,
  re-harvests a fresh link, and matches it back to the manifest entry by title.
- **`assets[].url` carries a value** — permitted only once durability has been *measured*. P5 fetches
  it directly and skips the page re-visit. A stored value may be a site-relative application route,
  which P5 resolves against the lesson's own `source_url`.

That second path exists because durability is a spectrum that has to be measured rather than assumed.
One platform's own published security documentation stated download URLs expire in about a minute;
measured behavior was a stable application route redirecting to a presigned URL valid for seven days.
Treating a vendor's documentation as ground truth and hardcoding it into this contract is a mistake
this framework has already made once — see `skills/course-genesis/SKILL.md` on preferring a
measurement to a citation.

`null` remains the safe default. When in doubt, leave it null and let P5 re-harvest; the cost is one
extra page fetch per lesson, and the failure mode of guessing wrong in the other direction is a
download phase that 403s hours into an unattended run.

### Why P11 is a gate rather than an advisory script

Every structural rule this pipeline depends on — wikilinks resolve, frontmatter is OCP-conformant,
every markdown directory has a role-bearing README, the manifest matches its schema, `course.config.json`
is filled in — used to be asserted in prose and enforced nowhere. A rule nothing can fail is a rule on
a decay clock: it looks like it is being followed right up until an agent skips it under time pressure,
and nothing catches that it did. `11_validate.py` exits non-zero on any real error, which is what makes
it a gate instead of a report someone might read. The install is not finished until it exits zero.

## Failure modes (verified across real courses)

Seeded only with what has actually been observed running this pipeline — nothing here is
hypothetical.

| Phase | Symptom | Resolution |
|---|---|---|
| Setup | Homebrew's Python ships a `pyexpat` compiled against a newer `libexpat` than macOS provides, so `pip`/`venv` bootstrap fails with `ImportError: ... _XML_SetAllocTrackerActivationThreshold` on whatever Python happens to be first on `PATH`. The specific broken/working version set drifts across Homebrew updates and across machines — pinning one version has failed twice already. | Probe for a working interpreter at venv-creation time instead of pinning one: try `python3.13`, then `3.12`, then `3.11`, and use the first one where `python -c "from xml.parsers import expat"` succeeds. See the from-scratch block below. |
| P0 / P1 | An unauthenticated scripted request to the course's own domain returns a bot-challenge or CDN-block page instead of course content, even though the operator's own browser session is logged in and working fine. Most hosted course platforms front their traffic with a CDN that fingerprints non-browser clients, so a correct cookie and a correct header set are not always sufficient. | Discovery (P0) and manifest extraction (P1) happen in a real, logged-in browser session, never via a scripted client probing the course platform's own pages. Once a lesson's actual media/asset URL is captured that way, that specific URL may be fetchable by script — the platform's own pages may not be. Never attempt to pass a challenge programmatically; observing that one exists is the correct finding. Per-vendor detection signatures and the diagnosis table live in [[auth-recipes]], which is the right home for vendor specifics. |
| P0 / P1 | The rendered outline looks complete but silently under-collects: a naive scrape of what is visible on a module/category page misses lessons hidden behind pagination or a nested "show more" sub-category — one real course lost 18% of its lessons this way (386 of 470 found) while looking entirely successful. Silent under-collection is worse than a crash because the output passes a casual glance. | Never trust your own enumeration on its own. Find a count the platform asserts independently of your crawl — a progress counter, a stated lesson total, per-module counts shown in the UI — and assert the recursive crawl against that number until it matches exactly. If no independent count exists anywhere on the platform, say so explicitly as a named risk in the P0 report, and cross-check by a second, structurally different route (e.g. walking every lesson's next-link chain) instead of trusting a single harvest method. |
| P5 | An asset or video URL captured earlier turns out to be signed and session- or time-scoped; by the time a scripted, possibly-unattended downloader requests it, it 401s/403s or silently serves stale bytes. URL durability is a spectrum (stable application route → long-lived presigned URL → short-lived signed URL → one-shot per-click URL), not a yes/no, and it varies by platform — sometimes in the opposite direction from what the platform's own documentation claims (one vendor's docs said ~1 minute; measured reality was a stable route with a 7-day presigned expiry behind it). | `url: null` is the safe default, not a universal truth — treat it as what you fall back to, not what you assume. `manifest.schema.json` permits a stored URL only where durability has been MEASURED (capture it, wait, re-request it, confirm it still resolves), and requires `null` otherwise. P5 re-visits each lesson with a live session cookie and re-harvests a fresh URL at download time regardless of what the manifest carries, matching it back to the manifest entry by title — never by reusing a URL the manifest happened to have on hand. |
| P4 | A host's rendition ladder exposes an untranscoded master/original alongside the normal quality tiers, and it is enormous — one measured 3.58 GB for a single lesson against 197 MB for that same lesson's 720-tier rendition. A downloader that walks the ladder and grabs "the biggest available" blows up the disk forecast by an order of magnitude or worse across a full course. Rendition heights are also non-standard across lessons (screen recordings sized to whatever window the presenter had open), so a fixed label like `"720p"` is not a safe selector either. | Cap selection by pixel `height`, never by a quality label. Treat the configured cap as a ceiling: when a lesson has no rendition at or under the cap, fail toward the smallest available rendition, never the largest, and never fetch a `master`/`original`-type rendition under any circumstance. |
| P6 | Local speech-to-text with a large model gets OOM-killed (`Killed`) on lower-memory machines when run at full precision. | Default to a quantized `transcription.stt_compute_type` (`int8`, roughly 4GB of RAM for a `large-v3`-class model); drop `transcription.stt_model` to `medium` or `small` if it still OOMs. This is a second, independent reason captions-first matters: every lesson with host captions never touches this model at all. |

## Re-running everything from scratch

```bash
# One-time environment setup. Probe for a working Python rather than pinning
# a version — see the "Setup" failure mode above.
cd "<this corpus's root>"
PYBIN=""
for py in python3.13 python3.12 python3.11 python3; do
  command -v "$py" >/dev/null 2>&1 && "$py" -c 'import pyexpat' 2>/dev/null && { PYBIN="$py"; break; }
done
[ -z "$PYBIN" ] && { echo "no working Python found"; exit 1; }

"$PYBIN" -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -U yt-dlp faster-whisper jsonschema pyyaml
# jsonschema and pyyaml are REQUIRED, not optional. Phase 11 exits 2 without them, by
# design: when they were probed-and-skipped, the gate could not tell whether a frontmatter
# block parsed and never once validated the manifest against its own schema — and reported
# two green lines either way, for the lifetime of two corpora.
brew install ffmpeg   # used for local audio extraction from downloaded video

# Every session after that: cd to the corpus root and activate.
cd "<this corpus's root>"
source .venv/bin/activate

# P0 / P1 — NOT scriptable. Run in a real, logged-in browser session against
# course.source_url (course.config.json), following _system/PHASE-1-BROWSER-PROMPT.md
# (itself authored by P0). Save the result to _system/manifest.json.

# P3 — pilot ONE lesson before anything else. This is a gate, not a formality.
python _system/scripts/04_download_media.py   --only "<slug>"
python _system/scripts/05_download_assets.py  --only "<slug>"
python _system/scripts/06_transcribe.py       --only "<slug>"
# Then, in an agent session: read the transcript and write
# notes/course/<NN - Module>/<slug>/README.md by hand, following _system/synthesis-template.md.
# Do not run 07_synthesize.py for this — see "Why synthesis is agentic" above.

# P4-P6 — full capture, once the pilot is approved.
python _system/scripts/04_download_media.py
python _system/scripts/05_download_assets.py
python _system/scripts/06_transcribe.py

# P7 — agentic. Loop over every remaining transcript in an agent session
# (skip-if-exists makes this resumable), or run the unattended fallback:
python _system/scripts/07_synthesize.py

# P8-P10 — derive. Idempotent; safe to re-run any time the syntheses change.
python _system/scripts/08_extract_concepts.py
python _system/scripts/09_build_index.py
python _system/scripts/10_build_resources.py

# P11 — validate. The gate. Fix errors and re-run until this exits zero.
python _system/scripts/11_validate.py
```

Total wall-time is unknown until P0/P1 report lesson count, average runtime, and caption
availability — that is the whole point of running Genesis before committing to a full pass. As a
reference point from courses this pipeline has actually processed: where host captions are widely
available, P6 finishes in minutes; where they are not, budget roughly lesson-runtime × 2–4 per lesson
on CPU with a `large-v3`-class model. P4's video downloads take materially longer than an audio-only
fetch would — check `media.max_height` and available disk before the full (non-pilot) run.
