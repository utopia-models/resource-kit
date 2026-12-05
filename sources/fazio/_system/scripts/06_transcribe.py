#!/usr/bin/env python3
"""Phase 6 (Transcripts) — give every lesson a `notes/<notes_dir>/…/<slug>/transcript.md`.

Order of operations per lesson, which must never be reversed:

  1. HOST CAPTIONS. If `transcription.prefer_host_captions` is true and the manifest says
     `lessons[].video.captions.available`, fetch them. The raw payload is written verbatim to
     `_sources/<slug>/captions.<ext>` (small, and it is ground truth), then rendered to markdown.
  2. LOCAL STT. Otherwise fall back to speech-to-text over the media downloaded in Phase 4,
     writing `_sources/<slug>/transcript-raw.json` and then the same markdown transcript.
  3. LESSON PROSE. For `text` / `mixed` lessons with `body_markdown` and nothing to transcribe,
     write the lesson's own prose as the body — clearly labelled as lesson text, not a
     transcript — so every lesson has a `transcript.md` and later phases need no special cases.

Why captions come first: STT on CPU runs at roughly 0.4–0.6x realtime (a 23-minute lesson takes
40–60 minutes), so a 30-hour course is a 12–18 hour run. A caption fetch is one HTTP request.
This is the single biggest wall-time lever in the whole build. The reference implementation ran
STT unconditionally and listed caption detection as a "someday" item; here it is the default path.

Resumability:
  - `transcript.md` exists -> skip (the default). `--force` re-renders it.
  - `--force` deliberately does NOT re-fetch captions or re-run STT. `_sources/` is immutable raw
    ingest, so an existing `captions.*` / `transcript-raw.json` is re-rendered instead. That makes
    a markdown-formatting fix a seconds-long run instead of a 14-hour one, and it means a stale
    cookie can never overwrite good ground truth. Use `--refresh-raw` when you genuinely want the
    expensive work redone.

Engineering notes (carried over from the reference implementation, still true):
  - faster-whisper over openai-whisper: ~4x faster on CPU via CTranslate2 quantization, comparable
    accuracy. `int8` keeps memory under ~4GB. Chunked by segment rather than by VAD so the
    speaker's pauses-for-emphasis survive into the transcript.
  - faster-whisper is imported lazily, so a corpus whose host ships captions never needs it
    installed at all.

Usage:
  python 06_transcribe.py --only "01 - <Title>"   # Phase 3 pilot, one lesson, inspect the output
  python 06_transcribe.py --captions-only         # fast pass: only lessons the host captions
  python 06_transcribe.py                         # full run; STT fills in whatever captions missed
"""
from __future__ import annotations

import argparse
import atexit
import html
import json
import logging
import re
import subprocess
import sys
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable

from _common import (
    Config,
    Lesson,
    NoteLayout,
    PhaseLock,
    add_common_args,
    configure_logging,
    ensure_dirs,
    format_timestamp,
    frontmatter,
    iter_lessons,
    load_manifest,
    note_dir,
    parse_duration,
    print_todo,
    raw_dir,
    resolve_paths,
    should_skip,
)

# Tunables that are implementation detail, not course identity, so they live here rather than in
# course.config.json — nobody needs to set them per course.
HTTP_TIMEOUT_SECONDS = 30
MIN_PLAIN_TEXT_CHARS = 40          # below this, a JSON string value is a label, not a transcript
SENTENCES_PER_PARAGRAPH = 4        # only used to make an untimed wall of text readable
ARROW = "-->"                      # cue timing separator, shared by WebVTT and SRT

# method -> (stats counter, tag). `method` is the provenance value written to frontmatter; keeping
# the three mappings in one place means a new method cannot be added to half the file.
METHOD_STAT = {
    "host_captions": "from_captions",
    "stt": "from_stt",
    "lesson_text": "from_body_text",
}
METHOD_TAG = {
    "host_captions": "host-captions",
    "stt": "machine-transcribed",
    "lesson_text": "lesson-text",
}


# ---------------------------------------------------------------------------
# Models
# ---------------------------------------------------------------------------

@dataclass
class CaptionPayload:
    """Raw caption bytes exactly as the host returned them, plus how to read them."""
    data: bytes
    kind: str                       # vtt | srt | json | txt | html
    source: str                     # endpoint, recorded as provenance in the transcript
    language: str | None = None


@dataclass
class Transcript:
    """A renderable transcript plus the provenance that must appear in its frontmatter."""
    method: str                                   # host_captions | stt | lesson_text
    segments: list[dict] = field(default_factory=list)   # {start, end, text}; empty when untimed
    paragraphs: list[str] = field(default_factory=list)  # used only when segments is empty
    language: str | None = None
    duration_seconds: int | None = None
    engine: str | None = None                     # STT only
    model: str | None = None                      # STT only
    source: str | None = None                     # captions only

    @property
    def timestamps(self) -> bool:
        """True only when real timings came from the source. We never infer timings."""
        return bool(self.segments)


class SttUnavailable(RuntimeError):
    """The configured STT engine cannot run here (not installed, or not implemented)."""


# ---------------------------------------------------------------------------
# Timestamp + cue parsing (stdlib only)
# ---------------------------------------------------------------------------

# Matches '1:02:03.456', '00:01:02,500', '01:02'. Hours and fractions are both optional.
_TS_RE = re.compile(r"(?:(\d+):)?(\d{1,2}):(\d{2})(?:[.,](\d{1,3}))?")
_SRT_HEAD_RE = re.compile(rb"^\s*\d+\s*\r?\n\s*\d{1,2}:\d{2}:\d{2}[,.]\d{1,3}\s*-->")
_BLANK_LINE_RE = re.compile(r"\r?\n[ \t]*\r?\n")
_WS_RE = re.compile(r"\s+")


def ts_to_seconds(text: str) -> float:
    """'00:01:02.500' -> 62.5. Returns 0.0 when no timestamp is present."""
    m = _TS_RE.search(text or "")
    if not m:
        return 0.0
    hours, minutes, seconds, frac = m.groups()
    total = int(hours or 0) * 3600 + int(minutes) * 60 + int(seconds)
    if frac:
        total += int(frac.ljust(3, "0")) / 1000.0
    return float(total)


