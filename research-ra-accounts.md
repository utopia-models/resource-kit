# How account managers run a book of clients (UTO-19353, fleet-8mr.4)

Sources: Gainsight https://www.gainsight.com/customer-success/ ; ChurnZero https://www.churnzero.com/blog/customer-health-score/ ; Vitally https://docs.vitally.io/ ; Planhat https://www.planhat.com/ ; HubSpot https://blog.hubspot.com/service/customer-health-score ; Salesforce https://www.salesforce.com/sales/account-based-selling/ ; Attio https://attio.com/pricing ; GitLab health triage https://handbook.gitlab.com/handbook/customer-success/csm/health-score-triage/ (already in map as acct-health-red-yellow-green).

## Practices common to all
- Tiering by value: top accounts get named owner + plan; long tail gets automated touches.
- Touch cadence per tier: high = every 2-4 weeks, mid = quarterly, low = event-triggered only.
- Health inputs: last reply, last delivered work, payment status, open asks, sentiment. Start as red/yellow/green with a dated signal; compute later.
- Success plan per account: goal, stakeholders, next step, due date.
- QBR: only for top tier; for us a one-paragraph written review.
- Renewal/expansion triggers: contract/engagement end date near, goal hit, new need mentioned.

## Scored shortlist (1-5; fit to Twenty record, copilot/autopilot/ignore, ~60 accounts, one voice-only human)
| Tool | Fit | Effort low | One-human | Total |
|---|---|---|---|---|
| Gainsight model | 5 | 3 | 4 | 12 |
| Vitally | 4 | 3 | 4 | 11 |
| ChurnZero | 3 | 3 | 3 | 9 |
| Planhat | 3 | 3 | 3 | 9 |
| HubSpot CS | 3 | 2 | 3 | 8 |
| Salesforce plans | 3 | 2 | 2 | 7 |
| Attio | 2 | 2 | 3 | 7 |
SaaS tools all need a second record system, which breaks "Twenty is the one person record"; copy the model, not the product.

## ONE recommendation: copy Gainsight's model (health + cadence + plan), no new product
Adds to EagleEye accounts table: `tier` (A/B/C by value), `health` (red/yellow/green) with `health_signal` + date, `next_touch_due`, `next_step`. Cadence rule maps to modes: tier A = copilot (card to Tyler), tier B = autopilot with due-date nudge, tier C/friends = ignore until a trigger. Replaces: ad-hoc judgement of who to contact. Removes nothing existing. Effort: about 1 day (migration, a nightly job setting health from existing signals, an accounts-view column). No spend.
Decided as copy of Gainsight because it ranks highest and needs no second system.
