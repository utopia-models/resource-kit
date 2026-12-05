---
name: install-course
description: Run the local half of the course-to-wiki pipeline (P2 through P11) — verify the manifest, finish course.config.json, probe for a working Python and build the venv, size the job from the manifest before capturing anything, download media, fetch attached assets, produce transcripts captions-first, write each lesson's synthesis directly as the agent, derive the concept graph, rebuild the index, build the resource pages, and pass the validation gate. Use when the user wants to "install", "populate", "build", "run", "download", "transcribe", "synthesize", or "regenerate" this course, or any subset of those phases. Resumable end-to-end; safe to re-invoke after a partial or failed run.
---

# Install this course — local runbook (P2 → P11)

You are an agent (Claude Code, or any agent with a filesystem and a shell) entering at the **corpus
root**. `ls` from your cwd should show `README.md`, `CLAUDE.md`, `course.config.json`, `_system/`,
`_sources/`, `notes/`, and `resources/`. If it does not, you are in the wrong directory — `cd` to the
corpus root before running anything here.

This runbook names no course, publisher, instructor, or platform, by design. **Course identity is a
value, never structure**: every course-specific fact lives in `course.config.json` at the corpus root
and is read from there by every script. Where this document needs an example lesson slug it writes
`"01 - <first lesson title>"`; substitute the real first slug from the manifest — including its padding
width, which is `001 - ` on a course of more than 99 lessons (§2.1).

The full pipeline is thirteen phases. **Two happen in a browser and are already done before you are
invoked**; one is the operator's, perpetually. You own the middle.

| Phase | Name | Actor | Output | Script |
|---|---|---|---|---|
| P0 | Genesis | Browser | `_system/course-structure-report.md` + `_system/PHASE-1-BROWSER-PROMPT.md` | — |
| P1 | Manifest | Browser | `_system/manifest.json` | — |
| **P2** | **Scaffold** | **you** | corpus tree + a filled-in `course.config.json` | `new-course.sh` |
| **P3** | **Pilot** | **you + operator** | one lesson end-to-end — **GATE** | — |
| **P4** | **Media** | **you** | `_sources/<slug>/video.mp4` + `audio.m4a` | `04_download_media.py` |
| **P5** | **Assets** | **you** | `notes/<notes_dir>/…/<slug>/<files>` | `05_download_assets.py` |
| **P6** | **Transcripts** | **you** | `notes/<notes_dir>/…/<slug>/transcript.md` | `06_transcribe.py` |
| **P7** | **Synthesis** | **you, directly** | `notes/<notes_dir>/…/<slug>/README.md` | `07_synthesize.py` (fallback only) |
| **P8** | **Concepts** | **you** | `notes/concepts/*.md` | `08_extract_concepts.py` |
| **P9** | **Index** | **you** | root `README.md` TOC | `09_build_index.py` |
| **P10** | **Resources** | **you** | `resources/link-appendix.md` + `core-resources-to-localize.md` | `10_build_resources.py` |
| **P11** | **Validate** | **you** | conformance report — **GATE** | `11_validate.py` |
| P12 | Use | Operator | Obsidian, `zipwiki` | — |

The script filename number equals the phase number. There are no sub-phases and no decimals.

---

## 0 — Mental model

The corpus is OCP-conformant. **Every piece of state lives in the filesystem.** There is no database,
no cache, no manifest of what has been done. "What is finished?" is answered by a directory walk,
which is exactly what makes every phase cheaply resumable.

The pipeline has two kinds of work, and knowing which is which prevents most of the ways this goes
wrong:

**Scripted work** — deterministic, runs via Python, lives in `_system/scripts/`: media download (P4),
asset download (P5), transcription (P6), concept extraction (P8), index build (P9), resource pages
(P10), validation (P11). Each is idempotent, skip-if-exists by default, `--force` to overwrite, and
prints a one-line stats summary when it finishes. Read the module docstring at the top of any script
before running it; each one documents its own design decisions.

**Agentic work** — judgment and writing, done by **you, directly**: synthesis (P7). You read each
`transcript.md` and write the corresponding `README.md` following `_system/synthesis-template.md`.

> **Do not run `07_synthesize.py` in an interactive session.** You are the model. Calling an LLM API
> from inside an agent session to produce writing the agent could just produce is redundant — an extra
> dependency, an extra credential, an extra failure mode, and a worse result because the API call sees
> less context than you do. `07_synthesize.py` exists for the case where **no agent is in the room at
> all**: a cron job, CI, a batch re-synthesis kicked off from a shell script. The general rule it
> encodes is *use what the runtime provides.*

**The load-bearing discipline in this runbook: pilot before you scale.** P3 is a real gate. Do not run
any phase across the whole course before running it on ONE lesson and showing the operator the result.
Transcription is the wall-time bottleneck (potentially many hours); synthesis is the quality risk (one
bad framing produces N mediocre notes, and N is the whole course). Both are validated on lesson 01
first, at a cost of about thirty minutes.

**And N can be large.** Assume nothing about the size of the course: a real one has measured **470
lessons, ~95 hours of runtime, and tens of gigabytes of video**, so any plan that quietly imagines
dozens of lessons is wrong by an order of magnitude. Two phases scale with lesson count and nothing
else does — P6's speech-to-text pass over whatever the host does not caption, and P7's synthesis — and
between them they account for essentially all of the build's wall time and all of its money. §1.3
computes those numbers from the manifest **before any capture starts**, so scale is a decision the
operator makes rather than a surprise they absorb at lesson 200.

---

## 1 — Orient, then check prerequisites

Before touching anything, establish where this corpus actually is and tell the operator. Run from the
corpus root:

```bash
# --- inputs from the browser phases -----------------------------------------
test -f _system/manifest.json   && echo "✓ manifest present"      || echo "✗ manifest MISSING (P1 not done)"
test -f course.config.json      && echo "✓ config present"        || echo "✗ config MISSING (P2 not done)"
test -f _system/synthesis-template.md && echo "✓ synthesis template chosen" || echo "✗ no synthesis template (see §2)"

# --- local environment -------------------------------------------------------
test -d .venv && echo "✓ venv present" || echo "✗ venv missing (see §1.2)"
for t in yt-dlp ffmpeg ffprobe; do command -v "$t" >/dev/null && echo "✓ $t" || echo "✗ $t missing"; done

# --- how much is already built ----------------------------------------------
python _system/scripts/status.py
```

> **Never re-derive that by hand, and never cache its output.** `status.py` walks the filesystem
> every time it runs, which is the only thing that stays true. This orientation block used to be a
> Python heredoc printed here, and it hardcoded the lesson-notes path: when the layout became a
> config value, both of its `.exists()` checks missed, so it reported zero lessons outstanding on a
> corpus that had none built. A wrong "0" is indistinguishable from finished.

Report those numbers to the operator in one short paragraph, then act on whichever gap is first. Once
the manifest is present, **size the job (§1.3) before any capture phase runs.**

### 1.1 — If the manifest is missing, stop

`_system/manifest.json` is produced by **P1, in a browser logged into the course**. You cannot produce
it locally: the lesson pages are behind an authentication wall, and on a protected platform a scripted
request gets served a bot challenge rather than the page (see §9). Tell the operator:

