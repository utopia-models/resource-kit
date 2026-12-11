# Max's zip (Daniel Fazio / Client Ascension): research digest (knowledge#19902, ask 4155)

Ask 4155, Tyler 2026-11-25: "We can use the zip file that Max gave us exactly, run research on this."

**Decision (one line):** "the zip" is the Client Ascension "AI Assisted Agency" material Max sent on 2026-09-24 (Drive file "AI Assisted Agency - Client Ascension.zip", 404 for tyler@, see `wi/work/reference/max-forbang-cold-email-brief.md` section 0.3); Tyler's own card calls it "the Daniel Fazio zip file" (#18994). Because the Drive zip is unreadable, the research runs on the course mirror captured from the same material through the stored course login, in this folder. No new capture was possible in this run.

## Current state (UTO-13258, ask 6084, 2026-12-11): the whole course is held and digested

The coverage figures further down are from the 2026-11-25 run on the older mirror and are superseded. The full course,
the same *AI Assisted Agency* material as the zip, now sits in `sources/fazio/`: **14 modules, 470 lessons, 129.1 hours,
470/470 with a transcript and a synthesis** (measured by `build_course_map.py`). Read in this order:

1. [COURSE-DIGEST.md](COURSE-DIGEST.md): what the whole course teaches, module by module, every point cited to its lesson.
2. [COURSE-MAP.md](COURSE-MAP.md): every lesson on one page with its one-line summary.
3. `sources/fazio/notes/course/<module>/<lesson>/README.md` (synthesis) and `transcript.md` (every word).

## What the research already is (read these, do not redo)
| artifact | what it answers |
|---|---|
| `INDEX.md` | lesson map: module, lesson, source URL, text path |
| `scorecard.md` | 45 criteria Fazio teaches vs our founder offer, each with verbatim quote, path, PASS/FAIL/UNKNOWN and the fix |
| `FAZIO-PRINCIPLES.md` | 14 short copy + client-relations rules, each cited to a source |
| `cards.md` | decisions to put to Tyler, one per scorecard cluster |
| `TRANSCRIPTION-STATUS.md` | what is video-only and not yet transcribed |

## Measured coverage (read from the files this run)
- Lesson/text files under `text/`: 401 markdown files across 34 modules, plus 13 attachments, 14 Gamma docs, 30 linked Google docs.
- Videos listed for transcription: 317 (`videos-to-transcribe.txt`, 318 lines); transcribed: 7 (the Upwork Proposal Mastery set, 6,796 words). Priority slice not yet transcribed: 42 videos (`videos-priority-offer-core.tsv`).
- Gamma docs behind Cloudflare, never captured: 39 lines in `gamma-pending.txt`.

## Findings that matter for the sprint (all from scorecard.md, verbatim sources there)
1. The teaching is Dream 100: build the thing first, give it, hook in a call. It fits our video-proposal sends; the video-only lessons (Claims and Guarantees, Authority/Evidence, VSL structure) are where the unread teaching is.
2. FAIL rows to fix in our offer: outcome headline (15), proof block near the offer (13, 14), qualify-out-loud line (12), plain-text email with no image (32), real scarcity statement (38).
3. The two Fazio-school authors disagree on volume (10 hyper-personalized vs 30,000 generic); the scorecard records the resolution.
4. Example docs in the zip are AI-written with invented stats; they are used for structure only.

## Gaps this run did not close (named, not hidden)
- Transcribing the 42-video priority slice: blocked by load on our server (measured in TRANSCRIPTION-STATUS.md); needs an idle or GPU host.
- Gamma docs and Drive PDFs behind Cloudflare/403.
- The Drive zip itself: Max must re-share to Tyler's company inbox; until then the mirror is the stand-in.