def _clean_cue_text(line: str) -> str:
    """Strip caption markup so the transcript is prose.

    Covers WebVTT inline tags (`<v Speaker>`, `<c.colorE5E5E5>`, inline `<00:00:01.000>` karaoke
    timings) and SSA/SRT override blocks (`{\\an8}`). HTML entities are unescaped because caption
    files routinely carry `&amp;` / `&#39;` where the speaker just said "and" / an apostrophe.
    """
    line = re.sub(r"<[^>]*>", "", line)
    line = re.sub(r"\{\\[^}]*\}", "", line)
    return html.unescape(line)


def _parse_cue_blocks(text: str) -> list[dict]:
    """Read blank-line-separated cue blocks into [{start, end, text}].

    WebVTT and SRT share this grammar — a block whose timing line contains '-->' followed by one
    or more text lines — so one reader serves both. `parse_vtt` / `parse_srt` stay as named entry
    points so call sites read clearly and so a format-specific quirk can be handled in one of them
    later without touching callers.
    """
    segments: list[dict] = []
    for block in _BLANK_LINE_RE.split(text.strip()):
        lines = [ln.strip() for ln in block.splitlines() if ln.strip()]
        if not lines:
            continue
        # WebVTT file header and metadata blocks carry no caption text.
        if lines[0].upper().startswith(("WEBVTT", "NOTE", "STYLE", "REGION")):
            continue
        idx = next((i for i, ln in enumerate(lines) if ARROW in ln), None)
        if idx is None:
            continue  # a cue identifier block with no timing line: nothing usable
        start_raw, _, end_raw = lines[idx].partition(ARROW)
        body = " ".join(_clean_cue_text(ln) for ln in lines[idx + 1:])
        body = _WS_RE.sub(" ", body).strip()
        if not body:
            continue
        seg = {
            "start": ts_to_seconds(start_raw),
            "end": ts_to_seconds(end_raw),
            "text": body,
        }
        # Rolling auto-captions repeat the previous line verbatim in the next cue. Collapse exact
        # consecutive duplicates so the transcript reads once rather than twice.
        if segments and segments[-1]["text"] == seg["text"]:
            segments[-1]["end"] = max(segments[-1]["end"], seg["end"])
            continue
        segments.append(seg)
    return segments


def parse_vtt(text: str) -> list[dict]:
    """WebVTT -> [{start, end, text}]."""
    return _parse_cue_blocks(text)


def parse_srt(text: str) -> list[dict]:
    """SubRip (.srt) -> [{start, end, text}]. The numeric index line is simply ignored."""
    return _parse_cue_blocks(text)


# ---------------------------------------------------------------------------
# JSON caption parsing
# ---------------------------------------------------------------------------

# Key names seen across caption/transcript JSON endpoints. Compared case- and
# separator-insensitively, so 'startTime' and 'start_time' both match 'starttime'.
_TEXT_KEYS = ("text", "content", "caption", "captionText", "line", "body", "utterance",
              "transcript", "plaintext", "words")
_START_KEYS = ("start", "startTime", "startSeconds", "startMs", "offset", "offsetMs",
               "time", "begin", "from")
_END_KEYS = ("end", "endTime", "endSeconds", "endMs", "to", "stop")
_DUR_KEYS = ("duration", "durationMs", "dur", "length")


def _norm(key: Any) -> str:
    return re.sub(r"[^a-z0-9]", "", str(key).lower())


def _pick(d: dict, keys: tuple[str, ...]) -> tuple[str | None, Any]:
    """First candidate key present in `d`, returned as (actual_key, value)."""
    flat = {_norm(k): (k, v) for k, v in d.items()}
    for cand in keys:
        hit = flat.get(_norm(cand))
        if hit is not None:
            return hit
    return None, None


def _time_value(key: str | None, value: Any) -> float | None:
    """Coerce a cue time to seconds.

    Milliseconds are only assumed when the KEY says so ('startMs', 'offset_ms') — guessing from
    magnitude would silently mangle a long lesson. `_sanity_rescale` below is the safety net for
    endpoints that ship milliseconds under a bare 'start'.
    """
    if value is None:
        return None
    if isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        seconds = float(value)
        if key and _norm(key).endswith("ms"):
            seconds /= 1000.0
        return seconds
    if isinstance(value, str):
        if ":" in value:
            return ts_to_seconds(value)
        try:
            return float(value)
        except ValueError:
            return None
    return None


def _cue_text(d: dict) -> str | None:
    key, val = _pick(d, _TEXT_KEYS)
    if isinstance(val, str) and val.strip():
        return _WS_RE.sub(" ", _clean_cue_text(val)).strip()
    # Some endpoints nest words: {"words": [{"text": "..."}]}
    if isinstance(val, list) and val and all(isinstance(w, dict) for w in val):
        parts = [_cue_text(w) or "" for w in val]
        joined = _WS_RE.sub(" ", " ".join(parts)).strip()
        return joined or None
    return None


def _looks_like_cue(obj: Any) -> bool:
    if not isinstance(obj, dict):
        return False
    if not _cue_text(obj):
        return False
    start_key, start_val = _pick(obj, _START_KEYS)
    return _time_value(start_key, start_val) is not None


def _find_cue_list(obj: Any) -> list[dict]:
    """Depth-first search for the first list of cue-shaped dicts, at any nesting depth."""
    if isinstance(obj, list):
        cues = [c for c in obj if _looks_like_cue(c)]
        if cues:
            return cues
        for item in obj:
            found = _find_cue_list(item)
            if found:
                return found
        return []
    if isinstance(obj, dict):
        for val in obj.values():
            found = _find_cue_list(val)
            if found:
                return found
    return []


def _find_plain_text(obj: Any) -> str | None:
    """Longest string under a known text key — the 'one plain-text block' endpoint shape."""
    best: str | None = None
    text_keys = {_norm(k) for k in _TEXT_KEYS}

    def walk(node: Any) -> None:
        nonlocal best
        if isinstance(node, dict):
            for key, val in node.items():
                if (isinstance(val, str) and _norm(key) in text_keys
                        and len(val.strip()) >= MIN_PLAIN_TEXT_CHARS):
                    if best is None or len(val) > len(best):
                        best = val
                else:
                    walk(val)
        elif isinstance(node, list):
            for item in node:
                walk(item)

    walk(obj)
    return best


