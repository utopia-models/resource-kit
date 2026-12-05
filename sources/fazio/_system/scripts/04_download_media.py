#!/usr/bin/env python3
"""Phase 4 (Media) — fetch one video per lesson, then derive its audio track locally.

Produces, for every lesson that expects media:
    _sources/<slug>/<media.video_filename>   (watchable offline archive)
    _sources/<slug>/<media.audio_filename>   (transcription input for Phase 6)

The load-bearing rule of this phase: **the media is fetched exactly once.** yt-dlp downloads
the video; the audio is then produced from that local file with an ffmpeg stream copy. There
is no second network request for the audio, ever. The reference implementation this script
was adapted from downloaded audio-only and therefore had to re-download if the operator later
wanted a watchable copy; that is the defect being fixed here.

Host-agnostic by construction. The host is a VALUE in `lessons[].video.host`, the Referer a
VALUE in `auth.referer`, the quality cap a VALUE in `media.max_height`. Nothing about any
particular course, publisher, platform, or vendor hostname appears in this file.

Resumable: a lesson whose expected outputs already exist is skipped unless --force is passed.
The two outputs are tracked independently, so a run killed between the download and the
ffmpeg step resumes by extracting audio from the video already on disk — it does not
re-download.

Usage:
  python 04_download_media.py                              # all lessons, skip existing
  python 04_download_media.py --only "01 - Introduction"   # one lesson (Phase 3 pilot)
  python 04_download_media.py --force                      # re-fetch + re-extract everything
  python 04_download_media.py --dry-run -v                 # print the exact commands
"""
from __future__ import annotations

import argparse
import atexit
import logging
import shutil
import subprocess
import sys
import time
from pathlib import Path

from _common import (
    Config,
    Lesson,
    NoteLayout,
    PhaseLock,
    VideoRef,
    add_common_args,
    configure_logging,
    ensure_dirs,
    frontmatter,
    iter_lessons,
    load_manifest,
    print_todo,
    raw_dir,
    resolve_paths,
    should_skip,
)


# ---------------------------------------------------------------------------
# Platform URL conventions
# ---------------------------------------------------------------------------

# A lookup table of PLATFORM CONVENTIONS, keyed on the host VALUE that the manifest reports in
# `lessons[].video.host`. This is explicitly NOT course identity: no entry here names a course,
# a publisher, an instructor, or a course-specific hostname, and adding a row does not make this
# script specific to any one course. It exists because a bare `media_id` is meaningless without
# knowing which player it belongs to, and these embed-URL shapes are stable public facts about
# each video platform.
#
# Hosts that serve progressive files (e.g. "html5") deliberately have no entry — for those the
# manifest is expected to carry `direct_url`, which wins over this table anyway.
HOST_URL_TEMPLATES: dict[str, str] = {
    "vimeo": "https://player.vimeo.com/video/{media_id}",
    "youtube": "https://www.youtube.com/watch?v={media_id}",
    "wistia": "https://fast.wistia.net/embed/iframe/{media_id}",
    "loom": "https://www.loom.com/share/{media_id}",
    "mux": "https://stream.mux.com/{media_id}.m3u8",
}

# Suffix for in-progress ffmpeg output. ffmpeg picks its container from the extension, so the
# real extension has to stay last. Writing to a partial name and renaming on success is what
# keeps the skip-if-exists check honest: a half-written audio file must never look finished.
PARTIAL_MARKER = ".partial"


# ---------------------------------------------------------------------------
# Preflight
# ---------------------------------------------------------------------------

def check_tools() -> None:
    """Verify yt-dlp + ffmpeg + ffprobe are on PATH before touching the network.

    ffmpeg is required even in audio-only mode because yt-dlp itself needs it to mux separate
    video and audio streams, which is the common case on every adaptive-streaming host.
    """
    missing: list[str] = []
    for tool in ("yt-dlp", "ffmpeg", "ffprobe"):
        if shutil.which(tool) is None:
            missing.append(tool)
        else:
            try:
                out = subprocess.run([tool, "-version" if tool != "yt-dlp" else "--version"],
                                     capture_output=True, text=True, check=True)
                logging.debug("%s: %s", tool, (out.stdout or "").strip().splitlines()[0])
            except (subprocess.CalledProcessError, OSError, IndexError):
                logging.debug("%s found but version probe failed (continuing).", tool)

    if missing:
        logging.error(
            "Missing required tool(s): %s\n"
            "  Install hints (macOS / Homebrew):\n"
            "    yt-dlp          ->  brew install yt-dlp     (or: pip install -U yt-dlp)\n"
            "    ffmpeg/ffprobe  ->  brew install ffmpeg",
            ", ".join(missing),
        )
        sys.exit(1)


