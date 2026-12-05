#!/usr/bin/env python3
"""Phase 0.5 — Preflight. Probe the MACHINE, and recommend config values from what it finds.

The framework probes the course with real rigour (Phase 0 has a thirteen-question interrogation and
a rule about falsifying your own briefing) and probed the machine it runs on not at all. The cost of
that asymmetry, measured on one real build: the corpus was configured for a CPU speech-to-text
engine and an entire course was forecast at roughly 42 hours of transcription. A GPU-backed engine
for the same hardware turned out to be ~14x faster — about 3 hours — and it was found by luck, late,
by someone wondering aloud whether something faster existed. Nothing in the pipeline had any reason
to mention it.

Finding that by accident is exactly what a preflight is for. This script answers, before any capture
begins:

  * what hardware is this, and is there a faster speech-to-text path available on it
  * are the external tools present, and which versions
  * is there enough free space — on BOTH volumes, when video is archived externally
  * does the session cookie actually work, and WHOSE session is it
  * how big is this job, in hours and gigabytes

It writes nothing and changes nothing. It prints findings and, where a config value is demonstrably
wrong for this machine, the line to change.

Usage:
  python 00_preflight.py
  python 00_preflight.py --probe-auth      # also make one authenticated request
"""
from __future__ import annotations

import argparse
import importlib.util
import logging
import platform
import shutil
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

from _common import (
    Config,
    raw_dir,
    add_common_args,
    configure_logging,
    format_timestamp,
    iter_lessons,
    load_manifest,
    resolve_paths,
)

OK, WARN, BAD = "✓", "~", "✗"


def _have(mod: str) -> bool:
    return importlib.util.find_spec(mod) is not None


def _tool(name: str) -> str | None:
    # Look beside the running interpreter first. These tools are normally pip-installed INTO the
    # corpus venv, and a venv's bin/ is only on PATH when the venv is "activated" — which an agent
    # invoking `.venv/bin/python script.py` has not done. Checking PATH alone reports a tool as
    # missing while the very interpreter running this check sits next to it.
    path = shutil.which(name, path=str(Path(sys.executable).parent)) or shutil.which(name)
    if not path:
        return None
    try:
        out = subprocess.run([path, "--version"], capture_output=True, text=True, timeout=10)
        return (out.stdout or out.stderr).splitlines()[0][:60]
    except Exception:
        return path


def check_hardware(config: Config) -> list[str]:
    """The finding that justifies this whole script: is a faster STT engine available here?"""
    notes = []
    machine, system = platform.machine(), platform.system()
    notes.append(f"{OK} platform            {system} {machine}, Python {platform.python_version()}")

    configured = str(config.get("transcription.stt_engine") or "auto")
    apple_silicon = system == "Darwin" and machine == "arm64"
    mlx = _have("mlx_whisper")
    faster = _have("faster_whisper")

    engines = [e for e, present in (("mlx-whisper", mlx), ("faster-whisper", faster)) if present]
    notes.append(f"{OK if engines else BAD} stt engines present  "
                 + (", ".join(engines) if engines else "NONE — P6 cannot transcribe"))

    if apple_silicon and mlx and configured == "faster-whisper":
        notes.append(
            f"{WARN} RECOMMENDATION       transcription.stt_engine is 'faster-whisper', but this is\n"
            "                       Apple silicon and mlx-whisper is installed. Measured on one\n"
            "                       real lesson: 25m44s -> 1m50s, about 14x. Across a 130-hour\n"
            "                       course that is the difference between roughly 42 hours and 3.\n"
            "                       Set transcription.stt_engine to \"auto\" (or \"mlx-whisper\").")
    elif apple_silicon and not mlx:
        notes.append(f"{WARN} RECOMMENDATION       Apple silicon with no mlx-whisper installed. "
                     "`pip install mlx-whisper`\n                       is worth roughly a 14x "
                     "speedup on the transcription phase.")
    elif configured == "auto":
        chosen = "mlx-whisper" if (apple_silicon and mlx) else "faster-whisper"
        notes.append(f"{OK} stt engine           auto -> {chosen} on this machine")
    return notes


