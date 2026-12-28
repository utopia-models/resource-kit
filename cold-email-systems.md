# Cold email campaign systems we copy

Tyler, ask 5506 (2026-11-29): "There are systems we copy for cold email campaigns, which we can add to our resource kit as well."

This page puts the cold email systems in the kit into one campaign, stage by stage. Each stage names the system we copy, where
to read it (a Fazio lesson under `sources/fazio/notes/course/`, or a kit entry id in `map.yaml`) and the rule we take from it.
`python3 tools/kit lookup "cold email campaign"` finds this page (owned id `cold-email-systems`). Rules we already apply to
our own sends are in `fazio-applied/founder_email_copy.md`.

The spine is the Fazio course (`copy-fazio`): module 04 (lessons 090-110) for one operator running cold email, and module 08
(lessons 266-298) for a whole cold email agency. Vendor guides fill the gaps it leaves. Where sources disagree, use the
stricter number.

## 1. Offer and targets
| Copy | From | Rule |
|---|---|---|
| Offer an outcome with a small-yes CTA | `copy-fazio` lessons 271, 103 | Offer an outcome, not the service name. The CTA asks for a yes to a video or sample, never for a call. |
| Pricing per booked call (agency model) | `copy-fazio` lesson 270 | Price so acquiring a client costs about 10-20% of its value. |
| Market size floor | `copy-fazio` lesson 094 | Need at least 10,000 companies in the market before cold email is worth running. |

## 2. Infrastructure (domains, inboxes, warmup)
| Copy | From | Rule |
|---|---|---|
| Sender authentication | `cold-google-yahoo-sender-rules` | SPF, DKIM (2048-bit), DMARC at p=none or stricter and aligned, one-click unsubscribe, spam rate under 0.10%. |
| Domains and inboxes | `box-own-domain-plain-text`; for sales campaigns `cold-instantly-infrastructure`, `copy-fazio` lesson 093 | A few personal letters go from your own mailbox on your main domain. A program sends from a subdomain, never from a lookalike domain (Spamhaus). The course's 2-5 alternate domains are out of date. |
| No warm-up network | `box-no-warm-up-network`, `box-slow-pace-hard-stop` | Corrected 2026-12-28: no warm-up service and no pre-warmed inboxes; Spamhaus and Validity list domains for it. Start with a few real mails a day and add slowly. The course (lessons 091, 283) and `cold-instantly-slow-ramp` still say the opposite. |
| Per-inbox cap | `copy-fazio` lesson 268, `vol-smartlead-per-mailbox-benchmark`, `vol-lemlist-instantly-mailbox-caps` | At most 20 cold sends per inbox per day (the course's number; vendors say 30). |
| One bill for the whole stack | `cold-listkit-all-in-one` | One subscription priced by daily volume that provisions domains, inboxes and warmup (the course's agency stack). |

## 3. Lead list
| Copy | From | Rule |
|---|---|---|
| ICP, list types, sources | `copy-fazio` lessons 094-100 | Define the ICP first. Then pull the list from a database (AI Ark, Clay), Google Maps or a custom scrape. |
| Cleaning and verification | `copy-fazio` lessons 101-102, `cold-reacher-verify`, `cold-hunter-finder` | Send only to addresses verified as safe. Keep bounces at or under 1%. |
| Enrichment waterfall | `clay` | Run lookups in order and stop at the first verified hit. |

## 4. Copy and sequence
| Copy | From | Rule |
|---|---|---|
| Script shape | `copy-fazio` lessons 103, 271-272 | Two sentences at most: a hook, optional extras, then a yes/no CTA. |
| Permission CTA and video | `cold-instantly-soft-cta`, `cold-growthexe-loom-permission`, `copy-fazio` lessons 110, 278 | Ask "mind if I send it?" first. Record the Loom only after a yes. |
| Interest CTA | `cold-gong-interest-cta` | Cold: ask about interest, not a time. After a positive reply: offer a specific time. |
| Length and reading level | `cold-length-readability` | 40-125 words at grade 5 or below, with 1-3 questions. |
| Sequence cadence | `cold-instantly-sequence-cadence`, `copy-fazio` lesson 285 | 3 steps with 4+ variants each, over about two weeks. Stop on any reply. |
| Personalization | `copy-fazio` lesson 279 | Four opener types: fan, ego-stroke, pain point, rapport. |
| Templates | `lemlist-template-library`, `sales-berman-cold-email` | A specific compliment, one relevant case, then a CTA. |

## 5. Sending engine
| Copy | From | Rule |
|---|---|---|
| Hosted platforms | `cold-smartlead-platform` (course lesson 274), `cold-instantly-platform`, `cold-lemlist-platform` | What a sender does: inbox rotation, sequences, one reply inbox. Its warm-up function stays off (`box-no-warm-up-network`). |
| Self-hosted (no per-send fee) | `cold-listmonk-campaigns` (AGPL, run), `cold-postal-mta` (MIT, run) | listmonk is the campaign queue and Postal is the delivery layer. Suppression and the cold-email rules above are ours to enforce. |
| Campaign logic to copy into Eagle Eye | `cold-mautic-sequences`, `cold-mailwizz-platform` | Triggers, delays, stop-on-reply and per-server send quotas. Copy the design only. |

## 6. Replies and booking
| Copy | From | Rule |
|---|---|---|
| Inbox management | `copy-fazio` lessons 108, 275, 286 | Reply within 5 minutes. Follow up until they book or opt out. Aim to book 50%+ of replies. |
| Reply routing | `cold-instantly-infrastructure` | Send interested replies to the CRM or a booking, "later" replies to nurture, and suppress not-interested replies at once. |
| Call the repliers | `copy-fazio` lesson 144 | Cold-call people who replied to the email. |
| Retarget past repliers | `cold-leadbird-nick-abraham` (lesson 280) | Run past repliers as their own campaign. |

## 7. Measurement and ops
| Copy | From | Rule |
|---|---|---|
| KPIs | `copy-fazio` lessons 092, 268, `instantly-benchmark-2026`, `lemlist-cold-email-benchmarks` | Reply rate measures deliverability, positive replies measure the offer, and bookings measure the inbox work. Ignore opens. Golden KPI: 1 deal per 1,000 prospects. |
| Testing | `copy-fazio` lessons 109, 276-277 | Change one element at a time. Kill the losers and move volume to the winners. Judge after volume, not after a few days. |
| Ops automations | `cold-n8n-workflows` (lessons 292-298) | Domain health alerts, daily campaign report, bounce-rate alerts, booked-call research doc. Build each as a fleet job, not a hosted n8n flow. |
| Volume benchmarks | `vol-bulk-sender-thresholds-google-microsoft-yahoo`, `vol-google-workspace-send-limits`, `vol-bridge-group-sdr-activity-2025` | Provider ceilings and normal SDR activity levels. |
