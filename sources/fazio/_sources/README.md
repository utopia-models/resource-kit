---
artifact_type: note
role: directory_index
status: pending
version: 0.1
tenant: personal
created: 2026-09-09
updated: 2026-09-09
tags: [directory-index, raw-ingest, immutable]
---

# Raw Source Ingest (Immutable)

Per OCP §22.4 (Paperclip subsumption), this directory holds the immutable raw ingest that backs every `note` of `type: source` under [[../notes/course/README|notes/course]]. **Never edit files here by hand.** Only the download and transcription scripts write here.

Contents per lesson:

```
<slug>/
├── video.mp4              ← the watchable archive copy; gitignored (heavy), kept on disk
├── audio.m4a              ← extracted from video.mp4 locally with ffmpeg stream-copy (NOT a second download); gitignored
├── captions.vtt           ← only when the host provided real captions; kept in git (small, ground truth)
├── transcript-raw.json    ← speech-to-text output when captions were unavailable; kept in git as ground truth
└── page-snapshot.html     ← gitignored, kept locally for debugging the extraction
```

`video.mp4` is the reason this directory is large on disk. It is deliberately excluded from git — it is regenerable at any time from `_system/manifest.json` (which records the source URL for every lesson), so losing the local copy is never a loss of data, only a re-download.

If we need to re-transcribe (e.g., switch to a better speech-to-text model) or re-synthesize (iterate on the prompt), we delete the corresponding derived file under `notes/course/<NN - Module>/<slug>/` and re-run the relevant phase. The raw ingest is the source of truth.