def parse_json_captions(data: bytes) -> tuple[list[dict], str | None]:
    """JSON payload -> (timed_segments, plain_text). Exactly one of the two is populated."""
    try:
        obj = json.loads(data.decode("utf-8-sig", errors="replace"))
    except json.JSONDecodeError as exc:
        logging.debug("caption payload is not valid JSON: %s", exc)
        return [], None
    if isinstance(obj, str):
        return [], obj if len(obj.strip()) >= MIN_PLAIN_TEXT_CHARS else None

    segments: list[dict] = []
    for cue in _find_cue_list(obj):
        text = _cue_text(cue)
        if not text:
            continue
        start = _time_value(*_pick(cue, _START_KEYS)) or 0.0
        end = _time_value(*_pick(cue, _END_KEYS))
        if end is None:
            dur = _time_value(*_pick(cue, _DUR_KEYS))
            end = start + dur if dur is not None else start
        segments.append({"start": start, "end": end, "text": text})
    if segments:
        return segments, None
    return [], _find_plain_text(obj)


def _sanity_rescale(segments: list[dict], expected_seconds: int | None) -> list[dict]:
    """Catch an endpoint that shipped milliseconds under a seconds-shaped key.

    Grounded in the manifest's own duration rather than a magic constant, and deliberately
    two-sided: the last cue must end far past the lesson's known length AND dividing by 1000 must
    land back near it. A manifest whose duration_seconds is simply wrong is a real possibility
    (a browser agent read the wrong label), and mangling correct seconds into milliseconds would
    be far worse than leaving an odd-looking timing alone. Without a known duration, no guess.
    """
    if not segments or not expected_seconds:
        return segments
    last_end = max(s["end"] for s in segments)
    if last_end <= expected_seconds * 5:
        return segments
    rescaled = last_end / 1000.0
    if not (expected_seconds * 0.5 <= rescaled <= expected_seconds * 2):
        logging.warning("caption timings end at %.0fs but the manifest says this lesson is %ds "
                        "long, and they are not milliseconds either. Leaving timings untouched — "
                        "check duration_seconds in the manifest.", last_end, expected_seconds)
        return segments
    logging.warning("caption timings end at %.0f for a %ds lesson; they are milliseconds. "
                    "Rescaling.", last_end, expected_seconds)
    for seg in segments:
        seg["start"] /= 1000.0
        seg["end"] /= 1000.0
    return segments


def to_paragraphs(text: str) -> list[str]:
    """Split untimed caption text into readable paragraphs. Layout only — no timings invented."""
    text = text.replace("\r\n", "\n").strip()
    if not text:
        return []
    blocks = [_WS_RE.sub(" ", b).strip() for b in re.split(r"\n\s*\n", text) if b.strip()]
    if len(blocks) > 1:
        return blocks
    # One undifferentiated wall of text: group sentences so a human can actually read it.
    sentences = re.findall(r"[^.!?]+[.!?]+(?:\s|$)|\S[^.!?]*$", blocks[0])
    sentences = [s.strip() for s in sentences if s.strip()]
    if not sentences:
        return blocks
    return [" ".join(sentences[i:i + SENTENCES_PER_PARAGRAPH])
            for i in range(0, len(sentences), SENTENCES_PER_PARAGRAPH)]


# ---------------------------------------------------------------------------
# Caption fetching
# ---------------------------------------------------------------------------

def detect_caption_kind(data: bytes, content_type: str, url: str) -> str:
    """Sniff the payload shape. Returns vtt | srt | json | txt | html."""
    head = data[:800].lstrip()
    lowered = head[:200].lower()
    ct = (content_type or "").lower()
    u = (url or "").lower()

    if lowered.startswith(b"webvtt"):
        return "vtt"
    # An HTML body almost always means a login wall or an error page, never captions.
    if lowered.startswith((b"<!doctype html", b"<html")) or "text/html" in ct:
        return "html"
    if "json" in ct or head[:1] in (b"{", b"["):
        return "json"
    if _SRT_HEAD_RE.match(head):
        return "srt"
    if ".vtt" in u or "vtt" in ct:
        return "vtt"
    if ".srt" in u or "srt" in ct:
        return "srt"
    if ARROW.encode() in head:
        return "vtt"  # timed cues without the WEBVTT header line
    return "txt"


def _http_get(url: str, config: Config) -> tuple[bytes, str]:
    """GET with whatever auth the corpus is configured to send. Raises on failure."""
    scheme = urllib.parse.urlsplit(url).scheme
    if scheme not in ("http", "https"):
        raise ValueError(f"refusing to fetch non-HTTP caption URL: {url!r}")
    req = urllib.request.Request(url)
    cookie = config.cookie_header()
    if cookie:
        req.add_header("Cookie", cookie)
    for header, key in (("Referer", "auth.referer"), ("User-Agent", "auth.user_agent")):
        val = config.get(key)
        if val:
            req.add_header(header, val)
    with urllib.request.urlopen(req, timeout=HTTP_TIMEOUT_SECONDS) as resp:  # noqa: S310 (scheme checked)
        return resp.read(), (resp.headers.get("Content-Type") or "")


def resolve_caption_url(lesson: Lesson) -> str | None:
    """`captions.source` as a fetchable URL, or None when it records a mechanism rather than one.

    Phase 1 is told to put the exact endpoint here, but a browser agent sometimes writes prose
    ('player JS config blob'). That is not a defect to crash on — it is a lesson that needs STT.
    """
    src = (lesson.video.captions_source or "").strip()
    if not src:
        return None
    if urllib.parse.urlsplit(src).scheme in ("http", "https"):
        return src
    if src.startswith("/"):
        base = lesson.video.page_url or lesson.source_url
        if base:
            return urllib.parse.urljoin(base, src)
    return None


