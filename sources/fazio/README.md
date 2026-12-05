---
artifact_type: note
role: org_definition
org_type: source_corpus
status: active
version: 1.0
tenant: personal
created: 2026-09-09
updated: 2026-10-09
source_corpus:
  title: "AI Assisted Agency"
  publisher: "Client Ascension"
  instructor: "Daniel Fazio"            # derived from lesson 001 captions; absent from page markup
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency"
  platform: "Kajabi"
  video_host: "Wistia"
  total_modules: 14
  total_lessons: 470
  total_runtime_hours: 129.1
  captions_coverage: "397/470 (84.5%) — 73 lessons need local speech-to-text (~21.0 h audio)"
  external_links: 437
  attachments: 15
  acquired_at: 2026-09-09
  acquisition_method: "Kajabi lesson capture → video archive → host captions or local STT → agent synthesis"
  access_basis: "Shared workspace seat on the publisher's own platform (two seat holders)"
references: [ADR-020]
tags: [course, client-ascension, ai-assisted-agency, agency, source-corpus, ocp]
---

# AI Assisted Agency — Derived Knowledge Base

> **You are here.** This is an OCP-conformant ([ADR-020](https://github.com/maxforbang/aios/blob/main/orgs/salesblaster/adrs/020-organizational-context-protocol.md)) knowledge base derived from Client Ascension's *AI Assisted Agency* course. Each lesson has its own directory under `notes/course/` containing a synthesis (the directory's `README.md`), the transcript (`transcript.md`), and any assets that shipped with the lesson. Cross-cutting concepts live in `notes/concepts/`. Every external resource the course links is aggregated under `resources/`.
>
> The source course is © Client Ascension. Everything here is derived from it — syntheses, transcripts and indexes written by a pipeline, not the course's own materials.

---

## 1. What This Is

A graph-of-markdown study knowledge base built from the *AI Assisted Agency* course — **14 modules, 470 lessons, ~129 hours**. Each lesson is processed by:

1. Enumerating the module/lesson tree and capturing every external link (**P1**, manifest).
2. Downloading the lesson video and extracting its audio track locally (**P4**).
3. Fetching host-provided captions, or transcribing locally when none exist (**P6**).
4. Synthesizing into a structured note (**P7**).
5. Cross-linking into a concept graph, a master index, and a corpus-wide resource appendix (**P8–P10**).

The pipeline that produced this corpus lives in `_system/`. Full pipeline documentation: [[_system/pipeline]].

**Three things distinguish this corpus from the reference implementation** it was built from:

- **The video is kept, not just the audio.** `_sources/<slug>/video.mp4` is a watchable offline archive copy. Audio for transcription is extracted from it locally — the media is never fetched twice.
- **Links are first-class content.** This is a resource-heavy course: much of its value sits in linked Google Drive / Docs / Sheets files, swipe files, and tool setups. Every link is preserved in the lesson that used it and aggregated in [[resources/link-appendix]].
- **A localization index is produced.** [[resources/core-resources-to-localize]] ranks which linked resources are crucial enough to download locally later. It is an index for a future agent to act on; this build downloads nothing.

## 2. How To Read This

**For a single concept** (e.g. "what does this course say about offer construction?"): open the matching page in `notes/concepts/`. It backlinks every lesson that touches the concept.

**For a single lesson**: open `notes/course/<NN - Module>/<NN - Title>/`. The directory's `README.md` is the synthesis, `transcript.md` is the full transcript, assets are co-located, and the lesson's external links are listed in its Resources section.

**For the course in order**: read the Table of Contents below, top to bottom, grouped by module.

**For everything the course links out to**: open [[resources/link-appendix]]. For what is worth pulling down to disk, [[resources/core-resources-to-localize]].

## 3. Table of Contents

> **Machine-owned region.** Everything between the two markers below is rewritten wholesale by
> `_system/scripts/09_build_index.py` (P9) on every run. Do not hand-edit it — edits do not survive.
> Removing the markers does not free the region; the script fails loudly rather than guessing where
> to write.

<!-- BEGIN:TOC -->
| # | Module | Lessons | Runtime |
|---|---|---|---|
| 1 | [[01 - Introduction\|Introduction]] | 18 | 4:42:04 |
| 2 | [[02 - Offers\|Offers]] | 15 | 5:21:22 |
| 3 | [[03 - Website & VSL\|Website & VSL]] | 29 | 7:40:00 |
| 4 | [[04 - Client Acquisition\|Client Acquisition]] | 104 | 28:25:34 |
| 5 | [[05 - Sales\|Sales]] | 36 | 12:02:47 |
| 6 | [[06 - AI Dashboard\|AI Dashboard]] | 8 | 35:49 |
| 7 | [[07 - Ads Funnels Copywriting Agency [BUSINESS MODEL]\|Ads/Funnels/Copywriting Agency [BUSINESS MODEL]]] | 55 | 8:47:31 |
| 8 | [[08 - Cold Email Lead Gen Agency [BUSINESS MODEL]\|Cold Email Lead Gen Agency [BUSINESS MODEL]]] | 33 | 7:43:33 |
| 9 | [[09 - AI Automation Agency [BUSINESS MODEL]\|AI Automation Agency [BUSINESS MODEL]]] | 21 | 7:55:19 |
| 10 | [[10 - Content Marketing Agency [BUSINESS MODEL]\|Content Marketing Agency [BUSINESS MODEL]]] | 30 | 4:27:49 |
| 11 | [[11 - E-Com Email Marketing Agency [BUSINESS MODEL]\|E-Com Email Marketing Agency [BUSINESS MODEL]]] | 51 | 9:12:35 |
| 12 | [[12 - Onboarding, Operations & Systems\|Onboarding, Operations & Systems]] | 26 | 17:16:04 |
| 13 | [[13 - AI Development & Workflows\|AI Development & Workflows]] | 41 | 11:51:34 |
| 14 | [[14 - Guest Coaching Calls\|Guest Coaching Calls]] | 3 | 3:03:27 |

**470 lessons · 129:05:28 of material**

Full lesson listings live in each module's index above; [[notes/README|notes]] explains the two ways in.
<!-- END:TOC -->


## 4. Directory Map

```
.
├── README.md                              ← this file (master index; §3 is machine-rebuilt)
├── CLAUDE.md                              ← project instructions for Claude Code / agent entry
├── .gitignore                             ← excludes video, audio, venv, caches
├── .venv/                                 ← Python venv (gitignored; Python 3.13 on this machine)
├── _system/                               ← pipeline substrate
│   ├── course-structure-report.md          ← Phase 0 output (Browser)
│   ├── PHASE-1-BROWSER-PROMPT.md           ← Phase 0 output (Browser) — the prompt that yields the manifest
│   ├── manifest.json                       ← Phase 1 output — the portable contract
│   ├── pipeline.md                         ← what each phase does, how to re-run, failure modes
│   ├── synthesis-template.md               ← canonical shape every lesson README follows
│   ├── scripts/                            ← Python for Phases 4–6
│   └── skills/
│       └── install-course/SKILL.md         ← runbook for Claude Code (see §6)
├── _sources/                              ← immutable raw ingest (video, audio, captions, snapshots)
│   └── <slug>/video.mp4, audio.m4a, captions.vtt | transcript-raw.json
├── notes/
│   ├── sources/                           ← one directory per lesson
│   │   └── <slug>/README.md, transcript.md, assets
│   └── concepts/                          ← cross-cutting concept graph (Phase 5.1)
└── resources/
    ├── link-appendix.md                   ← every external link in the course, by module/lesson
    └── core-resources-to-localize.md      ← which of those to download locally, and how
```

## 5. Status

| Phase | Status | Notes |
|---|---|---|
| **P0** Genesis (Browser) | ✅ Complete 2026-09-09 | [[_system/course-structure-report]] — refuted 3 research hypotheses; caught an outline truncation that would have lost 84 lessons |
| **P1** Manifest (Browser) | ✅ Complete 2026-09-09 | 470 lessons / 14 modules, asserted totals match the arrays |
| **P2** Scaffold + config | ✅ Complete 2026-09-09 | Framework skeleton adopted; `course.config.json` written from measured data |
| **P3** Pilot | ⏳ Next — **GATE** | One captioned + one uncaptioned lesson, end to end, then operator sign-off |
| **P4** Media | Pending | Video kept at ≤720p; audio extracted locally with ffmpeg (media fetched once) |
| **P5** Assets | Pending | 15 attachments via durable `/courses/downloads/` routes |
| **P6** Transcripts | Pending | 397 from Wistia captions, 73 via local STT (~21 h audio) |
| **P7** Synthesis | Pending | 470 syntheses — the phase whose cost dominates this build |
| **P8–P10** Concepts / index / resources | Pending | Concept graph, TOC, 437-link appendix + localization index |
| **P11** Validate | Pending — **GATE** | `11_validate.py` must exit zero |

Known environment facts for this machine (verified 2026-09-09): Apple M1 Max / 32 GB RAM; `python3.13` is the only Homebrew interpreter with a working `pyexpat`; `ffmpeg` present; `yt-dlp` to be installed into the venv.

The Wistia caption endpoint was verified reachable from this machine with no auth and no cookies, which is what makes the 397-lesson caption path viable.

---

## 6. Running the install pipeline

This corpus is a **scaffold** until the pipeline runs against it. Phases 0 and 1 run in a browser session logged into Client Ascension. Everything after that runs locally.

In a Claude Code session opened at this corpus root, say:

> "Install the course — follow `_system/skills/install-course/SKILL.md`."

The agent reads `CLAUDE.md` on entry, then the runbook, and proceeds: verify prerequisites → collect the session cookie → **pilot one lesson and stop for sign-off** → full run → concept graph, master index, resource appendix → validate.

### Why a SKILL.md instead of running the scripts by hand

The skill encodes the order of operations and the known failure modes, it enforces the pilot-before-scale gate that is load-bearing on quality, and it is a contract that works the same for any agent that reads it — or for future-you six months from now.

---

_Scaffolded 2026-09-09. Phases 0–1 pending._