> "I need `_system/manifest.json` before I can do anything local. Open
> `_system/PHASE-1-BROWSER-PROMPT.md`, paste it into a browser agent in a session logged into the
> course, and save the returned JSON to `_system/manifest.json`. If that prompt is still a
> placeholder, run P0 first using `_system/PHASE-0-BROWSER-PROMPT.md`."

Then stop. Do not proceed, do not improvise a manifest, and do not try to scrape the course yourself.

### 1.2 — If the venv is missing, build it — by probing, not pinning

**Probe for an interpreter that actually works. Do not hardcode a version.**

```bash
PY=""
for v in 3.13 3.12 3.11; do
  bin=$(command -v "python$v" 2>/dev/null) || continue
  if "$bin" -c "from xml.parsers import expat" 2>/dev/null; then
    echo "✓ python$v at $bin works"; PY="$bin"; break
  else
    echo "✗ python$v has a broken pyexpat (libexpat symbol mismatch)"
  fi
done
[ -z "$PY" ] && { echo "No working interpreter found. Try: brew install python@3.13"; exit 1; }

"$PY" -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -U yt-dlp faster-whisper jsonschema pyyaml
# jsonschema and pyyaml are REQUIRED, not optional. Phase 11 exits 2 without them, by
# design: when they were probed-and-skipped, the gate could not tell whether a frontmatter
# block parsed and never once validated the manifest against its own schema — and reported
# two green lines either way, for the lifetime of two corpora.
python --version
```

**Why a probe and not a pinned version.** A package manager sometimes ships a Python built against a
newer `libexpat` than the OS provides, and then *every* `pip` invocation dies with
`Symbol not found: _XML_SetAllocTrackerActivationThreshold`. **Which versions are broken drifts** —
across two real builds on this machine the working interpreter stayed 3.13 while the broken set
changed underneath it. A pinned version is a hardcoded assumption about someone else's packaging, and
hardcoded assumptions are how runbooks decay. Probe instead; the loop costs a second.

`faster-whisper` is imported lazily by P6, so if the host ships captions for every lesson you never
need it. Install it anyway — it is cheap, and the fallback path must exist before a run starts, not
after it fails at lesson 40.

**`yt-dlp`, `ffmpeg`, and `ffprobe` must be on PATH** (`brew install ffmpeg`). P4 checks for all three
before touching the network and exits non-zero if any is missing: `ffmpeg` is needed even in
audio-only mode because `yt-dlp` itself uses it to mux separate streams.

**The `anthropic` SDK is deliberately NOT installed.** You do synthesis directly. Install it only if
the operator explicitly asks for an unattended batch run through `07_synthesize.py` (§5.3).

### 1.3 — Pre-flight: size the job from the manifest, before capturing anything

Every number that decides how this build is run is already in the manifest. Compute them once, up
front, and **show the operator** — a build that begins with "this is 470 lessons, 95 hours, ~25 GB,
and 94 lessons needing speech-to-text" is a different build from one that begins with "it's about
forty lessons", and the difference is invisible until it is expensive.

```bash
python3 - <<'PY'
import json, pathlib, statistics
cfg = json.loads(pathlib.Path("course.config.json").read_text()) if pathlib.Path("course.config.json").exists() else {}
L   = json.loads(pathlib.Path("_system/manifest.json").read_text()).get("lessons") or []
cap   = int((cfg.get("media") or {}).get("max_height") or 720)
width = int((cfg.get("corpus") or {}).get("slug_prefix_width") or 2)

def video(e):    return e.get("video") or {}
def captioned(e): return ((video(e).get("captions") or {}).get("available")) is True
hours = lambda xs: sum((e.get("duration_seconds") or 0) for e in xs) / 3600
media = [e for e in L if e.get("content_type") in (None, "video", "mixed")]
stt   = [e for e in media if not captioned(e)]

# Per-lesson bytes: the largest rendition at or below the cap. Where a lesson has none, Phase 4's
# selector deliberately falls back to the SMALLEST rendition it has, so forecast that — never the
# largest, which on some hosts is an untranscoded master (§4.1).
total = unsized = 0
for e in L:
    r = [x for x in (video(e).get("renditions") or []) if x.get("size_bytes")]
    under = [int(x["size_bytes"]) for x in r if x.get("height") is None or int(x["height"]) <= cap]
    if under:  total += max(under)
    elif r:    total += min(int(x["size_bytes"]) for x in r)
    else:      unsized += 1

med = statistics.median([e.get("duration_seconds") or 0 for e in L]) / 60 if L else 0
print(f"lessons        : {len(L)}  ({len(media)} with media, {len(L) - len(media)} text-only)")
print(f"slug width     : {width}" + ("  OK" if len(L) < 10 ** width else f"  TOO NARROW for {len(L)} lessons — see §2.1"))
print(f"runtime        : {hours(L):.1f} h total, median lesson {med:.0f} min")
print(f"host captions  : {len(media) - len(stt)}/{len(media)} -> {len(stt)} lesson(s) need speech-to-text")
print(f"STT wall time  : ~{hours(stt) * 1.7:.1f}-{hours(stt) * 2.5:.1f} h on CPU "
      f"({hours(stt):.1f} h of audio at ~0.4-0.6x realtime)")
print(f"disk forecast  : ~{total * 1.10 / 2 ** 30:.1f} GB at <= {cap}px"
      + (f"   [{unsized} lesson(s) carry no rendition sizes and are NOT in this figure]" if unsized else ""))
print(f"assets / links : {sum(len(e.get('assets') or []) for e in L)} attachments, "
      f"{sum(len(e.get('external_links') or []) for e in L)} external links")
PY
df -h . | tail -1        # free space on this volume, for comparison with the forecast
```

Read the output against four questions.

**1. Is the lesson count believable?** This is the one number nothing downstream can check for you, and
a wrong one is the worst failure class in the pipeline because the corpus still builds, still
validates, and is simply incomplete. On a real course the outline was a paginated card grid whose
sub-sections each truncated at ten items behind a "show more" link into a nested sub-category with its
*own* pagination; harvesting the visible lesson links returned **386 of 470 lessons — 18% silently
missing, and the result looked entirely successful.** So never trust an enumeration on its own merits.
Compare the manifest against a total the **platform itself asserted independently of the crawl** — a
progress counter, a stated lesson total, summed per-module counts — which P0 was asked to record:

```bash
python3 -c "import json;print('manifest lessons:', len(json.load(open('_system/manifest.json'))['lessons']))"
grep -n -iE "[0-9]{2,} lessons?|lessons? (count|total)|[0-9]{2,} of [0-9]{2,}" \
     _system/course-structure-report.md | head
```

If the two disagree, **stop** and send it back to P1 (§9 carries the row for this). If the P0 report names no
independent count anywhere, say exactly that to the operator — the total is *unverified* — and the
cheap cross-check is a second, structurally different enumeration route (walking every lesson's
next-link chain), not a re-run of the same harvest, which would only reproduce the same blind spot.

**2. Does the disk forecast fit?** Compare it with the `df` line. If it does not fit comfortably, the
lever is `media.max_height` (§4.1) or `media.keep_video`, and it is free to pull before P4 and
expensive afterwards. A large `carry no rendition sizes` count means P1 could not read sizes on this
platform — the forecast is then partly blind, which is a P0/P1 finding to report rather than a number
to trust.

