#!/usr/bin/env bash
# ==============================================================================
# pipeline.sh — run the scripted phases in order, and make the gate unavoidable.
#
# WHY THIS EXISTS
# ---------------
# P11 was a gate by INSTRUCTION. The runbook said to run it; nothing made running it a condition of
# anything. "A gate is only worth its cost when it is unavoidable on the path to the thing it
# protects" — and there was no path, because there was no driver. Every phase was invoked by hand,
# so "done" was whenever someone stopped typing.
#
# This is that path. It cannot reach "done" without P11 exiting 0.
#
# WHAT IT DOES NOT DO
# -------------------
# It does not run P7 (synthesis). That phase is agentic by design — an agent reads each transcript
# and writes each note — and wrapping it in a shell loop would either call an API to do what the
# agent in the room could do better, or pretend a script can exercise judgment. When P7 has
# outstanding work this driver stops and says so, with the command that lists it.
#
# It is also NOT a replacement for the Phase 3 pilot. Do not run this across a whole course before
# one lesson has gone end-to-end and the operator has signed off on the synthesis quality.
#
# Usage:
#   _system/pipeline.sh                 # preflight -> P4..P6 -> P8..P10 -> P11
#   _system/pipeline.sh --from 8        # resume at a phase
#   _system/pipeline.sh --dry-run
#   _system/pipeline.sh --limit 3       # canary: prove the whole path on 3 lessons first
# ==============================================================================
set -uo pipefail

CORPUS_ROOT=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
cd "$CORPUS_ROOT" || exit 2

PY="${PY:-}"
if [ -z "$PY" ]; then
  if [ -x ".venv/bin/python" ]; then PY=".venv/bin/python"; else PY="python3"; fi
fi

FROM=0
EXTRA=()
# A `while`, not a `for a in "$@"` — `shift` has no effect on a for-loop's own iteration, so the
# value after `--from` fell through into EXTRA and was passed to the phase script as a stray
# positional argument.
while [ $# -gt 0 ]; do
  case "$1" in
    --from)   FROM="${2:-0}"; shift 2 ;;
    --from=*) FROM="${1#*=}"; shift ;;
    *)        EXTRA+=("$1"); shift ;;
  esac
done

log()  { printf '\n\033[1m[pipeline] %s\033[0m\n' "$*"; }
fail() { printf '\n\033[31m[pipeline] FAILED: %s\033[0m\n' "$*" >&2; exit 1; }

run_phase() {
  local num="$1" name="$2" script="$3"
  [ "$num" -lt "$FROM" ] && { printf '[pipeline] skipping P%s (%s)\n' "$num" "$name"; return 0; }
  log "P$num — $name"
  "$PY" "_system/scripts/$script" "${EXTRA[@]+"${EXTRA[@]}"}" || fail "P$num ($name) exited $?"
}

log "preflight"
"$PY" _system/scripts/00_preflight.py || fail "preflight found blocking problems — fix them first"

run_phase 4  "media"       04_download_media.py
run_phase 5  "assets"      05_download_assets.py
run_phase 6  "transcripts" 06_transcribe.py

# P7 is the agent's. Refuse to continue past it with work outstanding rather than deriving indexes,
# concepts and resource pages from a half-written corpus — every one of those is a whole-corpus
# rewrite, so doing it early produces a complete-looking set of artifacts over incomplete input.
if [ "$FROM" -le 7 ]; then
  todo=$("$PY" _system/scripts/07_synthesize.py --list-todo 2>/dev/null | grep -c . || true)
  if [ "${todo:-0}" -gt 0 ]; then
    log "P7 — synthesis is AGENTIC and has $todo lesson(s) outstanding"
    cat <<EOF

  This driver stops here on purpose. Synthesis is written by an agent reading each transcript,
  following _system/synthesis-template.md and _system/skills/install-course/subagent-synthesis-brief.md.

  The exact remaining slugs, one per line:
      $PY _system/scripts/07_synthesize.py --list-todo

  Generate every fan-out from that command, never from a list written down earlier — it is derived
  from the filesystem on each run, which is the only thing that stays true.

  Re-run this driver with --from 8 once the syntheses exist.
EOF
    exit 3
  fi
fi

run_phase 8  "concepts"  08_extract_concepts.py
run_phase 9  "index"     09_build_index.py
run_phase 10 "resources" 10_build_resources.py

# ---------------------------------------------------------------------------
# THE GATE. Nothing below it, and no path around it.
# ---------------------------------------------------------------------------
log "P11 — validate (GATE)"
if ! "$PY" _system/scripts/11_validate.py; then
  fail "the corpus does not pass its own gate. Every line above names a file and an action.
           A gate failure on a corpus you believe is clean is a defect to report upstream to the
           framework, not something to work around by editing the check."
fi

log "COMPLETE — every scripted phase ran and the corpus passes its gate."
"$PY" _system/scripts/status.py
