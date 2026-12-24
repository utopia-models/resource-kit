# SDLC playbook for one fleet feature (copied, 2026-12-24)

Copied from two published, proven playbooks and joined, not invented (Tyler 12-24: "copy a winning playbook... so it could be
reutilized by other members of the fleet"):
- **Shape Up** (Basecamp, Ryan Singer, https://basecamp.com/shapeup): shape before you build, fix the time (appetite) and
  flex the scope, one team owns the bet to done, no backlog grooming.
- **Design Sprint** (Google Ventures, Jake Knapp, https://www.thesprintbook.com/): map, sketch, decide, prototype, test, in a
  fixed box with the decider in the room only for the decisions.

How the fleet uses them: the person who decides (Tyler) is present only for Shape and Decide; the fresh session runs the rest
alone. Every phase has an exit you can show; a phase without its exit shown is not done.

| # | Phase (source) | What happens | Exit (evidence) | Tool |
|---|---|---|---|---|
| 1 | Shape (Shape Up: shaping) | Travis and Tyler write the pitch: problem, appetite (time box), the rough solution, rabbit holes, no-gos | `PITCH.md` approved by Tyler | Travis chat, AskUserQuestion |
| 2 | Bet (Shape Up: betting table) | Travis assigns one fresh session, one owner, the time box | session link + Paperclip issue | `fresh-session`, Paperclip |
| 3 | Map + interview (Sprint: Monday) | Session reads the pitch and references, interviews Tyler (questions only on what the pitch leaves open) | `research/` notes + the reference list | resource kit, reel ingest |
| 4 | Sketch (Sprint: Tuesday) | 5 distinct directions as mood boards, each from named references | 5 boards at phone + desktop | Higgsfield / screenshots, preview worker |
| 5 | Decide (Sprint: Wednesday) | Tyler picks one board (or merges two); the pick is final for this bet | the pick logged in `LIFECYCLE.md` | AskUserQuestion |
| 6 | Prototype (Sprint: Thursday) | Build the picked direction as a real page on a preview URL; tests first for any logic | preview URL + phone/desktop shots | preview deploy, Playwright |
| 7 | Test (Sprint: Friday) + review | A fresh reviewer (no context) checks it against the pitch; findings fixed | review notes, all fixed | fresh reviewer |
| 8 | Ship (Shape Up: done means deployed) | Tyler's yes, merge on green, read back live | live URL read in a real browser | GitHub, browser |
| 9 | Cool-down (Shape Up) | `RESULT.md` to Travis; what to copy next time goes back into this kit | RESULT.md, kit PR | resource kit |

Rules carried over from the sources:
- **Fixed time, variable scope** (Shape Up): when the box runs out, cut scope; never extend silently. Fleet box: 2 h per site (Tyler 12-24).
- **The decider decides once** (Sprint): Tyler is asked at Shape and Decide; questions in between go to Travis.
- **No backlogs** (Shape Up): anything not in the pitch is a new pitch, not a hidden to-do.
- **Prototype, don't polish before the pick** (Sprint): nothing is built until Decide.
- `LIFECYCLE.md` in the session's work dir shows the current phase and each exit; Travis reads it for status.

## Tyler's involvement (Tyler 12-24 17:25: "it's not clear what my involvement is")
- Who he talks to: **Travis** for the pitch (5 minutes) and for anything across features; **the fresh session directly** for its feature.
- In a session he does exactly three things: answers its research interview, picks 1 of 5, says yes to ship.
- Every session reply starts: `Phase: <name> · <minutes left>` then `Need from you: <one thing | nothing>`.
- Background sessions (no taste needed) never talk to him; their result reaches him through Travis.
- Travis keeps no feature context: he starts, briefs, watches status, handles money $25+ and messages to people, closes.