def fetch_captions_by_url(lesson: Lesson, config: Config) -> CaptionPayload | None:
    """Generic fetcher: treat `captions.source` as an endpoint and GET it.

    Handles the shapes that cover nearly every host: a plain `.vtt` / `.srt` file, or a JSON
    endpoint returning either timed cues or one plain-text block. Anything else — a player JS
    blob, a GraphQL POST, a token handshake — needs a host-specific fetcher; see CAPTION_FETCHERS.
    """
    url = resolve_caption_url(lesson)
    if not url:
        logging.info("[%s] captions.source %r is not a fetchable URL (Phase 1 recorded a "
                     "mechanism, not an endpoint). Falling through to STT.",
                     lesson.slug, lesson.video.captions_source)
        return None

    logging.debug("[%s] fetching captions from %s", lesson.slug, url)
    data, content_type = _http_get(url, config)
    if not data.strip():
        logging.warning("[%s] caption endpoint returned an empty body.", lesson.slug)
        return None

    kind = detect_caption_kind(data, content_type, url)
    if kind == "html":
        # Writing this to _sources/ would enshrine a login page as ground truth.
        logging.warning("[%s] caption endpoint returned HTML, not captions — the session cookie "
                        "(%s) is probably missing or expired. Falling through to STT.",
                        lesson.slug, config.get("auth.cookie_env_var", "COURSE_COOKIE"))
        return None
    return CaptionPayload(data=data, kind=kind, source=url,
                          language=lesson.video.captions_language)


CaptionFetcher = Callable[[Lesson, Config], "CaptionPayload | None"]

# Registry: host VALUE (`lessons[].video.host` from the manifest, lowercased) -> fetcher.
#
# "*" is the generic fallback and is deliberately the ONLY entry shipped. A host name written
# into this file would be exactly the platform identity this framework keeps out of its scripts;
# the host arrives as a value from the manifest instead. Adding a host-specific fetcher is one
# function plus one dict entry:
#
#     def fetch_from_somehost(lesson: Lesson, config: Config) -> CaptionPayload | None:
#         ...                      # return the raw bytes; all parsing below is shared
#     CAPTION_FETCHERS["somehost"] = fetch_from_somehost
#
# A fetcher returns None (or raises) to mean "no usable captions here": the caller logs it and
# falls through to STT. A fetcher must never exit the process.
CAPTION_FETCHERS: dict[str, CaptionFetcher] = {"*": fetch_captions_by_url}

# Preference order when several cached payloads exist: timed formats before untimed ones.
_CACHE_PREFERENCE = ("vtt", "srt", "json", "txt")


def cached_captions(raw: Path, source: str) -> CaptionPayload | None:
    """An already-fetched payload in `_sources/<slug>/`, if there is one."""
    for kind in _CACHE_PREFERENCE:
        path = raw / f"captions.{kind}"
        if not path.exists():
            continue
        data = path.read_bytes()
        if not data.strip():
            continue
        return CaptionPayload(data=data, kind=kind, source=source)
    return None


def fetch_captions(lesson: Lesson, config: Config, *, raw: Path,
                   refresh: bool) -> CaptionPayload | None:
    """Cache-first caption acquisition. Raises only on transport errors, which the caller logs."""
    # Provenance is the manifest's endpoint either way, so a re-render from cache records the same
    # source as the original fetch did.
    source = resolve_caption_url(lesson) or (lesson.video.captions_source or "host captions")

    cached = cached_captions(raw, source)
    if cached is not None and not refresh:
        logging.info("[%s] using cached captions.%s from _sources/ (--refresh-raw to re-fetch).",
                     lesson.slug, cached.kind)
        return cached

    host = (lesson.video.host or "").strip().lower()
    fetcher = CAPTION_FETCHERS.get(host) or CAPTION_FETCHERS.get("*")
    if fetcher is None:
        logging.info("[%s] no caption fetcher registered for host %r. Falling through to STT.",
                     lesson.slug, host)
        return None

    payload = fetcher(lesson, config)
    if payload is None:
        return None

    # Persist BEFORE parsing: even a payload this script cannot read is worth keeping on disk for
    # a human to look at, and re-running must not re-hit the host.
    raw.mkdir(parents=True, exist_ok=True)
    target = raw / f"captions.{payload.kind}"
    target.write_bytes(payload.data)
    logging.info("[%s] captions saved to _sources/%s/%s (%d bytes).",
                 lesson.slug, lesson.slug, target.name, len(payload.data))
    return payload


def captions_to_transcript(payload: CaptionPayload, lesson: Lesson) -> Transcript | None:
    """Parse a caption payload into a Transcript, or None when it yields no usable text."""
    text = payload.data.decode("utf-8-sig", errors="replace")
    segments: list[dict] = []
    plain: str | None = None

    if payload.kind == "vtt":
        segments = parse_vtt(text)
    elif payload.kind == "srt":
        segments = parse_srt(text)
    elif payload.kind == "json":
        segments, plain = parse_json_captions(payload.data)
    else:
        plain = text

    expected = lesson.duration_seconds or parse_duration(lesson.duration)
    language = payload.language or lesson.video.captions_language

    if segments:
        segments = _sanity_rescale(segments, expected)
        last_end = int(round(max(s["end"] for s in segments)))
        return Transcript(
            method="host_captions",
            segments=segments,
            language=language,
            duration_seconds=last_end or expected,
            source=payload.source,
        )

    if plain and plain.strip():
        # No timings in the source, so none in the output. Fabricating them would make a
        # machine-invented number look like a citable position in the video.
        return Transcript(
            method="host_captions",
            paragraphs=to_paragraphs(plain),
            language=language,
            duration_seconds=expected,
            source=payload.source,
        )
    return None


# ---------------------------------------------------------------------------
# STT fallback
# ---------------------------------------------------------------------------

