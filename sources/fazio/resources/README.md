---
artifact_type: note
role: directory_index
status: pending
version: 0.1
tenant: personal
created: 2026-09-09
updated: 2026-09-09
tags: [directory-index, resources, links, client-ascension]
---

# Resources

This course is resource-heavy: modules and lessons link out constantly to Google Drive / Docs /
Sheets files and other external material. Capturing every one of those links is a stated
priority for this build. Per-lesson pages under `notes/course/<NN - Module>/<slug>/` hold links in the context
of the lesson that used them; this directory holds the corpus-wide aggregate view.

- [[link-appendix]] — every external link found anywhere in the course, grouped by module and
  lesson, each entry carrying its anchor text, the lesson it came from, and a classification of
  link type. Generated at the end of the build from `_system/manifest.json` plus the finished
  lesson syntheses.
- [[core-resources-to-localize]] — the curated subset of those links that are crucial to actually
  completing the course, and therefore worth downloading to local disk rather than merely
  linking. This page is an index for a later agent to act on; nothing is downloaded as part of
  this build.
- Any course materials that are not lessons themselves (reference docs, bonus material) get added
  here as they surface.

Both pages are derived, not hand-authored — regenerate them from the manifest and syntheses
rather than editing them directly.