**3. Is the caption split what P0 predicted?** Partial coverage is the normal answer, not an edge case
(§4.3). The `need speech-to-text` count, not the lesson count, is what sets P6's wall time.

**4. Does the slug width survive the lesson count?** More than 99 lessons needs width 3 — §2.1, and it
must be settled before anything on disk is named.

---

## 2 — Finish P2: fill in `course.config.json`

`new-course.sh` seeded the config with the three values it had (title, publisher, source URL) and
honestly left the rest null. **Those nulls are the work of P2, and several of them block P3.** Anything
still null is either genuinely absent or an unanswered question — never invent a value to make the
file look complete.

List what is still empty:

```bash
python3 - <<'PY'
import json
d = json.load(open("course.config.json"))
def walk(node, path=""):
    for k, v in node.items():
        if k.startswith("$comment"): continue
        p = f"{path}.{k}" if path else k
        if isinstance(v, dict) and v: walk(v, p)           # recurse into populated objects
        elif v is None or v == [] or v == {}: print(f"  EMPTY  {p}")
walk(d)
PY
```

Fill them from two sources: `_system/course-structure-report.md` (the P0 findings) and
`_system/manifest.json` (the P1 extraction). The config file's own inline `$comment` keys document
every field; read them rather than guessing.

### 2.1 — What must be filled before P3

| Key | Why it must be right before the pilot |
|---|---|
| `course.title`, `course.source_url`, `course.platform` | P11's `config` check requires all three. They appear in generated frontmatter and in the root index. |
| `corpus.tenant` | Stamped on every generated note; P11 asserts every note's `tenant:` matches this value. |
| `corpus.base_tags` | Prepended to the tags of **every** generated note. Changing it later means regenerating everything, so get it right before you generate anything. |
| `corpus.slug_prefix_width` | Width of the zero-padded lesson ordinal in a slug. `2` gives `01 - Title`; **a course with more than 99 lessons must use `3`** (`001 - Title`) or the slugs sort wrongly in every file browser, in Obsidian's sidebar, and in the generated TOC (`100` lands between `10` and `11`). Real courses have exceeded 400 lessons. The slug is both a directory name and a wikilink target, so changing this after P3 means renaming every directory and rewriting every wikilink that points at one. |
| `synthesis.variant` + a copied `_system/synthesis-template.md` | **The highest-leverage decision in the build** — see §2.2. |
| `auth.cookie_env_var`, `auth.referer`, `auth.user_agent` | P5 (and host-caption fetches in P6) need a live session. P5 exits 2 with "No cookie source" without one. Copy the User-Agent verbatim from the logged-in browser's own request. |
| `structure.is_modular`, `structure.module_order` | P9 orders the table of contents from `module_order`. Empty is legitimate for a flat course (`lesson_number` ordering is used instead) — but it must be empty *because the course is flat*, not because nobody filled it in. |
| `media.keep_video`, `media.max_height` | Drive P4's disk forecast. Decide before downloading tens of gigabytes, not after. |
| `transcription.prefer_host_captions`, `transcription.stt_model` | Drive P6's wall time, which is the longest number in the build. |

These can stay null without blocking anything: `course.instructor`, `course.acquired_at`,
`course.access_basis`, `course.copyright_notice`, `auth.cookie_jar_path`,
`structure.module_tag_map`, `concepts.registry`, `concepts.stopwords`. Fill them if you know them.

Settle the slug width mechanically rather than by eye — the config value and the widths actually used
by the manifest's slugs must agree, because the manifest's slug is what becomes the directory name:

```bash
python3 - <<'PY'
import json, pathlib, re
L = json.loads(pathlib.Path("_system/manifest.json").read_text())["lessons"]
cfg = json.loads(pathlib.Path("course.config.json").read_text())
need = 3 if len(L) > 99 else 2
have = int((cfg.get("corpus") or {}).get("slug_prefix_width") or 2)
seen = sorted({len(m.group(1)) for e in L if (m := re.match(r"^(\d+) - ", e["slug"]))})
print(f"{len(L)} lessons -> width must be {need}; config says {have}; manifest slugs use {seen}")
print("MISMATCH — fix both before P3." if (need != have or seen != [need]) else "consistent.")
PY
```

If they disagree, re-pad the manifest and the config together — **only before P3, while nothing on
disk is named yet.** Re-padding is the cheap fix; re-running P1 in a browser for several hundred
lessons is not:

```bash
python3 - <<'PY'
import json, pathlib, re
mp, cp = pathlib.Path("_system/manifest.json"), pathlib.Path("course.config.json")
m = json.loads(mp.read_text()); L = m["lessons"]
w = 3 if len(L) > 99 else 2
for e in L:
    if (mm := re.match(r"^(\d+) - (.*)$", e["slug"])):
        e["slug"] = f"{int(mm.group(1)):0{w}d} - {mm.group(2)}"
mp.write_text(json.dumps(m, indent=2) + "\n")
cfg = json.loads(cp.read_text()); cfg.setdefault("corpus", {})["slug_prefix_width"] = w
cp.write_text(json.dumps(cfg, indent=2) + "\n")
print(f"re-padded {len(L)} slug(s) to width {w}: {L[0]['slug']} ... {L[-1]['slug']}")
PY
```

If directories already exist under that old width, stop and tell the operator: renaming them plus
rewriting every wikilink is a migration, not a config edit, and it is their call whether to do it or
rebuild.

### 2.2 — Choose the synthesis template variant (do this before the pilot)

**One template governs every lesson in the course.** It decides what a synthesis *is* — which sections
exist, in what order, what gets quoted, what gets compressed, what vocabulary is preserved. It is the
single decision with the widest blast radius in the entire build, and it is almost free to change
before the pilot, expensive to change at lesson 30, and ruinous at lesson 300 — which, on a course of
several hundred lessons, is a realistic place to be standing when you notice.

```bash
ls _system/synthesis-template-variants/          # see what ships; read the one you're considering
VARIANT="<variant-name>"                          # choose based on what kind of course this is
cp "_system/synthesis-template-variants/$VARIANT.md" _system/synthesis-template.md
python3 - "$VARIANT" <<'PY'
import json, pathlib, sys
p = pathlib.Path("course.config.json")
d = json.loads(p.read_text())
d.setdefault("synthesis", {})["variant"] = sys.argv[1]
p.write_text(json.dumps(d, indent=2) + "\n")
PY
```

Then **read `_system/synthesis-template.md` end to end** and adjust it for this course — particularly
its section list and its instructions about preserving the instructor's own coined terms. A synthesis
that paraphrases a course into generic prose has destroyed the thing worth keeping. Ask the operator to
confirm the variant choice; it is a taste decision, and they have the taste.

### 2.3 — The one secret

The pipeline needs at most **one** secret: a session cookie, for P5 asset downloads and for
host-caption fetches in P6. **The environment variable's name is a config value**, not a fixed string —
read it rather than assuming:

```bash
COOKIE_VAR=$(python3 -c "import json;print(json.load(open('course.config.json'))['auth']['cookie_env_var'])")
echo "Ask the operator to export \$$COOKIE_VAR with the full Cookie: header from a logged-in tab."
# e.g.:  export COURSE_COOKIE='sessionid=...; other=...'
```

`_system/auth-recipes.md` is the per-platform cookbook for obtaining it. A `cookies.txt` jar works
instead — set `auth.cookie_jar_path`, or pass `--cookie-jar` for a one-off run.

