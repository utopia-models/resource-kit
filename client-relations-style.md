# Client-relations style spec (T-004186; T-004183's style spec copies these sources, not Tyler's data)

Each kind of client message copies one entry in `map.yaml` (`copy_kinds`). The drafter cites the entry id on every draft
(`details.copy_entry` on the touch; the follow-up prompt names the entry); Eagle Eye roost rows carry `copyEntry` (the kit is attached to the roost's plan; there is no Resources tab). Voice stays Tyler's: first person, short, plain, no em dashes.

| kind | copies | entry id | what we take |
|---|---|---|---|
| follow_up | Grammarly follow-up guide, lemlist cadence | cr-grammarly-follow-up | one new thing per note, one ask, never "just checking in" |
| scheduling | Calendly help | cr-calendly-scheduling | two concrete times plus a booking link, length, timezone |
| proposal | Proposify, Asana | cr-proposify-proposal | their problem first, scope, deliverables, timeline, price, one next step |
| payment_ask | FreshBooks | cr-freshbooks-payment-reminder | invoice number, amount, due date, how to pay; firmer each note |
| onboarding | Bonsai, HoneyBook | cr-bonsai-onboarding | welcome, what we need, kickoff time, who does what, first deliverable date |

Code: `eagle/kit/kit.py` (loader), `eagle/server/send/followups.py` (drafter), `eagle/server/src/roosts.ts` (row citation). Domains `client_relations`, `agencies`, `companies` hold 8, 6 and 7 entries.

## Voice and roost messaging (T-004491, ask 5846)
Added `cr-helpscout-phrases`, `cr-hubspot-service-templates` (wording), `cr-podium-text-messaging` (roost texts) and `cr-close-call-voicemail`, `cr-gong-call-openers` (voice calls and voicemail). They sit in `client_relations` but are not in `copy_kinds`, which stays the five written kinds.

### The copy itself (UTO-13492, ask 5846, 2026-12-11)
The entries above were pointers; the wording they hold is now quoted in `sources/client-relations-copy/` (owned id
`client-relations-copy`): `client-emails.md`, `agency-playbook.md`, `voice-calls.md` and `roost-texts.md`, one section per
message kind. Each `> ` line is verbatim from the linked agency or company page, and each kind ends with an
`In Tyler's voice` line in our own words that a drafter can start from. New entries: `ag-asana-where-are-we-updates`,
`ag-teamwork-pm-email-templates`, `ag-smashing-web-client-emails`, `ag-hubspot-agency-follow-up`,
`cr-salesgravy-voicemail-scripts`, `cr-kixie-voicemail-scripts`, `cr-podium-text-templates`; `cr-close-call-voicemail` and
`cr-gong-call-openers` now point at the exact article.