def check_tools() -> list[str]:
    notes = []
    for name, why in (("yt-dlp", "media download (P4)"),
                      ("ffmpeg", "local audio extraction (P4)"),
                      ("ffprobe", "media inspection + silence detection (P4/P6)")):
        v = _tool(name)
        notes.append(f"{OK} {name:<20} {v}" if v else f"{BAD} {name:<20} MISSING — {why} will fail")
    for mod, why in (("yaml", "Phase 11 frontmatter validation"),
                     ("jsonschema", "Phase 11 manifest validation")):
        notes.append(f"{OK} python: {mod:<12} present" if _have(mod)
                     else f"{BAD} python: {mod:<12} MISSING — {why} cannot run (exit 2)")
    return notes


def check_disk(corpus_root: Path, config: Config, lessons: list) -> list[str]:
    """Free space on BOTH volumes — the corpus's, and the external archive's if configured."""
    notes = []
    media_lessons = [ls for ls in lessons if ls.expects_media]
    max_h = int(config.get("media.max_height", 720) or 720)

    est_video = est_audio = 0
    unsized = 0
    for ls in media_lessons:
        rends = [r for r in (ls.video.renditions or []) if isinstance(r, dict)]
        sized = [r for r in rends if r.get("size_bytes")]
        if not sized:
            unsized += 1
            continue
        under = [r for r in sized if (r.get("height") or 0) <= max_h]
        pick = max(under, key=lambda r: r.get("height") or 0) if under \
            else min(sized, key=lambda r: r["size_bytes"])
        est_video += int(pick["size_bytes"])
        est_audio += int((ls.duration_seconds or 0) * 16_000)   # ~128 kbps m4a

    def gb(n): return n / 1e9

    for label, path in (("corpus volume", corpus_root),
                        ("video archive", Path(str(config.get("media.video_dir") or "")).expanduser()
                         if config.get("media.video_dir") else None)):
        if path is None:
            continue
        if not path.exists():
            notes.append(f"{WARN} {label:<20} {path} is not present (unmounted?) — cannot check space")
            continue
        free = shutil.disk_usage(path).free
        need = gb(est_video) if label == "video archive" else gb(est_audio)
        mark = OK if free / 1e9 > need * 1.3 else BAD
        notes.append(f"{mark} {label:<20} {gb(free):.1f} GB free, ~{need:.1f} GB needed")

    if unsized:
        notes.append(f"{WARN} forecast confidence  {unsized}/{len(media_lessons)} media lessons "
                     "carry no rendition byte size — the estimate above is that much low")
    return notes