**Never ask for `ANTHROPIC_API_KEY`.** You are the model; see §0.

If the operator wants the bare-minimum corpus (transcripts + syntheses, no attached files), the cookie
is optional. Skip P5 and tell them plainly how many lessons have assets that will be missing:

```bash
python3 -c "
import json
L=json.load(open('_system/manifest.json')).get('lessons',[])
n=sum(1 for e in L if e.get('assets'))
print(f'{n} of {len(L)} lessons have attached assets that P5 would download')"
```

---

## 3 — P3: the pilot — **GATE, mandatory**

Run every local phase on **one lesson**, end to end, and get explicit sign-off before scaling. Catching
a framing problem at lesson 1 is N times cheaper than catching it at lesson N.

```bash
source .venv/bin/activate
SLUG=$(python3 -c "
import json
L=json.load(open('_system/manifest.json'))['lessons']
print(sorted(L, key=lambda e: e['lesson_number'])[0]['slug'])")
echo "Pilot lesson: $SLUG"
```

**If the course has more than one content type, pilot one of each.** A `text` lesson, a `mixed` lesson,
and an asset-bearing lesson exercise genuinely different code paths than a plain `video` lesson. And
where caption coverage is partial — the common case (§4.3) — **pilot one captioned lesson and one
uncaptioned one**, because they take different paths through P6 and produce transcripts of visibly
different quality; judging only the captioned one approves a path the other four-fifths of the course may
not take. Check what shapes exist:

```bash
python3 -c "
import json, collections
L=json.load(open('_system/manifest.json'))['lessons']
print(collections.Counter(e['content_type'] for e in L))"
```

### 3.1 — Scripted phases, one lesson

Run scripts from the corpus root. `_common.py` resolves the corpus root from its own location, so the
paths are correct from anywhere, and running from the root keeps the relative paths in the log readable.

```bash
python _system/scripts/04_download_media.py --only "$SLUG"
python _system/scripts/05_download_assets.py --only "$SLUG"     # skip if no cookie / no assets
python _system/scripts/06_transcribe.py      --only "$SLUG" --model base
```

`--model base` is deliberate for the pilot: it finishes in minutes instead of an hour and is plenty to
judge whether the transcript is usable. The full run decides its own model in §4.3. If the host ships
captions, P6 will use them and the `--model` flag is simply unused — you will see `from_captions=1` in
the stats line.

**Do not run P8, P9, or P10 in the pilot.** All three are corpus-wide aggregates. P8 with `--only`
would shrink `notes/concepts/` to one lesson's concepts (it warns loudly); P10 ignores `--only`
entirely rather than write a page that claims to describe the course while describing one lesson.

### 3.2 — Synthesize the pilot lesson yourself

No script, no API. Do this:

1. **Read `_system/synthesis-template.md`.** It is the single source of truth for the synthesis shape —
   its section list, its order, and its "Frontmatter contract" section. Follow it exactly.
2. **Read the transcript** at `notes/<notes_dir>/…/<slug>/transcript.md`.
3. **Read the lesson's manifest entry and its neighbors.** Import from `_common.py`; do not
   reimplement the ordering rule:

```bash
python3 - "$SLUG" <<'PY'
import json, sys
from pathlib import Path
sys.path.insert(0, "_system/scripts")
from _common import load_manifest, lesson_neighbors
m = load_manifest(Path("_system/manifest.json"))
slug = sys.argv[1]
entry = next(e for e in m["lessons"] if e["slug"] == slug)
prev, nxt = lesson_neighbors(m, slug)
print(json.dumps({"prev": prev, "next": nxt, "entry": entry}, indent=2))
PY
```

   Frontmatter values come from that entry: `lesson_number`, `module_number`, `module_title`, `title`,
   `duration`, `duration_seconds`, `source_url`, `video.host`, `video.media_id`, `epigraph`, `assets`,
   `external_links`. Tags are `corpus.base_tags` from the config plus this lesson's module tag.
   `prev`/`next` become the navigation wikilinks.
4. **Use the word budget you were given** — a band from `synthesis.word_budget_bands`, scaled to this lesson's source length; the dispatch brief carries the two numbers so you never compute them — and stay
   inside it. A synthesis that runs long stops being a synthesis.
5. **Write `notes/<notes_dir>/…/<slug>/README.md`.** Frontmatter per the template's contract; body per the
   template's section order; `[[wikilinks]]` for prev, next, any thematic siblings you can already
   identify, and each attached asset.

Preserve this course's own vocabulary. If the instructor coined a term, use the term — do not replace
it with a generic synonym. The value of a synthesis is that it compresses *this* course's framing;
flattening it into interchangeable summary prose is the main way this phase fails.

### 3.3 — Validate the pilot, then ask for sign-off

```bash
python _system/scripts/11_validate.py --only "$SLUG"; echo "validate exit=$?"
cat "$(python _system/scripts/status.py --path "$SLUG")/README.md"
head -40 "$(python _system/scripts/status.py --path "$SLUG")/transcript.md"
```

Then ask the operator, explicitly, and wait:

1. **Does the synthesis preserve the course's own framing and vocabulary, or has it been flattened into
   generic prose?** If flat, the fix is in `_system/synthesis-template.md`, not in this one file —
   tighten the template and redo the pilot (§8).
2. **Is the transcript clean enough?** If it came from host captions, this is settled. If it came from
   STT at `--model base`, decide whether the full run invests the wall time in a larger model — larger
   models are markedly better at proper nouns, book titles, and names, which are exactly the tokens a
   synthesis quotes. On a partially-captioned course the decision applies only to the uncaptioned
   remainder, and §4.3 prints how many lessons and hours that is, so the question has a real denominator
   rather than a worst-case one.
3. **Is the section structure right for this course?** Any section that is going to be empty or useless
   for most lessons should be removed from the template now, while it costs one edit.

**Do not proceed to §4 until the operator explicitly approves.** "No objections" is not approval.

---

## 4 — P4–P6: capture, at scale

Every phase here is skip-if-exists. A run that dies resumes by re-running the same command; nothing is
lost and nothing is redone. Run them in order — P6 consumes what P4 produced.

**Before starting, the operator should already have seen §1.3's numbers** and made the two decisions
those numbers drive: the quality cap (§4.1) and how much speech-to-text they are buying (§4.3). This is
the last cheap moment to change either. If they have not seen them, go back and show them.

### 4.1 — P4: media

```bash
python _system/scripts/04_download_media.py
```

P4 **forecasts disk before downloading anything**, using the byte sizes in the manifest's rendition
ladder, and warns loudly (without aborting) when the forecast exceeds 80% of free space. It does not
abort because the phase is resumable — a full disk is safe to resume after freeing space, so refusing
to start would cost more than it saves. **Read the forecast line before committing to a full run**;
`--dry-run` prints it and fetches nothing:

```bash
python _system/scripts/04_download_media.py --dry-run 2>&1 | grep -iE "disk forecast|DISK GUARD"
```

If it is larger than the operator expected, **lowering `media.max_height` is the lever** — and set it
*before* the run, not during it. `media.keep_video=false` is the bigger hammer, an order of magnitude
smaller on disk, at the cost of the watchable archive.