# ---------------------------------------------------------------------------
# URL resolution
# ---------------------------------------------------------------------------

def resolve_media_url(video: VideoRef) -> tuple[str | None, str]:
    """Pick the most durable URL yt-dlp can work with.

    Returns (url, how) on success, or (None, reason) when nothing is resolvable. Priority order
    matters: the earlier entries are less likely to have expired or to need an extra page fetch.
    """
    if video.direct_url:
        return video.direct_url, "direct_url"

    if video.hls_master_url:
        return video.hls_master_url, "hls_master_url"

    if video.host and video.media_id:
        template = HOST_URL_TEMPLATES.get(video.host.strip().lower())
        if template:
            return template.format(media_id=video.media_id), f"host:{video.host}"
        if video.page_url:
            # Unknown host, but yt-dlp's generic extractor is good at finding an embed on a page.
            return video.page_url, f"page_url (no URL template for host '{video.host}')"
        return None, (f"host '{video.host}' has no URL template in HOST_URL_TEMPLATES and the "
                      f"lesson carries no page_url — add a template or a page_url to the manifest")

    if video.page_url:
        return video.page_url, "page_url (generic extractor)"

    return None, "manifest has no direct_url, hls_master_url, host+media_id, or page_url"


# ---------------------------------------------------------------------------
# yt-dlp
# ---------------------------------------------------------------------------

def video_format_selector(max_height: int) -> str:
    """Prefer H.264 + AAC in mp4 (universally playable, and AAC stream-copies into m4a),
    then degrade gracefully so a download never simply fails.

    The last two alternatives drop the height filter, because some hosts report no height at all
    and a slightly-wrong file beats no file. But they ask for the *worst* available rather than
    the best, and that asymmetry is deliberate and load-bearing:

    A lesson whose smallest rendition is already above the cap matches none of the capped
    branches and falls through. If the uncapped fallback said `bv*+ba`, it would hand back the
    single LARGEST thing the host offers — which on hosts that expose an untranscoded master is
    the source file. One real course lesson measured 3.58 GB that way, against 197 MB for its
    720p rendition; across a few hundred lessons that is the difference between tens of
    gigabytes and a terabyte.

    So when the cap cannot be honored, fail toward the smallest file rather than the biggest.
    The operator set a cap to bound disk usage; honoring that intent in the failure case matters
    more than squeezing out quality on the handful of lessons that have no small rendition.
    `media.max_height` is a ceiling, never a target.
    """
    h = int(max_height)
    return (
        f"bv*[vcodec^=avc1][height<={h}]+ba[acodec^=mp4a]/"
        f"b[vcodec^=avc1][height<={h}][acodec^=mp4a]/"
        f"bv*[height<={h}]+ba/"
        f"b[height<={h}]/"
        f"wv*+ba/"
        f"w"
    )


def audio_format_selector() -> str:
    """Audio-only selector. m4a/AAC first so the file matches `media.audio_filename` without a
    re-encode; `ba`/`b` at the end so a host with only Opus or only muxed streams still works."""
    return "ba[ext=m4a]/ba[acodec^=mp4a]/ba/b"