def probe_auth(config: Config, lessons: list) -> list[str]:
    """One authenticated request, before a 470-iteration loop discovers the problem the hard way.

    Every local tool is checked before P4 touches the network. No network CREDENTIAL ever was: P5
    verified that a cookie was *configured* and then entered a loop over every lesson. A dead
    session therefore produced N identical failures instead of one, and a 403 caused by a missing
    Referer or a default user-agent looks exactly like an expired cookie from inside that loop.
    """
    notes = []
    cookie = config.cookie_header()
    if not cookie:
        var = config.get("auth.cookie_env_var", "COURSE_COOKIE")
        return [f"{WARN} auth                 no cookie in ${var} — P5 will refuse; set it before capture"]

    target = next((ls.source_url for ls in lessons if ls.source_url), None)
    if not target:
        return [f"{WARN} auth                 no lesson URL in the manifest to probe against"]

    req = urllib.request.Request(target, headers={
        "Cookie": cookie,
        "User-Agent": str(config.get("auth.user_agent") or "Mozilla/5.0"),
        "Referer": str(config.get("auth.referer") or ""),
    })
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            body = resp.read(80_000).decode("utf-8", "replace").lower()
        if any(s in body for s in ("sign in", "log in", "password")) and "logout" not in body:
            notes.append(f"{BAD} auth                 HTTP {resp.status} but the response looks like "
                         "a LOGIN PAGE — the session is not valid")
        else:
            notes.append(f"{OK} auth                 HTTP {resp.status}, response looks like real "
                         "lesson content")
    except urllib.error.HTTPError as e:
        hint = ""
        if e.code == 403:
            hint = ("\n                       A bare 403 with no challenge header is usually the "
                    "User-Agent or the\n                       Referer, NOT the cookie. Set "
                    "auth.user_agent and auth.referer from the\n                       logged-in "
                    "browser's own request before concluding the session is dead.")
        notes.append(f"{BAD} auth                 HTTP {e.code} {e.reason}{hint}")
    except Exception as e:  # noqa: BLE001
        notes.append(f"{BAD} auth                 request failed: {e}")
    return notes


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    add_common_args(parser)
    parser.add_argument("--probe-auth", action="store_true",
                        help="Make one authenticated request to a real lesson URL.")
    args = parser.parse_args()
    resolve_paths(args)
    configure_logging(args.verbose)

    config = Config.load(args.config)
    manifest = load_manifest(args.manifest)
    # Scope-filtered: a corpus that declares a partial scope must be sized, and judged
    # ready, against what it claims to cover — not against the whole course.
    lessons = list(iter_lessons(manifest, config=config))
    all_lessons = list(iter_lessons(manifest))

    print(f"\nPREFLIGHT — {config.get('course.title') or args.corpus_root.name}\n")
    if len(lessons) != len(all_lessons):
        print(f"  [scope] this corpus declares {len(lessons)} of {len(all_lessons)} "
              "lessons in scope; everything below is measured against that.\n")
    for section, notes in (("machine", check_hardware(config)),
                           ("tools", check_tools()),
                           ("disk", check_disk(args.corpus_root, config, lessons)),
                           ("auth", probe_auth(config, lessons) if args.probe_auth else
                            [f"{WARN} auth                 not probed (pass --probe-auth)"])):
        print(f"  [{section}]")
        for n in notes:
            print("  " + n)
        print()

    media = [ls for ls in lessons if ls.expects_media]
    to_transcribe = [ls for ls in lessons if ls.expects_transcript]
    secs = sum(ls.duration_seconds or 0 for ls in to_transcribe)
    print("  [job size]")
    print(f"  {OK} lessons              {len(lessons)} ({len(media)} with media)")
    print(f"  {OK} runtime              {format_timestamp(secs)} to transcribe")
    print("      Captions, where the host has them, cost minutes rather than hours — that is the\n"
          "      single largest wall-time lever in the pipeline, and P6 tries them first by default.")
    print()

    # BLOCKING depends on what is actually left to do. A corpus whose capture phases are complete
    # does not need yt-dlp or a speech-to-text engine, and failing it on their absence would stop a
    # derive-only or validate-only run for no reason — which is how a preflight becomes a step people
    # route around. Phase 11's two dependencies always block, because nothing can be validated
    # without them.
    audio_name = str(config.get("media.audio_filename", "audio.m4a"))
    capture_outstanding = any(
        not (raw_dir(args.corpus_root, ls.slug) / audio_name).exists()
        for ls in lessons if ls.expects_media)
    findings = check_hardware(config) + check_tools() + check_disk(args.corpus_root, config, lessons)
    blocking = [s for s in findings if s.startswith(BAD)]
    if not capture_outstanding:
        deferred = [s for s in blocking if ("yt-dlp" in s or "stt engines" in s)]
        blocking = [s for s in blocking if s not in deferred]
        if deferred:
            print("  [deferred — not blocking]")
            for s in deferred:
                print("  " + s.replace(BAD, WARN, 1))
            print("      Every lesson in scope already has its media, so the capture phases have\n"
                  "      nothing to do. Install these before extending the scope.\n")
    if blocking:
        print(f"  {len(blocking)} blocking problem(s) above. Fix them before continuing.\n")
        return 1
    print("  No blocking problems. Run the Phase 3 pilot next, not the whole course.\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