**`media.max_height` is a ceiling, never a target.** It bounds disk; it does not express a preferred
quality, and P4 does not try to land near it. Selection is by **pixel height, never by a label**,
because rendition ladders on a real course are heterogeneous — one measured course exposed max heights
of 600, 618, 620, 650, 690, 704, 720, 826, 974, 1080, 1342, 2112, and 2160, since screen recordings
come out at whatever window size the presenter happened to have open. A `"720p"` label on one lesson
and the same label on another are not comparable quantities, so nothing in this pipeline reads labels.

Two consequences are built into the format selector and worth understanding before you read its
output:

- **Some hosts expose an untranscoded master rendition an order of magnitude larger than any normal
  one.** Measured on a real course: **3.58 GB for a single lesson**, against 197 MB for that same
  lesson's 720-tier. Across a few hundred lessons that is the difference between tens of gigabytes and
  a terabyte. **Never fetch the master.** If you ever find yourself reaching for a "best available"
  selector, this is what it grabs.
- **Where a lesson has no rendition at or below the cap, P4 deliberately falls back to the *smallest*
  available rather than the largest.** A cap is never silently exceeded upward. The asymmetry is
  deliberate: the operator set a ceiling to bound disk, and honoring that intent on the handful of
  oversized lessons matters more than squeezing quality out of them. The forecast in §1.3 models the
  same rule, so the forecast and the run agree.

**The media is fetched exactly once.** `yt-dlp` downloads the video; the audio track is then produced
from that local file with an `ffmpeg` stream copy. There is no second network request for audio, ever.
The video is kept because the operator may want to rewatch the course; the audio exists because P6
needs it. Both outputs are tracked independently, so a run killed between the download and the
extraction resumes by extracting from the video already on disk.

Stats line: `downloaded= audio_extracted= skipped= failed= no_media= locked=`. A non-zero `failed` is
the only thing that makes the script exit non-zero; `locked` and `no_media` are normal and expected.

### 4.2 — P5: assets

```bash
export "$COOKIE_VAR"='...'        # the variable named by auth.cookie_env_var
python _system/scripts/05_download_assets.py
```

The manifest carries asset **metadata** — `title`, `filename_hint`, `size_hint` — plus a `url` that is
either a **measured-durable** link or `null`. P5 runs a different code path for each, and it is worth
knowing which path each asset is taking:

- **`url` present** → fetch it directly; no page re-visit. The fast path, and it exists only because
  P0 *measured* that URL still resolving after a wait.
- **`url: null`** → re-visit the lesson page at download time with a live cookie, harvest fresh
  download links from the freshly-rendered HTML, and match them back to manifest entries by title-word
  overlap. This is the default and is always safe.

**Durability is measured, not assumed, and it is a spectrum rather than a yes/no.** A stable
application route that redirects to the file, a long-lived presigned URL, a short-lived signed URL, and
a one-shot per-click URL have all been observed on real platforms. `null` is the safe default, not a
universal truth.

**Do not believe a platform's own documentation about expiry.** On a real build the vendor's published
security documentation stated that download URLs are minted per click and expire in about a minute.
Measurement found the opposite: a stable, unsigned application route that 302-redirects to a presigned
URL valid for **seven days**. The documentation was wrong, or described a different code path — and a
pipeline that took it at face value would have thrown away the fast path for the whole course. The
inverse error (storing a URL that dies mid-run) is worse, which is why `null` is the default. Either
way the answer comes from a measurement, never from a doc.

**A stored URL may be site-relative.** Platforms commonly expose a download as an application route
rather than an absolute URL, and the manifest may legitimately carry it exactly as the page wrote it.
It must be resolved against the course origin before it is requested. P5 hands a stored URL straight to
its HTTP client, so the resolution belongs in the manifest — which is also the only place it stays fixed
across re-runs. Check and resolve before the run; it is idempotent, because a second pass finds nothing
relative left to do:

```bash
python3 - <<'PY'
import json, pathlib
from urllib.parse import urlsplit, urljoin
mp  = pathlib.Path("_system/manifest.json"); m = json.loads(mp.read_text())
cfg = json.loads(pathlib.Path("course.config.json").read_text())
o = urlsplit((cfg.get("course") or {}).get("source_url") or m.get("source_url") or "")
origin = f"{o.scheme}://{o.netloc}"
stored = [(e["slug"], a) for e in m["lessons"] for a in (e.get("assets") or []) if a.get("url")]
rel    = [(s, a) for s, a in stored if not urlsplit(a["url"]).netloc]
print(f"{len(stored)} stored asset URL(s); {len(rel)} site-relative -> resolve against {origin}")
for s, a in rel:
    a["url"] = urljoin(origin + "/", a["url"])
    print(f"  {s}: {a['url']}")
if rel:
    mp.write_text(json.dumps(m, indent=2) + "\n")
    print(f"resolved {len(rel)} URL(s) in the manifest.")
PY
```

If the origin printed there is not this course's origin, fix `course.source_url` first (§2) — resolving
against the wrong origin produces absolute URLs that 404 confidently.

Stats line includes `challenged=` separately from `failed=`. A challenged asset is not a bug in the
script — see §9.

### 4.3 — P6: transcripts — **captions before speech-to-text, always**

This is the biggest wall-time lever in the whole build, and **partial caption coverage is the common
case** — not all-or-nothing. A real course measured **79% of sampled lessons captioned and 21% not**,
with no clean pattern, consistent with captions being ordered per video so that newer uploads lag older
ones. So plan for a mixed run by default: a cheap pass that covers most of the course and an expensive
pass over the remainder.

**The remainder list is free.** You do not discover it lesson by lesson during the run — the manifest's
per-lesson `video.captions.available` flags already name exactly which lessons will need
speech-to-text. Show the operator the split *before* committing the wall time:

```bash
python3 - <<'PY'
import json, pathlib
L = json.loads(pathlib.Path("_system/manifest.json").read_text())["lessons"]
def captioned(e): return (((e.get("video") or {}).get("captions")) or {}).get("available") is True
hours = lambda xs: sum((e.get("duration_seconds") or 0) for e in xs) / 3600
media = [e for e in L if e.get("content_type") in (None, "video", "mixed")]
free  = [e for e in media if captioned(e)]
stt   = sorted((e for e in media if not captioned(e)), key=lambda e: e["lesson_number"])
print(f"captions, no model : {len(free)} lesson(s), {hours(free):.1f} h  -> minutes of wall time")
print(f"speech-to-text     : {len(stt)} lesson(s), {hours(stt):.1f} h of audio "
      f"-> ~{hours(stt)*1.7:.1f}-{hours(stt)*2.5:.1f} h on CPU (~0.4-0.6x realtime)")
print(f"text-only, no media: {len(L) - len(media)} lesson(s) (prose becomes the transcript)")
print("\nSTT worklist, from the manifest's caption flags:")
for e in stt[:10]: print(f"  {e['slug']}")
if len(stt) > 10: print(f"  ... and {len(stt) - 10} more")
PY
```

A split like "372 free, 94 needing STT" is the difference between roughly twenty hours of compute and
ninety-five. That number is worth saying out loud to the operator before starting, because it is theirs
to accept.

Then run it in two passes. The fast pass first, across **everything**, so the cheap wins are banked
before the expensive run starts:

```bash
# Pass 1 — captions only, every lesson. Minutes. Never loads a model.
python _system/scripts/06_transcribe.py --captions-only

# Pass 2 — STT fills in only what Pass 1 could not cover (skip-if-exists does the filtering).
# Hours. Detach it.
nohup python _system/scripts/06_transcribe.py --stt-only > transcribe.log 2>&1 &
echo $! > transcribe.pid
tail -f transcribe.log        # Ctrl-C detaches the tail; the run keeps going
```

Pass 1's stats line reports `from_captions=` and leaves the rest `skipped=`; the two numbers should
match the split printed above, and a large disagreement means the manifest's caption flags are stale —
re-check a few lessons before spending the STT hours. If Pass 1 logged any *transient* caption-fetch
failures (`caption fetch failed ... Falling back to STT`), re-run `--captions-only` once before Pass 2:
a retried fetch costs seconds and each success it recovers saves an hour of CPU. `--stt-only` on Pass 2
then skips the caption attempt entirely, which is correct precisely because that path has been
exhausted; skip-if-exists does all the filtering, so nothing already transcribed is touched.

Never reverse the order. Running STT over lessons the host already captions burns hours to produce a
worse transcript than one HTTP request would have returned.

`_sources/` is **immutable raw ingest**: the caption payload and the raw STT output are written there
verbatim as ground truth. That is why `--force` only re-renders the markdown from what is already in
`_sources/` — a markdown-formatting fix is a seconds-long run rather than a 14-hour one, and a stale
cookie can never overwrite good ground truth. Use `--refresh-raw` only when you genuinely want the
expensive work redone.

Lessons that are `text` or `mixed` with no media still get a `transcript.md`, built from the lesson's
own prose and clearly labelled as lesson text rather than a transcript. That is deliberate: every
lesson having the file means no later phase needs a special case.

---

## 5 — P7: synthesis, at scale (you, directly)

When the transcripts exist, write the syntheses. **One at a time, by you, not by a script.**

For each lesson in manifest order whose `notes/<notes_dir>/…/<slug>/README.md` does **not** yet exist, follow
§3.2 exactly. List the remaining work first:

```bash
python _system/scripts/07_synthesize.py --list-todo          # one slug per line, on stdout
python _system/scripts/07_synthesize.py --list-todo | head -20   # the next batch
```

> **Generate every fan-out from that command, never from a list you wrote down.** This used to be a
> twelve-line Python heredoc printed here in the runbook, and it failed in both available ways. It
> went stale — an orchestrator that read it once, then dispatched subagents against the remembered
> list after the corpus had moved on, sent two agents at lessons that no longer needed work, and
> both improvised rather than stopping. And it was silently wrong — it hardcoded the old flat notes
> path, so after the layout changed, both `.exists()` calls missed, the `and` short-circuited, and
> it reported `0 lesson(s) still need a synthesis`. That is indistinguishable from finished. A
> derivation that lives as prose in a document is prose; only a command is a derivation.

Take the next batch off the top of that list; it regenerates correctly every time, because the
filesystem — not a progress file — is what records where
you are.

### 5.1 — Context management at several hundred lessons

**Size this phase before starting it.** P7 is the one phase whose cost scales with lesson count and
whose quality no script can check, so on a large course it is the phase to think hardest about. The
count from §1.3 is the multiplier on everything below: a course of several hundred lessons means several
hundred transcript reads, several hundred writes, and several hundred times whatever one synthesis
costs. Say the number to the operator before starting — "462 syntheses to write" sets a very different
expectation from "11".

Two strategies, both resting on the same fact: **skip-if-exists means the filesystem already records
exactly where you are**, so resumption needs no bookkeeping and a `/clear` costs nothing.

**Baseline — batch and resume.** Synthesize 5–10 lessons, report progress in one line, then ask the
operator to `/clear` and re-invoke "continue the install". On re-entry, re-run the query above and pick
up at the first missing README. No state is carried across the clear except the filesystem, which is the
point. This is always correct and it is the right choice for a small course, for the first batch of a
large one while you are still judging the template's output, and as the fallback wherever subagents are
unavailable. What it is not is fast: it serializes every synthesis through one context and requires the
operator to keep re-invoking. On several hundred lessons that is a lot of turns.

**What actually scales — fan out one subagent per lesson.** Each subagent's entire job is: read this
transcript, read this manifest entry, read the template, write this README. One lesson in, one file out,
no shared state. Keep 10–20 in flight rather than launching hundreds at once, so a template problem
surfaces while it is still cheap (§5.2) and a failure affects a batch rather than the course. Three rules
make this work:

- **Use a cheaper model tier for the subagents.** Transcript-to-synthesis against a fixed template is
  mechanical work with a clear spec and a clear output shape. Spending a frontier tier on it is paying
  for judgment the template already supplies. Reserve the expensive tier for the orchestrator, and for
  the template itself — that is where the judgment actually lives. At several hundred lessons this one
  choice is the difference between a rounding error and the largest line item in the build.
- **The orchestrator must not read the transcripts.** Pass each subagent a slug and let it do its own
  reading. The moment the orchestrator reads transcripts to "check the work", its context fills with
  exactly the material it was fanning out to avoid, and the strategy collapses into batch-and-resume
  with extra steps. Check the *output* — the README — not the input. On a large course this is not a
  nicety: it is the only reason the orchestrator survives to lesson 400.
- **Give every subagent the same spec, by reference.** Each one reads
  `_system/synthesis-template.md` itself rather than receiving a paraphrase of it. A paraphrase is a
  second template that drifts from the first, and then the course has two synthesis shapes and no
  record of why.

> **The brief itself is a file: `subagent-synthesis-brief.md`, beside this one.** Send it by reference with the parameters filled in; do not compose one per call. This rule was stated here about the synthesis TEMPLATE, and then the brief carrying that reference was improvised fresh on every fan-out — an unversioned paraphrase, with no stop conditions, generated N times. Two subagents then improvised when their inputs were missing: one ran a pipeline script concurrently with this phase, one reconstructed metadata it could not read. Nothing had told them not to.

Whichever you use, report progress as a count, not as a summary: `Wrote 120/470 syntheses. Latest:
<slug>.` The files are the deliverable; re-summarizing them in chat wastes the context you were
protecting.

### 5.2 — Quality control while scaling

Spot-check against two questions: does it preserve the course's own terms, and is it inside the word
budget? Cadence scales with the run — **check the first two or three of the first batch closely**, since
that is where a template defect is cheapest to find, then one per batch after that. If several in a row
drift, **stop and fix the template**, then re-synthesize the drifted ones with a `rm` and a redo. Do not
hand-patch individual files — a problem appearing in several syntheses is a template problem, and
patching the symptoms leaves it to recur for the rest of the course. On a several-hundred-lesson course,
the cost of noticing a template defect at lesson 200 instead of lesson 3 is the entire argument for this
subsection.

### 5.3 — Fallback: unattended batch synthesis