class SttRunner:
    """Lazy holder for the speech-to-text model.

    Both the import and the model load are deferred until a lesson actually needs STT. The
    reference implementation loaded the model up front, which would make the common (captions)
    path depend on a multi-GB model download it never uses.
    """

    def __init__(self, engine: str, model_name: str, compute_type: str,
                 language: str | None = None):
        self.engine = engine
        self.model_name = model_name
        self.compute_type = compute_type
        self.language = language
        self._model: Any = None

    def _load(self) -> Any:
        if self._model is not None:
            return self._model
        if self.engine == "mlx-whisper":
            # mlx-whisper has no persistent model object — transcribe() takes a repo id and
            # manages weights itself. Loading is therefore a no-op beyond the import check.
            try:
                import mlx_whisper  # noqa: F401
            except ImportError as exc:
                raise SttUnavailable(
                    "mlx-whisper is not installed. In the corpus venv: pip install mlx-whisper\n"
                    "  (Apple-silicon only. On other hardware set transcription.stt_engine to "
                    "'faster-whisper'.)"
                ) from exc
            self._model = "mlx"
            return self._model
        if self.engine != "faster-whisper":
            raise SttUnavailable(
                f"transcription.stt_engine={self.engine!r} is not implemented in this script; "
                "implemented engines are 'faster-whisper' and 'mlx-whisper'. Add the engine "
                "here, or rely on host captions."
            )
        try:
            from faster_whisper import WhisperModel  # imported lazily on purpose
        except ImportError as exc:
            raise SttUnavailable(
                "faster-whisper is not installed. In the corpus venv: pip install faster-whisper"
            ) from exc
        logging.info("Loading STT model %s (%s)...", self.model_name, self.compute_type)
        self._model = WhisperModel(self.model_name, device="cpu", compute_type=self.compute_type)
        logging.info("STT model loaded.")
        return self._model

    # Bare model names map to the community MLX conversions; anything containing "/" is treated
    # as an explicit HF repo id and passed through untouched.
    MLX_REPO_TEMPLATE = "mlx-community/whisper-{model}-mlx"

    def _mlx_repo(self) -> str:
        return (self.model_name if "/" in self.model_name
                else self.MLX_REPO_TEMPLATE.format(model=self.model_name))

    def _run_mlx(self, media_path: Path) -> dict:
        """Transcribe on Apple-silicon GPU via MLX.

        Why this engine exists: on an M-series machine, faster-whisper runs large-v3 on CPU at
        roughly HALF realtime, while MLX runs the same model on the GPU at several times
        realtime — a measured 25m44s versus 1m50s for the same 12m54s lesson, ~14x, with
        materially identical output. Across a course with tens of hours of uncaptioned audio
        that is the difference between an overnight-plus run and a coffee break.

        The quality tradeoff people usually reach for instead — dropping to a smaller model — is
        the wrong lever for course material: smaller models mangle exactly the proper nouns
        (product names, tools, brands) that a course's value is concentrated in.
        """
        import mlx_whisper
        repo = self._mlx_repo()
        logging.info("[%s] running mlx-whisper %s on %s (Apple-silicon GPU).",
                     media_path.parent.name, repo, media_path.name)
        result = mlx_whisper.transcribe(
            str(media_path), path_or_hf_repo=repo,
            language=self.language, verbose=False,
            condition_on_previous_text=True,
        )
        segments = [
            {"id": i, "start": float(s.get("start", 0.0)), "end": float(s.get("end", 0.0)),
             "text": (s.get("text") or "").strip()}
            for i, s in enumerate(result.get("segments") or [])
        ]
        return {
            "engine": self.engine,
            "model": repo,
            "language": result.get("language") or self.language or "en",
            "duration": segments[-1]["end"] if segments else 0.0,
            "segments": segments,
        }

    def run(self, media_path: Path) -> dict:
        """Transcribe one media file. Returns the raw dict written to transcript-raw.json."""
        model = self._load()
        if self.engine == "mlx-whisper":
            return self._run_mlx(media_path)
        logging.info("[%s] running %s %s on %s (this may take a while — roughly 1–2x the media's "
                     "own length on CPU).", media_path.parent.name, self.engine, self.model_name,
                     media_path.name)
        # These kwargs are preserved verbatim from the proven reference implementation.
        segments_iter, info = model.transcribe(
            str(media_path),
            language=self.language,       # None = auto-detect
            beam_size=5,
            vad_filter=False,             # preserve pauses
            word_timestamps=False,        # segment-level is sufficient for synthesis
            condition_on_previous_text=True,
        )
        # Materialize the iterator (faster-whisper is lazy — no work happens until you iterate).
        segments = [
            {"id": seg.id, "start": seg.start, "end": seg.end, "text": seg.text.strip()}
            for seg in segments_iter
        ]
        # engine/model are recorded in the raw file too, so a later re-render from cache reports
        # accurate provenance even if the config has changed since.
        return {
            "engine": self.engine,
            "model": self.model_name,
            "language": info.language,
            "duration": info.duration,
            "segments": segments,
        }


def stt_raw_to_transcript(raw: dict, *, engine: str, model: str) -> Transcript:
    segments = [s for s in (raw.get("segments") or []) if (s.get("text") or "").strip()]
    duration = raw.get("duration")
    if duration:
        duration_seconds = int(round(float(duration)))
    elif segments:
        duration_seconds = int(round(max(s["end"] for s in segments)))
    else:
        duration_seconds = None
    return Transcript(
        method="stt",
        segments=segments,
        language=raw.get("language"),
        duration_seconds=duration_seconds,
        engine=raw.get("engine") or engine,
        model=raw.get("model") or model,
    )


def find_media(raw: Path, audio_name: str, video_name: str) -> Path | None:
    """Audio is preferred (smaller, faster to decode), but the STT engine reads a video container
    fine — so a corpus that kept video.mp4 without extracting audio still transcribes."""
    for name in (audio_name, video_name):
        if name and (raw / name).exists():
            return raw / name
    return None


# ---------------------------------------------------------------------------
# Lesson prose fallback
# ---------------------------------------------------------------------------

def lesson_text_transcript(lesson: Lesson) -> Transcript:
    """Use the lesson's own written prose as the transcript body.

    The markdown is emitted VERBATIM rather than reflowed: body_markdown can contain headings,
    lists and links, and rewrapping it would destroy them.
    """
    return Transcript(
        method="lesson_text",
        paragraphs=[(lesson.body_markdown or "").strip()],
        duration_seconds=lesson.duration_seconds or parse_duration(lesson.duration),
    )


# ---------------------------------------------------------------------------
# Rendering
# ---------------------------------------------------------------------------

def segment_paragraphs(segments: list[dict], window_seconds: int) -> list[str]:
    """Group segments into ~window_seconds paragraphs so the transcript is scannable.

    Behaviour preserved from the reference implementation; only the window is parameterized
    (transcription.paragraph_seconds).
    """
    out: list[str] = []
    current: list[dict] = []
    current_start: float | None = None

    def flush(paragraph: list[dict], start: float) -> None:
        if not paragraph:
            return
        text = " ".join(s["text"] for s in paragraph).strip()
        if not text:
            return
        out.append(f"**[{format_timestamp(start)}]** {text}")
        out.append("")

    for seg in segments:
        if current_start is None:
            current_start = seg["start"]
        current.append(seg)
        if (seg["end"] - current_start) >= window_seconds:
            flush(current, current_start)
            current = []
            current_start = None
    flush(current, current_start or 0.0)
    return out