def build_ytdlp_cmd(url: str, target: Path, fmt: str, config: Config, *,
                    merge_mp4: bool, verbose: bool) -> list[str]:
    """Assemble the yt-dlp invocation. Every auth/quality decision comes from config."""
    cmd: list[str] = [
        "yt-dlp",
        "--no-playlist",          # a player/embed URL occasionally resolves to a channel or album
        "--retries", "5",
        "--fragment-retries", "10",
        "-f", fmt,
        "-o", str(target),
    ]
    if merge_mp4:
        cmd += ["--merge-output-format", "mp4"]
    if not verbose:
        cmd.append("--no-warnings")

    referer = config.get("auth.referer")
    if referer:
        # --add-headers is the documented form. `--referer` also exists but is a hidden option,
        # so it is not safe to depend on across yt-dlp versions.
        cmd += ["--add-headers", f"Referer:{referer}"]

    user_agent = config.get("auth.user_agent")
    if user_agent:
        cmd += ["--user-agent", str(user_agent)]

    jar = config.get("auth.cookie_jar_path")
    if jar:
        cmd += ["--cookies", str(jar)]

    cookie = config.cookie_header()
    if cookie:
        # Passing a raw Cookie header covers hosts the jar does not. When both are configured the
        # jar wins for the domains it covers; yt-dlp folds this header into its cookie store.
        cmd += ["--add-headers", f"Cookie:{cookie}"]

    return cmd + [url]


def _redacted(cmd: list[str]) -> str:
    """Command line safe to log — a session cookie is a credential and must never hit a logfile."""
    out: list[str] = []
    for part in cmd:
        if part.startswith("Cookie:"):
            out.append("Cookie:<redacted>")
        else:
            out.append(part)
    return " ".join(out)


def _settle_output(target: Path) -> Path | None:
    """Return the file yt-dlp actually produced, normalized to `target`.

    yt-dlp usually honors the extension in -o, but when it cannot produce the requested container
    it writes a different one. Downstream phases address this file by the configured
    `media.video_filename`, so we rename it into place and say loudly that we did. The bytes are
    untouched — ffmpeg/ffprobe detect the real container from content, so transcription still
    works; only a strict player might object to the extension.
    """
    if target.exists():
        return target

    candidates = [
        p for p in target.parent.glob(target.stem + ".*")
        if p.is_file()
        and PARTIAL_MARKER not in p.name
        and p.suffix not in (".part", ".ytdl", ".temp")
    ]
    if not candidates:
        return None
    produced = max(candidates, key=lambda p: p.stat().st_size)
    logging.warning(
        "yt-dlp wrote %s, not the configured %s — the host had no mp4-compatible rendition. "
        "Renaming so downstream phases find it; the real container may differ from the "
        "extension, which ffmpeg tolerates but a strict player may not.",
        produced.name, target.name,
    )
    produced.replace(target)
    return target


def run_download(url: str, target: Path, fmt: str, config: Config, *,
                 merge_mp4: bool, dry_run: bool, verbose: bool) -> bool:
    """One download = one subprocess, so a single dead video cannot kill a 90-lesson run."""
    cmd = build_ytdlp_cmd(url, target, fmt, config, merge_mp4=merge_mp4, verbose=verbose)
    if dry_run:
        logging.info("DRY-RUN would execute: %s", _redacted(cmd))
        return True

    logging.debug("Running: %s", _redacted(cmd))
    try:
        subprocess.run(cmd, check=True, capture_output=True, text=True)
    except subprocess.CalledProcessError as e:
        logging.error("yt-dlp failed for %s: %s", url, (e.stderr or "").strip()[-1500:])
        return False

    if _settle_output(target) is None:
        logging.error("yt-dlp reported success but no output file appeared at %s", target)
        return False
    return True


# ---------------------------------------------------------------------------
# ffmpeg — local audio derivation (never a second network request)
# ---------------------------------------------------------------------------

def probe_audio_codec(video_path: Path) -> str | None:
    """Codec name of the first audio stream, or None if it cannot be determined."""
    cmd = [
        "ffprobe", "-v", "error",
        "-select_streams", "a:0",
        "-show_entries", "stream=codec_name",
        "-of", "default=noprint_wrappers=1:nokey=1",
        str(video_path),
    ]
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, check=True)
    except (subprocess.CalledProcessError, OSError) as e:
        logging.debug("ffprobe failed on %s: %s", video_path, e)
        return None
    codec = (out.stdout or "").strip().splitlines()
    return codec[0].strip().lower() if codec else None


