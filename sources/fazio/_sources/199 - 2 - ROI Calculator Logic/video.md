---
artifact_type: note
type: source
role: media_pointer
status: active
version: 1.0
tenant: personal
created: 2026-09-10
updated: 2026-09-10
video:
  path: /Volumes/Seagate/AI Assisted Agency/199 - 2 - ROI Calculator Logic.mp4
  volume: /Volumes/Seagate
  size_bytes: 24498658
  present_at_write_time: true
lesson:
  lesson_number: 199
  slug: 199 - 2 - ROI Calculator Logic
tags: [ai-assisted-agency, client-ascension, media-pointer, external-storage]
---

# 199 - 2 - ROI Calculator Logic — video location

The video for this lesson is **not** stored in the corpus. It lives on external storage:

```
/Volumes/Seagate/AI Assisted Agency/199 - 2 - ROI Calculator Logic.mp4
```

Size: 23.4 MB. Everything else for this lesson — extracted audio, captions or transcript,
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
python _system/scripts/04_download_media.py --only "199 - 2 - ROI Calculator Logic" --force
```

Nothing downstream depends on the video file. The audio was extracted from it at download time and
the transcript came from the audio or from host captions, so a missing video costs you the ability
to rewatch, not any part of the corpus.