# A long transcript with no internal structure cannot be cited or navigated. Measured on one real
# corpus: 404 of 470 transcripts came from host captions that carried NO timings, so each rendered
# as a single unbroken block — the longest 22,622 words with exactly one heading in it. A synthesis
# that wants to point at "the part about pricing" has nowhere to point, and a reader has nothing to
# scroll to. These two constants add the anchors.
SECTION_EVERY_SECONDS = 300     # timed sources: a heading roughly every five minutes
SECTION_EVERY_WORDS = 700       # untimed sources: a heading roughly every five minutes of speech


def _anchor_untimed(paragraphs: list[str]) -> list[str]:
    """Insert `## Part N` headings into an untimed transcript, on paragraph boundaries."""
    out: list[str] = []
    words = 0
    part = 0
    for para in paragraphs:
        if not para.strip():
            continue
        if part == 0 or words >= SECTION_EVERY_WORDS:
            part += 1
            words = 0
            out += [f"## Part {part}", ""]
        out += [para, ""]
        words += len(para.split())
    return out


def _anchor_timed(rendered: list[str]) -> list[str]:
    """Insert `## [h:mm:ss]` headings into an already-rendered timed transcript.

    Operates on the rendered paragraphs (each of which opens `**[t]**`) rather than re-deriving from
    segments, so the paragraph windowing stays exactly where it was.
    """
    out: list[str] = []
    last = None
    for line in rendered:
        m = re.match(r"^\*\*\[(\d+):(\d{2})(?::(\d{2}))?\]\*\*", line)
        if m:
            a, b, c = m.groups()
            secs = (int(a) * 3600 + int(b) * 60 + int(c)) if c else (int(a) * 60 + int(b))
            if last is None or secs - last >= SECTION_EVERY_SECONDS:
                out += [f"## [{format_timestamp(secs)}]", ""]
                last = secs
        out.append(line)
    return out


# Mean volume below this is silence for practical purposes. Measured: narrated lessons in a real
# course sit around -27 dB; four wordless screen recordings measured -79 to -82 dB. -60 leaves a wide
# margin either way, and the probe costs about a second per lesson against the minutes STT costs.
SILENCE_MEAN_DB = -60.0


def probe_mean_volume_db(media: Path) -> float | None:
    """Mean volume of a media file in dB, via ffmpeg's volumedetect, or None if it cannot be read.

    This exists so the pipeline DETECTS a silent lesson instead of depending on Phase 1 to have
    noticed one. Phase 1 reads a page; it cannot hear anything. Without this probe the only thing
    standing between a wordless screen recording and a fabricated transcript is whether a human
    happened to listen.
    """
    try:
        out = subprocess.run(
            ["ffmpeg", "-hide_banner", "-nostats", "-i", str(media),
             "-af", "volumedetect", "-f", "null", "-"],
            capture_output=True, text=True, timeout=180)
    except Exception:  # noqa: BLE001
        return None
    m = re.search(r"mean_volume:\s*(-?[\d.]+) dB", out.stderr or "")
    return float(m.group(1)) if m else None


def render_transcript_md(lesson: Lesson, config: Config, t: Transcript, *,
                         paragraph_seconds: int, media_name: str | None) -> str:
    """Render a Transcript as the lesson's transcript.md, provenance first."""
    # Provenance block. A reader must be able to tell a fetched caption from a machine
    # transcription at a glance, so `method` leads and `timestamps` is always stated.
    provenance: dict[str, Any] = {"method": t.method}
    if t.engine:
        provenance["engine"] = t.engine
    if t.model:
        provenance["model"] = t.model
    if t.source:
        provenance["source"] = t.source
    provenance["language"] = t.language
    provenance["duration_seconds"] = t.duration_seconds
    provenance["timestamps"] = t.timestamps

    # `role` stays video_transcript for every method, including lesson_text: later phases key on
    # role, and making it vary would reintroduce the special-casing this file exists to avoid.
    # transcription.method carries the truth, and so do the tag, the H1 and the note below.
    front = frontmatter(
        "video_transcript",
        config,
        type_="source",
        extra={
            "transcription": provenance,
            "source_url": lesson.source_url or None,
            "synthesis": "[[README|Synthesis]]",
        },
        tags=["transcript", METHOD_TAG.get(t.method), config.module_tag(lesson.module_title)],
    )

    heading = "Lesson Text" if t.method == "lesson_text" else "Transcript"
    lines = [front, "", f"# {lesson.slug} — {heading}", ""]

    if t.method == "host_captions":
        lines.append("> Fetched from the host's own captions — **not** machine-transcribed.")
        lines.append(f"> Source: `{t.source}` (raw payload kept in `_sources/{lesson.slug}/`).")
    elif t.method == "stt":
        lines.append(f"> Machine-transcribed by {t.engine} `{t.model}` from "
                     f"`_sources/{lesson.slug}/{media_name}`.")
        lines.append("> Proper nouns and the course's coined terms are the likeliest errors; "
                     "check the source before quoting.")
    else:
        lines.append("> This is the lesson's own written text, copied from the course page — "
                     "**not** a transcript of spoken audio.")
    if not t.timestamps and t.method != "lesson_text":
        # lesson_text needs no such note — the line above already says there is no audio.
        lines.append("> The source carried no timings, so this file has **no timestamps**. "
                     "None have been inferred.")
    lines.append("> For the curated synthesis of this lesson, see [[README]].")
    lines += ["", "---", ""]

    if t.segments:
        lines += _anchor_timed(segment_paragraphs(t.segments, paragraph_seconds))
    else:
        lines += _anchor_untimed(t.paragraphs)

    return "\n".join(lines).rstrip() + "\n"


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def plan_method(lesson: Lesson, *, prefer_captions: bool, media: Path | None,
                captions_only: bool) -> str:
    """What --dry-run forecasts for one lesson. Mirrors the real order of operations."""
    if prefer_captions and lesson.video.captions_available:
        return "host_captions"
    if media is not None and not captions_only:
        return "stt"
    if captions_only and lesson.expects_media and media is not None:
        # Deferred to the STT pass — NOT substituted with page prose. See the main loop.
        return "deferred_to_stt"
    if lesson.body_markdown and lesson.content_type in ("text", "mixed"):
        return "lesson_text"
    if lesson.expects_media and media is None:
        return "missing_media"
    return "nothing"


