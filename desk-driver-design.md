# Design: 24x7 desk driver, N actions per screenshot (T-003910)
Prior art: desks-computer-use-latency, desks-uia-pywinauto, desks-set-of-mark, desks-omniparser, desks-autohotkey-sendinput, desks-rustdesk-sunshine, desks-stagehand-skyvern-browseruse

## Objective
A remote desk step took 1-5 min per click (screenshot -> reason -> click through our server desk-web). Target: benchmark flow (open app, type, click 5 targets) under 30 s on the winvm test VM. Input stays real OS input, 24x7.

## Where the minutes go
1. One LLM round-trip per click (the dominant cost). 2. Full-resolution screenshot over a remote-screen relay. 3. A relay drops Shift/Ctrl. 4. Other windows steal focus. 5. Tiny remote resolution makes pixel grounding unreliable.

## Approach (ordered by payoff)
1. **Batch**: the model returns a list of up to N actions per screenshot (`tools/desk_batch`: JSON plan, one executor call). Screenshot only after the batch, or after an action flagged `observe`. Type and key actions never trigger a screenshot.
2. **On-box agent** (small Windows service in the user session, started by a scheduled task at logon): executes batches with Win32 SendInput (real input, Shift/Ctrl work, no key relay), takes the screenshot locally and returns it downscaled. Removes the relay from the hot path; there is no remote-screen fallback.
3. **Target by UIA, not pixels**: `click {"name":"Save","role":"Button"}` resolves through UI Automation to the element centre. Pixel/SoM fallback: number the marks (UIA elements, else OmniParser) on one screenshot so the model answers by mark id.
4. **Focus guard**: before each action verify the foreground window title/process matches the batch's `window`; if not, SetForegroundWindow (via the AttachThreadInput trick) once, else abort the batch and report. Pre-step: set a fixed resolution (1920x1080) and dismiss toasts.
5. **Verify cheaply**: each action has an optional `expect` (UIA element exists, window title contains). A failed expect stops the batch and returns a fresh screenshot, so the LLM is only called on surprise.
6. **Macro cache**: a batch that succeeded is stored by (app, goal) and replayed with no LLM; the LLM is called only on an `expect` failure (Stagehand pattern).
7. **Grounding split** (later): a small local model (UI-TARS/ShowUI/OmniParser on our server) grounds text targets when UIA has no tree; big model only plans.
8. **Transport**: no remote-screen transport (RustDesk and Sunshine are on hold (MeshCentral removed, ask 5686): agents need local input; no human fallback). The on-box agent is the only path.

## Budget for the benchmark (open app, type, click 5)
1 plan call (~8 s incl. one downscaled screenshot) + batch execution of 7 actions with 150-400 ms human-style jitter (~3 s) + 1 verify screenshot (~2 s) = ~13 s, under 30 s. A cached macro replay is ~4 s.

## Acceptance checks
- `python3 -m pytest tools/desk_batch -q` (plan validation, N-per-screenshot accounting, abort on failed expect, focus guard).
- Live (needs winvm): run `tools/desk_batch/benchmark_plan.json` through the on-box agent; wall time < 30 s.

## Status / honest gaps
No `winvm` exists on our server today (no libvirt, no VM host found), and the on-box agent is not built. This session delivers the kit entries, this design, and the batch plan format plus a tested executor core with a pluggable backend. Next: stand up winvm, write the Windows backend (SendInput + UIA), measure.

## Rollback
Docs and an isolated module; delete `tools/desk_batch` and the added `desks-*` entries.
