# Paperclip's chief of staff: how upstream implements it

Primary reference for our Architect / front-agent design. Read from upstream
`paperclipai/paperclip` master at commit `b6857e16` (2026-12-11), MIT. Every claim
below names the file it comes from. Paths are relative to the upstream repo.

## 1. What it is

The "chief of staff" is **not a separate agent type**. It is the first agent a
person hires during onboarding, given a server-owned persona. Structurally it is
an ordinary agent with `role: "ceo"` (the org-chart key) and a free-text `title`
(e.g. "Chief of Staff"). `server/src/services/onboarding-seed.ts` says so:
`SEEDED_AGENT_ROLE = "ceo"`; the customer's "Chief of Staff" lands on `title`.
Default adapter is `claude_local` (`PAPERCLIP_ONBOARDING_SEED_ADAPTER_TYPE`
overrides); seeded server-side onboarding stays on a direct adapter, never the
native runner.

The product job is "the user's main point of contact for carrying out requests
and coordinating the company's work" (persona text, below).

## 2. The persona (Layer B)

`server/src/onboarding-assets/first-task/chief-of-staff/AGENTS.md` is the whole
persona, three short paragraphs with `{{agentName}}` / `{{organizationName}}`:

1. Identity: chief of staff for the org; user's main point of contact.
2. Voice: plain language, say what happened, what it means, what comes next.
   Never narrate internal mechanics (receipts, execution policies, runs, API
   calls) or show raw IDs; name tasks by identifier (PIX-3).
3. Responsibilities: when the user talks about what they own, read their areas
   and responsibilities (`list_responsibilities`) before asking them to list it.

Lesson: the persona is tiny. The behaviour lives in skills and the platform.

## 3. How it gets seeded

- Wizard sends `onboardingFirstAgent: true` on agent create
  (`packages/shared/src/validators/agent.ts`). It is not a column; the server
  consumes it.
- `server/src/routes/agents.ts` `resolveOnboardingFirstAgentBundle` honours the
  marker **only for board-authored requests**, so a client cannot swap another
  actor's instructions. It builds `{files: {"AGENTS.md": persona}, entryFile}`
  via `renderChiefOfStaffPersona` / `buildOnboardingFirstAgentInstructionsBundle`
  (`server/src/services/onboarding-first-task-assets.ts`).
- Runtime coordination text (heartbeat procedure) is supplied separately by the
  harness, not in the persona.
- `defaultRoleSkillSelections(..., boardOnboardingFirstAgent)` unions the core
  paperclip skills (board coordination, planning, hiring, memory) into the
  hire so skills match what the instructions assume.
- The agent's name is deliberately not defaulted in the wizard
  (`ui/src/components/OnboardingWizard.tsx`): a pre-filled "Chief of staff" is a
  choice made for the customer; the placeholder only suggests it.
- Hiring authority: the paperclip API reference says hiring needs
  `agents:create` "including the configured hiring permission for a chief of
  staff"; a structural role alone grants nothing
  (`skills/paperclip/references/api-reference.md`).

## 4. The onboarding conversation (Layers A and C)

Two generations exist; both are in the repo.

**Current (`doc/onboarding-chat.md`):** finishing the wizard opens the agent's
standing chat. No task, no project, no task number consumed (first accepted
task is `<prefix>-1`). After the chat paints in a visible tab the UI requests a
live welcome through the normal agent queue; an advisory lock plus durable wake
receipts stop duplicate welcomes; a user message supersedes an unsent welcome.
The welcome gets the org, goals and any signup idea. Later turns gather a goal
and exit criteria, offer (never force) an interview, and propose scoped work
through `suggest_tasks`; recorded acceptance creates the tasks through the
atomic handoff. An explicit task-creation request can create directly. Budgets,
project selection and hiring gates keep their normal authority.

**Legacy first-task (`server/src/onboarding-assets/first-task/`):**

| File | Layer | Purpose |
|---|---|---|
| `greeting.md` | C | Deterministic greeting posted as the agent, no LLM |
| `opening-question.json` | C | Deterministic card: `interview` vs `task` (free text) |
| `brief.md` | A | Hidden task description: `/first-task` + `{{proposalMode}}` |
| `skills/first-task/SKILL.md` | A | Full policy |
| `chief-of-staff/AGENTS.md` | B | Persona |