Only if the operator explicitly asks for a run with no agent present ("kick it off and let it run
overnight"):

```bash
pip install anthropic
export ANTHROPIC_API_KEY=...
python _system/scripts/07_synthesize.py --model "<current-model-id>"
```

The script reads the same `_system/synthesis-template.md` you do — the template is the shared source of
truth for both paths, so a template fix improves both. It sets no default model on purpose; pass a
current model id. Cost scales with transcript length × lesson count; check current pricing before
committing to a full course.

---

## 6 — P8–P10: derive

Three phases, all local, all fast, all **idempotent full rewrites** from what is already on disk.
Nothing here touches the network. Run them after the syntheses exist — each reads the finished
syntheses, so running them early produces a correct-looking page describing a half-built corpus.

```bash
python _system/scripts/08_extract_concepts.py          # notes/concepts/*.md
python _system/scripts/09_build_index.py               # root README.md TOC
python _system/scripts/10_build_resources.py           # the two resources/ pages
```

**P8 derives its vocabulary; it does not ship one.** Nobody can know a course's vocabulary before
reading the course, so P8 frequency-analyses the finished syntheses and promotes a term to a concept
page once it recurs across `concepts.min_lessons_for_page` lessons. Preview before writing with
`--discover`, which prints ranked candidates and writes nothing. If the results are noisy, add to
`concepts.stopwords`; if a concept you care about sits below threshold, pin it in `concepts.registry`,
which is merged over the derived set. Tune the config, not the script.

**The threshold scales with the course.** `concepts.min_lessons_for_page: 3` means something quite
different across 40 lessons than across 470, where it will promote almost anything that recurs at all.
Run `--discover` first on a large course and raise the threshold until the ranked list reads like a
vocabulary rather than an index of every noun in it.

**P9 rewrites only the region between `<!-- BEGIN:TOC -->` and `<!-- END:TOC -->` in the root
`README.md`.** Everything else in that file is yours and the operator's. If the markers are missing the
script refuses to run rather than guess where to write — add the two comment lines where the TOC
belongs.

**P10 produces two pages with deliberately different jobs:**

- `resources/link-appendix.md` — **exhaustive and unopinionated.** Every external link anywhere in the
  course, one row per unique URL, grouped by module in course order, URLs and anchor text verbatim. On
  a resource-heavy course, much of the value sits in what the course links *out* to; those links are
  content, not decoration.
- `resources/core-resources-to-localize.md` — **a work order for a later agent, and this build does not
  act on it.** It ranks candidates worth pulling to local disk by heuristic, names the lessons that
  depend on each, and suggests a local path and fetch method. The ranking is a heuristic and the page
  says so; it is marked as requiring review. Downloading those resources is a separate, later,
  explicitly-requested job — **do not start fetching them as part of the install.** Mentioning the page
  to the operator is the correct handoff.

Both P10 outputs preserve everything above their `<!-- BEGIN:GENERATED -->` marker across runs, so
operator notes in the preamble survive. `--force` also refreshes the preamble.

---

## 7 — P11: validate — **the gate. The install is not complete until this exits 0.**

```bash
python _system/scripts/11_validate.py; echo "exit=$?"
```

Exit codes: **0** = clean (warnings allowed) · **1** = errors found · **2** = could not run (no corpus
root, missing or unparseable config, unknown `--check` name).

Six checks, each independently reportable with its own counts:

| Check | Asserts |
|---|---|
| `wikilinks` | every `[[link]]` and `[[link\|alias]]` resolves to something on disk |
| `frontmatter` | every `.md` has frontmatter; `artifact_type` is inside the OCP closed five; `role`/`status`/`version`/`tenant`/`created`/`updated` present; tenant matches `corpus.tenant`; dates ISO |
| `directory-index` | every directory containing markdown has a `README.md` declaring a `role:` |
| `manifest` | `_system/manifest.json` validates against `_system/manifest.schema.json`, plus `lesson_number` contiguity and slug uniqueness |
| `coverage` | per lesson: media / transcript / synthesis present; N/M complete; short syntheses flagged |
| `config` | `course.config.json` parses and its identity fields are filled in |

Useful narrowings: `--check wikilinks` (repeatable), `--only "<slug>"` to scope coverage to the pilot,
`--strict` to promote every warning to an error, `--no-ignore-templates` to also validate placeholder
wikilinks in scaffold files.

**Why this is a gate and not a nicety.** `CLAUDE.md` *asserts* the structural rules of this corpus:
artifact types stay inside the OCP closed five, every note carries the required frontmatter, every
directory has an index declaring its role, generated files are not hand-edited. In the framework this
corpus came from, those rules were stated in prose and enforced by nothing — which means they were on a
decay clock, drifting quietly while still *looking* enforced. `11_validate.py` is where they become
executable. A rule nothing can fail is not a rule.

**Expect it to be green on structure.** For a corpus these phases built correctly, `wikilinks`,
`frontmatter`, `directory-index`, `manifest`, and `config` should all pass on the first run. The only
checks that routinely have something to say are `coverage` (lessons legitimately still missing an
output) and the short-synthesis warnings. That expectation is what makes the gate worth running: a
structural failure means **real drift** — a hand-edited generated file, a phase that half-ran, a config
key filled in after generation had already started — not background noise to be triaged away. Read every
failure as a finding about the corpus, and fix the corpus.

**And if it ever reports structural failures on a corpus you know is clean, that is a defect in the
gate, and it belongs upstream in the framework.** Report it; do not work around it by loosening a check,
deleting the wikilink it objected to, or skipping the gate for this build. A gate with a locally
tolerated false positive is a gate nobody reads, which is strictly worse than having no gate at all,
because it still looks enforced. (This corpus carries its own copy of the pipeline, so editing
`11_validate.py` here fixes nothing for the next course and silently forks this one — the same reason a
script that looks wrong for this course wants a config key, not a code edit.)

Fix the errors it reports and re-run until it exits 0. Common ones and their owners:

- orphan `[[Concept]]` wikilink → the concept did not clear P8's threshold. Pin it in
  `concepts.registry` and re-run P8 and P9, or fix the link in the synthesis.
- missing `role:` on a directory index → add one to that directory's `README.md`.
- coverage gaps → re-run the owning phase for those slugs with `--only`.
- `config` failures → §2.

Then hand off to P12:

```bash
python _system/scripts/11_validate.py --strict && echo "corpus conformant"
open -a Obsidian . 2>/dev/null || echo "Open this directory as an Obsidian vault."
```

Tell the operator what the pipeline owns and what is theirs: **the pipeline owns each lesson's
`README.md` and `transcript.md`, plus `notes/concepts/`, the root README's TOC region, and
`resources/`.** Everything else in a lesson directory is theirs — personal annotations belong in their
own file (e.g. `notes/<notes_dir>/…/<slug>/personal-notes.md`) and are never overwritten.

---

## 8 — Re-running one phase

Every scripted phase honors the same CLI contract (defined once in `_system/scripts/_common.py`):

| Flag | Effect |
|---|---|
| `--only "<slug>"` | operate on a single lesson |
| `--force` | overwrite existing outputs (default is skip-if-exists) |
| `--dry-run` | print what would happen, change nothing |
| `--verbose` / `-v` | DEBUG logging |
| `--manifest` / `--config` / `--corpus-root` | point at non-default paths |

Phase-specific flags worth knowing: `06_transcribe.py` has `--model`, `--compute-type`,
`--captions-only`, `--stt-only`, `--refresh-raw`; `05_download_assets.py` has `--cookie-jar`;
`08_extract_concepts.py` has `--discover`; `11_validate.py` has `--check`, `--strict`,
`--no-ignore-templates`.

Which phases are skip-if-exists (P4, P5, P6, P7) and which are wholesale rewrites (P8, P9, P10) matters
when you are iterating: a rewrite phase needs no `--force` and ignores `--only`.

Common loops:

```bash
# Re-do one synthesis after a template fix (agentic path — §3.2, not a script)
rm "$(python _system/scripts/status.py --path "01 - <first lesson title>")/README.md"
# then redo that one lesson following §3.2

# Re-render one transcript's markdown without re-running STT
python _system/scripts/06_transcribe.py --only "01 - <first lesson title>" --force

# Re-do the expensive work for one lesson (rare — overwrites raw ingest)
python _system/scripts/06_transcribe.py --only "01 - <first lesson title>" --force --refresh-raw

# After editing concepts.registry / concepts.stopwords
python _system/scripts/08_extract_concepts.py --discover      # preview
python _system/scripts/08_extract_concepts.py
python _system/scripts/09_build_index.py
python _system/scripts/11_validate.py

# Pick up new lessons after the course was updated (regenerate the manifest in P1 first)
python _system/scripts/04_download_media.py
python _system/scripts/06_transcribe.py
# then synthesize only the missing READMEs (§5), then P8–P11
```

---

## 9 — Failure modes

Seeded **only** with failures actually observed on real builds. Each row is a diagnosis plus the
resolution that worked — not a guess about what might happen.

| Symptom | What it actually is | Resolution |
|---|---|---|
| `Symbol not found: _XML_SetAllocTrackerActivationThreshold` / `ImportError` on `pyexpat`, on **any** `pip` invocation | A package manager shipped a Python linked against a newer `libexpat` than the OS provides. Observed on two separate builds, and **the broken set differed between them** while the working interpreter stayed the same. | Run §1.2's probe and use the first interpreter whose `from xml.parsers import expat` succeeds. Never pin a version — the broken set drifts as the package manager updates. |
| A scripted request to the course domain returns an HTML challenge page where a page or a binary was expected; the response carries a `cf-mitigated` header; or P5 reports `challenged=` | The platform sits behind a bot-mitigation layer. A scripted HTTP client (`urllib`, `yt-dlp`, `curl`) gets served an interstitial; only a real logged-in browser session gets the content. | **Capture from the logged-in browser instead.** Re-do discovery or harvesting in the browser runtime (P0/P1), or have the operator download the handful of challenged files by hand into `notes/<notes_dir>/…/<slug>/`. **Never retry, rotate headers, or otherwise try to defeat the challenge** — P5 counts these separately from real failures precisely so they are visible as an operator task rather than buried as a bug. Once an individual signed media/asset URL has been captured, *that* URL is often fetchable by script; the course's own pages are not. |
| Asset download 404s, or an asset URL that worked minutes ago stops working | The platform mints short-lived signed download URLs, and the one stored during P1 died long before this run reached it. Durability is a spectrum and this platform sits at the short end of it. | Set that asset's `url` back to `null` so P5 takes the re-harvest path: it re-visits the lesson page with a live cookie and matches fresh links to manifest entries by title. `null` is the safe default precisely because this failure is silent-ish and late. If P5 reports `no_match=`, compare the manifest's asset `title` against the page's actual anchor text — the match is on title-word overlap. |
| The manifest's lesson count is lower than a total the platform itself displays (a progress counter, a stated lesson total, summed per-module counts) | **P1's enumeration silently under-collected.** Observed on a real course: a paginated card grid whose sub-sections each truncated at ten items behind a "show more" link into a nested sub-category with its own pagination. A harvest of the visible lesson links returned **386 of 470 — 18% missing, with every appearance of success.** | Do not proceed, and do not "top up" by hand. This is the worst failure class available here: the corpus builds, validates, and is simply incomplete, and no later phase can detect the absence. Send it back to P1 with the independently-asserted count as the assertion the crawl must satisfy and with unbounded recursion into every "show more" target. Where the platform asserts no count anywhere, cross-check with a structurally different route — walking every lesson's next-link chain — and record the total as unverified in the P0 report. |
| P6 is `Killed`, or reports an out-of-memory error | The largest STT model needs roughly 4 GB of RAM even at `int8` quantization. | Drop the model size: `--model medium` or `--model small` for the affected run, or lower `transcription.stt_model`. First check whether the host has captions for those lessons — `--captions-only` uses no model at all. |
| Syntheses read as generic AI summary prose, interchangeable between courses | The template is not anchoring hard enough on this course's own vocabulary. This is a template defect, never a per-lesson one. | Tighten `_system/synthesis-template.md` — it is the instruction source for both the agentic and the scripted path. Then re-do the **pilot lesson only** (§8) and re-read it. Do not scale until the template produces something you would keep. |

Adding a row: record what was **observed**, dated, with the resolution that actually worked. An
anticipated failure mode in this table is noise that makes the real rows harder to trust.

---

## 10 — Engineering principles this runbook embodies

- **Use what the runtime provides.** Synthesis is done by the agent reading the file, not by the agent
  calling an API to read the file for it. `07_synthesize.py` exists only for the case where no agent is
  present. The general form: do not build a wrapper around a capability the runtime already has.
- **Pilot before scale.** P3 gates P4–P11. Catching a framing problem at lesson 1 costs thirty minutes;
  catching it at lesson N costs N syntheses. The gate is the cheapest insurance in the build.
- **Resumability over getting it right first time.** Every capture phase is skip-if-exists. A 14-hour
  run that dies at hour 12 loses nothing. The same logic covers your own context: if it fills
  mid-batch, the operator clears and re-invokes, and you resume from what is on disk.
- **Filesystem as state.** No database, no cache, no hidden mutable state. The markdown tree IS the
  application state, which is what makes "what is finished?" a directory walk and resumption free.
- **Immutable raw, derived notes.** `_sources/` holds ground truth and only the capture phases write
  there. `notes/` is derived and regenerable. That split is why `--force` is safe.
- **Modular phases.** Media download is independent of transcription is independent of synthesis. A bad
  synthesis never costs a re-download. Any phase can be iterated without touching the others.
- **Probe, don't hardcode.** The interpreter probe in §1.2 is the microcosm: detect what actually works
  in this environment instead of asserting what should. Hardcoded environmental assumptions are the
  main way a runbook rots while still looking correct. The rule extends to *other people's documentation*:
  §4.2's durable-URL path exists only because someone measured a URL's expiry instead of believing a
  vendor's published claim, which was wrong by four orders of magnitude. Measure; then write down what
  you measured.
- **Never trust your own enumeration.** A crawl that under-collects reports success, so correctness has
  to come from outside it: a count the platform asserts independently, or a second enumeration by a
  structurally different route. §1.3 makes that cross-check a pre-flight step rather than a post-mortem,
  because an incomplete corpus is the one defect that passes every gate downstream of it.
- **Scale is a decision, not a discovery.** Lessons, runtime, caption split, and disk are all computable
  from the manifest before a byte is fetched (§1.3). Showing the operator those numbers converts "this
  is taking longer than I thought" into a choice they made — usually about `media.max_height`, the STT
  model, or the synthesis model tier.
- **Course identity is a value, never structure.** Nothing in this runbook or in `_system/scripts/`
  names a course. Everything course-specific is a key in `course.config.json`. If you ever want to type
  this course's name into a script, add a config key instead.
- **Canon must be executable.** P11 is the gate that turns `CLAUDE.md`'s asserted rules into something
  that can fail. Rules nothing can fail decay silently, which is worse than having no rules, because
  they still look enforced.