def resolve_stt_engine(configured: str | None) -> str:
    """Turn 'auto' into the fastest engine actually available on THIS machine.

    The skeleton used to default to 'faster-whisper'. On Apple silicon with mlx-whisper installed
    that is roughly 14x slower — one measured lesson went 25m44s -> 1m50s — so every new course on
    such a machine inherited the slow path unless a human happened to remember. A default that waits
    for someone to remember is the failure mode this framework exists to remove, so the default now
    probes instead of assuming, and LOGS which engine it chose and why.
    """
    configured = (configured or "auto").strip()
    if configured != "auto":
        return configured
    import importlib.util
    import platform as _platform
    if (_platform.system() == "Darwin" and _platform.machine() == "arm64"
            and importlib.util.find_spec("mlx_whisper") is not None):
        logging.info("transcription.stt_engine=auto -> mlx-whisper (Apple silicon, GPU-backed).")
        return "mlx-whisper"
    logging.info("transcription.stt_engine=auto -> faster-whisper "
                 "(no Apple-silicon GPU path available here).")
    return "faster-whisper"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    add_common_args(parser)
    # Config supplies the defaults; these overrides exist so a pilot run can try a smaller model
    # without editing course.config.json.
    parser.add_argument("--model", default=None,
                        help="Override transcription.stt_model for this run.")
    parser.add_argument("--compute-type", default=None,
                        help="Override transcription.stt_compute_type for this run.")
    parser.add_argument("--captions-only", action="store_true",
                        help="Never run STT. Fast pass over the lessons the host captions; the "
                             "rest are left for a later run.")
    parser.add_argument("--stt-only", action="store_true",
                        help="Ignore host captions and transcribe locally.")
    parser.add_argument("--refresh-raw", action="store_true",
                        help="Re-fetch captions / re-run STT even when _sources/ already holds a "
                             "raw payload. Without this, --force only re-renders markdown.")
    args = parser.parse_args()
    resolve_paths(args)
    configure_logging(args.verbose)

    if args.captions_only and args.stt_only:
        logging.error("--captions-only and --stt-only are mutually exclusive.")
        return 2

    config = Config.load(args.config)
    manifest = load_manifest(args.manifest)
    layout = NoteLayout(args.corpus_root, config, manifest)
    lessons = list(iter_lessons(manifest, only=args.only, config=config))
    if args.list_todo:
        return print_todo(lessons,
                          lambda ls: note_dir(args.corpus_root, ls.slug, layout) / 'transcript.md',
                          phase='P6 transcripts', applies=lambda ls: ls.expects_transcript)

    lock = PhaseLock(args.corpus_root, "P6 transcripts").__enter__()
    atexit.register(lock.__exit__, None, None, None)
    if args.only and not lessons:
        logging.error("No lesson in the manifest has slug %r.", args.only)
        return 2

    prefer_captions = (bool(config.get("transcription.prefer_host_captions", True))
                       and not args.stt_only)
    paragraph_seconds = int(config.get("transcription.paragraph_seconds", 30) or 30)
    audio_name = config.get("media.audio_filename", "audio.m4a")
    video_name = config.get("media.video_filename", "video.mp4")

    stt_engine = resolve_stt_engine(config.get("transcription.stt_engine", "auto"))
    stt_model = args.model or config.get("transcription.stt_model", "large-v3")
    stt_compute = args.compute_type or config.get("transcription.stt_compute_type", "int8")
    # transcription.language is optional. Absent, the engine auto-detects per lesson; setting it
    # avoids a lesson with a music intro being misdetected. Never hardcode a language here — that
    # is a course property, not a framework property.
    stt = SttRunner(stt_engine, stt_model, stt_compute,
                    language=config.get("transcription.language"))

    logging.info("Processing %d lesson(s). captions_first=%s stt=%s/%s",
                 len(lessons), prefer_captions, stt_engine, stt_model)

    stats = {"from_captions": 0, "from_stt": 0, "from_body_text": 0,
             "skipped": 0, "missing_media": 0, "failed": 0}

    for lesson in lessons:
        # A lesson declared `video-silent` has no speech to transcribe. Running speech-to-text on
        # it does not fail — it returns the filler tokens these models emit over silence, which is
        # worse than failing because it looks like content. Four such lessons in one real corpus
        # measured -82 dB mean volume against -27 dB for a narrated one, and their transcripts were
        # rewritten BY HAND to record the silence and its measurement. A later `--force` run would
        # have overwritten that honest record with invented words.
        if not lesson.expects_transcript and lesson.expects_media:
            logging.info("[%s] content_type=%s — no speech expected; leaving its transcript alone.",
                         lesson.slug, lesson.content_type)
            stats["skipped"] += 1
            continue

        if lesson.locked:
            logging.info("[%s] locked on the platform — nothing to transcribe. skip.", lesson.slug)
            stats["skipped"] += 1
            continue

        md_target = note_dir(args.corpus_root, lesson.slug, layout) / "transcript.md"
        if should_skip(md_target, args.force):
            logging.info("[%s] transcript.md exists, skip.", lesson.slug)
            stats["skipped"] += 1
            continue

        raw = raw_dir(args.corpus_root, lesson.slug)
        media = find_media(raw, audio_name, video_name)

        if args.dry_run:
            planned = plan_method(lesson, prefer_captions=prefer_captions, media=media,
                                  captions_only=args.captions_only)
            # Count the forecast so a dry run doubles as a wall-time estimate: from_stt=47 tells
            # the operator to brace for ~47 lessons of CPU.
            if planned in METHOD_STAT:
                logging.info("DRY-RUN [%s] would produce transcript.md via %s",
                             lesson.slug, planned)
                stats[METHOD_STAT[planned]] += 1
            elif planned == "missing_media":
                logging.warning("DRY-RUN [%s] expects media but none is downloaded — run Phase 4 "
                                "first.", lesson.slug)
                stats["missing_media"] += 1
            else:
                logging.info("DRY-RUN [%s] has nothing to transcribe (content_type=%s).",
                             lesson.slug, lesson.content_type)
                stats["skipped"] += 1
            continue

        # Directories are created at the write point, not here: a lesson that produces nothing
        # must not leave an empty notes/<notes_dir>/…/<slug>/ behind for later phases to trip over.
        transcript: Transcript | None = None
        captions_attempted = False

        # --- 1. Host captions: one HTTP fetch instead of ~an hour of CPU. Never reordered. ---
        if prefer_captions and lesson.video.captions_available:
            captions_attempted = True
            payload = None
            try:
                payload = fetch_captions(lesson, config, raw=raw, refresh=args.refresh_raw)
            except Exception as exc:  # transport, auth, malformed URL — all recoverable via STT
                logging.warning("[%s] caption fetch failed (%s). Falling back to STT.",
                                lesson.slug, exc)
            if payload is not None:
                transcript = captions_to_transcript(payload, lesson)
                if transcript is None:
                    logging.warning("[%s] captions fetched but contained no usable text "
                                    "(kind=%s). Falling back to STT.", lesson.slug, payload.kind)

        # --- 2. Local STT fallback. ---
        if transcript is None and not args.captions_only:
            if media is None:
                if lesson.expects_media:
                    logging.warning("[%s] media not downloaded (no %s / %s under _sources/), so "
                                    "no local transcription. Run Phase 4 (media) first.",
                                    lesson.slug, audio_name, video_name)
            else:
                cache = raw / "transcript-raw.json"
                try:
                    if cache.exists() and not args.refresh_raw:
                        logging.info("[%s] re-rendering from cached transcript-raw.json "
                                     "(--refresh-raw to re-run STT).", lesson.slug)
                        raw_json = json.loads(cache.read_text())
                    else:
                        # PROBE BEFORE TRANSCRIBING. Speech-to-text over silence does not error; it
                        # invents filler, which then reads as content and survives into the corpus.
                        db = probe_mean_volume_db(media)
                        if db is not None and db < SILENCE_MEAN_DB:
                            logging.error(
                                "[%s] audio is effectively silent (mean volume %.1f dB, floor "
                                "%.1f). Refusing to run speech-to-text: it would return invented "
                                "filler rather than fail.\n"
                                "  If this lesson really is a wordless screen recording, set its "
                                "content_type to 'video-silent' in the manifest and write a "
                                "transcript.md that records the silence and this measurement.",
                                lesson.slug, db, SILENCE_MEAN_DB)
                            stats["failed"] += 1
                            continue
                        if db is not None:
                            logging.debug("[%s] mean volume %.1f dB — transcribing.", lesson.slug, db)
                        raw_json = stt.run(media)
                        cache.write_text(json.dumps(raw_json, indent=2))
                    candidate = stt_raw_to_transcript(raw_json, engine=stt_engine, model=stt_model)
                    if not candidate.segments:
                        # An empty transcript is worse than no file: Phase 7 would synthesize from
                        # nothing. Fail loudly so a re-run retries (cheaply, from the cache).
                        logging.error("[%s] STT produced no segments. Is the media silent or "
                                      "truncated?", lesson.slug)
                        stats["failed"] += 1
                        continue
                    transcript = candidate
                except SttUnavailable as exc:
                    logging.error("[%s] %s", lesson.slug, exc)
                    stats["failed"] += 1
                    continue
                except Exception as exc:
                    logging.exception("[%s] transcription failed: %s", lesson.slug, exc)
                    stats["failed"] += 1
                    continue

        # --- 3. Lesson prose, so text/mixed lessons still get a transcript.md. ---
        # CRITICAL ORDERING: prose is a fallback for lessons that have no spoken content to
        # transcribe — never a stand-in for a transcription that has merely been DEFERRED.
        #
        # A `mixed` lesson carries both a video and a short page blurb. When STT is deferred
        # (--captions-only, so the expensive pass can run separately), writing the blurb here
        # would create a transcript.md that satisfies skip-if-exists — and the later STT pass
        # would skip the lesson forever. Observed for real: 29 lessons had ~48-word page blurbs
        # silently standing in for 8.1 hours of video, in a corpus that reported a full set of
        # transcripts and looked complete. That is the silent-under-collection failure class,
        # and it is the worst one available here because nothing downstream notices.
        stt_deferred = (args.captions_only and lesson.expects_media and media is not None)
        if (transcript is None and not stt_deferred
                and lesson.body_markdown and lesson.content_type in ("text", "mixed")):
            transcript = lesson_text_transcript(lesson)

        if transcript is None:
            if args.captions_only and lesson.expects_media:
                logging.info("[%s] no usable host captions; deferred (running --captions-only).",
                             lesson.slug)
                stats["skipped"] += 1
            elif lesson.expects_media and media is None:
                stats["missing_media"] += 1
            elif captions_attempted:
                # Captions were advertised, could not be used, and nothing else could stand in.
                # That is a real failure, not an absence.
                logging.error("[%s] captions were advertised but unusable, and there is no "
                              "fallback content.", lesson.slug)
                stats["failed"] += 1
            else:
                logging.info("[%s] no media, no captions, no prose (content_type=%s). Nothing to "
                             "transcribe.", lesson.slug, lesson.content_type)
                stats["skipped"] += 1
            continue

        try:
            ensure_dirs(args.corpus_root, lesson.slug, layout)
            md_target.write_text(render_transcript_md(
                lesson, config, transcript,
                paragraph_seconds=paragraph_seconds,
                media_name=media.name if media else None,
            ))
        except Exception as exc:
            logging.exception("[%s] writing transcript.md failed: %s", lesson.slug, exc)
            stats["failed"] += 1
            continue

        stats[METHOD_STAT[transcript.method]] += 1
        logging.info("[%s] transcript.md written via %s (%d segments, timestamps=%s).",
                     lesson.slug, transcript.method, len(transcript.segments),
                     transcript.timestamps)

    prefix = "(dry-run) " if args.dry_run else ""
    logging.info("%sPhase 6 done. from_captions=%d from_stt=%d from_body_text=%d skipped=%d "
                 "missing_media=%d failed=%d",
                 prefix, stats["from_captions"], stats["from_stt"], stats["from_body_text"],
                 stats["skipped"], stats["missing_media"], stats["failed"])
    if stats["missing_media"]:
        logging.info("%d lesson(s) had no media to transcribe — run Phase 4 (04_download_media.py) "
                     "then re-run this phase.", stats["missing_media"])
    return 0 if stats["failed"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
