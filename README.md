<p><picture><source media="(prefers-color-scheme: dark)" srcset=".github/resource-kit-lockup-dark.svg"><img src=".github/resource-kit-lockup-light.svg" alt="Resource kit" height="40"></picture></p>

# FLEET RESOURCE KIT: who we copy, clone, fork or run

Design rules (the Eagle family look: palette, the woven-star mark, type): https://github.com/utopia-models/brand/blob/main/DESIGN.md

## Find it in seconds: six shelves
<!-- groups:start -->
| Shelf | For | Plays | Entries |
|---|---|---|---|
| [Hermes by hand](groups/hermes.md) | one person writes to one person: first messages, answers, follow-ups | 34 | 117 |
| [Automatic campaigns](groups/campaigns.md) | letters and follow-ups a program writes and sends: copy, order, pace, the inbox | 20 | 76 |
| [Recruiters and introductions](groups/recruiters.md) | recruiters, referrals, introductions, and the calls they lead to | 13 | 32 |
| [Marketing](groups/marketing.md) | being found and believed: proof of work, posts, pages, persuasion | 17 | 100 |
| [Video](groups/video.md) | scripts, recording and editing | 1 | 35 |
| [Building](groups/building.md) | the software, agents and tools we copy, fork or run | 0 | 320 |
<!-- groups:end -->
In a terminal: `python3 tools/kit group hermes` prints a shelf, `python3 tools/kit lookup "follow-up"` searches all of them.

**Fork it for your own Eagle Eye and Eagle Live:** [FORK.md](FORK.md).

This repository is the kit (`utopia-models/resource-kit`, Apache-2.0). It was a folder in the fleet repository until 2026-11-30 and is now its own public repository; the fleet reads it from a checkout at `/srv/resource-kit` on both of its servers.

A living map of pointers (repos, docs, companies, devs). We copy them; we don't store copies of them. Every plan and card starts here. `map.yaml` holds the entries; each has a domain, target, pointers, what we copy, status (chosen / candidate / reference / rejected), where it was decided, and last checked.

## Decisions (Tyler cards, 11-29)
- **Spine:** the Anthropic long-running agent harness plus Anthropic's plugins and tools (Claude Code plugins, skills, hooks, Agent SDK, MCP). When domains conflict, the spine wins. Tyler: "I like all of these so you decide, but yes anthropic harness sounds good, anthropic plugins and tools as well."
- **Home:** this repository.
- **Engrained like Rust RFCs, not strict:** every plan has a Prior art section and cards cite the entry (T-2803). Filing is wired by T-005021, see "The prior-art rule" below.
- **Kept current:** a weekly job checks pointers and opens one PR (T-2804). Anyone can add an entry (Tyler with one line on a card, the Architect, or the job); the weekly job prunes dead or beaten ones.
- **Users (measured over 7 days):** mainly the Architect. Ops made no design proposals. Eagle gets one line listing the domains.
- **Deepen first:** agents + engine. **Missing domains to add:** sales pipeline / CRM, and finance / spend.
- **CI/CD:** self-hosted runners plus the checker as the only serial merger, copied from Gas Town's Refinery (T-2805).

