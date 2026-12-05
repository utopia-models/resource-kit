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
  path: "/Volumes/Seagate/AI Assisted Agency/468 - \"How To Turn $3k Ecom Clients Into $100k+ Relationships\" Guest Coaching Call with Andrej Tumachowitsch.mp4"
  volume: /Volumes/Seagate
  size_bytes: 385717259
  present_at_write_time: true
lesson:
  lesson_number: 468
  slug: "468 - \"How To Turn $3k Ecom Clients Into $100k+ Relationships\" Guest Coaching Call with Andrej Tumachowitsch"
tags: [ai-assisted-agency, client-ascension, media-pointer, external-storage]
---

# 468 - How To Turn $3k Ecom Clients Into $100k+ Relationships Guest Coaching Call with Andrej Tumachowitsch — video location

The video for this lesson is **not** stored in the corpus. It lives on external storage:

```
/Volumes/Seagate/AI Assisted Agency/468 - How To Turn $3k Ecom Clients Into $100k+ Relationships Guest Coaching Call with Andrej Tumachowitsch.mp4
```

Size: 367.8 MB. Everything else for this lesson — extracted audio, captions or transcript,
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
python _system/scripts/04_download_media.py --only "468 - How To Turn $3k Ecom Clients Into $100k+ Relationships Guest Coaching Call with Andrej Tumachowitsch" --force
```

Nothing downstream depends on the video file. The audio was extracted from it at download time and
the transcript came from the audio or from host captions, so a missing video costs you the ability
to rewatch, not any part of the corpus.