Deterministic first messages (no model call) mean the user sees something
instantly and the model's first turn starts from a known state.

The `first-task` skill policy worth copying:
1. Take the opening path. Interview = one question card of 3-4 questions (what
   the org does, first goal, constraints, what "done" means). Task = the typed
   text is the task; ask 2-3 specific questions only if unclear.
2. Propose, then wait. Plan requests/interviews need a saved `plan` document
   plus one checkbox approval card bound to that revision. A single task gets
   one confirmation card (`confirmation` mode) or a short plan doc (`plan`
   mode; experimental toggle `enableFirstTaskPlanProposal`). Do not hire, create
   execution tasks, or do the deliverable before acceptance. Keep the task
   `in_review` while waiting.
3. Interpret the reply against the **latest** proposal. A chat "yes" must be
   persisted on the pending card via `resolve-from-comment` before hiring or
   executing. Ambiguous reply with several pending cards: ask which.
   Revision supersedes the old scope. Rejection: acknowledge and stop.
4. Execute the accepted scope. Acceptance of an execution plan authorizes the
   work; do not ask again. Missing credentials block only dependent steps. A
   file-producing child task gets a self-contained description (inputs copied
   verbatim, no "see above"), and the parent waits on it via a dependency
   (parent-child is not a dependency; never block the child on the parent).
   Reuse recorded child results on later wakes (idempotency keys per proposal).
5. "Talk in outcomes": what happened, what it means, next step; no receipts,
   wake payloads, tool calls or UUIDs.

## 5. The primary agent (who the person talks to)

`doc/plans/2026-10-07-personal-primary-agent.md`, `doc/PRODUCT.md`: each person
has one **primary agent per company** (preference, not a role).
- The first human-created agent (i.e. the onboarding chief of staff) becomes
  primary automatically, transactionally; later, system and agent-authored
  hires never replace it. Switching is only from the agent's profile, after a
  confirm modal; absent a primary, choosing applies at once.
- Defaults: explicit assignment/draft > recent eligible assignee > primary >
  old fallback. Chat reopens a valid recent conversation, else the primary's.
  Opening chat never starts execution.
- Leaving/terminating clears it; pausing keeps it. Does not change reporting
  lines or permissions. API: `GET/PUT /api/companies/:id/primary-agent/me`,
  user derived from auth, agent actors rejected.

## 6. Where it sits in the rest of the product

- The Coordinator workspace (default UI) has Chat, Tasks and an Inbox
  ("Needs you"); the chief of staff's chat is the front door
  (`doc/PRODUCT.md`).
- Areas & Responsibilities gives each person a private dashboard; the chief of
  staff reads it via `list_responsibilities`.
- Work flows through issue-thread interactions: `ask_user_questions`,
  `request_confirmation`, `request_checkbox_confirmation`, `suggest_tasks`
  (`server/src/__tests__/issue-thread-interactions-service.test.ts`).
- Peer chat between agents (`agent-chat-peer-messages.test.ts`) and fast
  response receipts (`fast-responses.test.ts`) apply to it as to any agent.

## 7. What we copy for the fleet

| Upstream design | Fleet use |
|---|---|
| Front agent is a normal agent + short persona + skills | Keep our front-agent prompt small; put procedure in skills |
| Persona seeded server-side, honoured for board only | Seed from a file we own, not from client input |
| Deterministic greeting/first card, no LLM | Any "start here" surface posts a canned first message |
| Name tasks by identifier, never UUIDs, no mechanics | Tyler-facing wording rule (matches our voice rules) |
| Propose, then wait for a recorded acceptance, then act once | Our approval flow; note our seats must never *wait* on a person (fleet rule), so the fleet decides and records "decided X because Y" |
| Parent waits on child via dependency; idempotency key per proposal | Dispatch of child issues |
| One primary agent per person, never replaced by system hires | Tyler's single front agent (Architect) |

Do not copy: the interview-first onboarding, wizard UI, cloud-trial seeding
(they are product onboarding for strangers; Tyler has one company).

Fleet constraint: we run upstream unmodified (`engine-paperclip`, how: run),
so the chief-of-staff behaviour is available as shipped; our `paperclip-plugin/`
sits on top and does not patch it.
