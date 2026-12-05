#!/usr/bin/env python3
"""Where is this corpus? — derived on demand, stored nowhere.

Answers, from the filesystem and the manifest alone: how many lessons exist, how many have media, a
transcript, a synthesis; which phase is the next one with work in it; and how big the remaining job
is. Run it on entry to a session, after an interruption, or any time you are about to decide what
to do next.

WHY THIS IS A SCRIPT AND NOT A PARAGRAPH IN THE RUNBOOK.

There was no status command, so the runbook carried the query as prose — a Python heredoc printed
inside a thousand-line document, for a human or an agent to copy out and run. That failed in both
available ways during one real build:

  * It went STALE. An orchestrator read it once, built a worklist, and dispatched fan-out subagents
    against that list after the corpus had moved on. Two agents were sent at lessons that no longer
    needed work, and both improvised rather than stopping.
  * It went SILENTLY WRONG. It hardcoded the lesson-notes path. When the layout changed, both
    `.exists()` calls missed, the `and` short-circuited, and it reported zero lessons outstanding —
    indistinguishable from finished.

A derivation that lives as prose is prose. Only a command is a derivation.

DELIBERATELY NO STATE FILE. A stored progress file is a second source of truth about what is on
disk, written by whichever agent happens to be running at the moment it is most likely to be
interrupted. The first time it disagrees with the filesystem, the agent trusts the file and skips
real work — `should_skip`'s failure mode promoted one level up and made harder to see, because a
stale file looks authoritative in a way a stale directory listing does not. The corpus IS the state.
`courses-index.sh` makes the same choice one altitude up, for the same reason.

Usage:
  python status.py                     # the table
  python status.py --next              # just the next phase with work, for scripting
  python status.py --path "<slug>"     # where that lesson's notes live under the current layout
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from _common import (
    Config,
    NoteLayout,
    add_common_args,
    configure_logging,
    format_timestamp,
    iter_lessons,
    load_manifest,
    raw_dir,
    resolve_paths,
)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    add_common_args(parser)
    parser.add_argument("--next", action="store_true",
                        help="Print only the next phase that has work, and exit.")
    parser.add_argument("--path", metavar="SLUG", default=None,
                        help="Print where SLUG's notes live under the current layout, and exit.")
    args = parser.parse_args()
    resolve_paths(args)
    configure_logging(args.verbose)

    config = Config.load(args.config)
    manifest = load_manifest(args.manifest)
    layout = NoteLayout(args.corpus_root, config, manifest)

    if args.path:
        print(layout.note_dir(args.path))
        return 0

    video_name = str(config.get("media.video_filename", "video.mp4"))
    audio_name = str(config.get("media.audio_filename", "audio.m4a"))
    video_dir_cfg = str(config.get("media.video_dir") or "").strip()
    external = Path(video_dir_cfg).expanduser() if video_dir_cfg else None
    external_ok = external.is_dir() if external else True

    # Scope-filtered, like the gate. Before this, status.py counted against the whole
    # manifest while Phase 11 counted against the declared scope, so the two tools
    # disagreed about the same corpus — one reporting 61 lessons outstanding and the
    # other reporting it complete. Two answers to one question is worse than either.
    lessons = list(iter_lessons(manifest, config=config))
    all_lessons = list(iter_lessons(manifest))
    counts = {k: 0 for k in ("media", "transcript", "synthesis")}
    expects = {"media": 0, "transcript": 0}
    todo: dict[str, list[str]] = {"P4 media": [], "P6 transcripts": [], "P7 synthesis": []}
    remaining_seconds = 0

    for ls in lessons:
        rawd, noted = raw_dir(args.corpus_root, ls.slug), layout.for_lesson(ls)
        has_media = (rawd / audio_name).exists() or (rawd / video_name).exists() or (
            bool(external) and external_ok and (external / f"{ls.slug}{Path(video_name).suffix}").exists())
        has_transcript = (noted / "transcript.md").exists()
        has_synthesis = (noted / "README.md").exists()

        if ls.expects_media:
            expects["media"] += 1
            counts["media"] += has_media
            if not has_media:
                todo["P4 media"].append(ls.slug)
        if ls.expects_transcript:
            expects["transcript"] += 1
            counts["transcript"] += has_transcript
            if not has_transcript:
                todo["P6 transcripts"].append(ls.slug)
                remaining_seconds += ls.duration_seconds or 0
        counts["synthesis"] += has_synthesis
        if not has_synthesis:
            todo["P7 synthesis"].append(ls.slug)

    next_phase = next((p for p, items in todo.items() if items), None)
    if args.next:
        print(next_phase or "complete")
        return 0

    title = config.get("course.title") or args.corpus_root.name
    total_seconds = sum(ls.duration_seconds or 0 for ls in lessons)
    print(f"\n{title}")
    if len(lessons) != len(all_lessons):
        print(f"  scope           PARTIAL — {len(lessons)} of {len(all_lessons)} "
              "lessons declared in course.scope.lesson_numbers")
    print(f"  layout          notes/{layout.notes_dir}/"
          + ("<NN - Module>/<slug>/" if layout.nest else "<slug>/"))
    print(f"  lessons         {len(lessons)}  ({format_timestamp(total_seconds)} of material)")
    print(f"  media           {counts['media']}/{expects['media']}"
          + ("" if external_ok else "   [video volume NOT MOUNTED — video unverifiable]"))
    print(f"  transcripts     {counts['transcript']}/{expects['transcript']}")
    print(f"  syntheses       {counts['synthesis']}/{len(lessons)}")
    concepts = args.corpus_root / "notes" / "concepts"
    n_concepts = len([p for p in concepts.glob("*.md") if p.name != "README.md"]) if concepts.is_dir() else 0
    print(f"  concept pages   {n_concepts}")

    print()
    if next_phase:
        print(f"  NEXT: {next_phase} — {len(todo[next_phase])} lesson(s) outstanding")
        if next_phase == "P6 transcripts" and remaining_seconds:
            print(f"        {format_timestamp(remaining_seconds)} of audio still to transcribe")
        script = {"P4 media": "04_download_media.py", "P6 transcripts": "06_transcribe.py",
                  "P7 synthesis": "07_synthesize.py"}[next_phase]
        print(f"        python _system/scripts/{script} --list-todo    # the exact slugs, one per line")
    else:
        print("  NEXT: nothing outstanding — run 11_validate.py to confirm the corpus is conformant.")
    print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
