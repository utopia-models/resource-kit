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
  path: /Volumes/Seagate/AI Assisted Agency/010 - 1 - Who is Mario Lanzarotti.mp4
  volume: /Volumes/Seagate
  size_bytes: 43623675
  present_at_write_time: true
lesson:
  lesson_number: 10
  slug: 010 - 1 - Who is Mario Lanzarotti
tags: [ai-assisted-agency, client-ascension, media-pointer, external-storage]
---

# 010 - 1 - Who is Mario Lanzarotti — video location

The video for this lesson is **not** stored in the corpus. It lives on external storage:

```
/Volumes/Seagate/AI Assisted Agency/010 - 1 - Who is Mario Lanzarotti.mp4
```

Size: 41.6 MB. Everything else for this lesson — extracted audio, captions or transcript,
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
python _system/scripts/04_download_media.py --only "010 - 1 - Who is Mario Lanzarotti" --force
```

Nothing downstream depends on the video file. The audio was extracted from it at download time and
the transcript came from the audio or from host captions, so a missing video costs you the ability
to rewatch, not any part of the corpus.