def extract_audio(video_path: Path, audio_path: Path, *, dry_run: bool) -> bool:
    """Derive the audio track from the local video file.

    Stream-copy when the source audio is already AAC — that is the whole point of preferring
    avc1+mp4a in the format selector. When it is not (Opus, AC-3, Vorbis: none of which belong
    in an m4a container), re-encode to AAC. Either way this is purely local work.
    """
    codec = None if dry_run else probe_audio_codec(video_path)

    if dry_run:
        audio_args = ["-c:a", "copy"]
        mode = "copy (assumed; cannot probe in --dry-run)"
    elif codec == "aac":
        audio_args = ["-c:a", "copy"]
        mode = "stream-copy (source is aac)"
    elif codec is None:
        # Unknown codec: re-encoding always yields a valid m4a, a bad stream-copy does not.
        audio_args = ["-c:a", "aac", "-b:a", "160k"]
        mode = "re-encode to aac (source codec unknown)"
    else:
        audio_args = ["-c:a", "aac", "-b:a", "160k"]
        mode = f"re-encode to aac (source is {codec}, not m4a-compatible)"

    partial = audio_path.with_name(audio_path.stem + PARTIAL_MARKER + audio_path.suffix)
    cmd = [
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
        "-i", str(video_path),
        "-vn", "-sn",            # drop video and subtitle streams
        "-map", "0:a:0",         # first audio stream only
        *audio_args,
        str(partial),
    ]

    if dry_run:
        logging.info("DRY-RUN would execute [%s]: %s", mode, " ".join(cmd))
        return True

    logging.info("  extracting audio — %s", mode)
    logging.debug("Running: %s", " ".join(cmd))
    try:
        subprocess.run(cmd, check=True, capture_output=True, text=True)
    except subprocess.CalledProcessError as e:
        logging.error("ffmpeg audio extraction failed for %s: %s",
                      video_path, (e.stderr or "").strip()[-1500:])
        partial.unlink(missing_ok=True)
        return False

    if not partial.exists() or partial.stat().st_size == 0:
        logging.error("ffmpeg produced no audio for %s", video_path)
        partial.unlink(missing_ok=True)
        return False

    partial.replace(audio_path)
    return True


# ---------------------------------------------------------------------------
# Disk guard
# ---------------------------------------------------------------------------

def _human(n: float) -> str:
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if abs(n) < 1024 or unit == "TB":
            return f"{n:.1f} {unit}"
        n /= 1024
    return f"{n:.1f} TB"


def forecast_bytes(lessons: list[Lesson], max_height: int) -> tuple[int, int]:
    """(forecast_bytes, lessons_with_no_size_info).

    For each lesson, the rendition we expect to fetch is the LARGEST one at or below the height
    cap, so its `size_bytes` is the per-lesson estimate. Renditions that report no size are
    invisible to the forecast — hence the second return value, which tells the operator how much
    of the total is guesswork.
    """
    total = 0
    unknown = 0
    for lesson in lessons:
        rends = [r for r in (lesson.video.renditions or []) if r.get("size_bytes")]
        under_cap = [
            int(r["size_bytes"]) for r in rends
            if r.get("height") is None or int(r["height"]) <= max_height
        ]
        if under_cap:
            total += max(under_cap)
        elif rends:
            # Nothing at or below the cap. The selector's uncapped fallback will take the
            # SMALLEST available (see video_format_selector), so forecast that — not zero.
            # Treating these lessons as "unknown" would make the forecast silently omit exactly
            # the lessons most likely to be oversized, which is the worst possible blind spot
            # for a guard whose whole job is predicting disk usage.
            total += min(int(r["size_bytes"]) for r in rends)
        else:
            unknown += 1
    return total, unknown


def resolve_video_dir(config: Config, corpus_root: Path) -> tuple[Path | None, str]:
    """Where video files go. Returns (external_dir | None, human description).

    `media.video_dir` lets the heavy artifact live off the boot volume — an external drive, a NAS
    mount — while everything else (audio, captions, transcripts, notes) stays in the corpus. Video
    is the only artifact big enough to justify the split: on a real course it is ~35 GB against
    ~7 GB for audio and a few MB of markdown.

    Returns None when unset, in which case video stays in `_sources/<slug>/` as normal.
    """
    raw = config.get("media.video_dir")
    if not raw:
        return None, "corpus (_sources/<slug>/)"
    return Path(str(raw)).expanduser(), str(raw)


