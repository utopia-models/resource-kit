---
artifact_type: note
role: directory_index
status: active
version: 0.1
tenant: personal
created: 2026-09-09
updated: 2026-09-09
tags: [directory-index, pipeline, substrate]
---

# Pipeline Substrate

Everything that *builds* this corpus, as opposed to the corpus itself. Nothing here is study
material; it is the machinery plus the contracts the machinery honors.

| Path | What it is |
|---|---|
| `course.config.json` (at the corpus root) | The single place course identity lives. Every script reads it. |
| `manifest.json` | P1 output — the portable contract between the browser runtime and the local one. |
| `manifest.schema.json` | What `manifest.json` must conform to. Checked by P11. |
| `course-structure-report.md` | P0 output — what the course's shape actually is. |
| `PHASE-0-BROWSER-PROMPT.md` | Paste-ready prompt that produces the P0 report and the P1 prompt. |
| `PHASE-1-BROWSER-PROMPT.md` | P0 authors this; it produces `manifest.json`. |
| `pipeline.md` | Every phase, what it consumes and produces, and the failure modes seen so far. |
| `auth-recipes.md` | How to obtain the session credential per platform, for the operator's own account. |
| `synthesis-template.md` | The canonical shape every lesson synthesis follows. |
| `synthesis-template-variants/` | Domain-specific replacements. Copy one over the template **before** the P3 pilot. |
| `skills/course-genesis/` | The P0 runbook, for the browser-side agent. |
| `skills/install-course/` | The P2–P11 runbook, for the local agent. |
| `scripts/` | The phase scripts. Script number equals phase number. |

## Reading order for an agent arriving cold

1. The corpus root `README.md` — what this corpus is and how far along it is.
2. `CLAUDE.md` — the conventions you must honor.
3. `pipeline.md` — the phase map.
4. `skills/install-course/SKILL.md` — the runbook to actually do the work.

## Two rules that govern this directory

**Course identity is a value, never structure.** No script here may hardcode a course title,
publisher, instructor, platform, vendor hostname, or domain vocabulary. It all comes from
`course.config.json`. If a phase looks wrong for this course, the fix is a config key, not a code
edit.

**The scripts are a copy, deliberately.** This corpus carries its own pipeline so it stays portable
and openable years from now with no dependency on the framework directory that produced it. The cost
is drift; the framework's `upgrade-skills.sh` reports and resolves it.
