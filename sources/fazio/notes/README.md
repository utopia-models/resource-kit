---
artifact_type: note
role: directory_index
display_name: Notes
status: active
version: 1.0
tenant: personal
created: 2026-09-10
updated: 2026-09-10
tags: [ai-assisted-agency, client-ascension, directory-index]
---

# notes/

The knowledge graph. Everything here is **derived** — written by the pipeline or by an agent
following it, from the raw material in `_sources/` and the metadata in `_system/manifest.json`.
Nothing here is the original course; it is a distillation of it.

## What lives here

| Directory | Role | What it holds |
|---|---|---|
| [[course/README\|course]] | `directory_index` | The course itself, grouped by module — one directory per lesson, each with its synthesis and transcript |
| [[concepts/README\|concepts]] | `directory_index` | Recurring ideas and tools, derived by frequency across every synthesis, each backlinking the lessons that use it |

Corpus-wide resource pages sit outside this tree, in [[../resources/README|resources]]. Raw media
and captions sit in `_sources/`, which is immutable ingest and not part of the graph.

## Two ways in

**Reading the course.** Start at [[course/README|notes/course]] and pick a module. The course has a
shared spine and five parallel business-model tracks, so the module index tells you which ones you
are expected to choose between rather than read end to end.

**Answering a question.** Start at [[concepts/README|notes/concepts]] if you know the idea or the
tool, or at the root [[../README|README]] if you want the whole map. Each concept page lists every
lesson that touches it, so a concept is a usable entry point into the course rather than a glossary
entry.

## Conventions

- Every directory here has a `README.md` declaring a `role:` in frontmatter (OCP P20).
- A lesson directory's `README.md` **is** the lesson note; `transcript.md` beside it is the source
  it was written from. The synthesis always links the transcript, and the transcript always links
  back.
- Cross-references use Obsidian wikilink syntax, `[[<slug>]]`, naming a lesson by its slug only —
  never by path. The module a lesson belongs to is in its frontmatter, so links survive the course
  being reorganized above the lesson.
- Generated files are not hand-edited. To change one, re-run its phase with `--only "<slug>"
  --force`. Personal annotations belong in a file the pipeline never writes.

`_system/scripts/11_validate.py` enforces all of the above mechanically. Run it rather than trusting
this list.