## The prior-art rule (T-005021; Rust-RFC style, lenient)
Every Feature and every code or research task carries one line in its objective: `Prior art: <map.yaml id>[, <id>]` or
`Prior art: none found (searched: <where>)`. Start from what we own (Fazio course, the kit) before any web search.
- **Try it first (any machine, python3 + PyYAML):** `git clone https://github.com/utopia-models/resource-kit && python3 resource-kit/tools/kit lookup "litellm budgets"` prints the matching entries; `tools/kit` reads this checkout's `map.yaml`.
- **Lookup:** `kit lookup "<text>" [--json] [-n N]` (the fleet's `control/filing/kit`, on both servers `/opt/fleet/control/filing/kit`; it reads `/srv/resource-kit/map.yaml`, or `$FLEET_RESOURCE_KIT`, and exits 1 loudly when the kit is missing) prints the matching
  entries with ring, what we copy and where to read them, plus owned sources (`owned:` in `map.yaml`, e.g. `copy-fazio`).
  It is the only matcher: the filer, the Paperclip planners and the Architect's kit-inject hook all call `filing.copymap`.
- **Filer** (`control/filing/copymap.py`, in `validate`): suggests the top 3 entries (a WARNING on the filing) and records
  the choice as a task label (`prior-art:<id>`, `prior-art:none`, or `prior-art:unset`). It REFUSES (exit 3, field
  `objective`) in one case only: an adopt-ring entry matches strongly and the filing neither cites it nor gives a reason.
  An id that is not in the map is refused too. Anything else files. `python -m filing do` and ideas append the filer's own
  choice (`copymap.autocite`).
- **Planners:** the three hourly Epic planners (`paperclip-plugin/paperfleet/structure.py`) get the nearest entries per Feature
  and the owned sources in their brief, are told to cite, and `paperfleet.file.prepare` applies the same refusal.

## Where it shows: Eagle Eye
[Eagle Eye](https://github.com/utopia-models/eagle-eye) (the same license and layout as this repository) reads this map and lists it under **Hunts > Playbooks**, grouped by the seven fleet domains of ADR-0049 (Hunts, Universe, Funnel, Roosts, Finance, Life, Platform; `fleet_domains` in `map.yaml`). Each entry links to its source and to the hunts and roosts that used it: hunt sends and roost drafts write the entry id they copied (`kit_entries` on a hunt's `proposal_sent` row, `kit_entry` on a roost draft), and the view counts them. In the app: `eagleeye://hunts?kind=playbooks`.

## Public lane checks
Same as Eagle Eye: the `guard` workflow (`.github/workflows/guard.yml`) runs gitleaks over the tree and the full history, `scripts/pii-grep.sh` (phone numbers, personal emails, private paths) and `scripts/check-map.py`. Before a push from the fleet, `eagle/kit/publish_check.py` in the fleet repository also checks the tree against the private list of client and contact names; that list never lives here. Contributing: [CONTRIBUTING.md](CONTRIBUTING.md). Security: [SECURITY.md](SECURITY.md).

## License
[Apache License 2.0](LICENSE). Made by [Utopia Models, Inc.](https://utopiamodels.ai)

## Status
v1 (T-2802, 2026-11-29): 16 domains, 78 entries (36 chosen, 13 candidate, 25 reference, 4 rejected). All 144 pointer URLs were fetched on 2026-11-29 and returned HTTP 200. The 9 links that had been unconfirmed (`evidence: verify`) are now fixed or confirmed: Gas Town moved to `gastownhall/gastown`, OpenAI Symphony is `openai/symphony` (SPEC.md), Woodpecker docs moved to `/docs/intro`, Levitate gained its site, Devin and OpenHands gained their docs, and Factory, Remotion, agentskills.io and the Backstage/ADR/llms.txt links were confirmed as they stood.

## Format (`map.yaml`)
```yaml
name: Fleet resource kit
how_labels: {copy: ..., clone: ..., fork: ..., run: ...}
domains: [engine, ci_cd, ...]          # every domain must hold at least one entry
entries:
- id: engine-k8s-job                   # unique, kebab-case; cards and plans cite this id ("Prior art: engine-k8s-job")
  domain: engine                       # one of `domains`
  feeds: [platform]                    # required: the ADR-0049 domain(s) this entry feeds (hunts|universe|funnel|roosts|finance|life|platform); default = the `fleet_domains` row of `domain`
  aliases: [old-merged-id]             # optional: slugs of duplicates merged into this entry; `kit lookup` and "Prior art:" still resolve them
  target: Kubernetes Job               # what we take from; quote it if it has a comma
  kind: system | repo | doc | company | person
  status: chosen | candidate | reference | rejected
  evidence: read | verify              # verify = named but the pointer is not confirmed on a primary source
  pointers:                            # URLs only; each must answer HTTP 200
    repo: https://github.com/owner/name      # a string or a list
    docs: https://...
    blog: https://...
    pricing: https://...
    people: [Name]                     # names, not URLs
  refs: [RN/<note>.md]                 # optional: research notes with no URL (not fetched)
  copy: what exactly we copy
  decided_where: the note, card or PR that decided it
  last_checked: 2026-11-29             # date the pointers last returned 200
  owner: architect | ops | eagle
  how: copy | clone | fork | run
```
Private pointers (`github.com/utopia-models/...`) are checked through the GitHub API, or against the local mirrors when no token works.

## Domains
agents-tools (33) · desks (26) · outbound (26) · ci_cd (19) · engine (15) · finance (14) · sales_crm (14) · compute (13) · agents-harness (12) · roosts (12) · inbound (11) · one_shot (11) · board (10) · agents-fleets (9) · vsl (9) · ops_practice (8) · client_relations (8) · voice (7) · eagle (6) · agencies (6) · companies (6) — 279 entries
personal_brand (19, added 2026-12-01: Tyler Youk copied from leerob.com, Justin Welsh and Hussein Nasser; the Pharaoh channel format copied from Fireship, module publishers Unsloth / Willison / Instructor / skills, held text-brand references; sources/personal-brand/)
client-relations copy (added 2026-12-11, ask 5846): quoted email, agency, voice-call, voicemail and roost-text templates from HubSpot, Help Scout, Asana, Teamwork, Close, Gong, Podium and others; sources/client-relations-copy/ (owned id `client-relations-copy`)
cold email campaign systems (added 2026-12-11, ask 5506): [`cold-email-systems.md`](cold-email-systems.md) puts every cold email system in the kit into one campaign in seven stages (offer, infrastructure, list, copy, sending, replies, measurement), each with its Fazio lesson and entry ids (owned id `cold-email-systems`); new entries `cold-listkit-all-in-one`, `cold-leadbird-nick-abraham`, `cold-instantly-infrastructure`, `cold-n8n-workflows`

Eagle's one line: `Resource kit domains: engine, ci_cd, agents, desks, inbound, roosts, outbound_copy, vsl, one_shot, remote_compute, voice, board_tracking, eagle, org_practice, sales pipeline/CRM, finance/spend.`

## How to add an entry
1. Append an entry under `entries:` with a new `id`, an existing `domain` (or add the domain to `domains:` too), and at least one pointer URL. Use `evidence: verify` if you haven't opened the primary page yet.
2. Run the check from a clone of this repository: `python3 tools/copy_map/check_pointers.py` (exit 0 = every pointer answers 200 and every domain has an entry). Add `--stamp` to set `last_checked` on the entries that passed.
3. Open a pull request against `utopia-models/resource-kit` (`gh repo clone utopia-models/resource-kit`, branch, push, `gh pr create`); the checker merges it. Fleet agents add entries this way, not through the fleet repository. Tyler can also add an entry with one line on a card, and the Architect writes it here.

## More decisions (Tyler cards, 11-29 ~04:10Z)
- **Name:** Fleet resource kit (was copy map); folder `./`.
- **How we take from each entry:** COPY rebuilds its design ourselves (Anthropic harness, Kubernetes retries). CLONE recreates a product's whole behavior (Beeper inbox). FORK takes its code and changes it (OpenClaw, Paperclip: our fork `utopia-models/paperclip` plus `paperclip-plugin/`). RUN uses it as-is (Synapse, Daytona, ERPNext).
- **New domains:** sales pipeline / CRM (chosen: GigRadar's Upwork-agency funnel, built inside Eagle Eye) and finance / spend (chosen: ERPNext Budget plus Paperclip-style caps, enforced in purser). Both still need Tyler's card.
- **The Architect is Tyler's main agent and builder.** It builds small things itself in the same turn (docs, config, one-line fixes) and files anything bigger to the fleet. It stays accountable for every build landing.

## v3 (11-29 ~05:10Z): four research passes applied, Tech Radar rings (Tyler card "Adopt rings + cleanup")
- 219 entries across 16 domains: 106 added and 84 changed by four parallel research passes, each with pointers checked (`research-rk_*.yaml`).
- `status` is replaced by ThoughtWorks Tech Radar rings: **adopt** means in production use, **trial** means being proven on a real task, **assess** means worth a look or a lesson, **hold** means don't start new work with it. `role` says whether we run it, copied its design, or keep it as prior art.
- Domains renamed: sales_crm, finance, outbound, board, compute, ops_practice. The `agents` domain has 54 entries, above the 25 split bar, so it gets split next.
- Decided with it: Eagle's call capture runs Vexa (Recall.ai fallback). The Upwork cover letter's line 1 is "I recorded a short video for you (attached)", A/B-tested against the other wording. Purser becomes a job (RETIRE A1-A7), and spend gating lives in that job.

See `ARCHITECTURE.md` for how the map, filing code, pointer check and weekly refresh fit together (and the known refresh.py drift).

## Kit hook: every Agent brief carries the matching entries (T-005082, Tyler card 11-30)
- **Hook:** `control/filing/kit_hook.py` is a Claude Code PreToolUse hook on `Agent|Task`, wired in `ops/architect-profile/settings.json`. It ranks entries against the brief (tag phrase or id word = 3, target word = 1, domain = 1; a match needs 3; tagged entries with local material rank first) and appends up to 6 entries with their local paths and pointers to the subagent's `prompt` (`updatedInput`). The parent gets the same block as `additionalContext`. It never blocks: no match, a broken kit or bad input means the tool runs unchanged.
- **Planners:** `python3 control/filing/kit_hook.py --lookup "<text>"` or `python -m filing kit "<text>"` prints the same block. `plan-start` appends it, and the filing Prior-art warning ranks its candidates the same way.
- **New entry fields (optional):** `tags:` (phrases such as `cold email`), `local:` / `local_index:` / `local_principles:` (repo-relative paths), `modules:` (`- path:` + `tags:`; only the modules the brief names are listed).
- **Fazio course:** `sources/fazio/` is the team's own LLM-friendly version of the course (Max's zip of 2026-10-18, unchanged except one shared course password replaced by `[redacted]`); our notes on it are in `sources/fazio-notes/` and the rule files we derive from it are in `fazio-applied/`.

## Moved out of the fleet repository (2026-11-30)
The kit left `docs/resource-kit/` so that it can be public. In the fleet: `control/filing/copymap.py` and `eagle/kit/kit.py` find the map at `$FLEET_RESOURCE_KIT`, else `/srv/resource-kit/map.yaml` (a gitops checkout of this repository on both servers), and fail loudly when it is missing; the weekly refresh (`tools/copy_map/refresh.py`) clones this repository, edits `map.yaml` and opens one pull request here; `control/fazio_reapply` reads `sources/fazio/notes/course/` and `fazio-applied/` from the checkout.

## Optimize pass (2026-12-06, fleet#2926)
428 entries to 375. 11 duplicates (same upstream URL) merged into the stronger entry, each old slug kept as `aliases:` on the keeper; 41 entries nothing referenced (fleet repo, specs, this kit) and one dead one (archived bors-ng) deleted; 3 dead or archived pointers dropped; the 2 entries with `how: null` fixed; every entry now carries `feeds:`. `scripts/check-map.py` enforces `how`, `feeds` and alias hygiene.
