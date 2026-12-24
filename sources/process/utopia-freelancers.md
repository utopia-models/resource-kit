# Utopia freelancers playbook: paid videos and page polish inside a budget (copied, 2026-12-24)

We buy videos and page polish from freelancers, and we count spend and calls booked. The pilot is the video on the Hired
page. The brief and the buying steps are copied, not invented.

## Copy from

| What | Source |
|---|---|
| Brief template | Billo https://billo.app and Insense https://insense.pro |
| Fixed-price spokesperson gigs | https://www.fiverr.com/categories/video-animation/spokespersons-videos |
| Contest, pay the winner only | https://www.freelancer.com/contest |
| Low-cost creators | https://joinbrands.com |
| Quality bar for a sales video | https://www.agencyclients.com/watch |

## Where the code is

Repo `utopia-models/fleet`, branch `tf-utopia-freelancers` until it merges.

| Path | What it holds |
|---|---|
| `docs/features/utopia-freelancers/README.md` | the locked lines L-01 to L-05; they beat this playbook |
| `docs/features/utopia-freelancers/briefs/` | `TEMPLATE.md` and the Hired briefs |
| `docs/features/utopia-freelancers/scripts/` | one script per surface, such as `hired-vsl-v2.md` |
| `hiring/content/freelancers.yaml` | card, month caps, surfaces, marketplaces |
| `hiring/hiring/freelancers.py` | spend and event ledger |
| `hiring/hiring/freelancer_spec.py` | delivery check |
| `hiring/hiring/freelancer_finish.py` | intake, captions, UTM link, booked calls |

## Money rules

- Every charge is on the Utopia company card (the only payment method; the fleet config names it).
- Spend stays inside the monthly per-surface budget in the fleet repo's `hiring/content/freelancers.yaml` (US Eastern month).
- Run `freelancers check` before each order. Exit 3 means refused. Do not order. If it also prints `CARD NEEDED`, send
  Tyler a card.
- No order before Tyler approves the surface's script, once. The script's front matter must say `status: approved`.
  Later scripts made from an approved template need no new review.
- No Upwork. Page polish uses Fiverr or a Freelancer.com contest.
- No code here moves money. It only refuses or records.

## The loop, each round

Run the commands from the fleet repo's `hiring/` folder. A piece id is `fl-<surface>-<marketplace>-<seller>`. The
marketplaces are `fiverr`, `freelancer` and `joinbrands`. `<card>` is the `card` value in `hiring/content/freelancers.yaml`.

| # | Step | Command or action | Exit (evidence) |
|---|---|---|---|
| 1 | Draft | Write the script from the surface's approved template. Spoken lines go under `## Script`, notes under `## Notes`. Fill the brief from `briefs/TEMPLATE.md`. | script says `status: approved` |
| 2 | Check | `python -m hiring.freelancers check <surface> <amount> <card>` | exit 0 |
| 3 | Order | Order 3 gigs from 3 different sellers. Check each one first. Then record it (next two rows). | 3 orders placed |
| 4 | Record the charge | `python -m hiring.freelancers charge <surface> <marketplace> <piece> <amount> <card> <bank_txn> --seller <s> --order <o>` | exit 0 |
| 5 | Record the order | `python -m hiring.freelancers event ordered <surface> <marketplace> <piece> --order <o>` | row printed |
| 6 | Intake | `python -m hiring.freelancer_finish intake <video> <piece>`, then `event delivered` | stored path printed |
| 7 | Delivery check | `python -m hiring.freelancer_spec <video> <script.md>`, then `event passed` or `event failed` | see below |
| 8 | Final cut | Tyler sees the passed cuts once and picks. | his pick |
| 9 | Finish | `python -m hiring.freelancer_finish burn <video> <out>` and `python -m hiring.freelancer_finish link <piece>` | captioned file and UTM link |
| 10 | Go live | Put the captioned video on the page. Use the UTM link for that video. Then `event live`. | page read back live |
| 11 | Weekly | `python -m hiring.freelancer_finish sync-calls`, then `python -m hiring.freelancers render --out <file>` | ledger table |
| 12 | Next round | Set the budget by the ledger's `calls_per_100` (calls booked for the money spent), inside the caps. | next round's amounts |

Delivery check results:

- Exit 0: pass.
- Exit 1: fail. Send the `revision` text back to the seller. The Hired briefs give one free revision.
- Exit 2: the check could not run. Fix that. Do not blame the seller.

Things that bite:

- `check` counts only recorded charges. Record each charge before you check the next order.
- A script with no `## Script` heading cannot be checked (exit 2).
- The delivery check and `burn` need `faster-whisper` on the machine that runs them.
- Nothing runs `sync-calls` on a schedule. Run it yourself each week.
- Deliveries never go into git.
- The presenter never claims to be Tyler or a client (FTC rule, 16 CFR 465.2).

## Round 1, Hired page, inside its monthly budget

One video per order, same brief: Fiverr twice (two sellers), one Freelancer.com contest ($20-30 prize), one JoinBrands.
Compare each marketplace on cost, days to delivery, pass rate and calls booked. Round 2 uses the winner.

## Later, not now

Each one is a new cost, so each goes to Tyler as a card first.

- A virtual assistant from OnlineJobs.ph to run this loop. The employer plan is $69 a month, plus pay.
- Billo, Insense or Trend creators, once a surface shows ROI.