def verify_external_dir(video_dir: Path, dry_run: bool) -> bool:
    """Refuse to write video to an external path whose volume is not actually mounted.

    This check is the whole reason `media.video_dir` is safe to use. On macOS an unmounted volume
    leaves an empty, WRITABLE directory at its mountpoint — so `/Volumes/Drive/...` silently
    resolves to the boot disk when the drive is unplugged. Without this guard, a full run with the
    drive detached would quietly write tens of gigabytes to the very disk the setting exists to
    protect, and skip-if-exists would then treat those files as done.

    Heuristic, deliberately: if the configured path sits under a mount root (/Volumes on macOS,
    /media or /mnt on Linux), require that the VOLUME directory itself is a real mount point.
    """
    parts = video_dir.resolve().parts
    for mount_root in ("/Volumes", "/media", "/mnt"):
        root = Path(mount_root)
        try:
            rel = video_dir.resolve().relative_to(root)
        except ValueError:
            continue
        if not rel.parts:
            continue
        volume = root / rel.parts[0]
        if not volume.is_mount() and not (volume.exists() and any(volume.iterdir())):
            logging.error(
                "media.video_dir points at %s but %s is not mounted.\n"
                "  Mount the volume and re-run. Refusing to proceed: writing here now would put\n"
                "  the video on the boot disk instead, and skip-if-exists would later treat those\n"
                "  files as complete.",
                video_dir, volume,
            )
            return False
        break

    if not dry_run:
        try:
            video_dir.mkdir(parents=True, exist_ok=True)
            probe = video_dir / ".write-probe"
            probe.touch()
            probe.unlink()
        except OSError as e:
            logging.error("media.video_dir %s is not writable: %s", video_dir, e)
            return False
    logging.info("Video destination: %s (%d parts resolved)", video_dir, len(parts))
    return True


def _volume_of(path: Path) -> str:
    """Best-effort mount point for `path`, so a pointer note names the drive to plug in."""
    p = Path(path).resolve()
    for root in ("/Volumes", "/media", "/mnt"):
        try:
            rel = p.relative_to(root)
        except ValueError:
            continue
        if rel.parts:
            return f"{root}/{rel.parts[0]}"
    while p != p.parent and not p.is_mount():
        p = p.parent
    return str(p)


POINTER_FILENAME = "video.md"


def write_video_pointer(note_target: Path, video_path: Path, lesson: Lesson,
                        config: Config, dry_run: bool) -> None:
    """Leave a signpost in _sources/<slug>/ saying where the video actually lives.

    Without this, the corpus silently lies: `_sources/<slug>/` holds audio and captions, and a
    reader looking for the video finds nothing and has no way to know whether it was never
    downloaded or simply lives elsewhere. The pointer makes the split self-documenting on disk
    rather than only in config.
    """
    if dry_run:
        return
    size = video_path.stat().st_size if video_path.exists() else None
    extra = {
        "video": {
            "path": str(video_path),
            # The mount point, not the filesystem root — `Path.anchor` is always "/" on POSIX and
        # tells a reader nothing about which drive to plug in.
        "volume": _volume_of(video_path),
            "size_bytes": size,
            "present_at_write_time": video_path.exists(),
        },
        "lesson": {"lesson_number": lesson.lesson_number, "slug": lesson.slug},
    }
    fm = frontmatter("media_pointer", config, artifact_type="note", type_="source",
                     extra=extra, tags=["media-pointer", "external-storage"])
    human_size = _human(size) if size else "unknown"
    body = f"""
# {lesson.slug} — video location

The video for this lesson is **not** stored in the corpus. It lives on external storage:

```
{video_path}
```

Size: {human_size}. Everything else for this lesson — extracted audio, captions or transcript,
and the synthesis — is in the corpus as normal.

## Why

Video is the only artifact large enough to be worth keeping off the boot volume; a full course
runs to tens of gigabytes of it against a few gigabytes of everything else combined. The location
is set by `media.video_dir` in `course.config.json`, and changing it moves where future downloads
land — it does not move files already written.

## If the file is not there

The external volume may simply not be mounted. Mount it and look again before concluding anything
is missing. If it is genuinely gone, the video is regenerable: re-run Phase 4 for this lesson with

```bash
python _system/scripts/04_download_media.py --only "{lesson.slug}" --force
```

Nothing downstream depends on the video file. The audio was extracted from it at download time and
the transcript came from the audio or from host captions, so a missing video costs you the ability
to rewatch, not any part of the corpus.
""".rstrip() + "\n"
    note_target.write_text(fm + "\n" + body)


