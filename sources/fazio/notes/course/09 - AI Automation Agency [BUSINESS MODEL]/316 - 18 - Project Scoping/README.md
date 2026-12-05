---
artifact_type: note
type: source
role: video_synthesis
status: active
version: 1.0
tenant: personal
created: 2026-09-10
updated: 2026-09-10
source:
  lesson_number: 316
  module: "AI Automation Agency [BUSINESS MODEL]"
  position_in_module: 18
  title: "18 - Project Scoping"
  duration: "13:15"
  duration_seconds: 795
  video_host: "wistia"
  media_id: "valg70i7t2"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843062/posts/2192469325"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[315 - 17 - Client Management]]"
  - "[[317 - 19 - Scoping Process Breakdown]]"
display_name: 18 - Project Scoping
summary: "Scoping is the design step before any automation gets built: define the goal, inventory what the client already has, then flowchart the exact logic connecting the two."
module_dir: "09 - AI Automation Agency [BUSINESS MODEL]"
prev: "[[315 - 17 - Client Management]]"
next: "[[317 - 19 - Scoping Process Breakdown]]"
concepts: ["[[Airtable]]"]
tags: [ai-assisted-agency, client-ascension, project-scoping, automation-design, black-box-framework, effectual-reasoning]
---

# 316 - 18 - Project Scoping

## TL;DR

Scoping is the design step before any automation gets built: define the goal, inventory what the client already has, then flowchart the exact logic connecting the two. The instructor argues this is the one part of agency work AI can't take over, and walks through his three-step process using a real Airtable/Softr client-portal build as the case study.

## What This Lesson Teaches

After this lesson you can run a structured scoping pass on a new build instead of improvising: write a goal statement that anchors every downstream decision, inventory the client's existing stack rather than assume you need new tools, and turn the gap between the two into a visual decision map — trigger, branches, actions, error handling, terminator — before opening any automation platform.

## The Play

1. **Define the goal.** State what you're building, for whom, the immediate outcome it gets them, the downstream benefit that unlocks, and the manual work it removes. Example given: a live dashboard so a client's team can track ad spend, ROAS, CPA, and cost-per-call, so they can make better campaign and staffing calls, without manually pulling numbers from five separate platforms.
2. **Find your inputs — effectual reasoning.** Rather than assume you need to source new tools ("causal reasoning" — going shopping for ingredients), inventory what's already available: the client's current tech stack, their data storage, any API endpoints, and whatever AI prompting, formulas, or functions can reshape data that's already there. He likens this to cooking with what's in the cupboard.
3. **Traverse the gap — design the black box.** Map input-to-output logic as a flowchart: start at the trigger, add every decision point (if/then, yes/no branches), add the action each branch takes, add error handling, and end at a terminator step confirming the goal is met.

Framing device behind steps 1 and 3: every build is input → black box → output. The output is what the client asked for; the black box is the undefined automation logic connecting the two. Scoping designs what goes inside that box before any build tool gets opened.

## Tools & Stack

- **Lucidchart** — flowcharting tool the instructor uses to map every automation's logic before building it; his stated default (rejects Whimsical on looks, Excalidraw for losing diagrams when cookies clear, Miro for costing more with no added benefit).
- **Airtable** — backend database in the case study (Portal Users and Clients tables); standard on every client build per the instructor.
- **Softr.io** — front-end portal layer in the case study: handles signup, login, and the ad-creative approval/revision interface.
- **ChatGPT / OpenRouter** — the AI layer for transforming inputs (prompt-driven data manipulation) inside a build.
- **make.com, Zapier, n8n** — named as the integration/automation platforms the case-study build ran on.

## Scripts / Templates / Prompts

Rather than a literal script, the instructor teaches a fill-in-the-blank goal statement: name the system, the client, the immediate outcome, the downstream benefit it enables, and the manual step it eliminates. He notes the same anchor-statement shape (ICP, problem, desired result) anchors his cold-email angles too — copy, lead lists, and campaign structure trace back to that one sentence.

## Numbers & Benchmarks

- **13:15** — total lesson runtime.
- **~$5–9/month** — cost the instructor cites for a Lucidchart subscription, given as the reason cost isn't a real objection to using it.
- **90%** — the instructor's estimate of how much of an agency's sales depend on scoping skill specifically, not build execution; his stated reason clients actually buy the service.
- **Five platforms** — tools the sales-tracker example says the client was manually pulling data from before the build.

## Pitfalls

- **Skipping the goal statement** — building without first naming the client, immediate outcome, downstream benefit, and eliminated step leaves you designing blind; it's the anchor for every later choice, not an optional intro.
- **Defaulting to causal reasoning** — assuming you need new tools before starting, instead of inventorying what the client's stack already provides (API access, existing tables, AI keys), wastes time a build could have started without.
- **Treating scoping as a written doc instead of a visual map** — the case study's bug (new signups linking to a blank, disconnected client record) is the kind of edge case a flowchart's decision branches surface that prose requirements miss.
- **Not designing for the off-script path** — in automations or chatbot flows alike, skipping a decision branch for unexpected input leaves the system undefined the moment a user or record doesn't match the happy path.

## Related Lessons

- [[315 - 17 - Client Management]] — the lesson just before this one in sequence.
- [[317 - 19 - Scoping Process Breakdown]] — the lesson just after this one; picks up with the live Lucidchart walkthrough this lesson sets up but doesn't show.

## Resources / Links

**Links**
- [https://drive.google.com/drive/folders/1vad8UYv-riNTITgrVELIcHEZN_1Yhvt4?usp=sharing](https://drive.google.com/drive/folders/1vad8UYv-riNTITgrVELIcHEZN_1Yhvt4?usp=sharing)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843062/posts/2192469325._