def disk_guard(corpus_root: Path, lessons: list[Lesson], max_height: int,
               video_dir: Path | None = None) -> None:
    """Warn loudly — but do not abort — when the forecast does not comfortably fit.

    Not a hard stop by design: the operator may have just freed space, may be writing to an
    external volume, or may accept a partial run. Skip-if-exists makes a run that dies on a full
    disk safe to resume after freeing space, so refusing to start would cost more than it saves.
    """
    forecast, unknown = forecast_bytes(lessons, max_height)
    # The extracted audio is a second copy of bytes already counted inside the video, so add a
    # modest headroom factor rather than pretending extraction is free.
    forecast = int(forecast * 1.10)

    # Check free space on the volume that will actually hold the VIDEO. When media.video_dir
    # sends video to an external drive, measuring the boot disk answers the wrong question in
    # both directions: it can warn about a corpus volume that will only receive audio, or stay
    # silent while the external drive fills.
    target_vol = video_dir if video_dir is not None else corpus_root
    try:
        free = shutil.disk_usage(target_vol).free
    except OSError as e:
        logging.debug("Could not read free space for %s: %s", target_vol, e)
        return

    note = f" ({unknown} lesson(s) report no rendition sizes and are NOT in this figure)" if unknown else ""
    where = f" on {target_vol}" if video_dir is not None else ""
    logging.info("Disk forecast: ~%s for %d lesson(s) at <=%dp; %s free%s%s",
                 _human(forecast), len(lessons), max_height, _human(free), where, note)

    if video_dir is not None:
        # Audio still lands in the corpus, so the boot volume is not off the hook — it just needs
        # far less. Report it separately rather than folding two volumes into one number.
        try:
            corpus_free = shutil.disk_usage(corpus_root).free
            audio_est = int(forecast / 1.10 * 0.14)
            logging.info("  corpus volume holds audio only: ~%s needed, %s free",
                         _human(audio_est), _human(corpus_free))
            if audio_est > corpus_free * 0.80:
                logging.warning("DISK GUARD — extracted audio (~%s) may not fit the %s free "
                                "on the corpus volume.", _human(audio_est), _human(corpus_free))
        except OSError:
            pass

    if forecast > free * 0.80:
        logging.warning(
            "DISK GUARD — forecast ~%s exceeds 80%% of the %s free on %s.\n"
            "  Lower media.max_height in course.config.json (e.g. 720 -> 480), point\n"
            "  media.video_dir at a larger volume, set media.keep_video=false for audio-only,\n"
            "  or free space before the full run.\n"
            "  Proceeding anyway; the run is resumable if it hits a full disk.",
            _human(forecast), _human(free), target_vol,
        )


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    add_common_args(parser)
    args = parser.parse_args()
    resolve_paths(args)
    configure_logging(args.verbose)
    # --list-todo is a read-only query answered from the filesystem. It must not require the
    # prerequisites a real run needs (a toolchain, a session cookie, a model id) — an agent
    # asks what is left BEFORE setting those up, and a worklist query that errors out is a
    # worklist query nobody uses, which puts us back to hand-written lists.
    if not args.list_todo:
        check_tools()

    config = Config.load(args.config)
    manifest = load_manifest(args.manifest)
    layout = NoteLayout(args.corpus_root, config, manifest)

    keep_video = bool(config.get("media.keep_video", True))
    max_height = int(config.get("media.max_height", 720))

    # Where video lands. None = inside the corpus, as normal.
    video_dir, video_dest_desc = resolve_video_dir(config, args.corpus_root)
    # The unmounted-volume refusal is exactly right for a real run and wrong for a query: asking
    # what is left to download must work whether or not the archive volume happens to be
    # attached, which is the normal state between runs.
    if video_dir is not None and keep_video and not args.list_todo:
        if not verify_external_dir(video_dir, args.dry_run):
            return 2
    write_pointer = bool(config.get("media.video_pointer_note", True))
    audio_only_fallback = bool(config.get("media.audio_only_fallback", True))
    video_filename = str(config.get("media.video_filename", "video.mp4"))
    audio_filename = str(config.get("media.audio_filename", "audio.m4a"))
    sleep_seconds = float(config.get("media.sleep_between_downloads_seconds", 0) or 0)

    lessons = list(iter_lessons(manifest, only=args.only, config=config))
    if args.list_todo:
        # The target must be the REAL destination. When media.video_dir is set, video does not live
        # under _sources/ at all, so checking there reports every lesson as outstanding — and acting
        # on that would re-download the entire course over an archive that is already complete.
        # Same blindness the P11 coverage check had: audio-in-_sources is not evidence about video.
        if video_dir is not None:
            if not video_dir.is_dir():
                logging.error(
                    "media.video_dir (%s) is not mounted, so what is already downloaded cannot be "
                    "determined. Refusing to guess — mount the volume and re-run. Reporting every "
                    "lesson as outstanding here would invite a full re-download of a complete "
                    "archive.", video_dir)
                return 2
            suffix = Path(str(config.get("media.video_filename", "video.mp4"))).suffix
            target_of = lambda ls: video_dir / f"{ls.slug}{suffix}"
        else:
            video_name = str(config.get("media.video_filename", "video.mp4"))
            target_of = lambda ls: raw_dir(args.corpus_root, ls.slug) / video_name
        return print_todo(lessons, target_of, phase="P4 media",
                          applies=lambda ls: ls.expects_media)

    lock = PhaseLock(args.corpus_root, "P4 media").__enter__()
    atexit.register(lock.__exit__, None, None, None)
    if not lessons:
        logging.warning("No lessons to process (only=%s).", args.only)
        return 0

    logging.info("Phase 4 — Media. %d lesson(s) to process. keep_video=%s max_height=%dp",
                 len(lessons), keep_video, max_height)

    # Forecast only on a full run, and only when video is being kept — audio-only footprints are
    # roughly an order of magnitude smaller and the rendition sizes would produce false alarms.
    if not args.only:
        if keep_video:
            disk_guard(args.corpus_root, [l for l in lessons if l.expects_media],
                       max_height, video_dir if keep_video else None)
        else:
            logging.info("keep_video=false — skipping the disk forecast (audio-only footprint).")

    stats = {"downloaded": 0, "audio_extracted": 0, "skipped": 0,
             "failed": 0, "no_media": 0, "locked": 0}
    fallbacks = 0

    for lesson in lessons:
        # Locked first: `expects_media` is also False for a locked lesson, and conflating the two
        # would hide "the operator does not have access" behind "this lesson has no video".
        if lesson.locked:
            logging.info("[%s] Locked in the manifest — no media to fetch.", lesson.slug)
            stats["locked"] += 1
            continue

        if not lesson.expects_media:
            logging.info("[%s] content_type=%s, no media reference. Skipping.",
                         lesson.slug, lesson.content_type)
            stats["no_media"] += 1
            continue

        url, how = resolve_media_url(lesson.video)
        if not url:
            logging.warning("[%s] Unresolvable media: %s", lesson.slug, how)
            stats["no_media"] += 1
            continue

        # --dry-run must not touch the filesystem at all, so the mkdir is conditional. Path
        # computation below is pure, so the printed commands are still the real ones.
        if not args.dry_run:
            ensure_dirs(args.corpus_root, lesson.slug, layout)
        dest = raw_dir(args.corpus_root, lesson.slug)
        audio_target = dest / audio_filename
        # Audio always stays in the corpus. Video goes external when media.video_dir is set —
        # named by slug and kept flat, so the drive sorts in lesson order and is browsable by a
        # human who just wants to watch something.
        if video_dir is not None:
            video_target = video_dir / f"{lesson.slug}{Path(video_filename).suffix}"
        else:
            video_target = dest / video_filename

        # ---- audio-only mode: one download, no ffmpeg step -------------------
        if not keep_video:
            if should_skip(audio_target, args.force):
                logging.info("[%s] %s exists, skip.", lesson.slug, audio_filename)
                stats["skipped"] += 1
                continue
            logging.info("[%s] downloading audio via %s -> %s", lesson.slug, how, audio_filename)
            ok = run_download(url, audio_target, audio_format_selector(), config,
                              merge_mp4=False, dry_run=args.dry_run, verbose=args.verbose)
            stats["downloaded" if ok else "failed"] += 1
            if ok and sleep_seconds and not args.dry_run:
                time.sleep(sleep_seconds)
            continue

        # ---- video mode: download video, then derive audio locally -----------
        # The two outputs are checked independently so a run interrupted between the download and
        # the ffmpeg step resumes by extracting from the video already on disk.
        have_video = video_target.exists() and not args.force
        have_audio = audio_target.exists() and not args.force

        if have_video and have_audio:
            logging.info("[%s] %s + %s exist, skip.", lesson.slug, video_filename, audio_filename)
            # Still (re)write the pointer: a skipped lesson whose video moved to external storage
            # must not be left without a signpost, or re-running would never backfill one.
            if video_dir is not None and write_pointer:
                write_video_pointer(dest / POINTER_FILENAME, video_target, lesson,
                                    config, args.dry_run)
            stats["skipped"] += 1
            continue

        if not have_video:
            logging.info("[%s] downloading video via %s -> %s", lesson.slug, how, video_filename)
            ok = run_download(url, video_target, video_format_selector(max_height), config,
                              merge_mp4=True, dry_run=args.dry_run, verbose=args.verbose)
            if not ok and audio_only_fallback and have_audio:
                # A lesson whose video is permanently unavailable would otherwise re-fetch its
                # audio on every single run: "audio present, video absent" is exactly the state
                # an earlier fallback leaves behind, and it is indistinguishable from a fresh
                # start. One cheap failed video attempt per run is acceptable; re-downloading
                # the audio is not.
                logging.warning(
                    "[%s] video download failed again; %s is already present from an earlier "
                    "audio-only fallback — leaving it as is.", lesson.slug, audio_filename
                )
                stats["skipped"] += 1
                continue

            if not ok and audio_only_fallback:
                # Video failed (DRM, a broken rendition ladder, a host yt-dlp only partly
                # supports). Transcription only needs audio, so try that before giving up —
                # a lesson with a synthesis and no archive copy beats a missing lesson.
                logging.warning("[%s] video download failed; retrying audio-only.", lesson.slug)
                ok = run_download(url, audio_target, audio_format_selector(), config,
                                  merge_mp4=False, dry_run=args.dry_run, verbose=args.verbose)
                if ok:
                    fallbacks += 1
                    stats["downloaded"] += 1
                    logging.warning("[%s] audio-only fallback succeeded — no %s for this lesson.",
                                    lesson.slug, video_filename)
                    if sleep_seconds and not args.dry_run:
                        time.sleep(sleep_seconds)
                    continue
            if not ok:
                stats["failed"] += 1
                continue
            stats["downloaded"] += 1
            have_video = True
            if video_dir is not None and write_pointer:
                write_video_pointer(dest / POINTER_FILENAME, video_target, lesson,
                                    config, args.dry_run)
            if sleep_seconds and not args.dry_run:
                time.sleep(sleep_seconds)

        if not have_audio:
            if extract_audio(video_target, audio_target, dry_run=args.dry_run):
                stats["audio_extracted"] += 1
            else:
                stats["failed"] += 1

    logging.info(
        "Phase 4 done. downloaded=%d audio_extracted=%d skipped=%d failed=%d no_media=%d locked=%d",
        stats["downloaded"], stats["audio_extracted"], stats["skipped"],
        stats["failed"], stats["no_media"], stats["locked"],
    )
    if fallbacks:
        logging.warning("%d lesson(s) have audio only (video download failed). "
                        "Transcription will work; the offline archive is incomplete.", fallbacks)

    return 0 if stats["failed"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
