---
artifact_type: note
type: resource_index
role: link_appendix
status: active
version: 1.0
tenant: personal
created: 2026-10-09
updated: 2026-10-09
derived_from: [_system/manifest.json]
generated_by: _system/scripts/10_build_resources.py
link_count: 246
access_basis: "Shared workspace seat on the publisher's own platform (two seat holders)"
tags: [ai-assisted-agency, client-ascension, resources, links, appendix, derived]
---

# External Link Appendix

> **Derived page — regenerate, do not hand-maintain.** Everything below the
> `BEGIN:GENERATED` comment is rewritten by Phase 10 on every run. Notes you add above the marker
> survive. The authoritative per-lesson record is the `external_links` array in
> `_system/manifest.json`; the authoritative in-context record is each lesson's own resources
> section. This page is the corpus-wide aggregate view of both.

## What belongs here

Every external link that appears anywhere in the course: in a lesson body, under a video, in a
module description, in a downloads block, on a course-level page, or on a non-lesson page. This
page is **exhaustive and unopinionated**. Selection happens in
[[core-resources-to-localize]], not here.

Links to pages *inside* the course platform (lesson-to-lesson navigation) do not belong here —
those are expressed as Obsidian wikilinks between lesson pages.

## Rules this page keeps

1. **URLs verbatim.** Never shortened, normalized, redirect-expanded, or stripped of query
   parameters. The id inside a URL is usually the only thing that makes the resource resolvable.
2. **Anchor text verbatim**, even when useless ("click here"). Commentary goes in Notes.
3. **One row per unique URL, provenance not collapsed.** When several lessons link the same URL,
   the Lessons column lists all of them rather than the row being duplicated. Distinct anchor
   texts for the same URL are joined with ` / `.
4. **Grouped by module in course order**, one table per module, with a final `Uncategorized`
   group for links no lesson owns.
5. **Module-description links are attributed to every lesson in that module** — a link that
   governs twelve lessons should not look like it belongs to none.
6. **Dead and gated links stay.** A dead link is a finding, not a row to delete.

## Column contract

| Column | Meaning |
|---|---|
| Anchor text | The link text exactly as the course wrote it |
| URL | Verbatim |
| Type | From the `external_links[].type` vocabulary in `_system/manifest.schema.json` |
| Lessons | `[[NN - Title]]` wikilink per depending lesson |
| Access | `public` (opens with no extra auth) / `gated` (separate account, purchase or request) / `unknown` (not verified) / `dead` (404 or removed) |
| Notes | Where it was found, occurrence count, and anything the manifest flagged |

---

<!-- BEGIN:GENERATED -->

## Links by module

_246 unique URL(s) across 437 occurrence(s). Generated 2026-10-09 by `_system/scripts/10_build_resources.py` from `_system/manifest.json`. Everything below the marker is rewritten on every run — put your own notes above it._

### Module 01 — Introduction (5 links)

| Anchor text | URL | Type | Lessons | Access | Notes |
|---|---|---|---|---|---|
| https://gamma.app/docs/Mindset-Bottleneck-Thinking-lkwn0egrlwl1ea3 | https://gamma.app/docs/Mindset-Bottleneck-Thinking-lkwn0egrlwl1ea3 | gamma | [[003 - Mindset & Bottleneck Thinking]] | unknown | found in: lesson_body |
| https://assessment-4495b4037097.ca-server.net/assessment?useCase=internal&v=13 | https://assessment-4495b4037097.ca-server.net/assessment?useCase=internal&v=13 | other | [[005 - Onboarding Module]] | unknown | found in: lesson_body |
| https://whop.com/sell/?a=danielfazio | https://whop.com/sell/?a=danielfazio | community | [[006 - How to Accept Payments]] | unknown | found in: lesson_body |
| https://docs.google.com/forms/d/e/1FAIpQLSftUgq2C9vDh5Wut7jdOkAfKPCrAykx90Kl5byg1ecCVdVxZQ/viewform?usp=dialog / Submit Feedback Form | https://docs.google.com/forms/d/e/1FAIpQLSftUgq2C9vDh5Wut7jdOkAfKPCrAykx90Kl5byg1ecCVdVxZQ/viewform?usp=dialog | gform | [[008 - Submit Feedback to Daniel]] | unknown | found in: lesson_body, course_sidebar. course-level link. 2 occurrences |
| https://drive.google.com/file/d/16qaK4Dn6QCmph17efu1G5ghdxl6rZqOb/view?usp=sharing | https://drive.google.com/file/d/16qaK4Dn6QCmph17efu1G5ghdxl6rZqOb/view?usp=sharing | gdrive-file | [[018 - BONUS The AIAA Operator Transformation System]] | unknown | found in: lesson_body |

### Module 02 — Offers (9 links)

| Anchor text | URL | Type | Lessons | Access | Notes |
|---|---|---|---|---|---|
| https://gamma.app/docs/AIAA-Offers-x6jr2brhztt8fwb | https://gamma.app/docs/AIAA-Offers-x6jr2brhztt8fwb | gamma | [[019 - Understanding Front-End Cold Traffic Offers]], [[020 - Product-Market Fit]], [[021 - Claims & Guarantees]], [[022 - Authority, Evidence, Case Studies]], [[024 - Slinging Deals, Upsells, and Cross-Sells]], [[025 - Demand Capture Vs. Demand Generation Offers]] | unknown | found in: lesson_body. 6 occurrences |
| https://gamma.app/docs/Cold-Email-Setup-Offer-V4-ListKit-xex6lfg3nmy5pom | https://gamma.app/docs/Cold-Email-Setup-Offer-V4-ListKit-xex6lfg3nmy5pom | gamma | [[023 - How to Sell High Ticket Offers]], [[047 - VSL Examples + Templates]] | unknown | found in: lesson_body. 2 occurrences |
| https://gamma.app/docs/How-We-Spend-6000day-on-Ads-Profitably-Acquire-120-Clients-Per-Mo-5960npqy32hat85 | https://gamma.app/docs/How-We-Spend-6000day-on-Ads-Profitably-Acquire-120-Clients-Per-Mo-5960npqy32hat85 | gamma | [[023 - How to Sell High Ticket Offers]], [[047 - VSL Examples + Templates]] | unknown | found in: lesson_body. 2 occurrences |
| https://gamma.app/docs/How-to-Sell-High-Ticket-Offers-6x4q28vo0xvyq6e | https://gamma.app/docs/How-to-Sell-High-Ticket-Offers-6x4q28vo0xvyq6e | gamma | [[023 - How to Sell High Ticket Offers]] | unknown | found in: lesson_body |
| https://gamma.app/docs/How-to-Pick-a-Niche-as-a-Beginner-h2xrr9r3bfcvqm0 | https://gamma.app/docs/How-to-Pick-a-Niche-as-a-Beginner-h2xrr9r3bfcvqm0 | gamma | [[026 - Intro How to Pick a Niche as a Beginner]], [[028 - The $15,000 LTV Rule]], [[029 - Using AI to Find & Analyze Niches]], [[030 - Using AI to Build Test Batch Lead Lists]] | unknown | found in: lesson_body. 4 occurrences |
| https://docs.google.com/document/d/1DU9z9d8UqZRudZd7dW00juMGRFWjMauknQPScY7tRPU/edit?usp=sharing | https://docs.google.com/document/d/1DU9z9d8UqZRudZd7dW00juMGRFWjMauknQPScY7tRPU/edit?usp=sharing | gdoc | [[029 - Using AI to Find & Analyze Niches]] | unknown | found in: lesson_body |
| https://manus.im/share/s0Qlxbbm9VcsMBAMU37O6O?replay=1 | https://manus.im/share/s0Qlxbbm9VcsMBAMU37O6O?replay=1 | tool-signup | [[030 - Using AI to Build Test Batch Lead Lists]] | unknown | found in: lesson_body |
| https://gamma.app/docs/Physiology-Hacking-iqxc1zbfgcbf4vm | https://gamma.app/docs/Physiology-Hacking-iqxc1zbfgcbf4vm | gamma | [[032 - (Optional Video) - Physiology Hacking]] | unknown | found in: lesson_body |
| https://gamma.app/docs/AIAA-AdsFunnelsCopywriting-Offers-Packaging-omkvifk251s621c | https://gamma.app/docs/AIAA-AdsFunnelsCopywriting-Offers-Packaging-omkvifk251s621c | gamma | [[033 - Offer Packagings for AdsFunnels Agency]] | unknown | found in: lesson_body |

### Module 03 — Website & VSL (32 links)

| Anchor text | URL | Type | Lessons | Access | Notes |
|---|---|---|---|---|---|
| https://static.app/ | https://static.app/ | tool-signup | [[034 - 0 - Build Your Landing Page With AI (#1 EASIEST METHOD)]] | unknown | found in: lesson_body |
| https://wistia.com/ | https://wistia.com/ | other | [[034 - 0 - Build Your Landing Page With AI (#1 EASIEST METHOD)]] | unknown | found in: lesson_body |
| https://www.aura.build/templates/ca-agency-template-63 | https://www.aura.build/templates/ca-agency-template-63 | template | [[034 - 0 - Build Your Landing Page With AI (#1 EASIEST METHOD)]] | unknown | found in: lesson_body |
| https://www.aura.build/templates/ca-agency-template-81 | https://www.aura.build/templates/ca-agency-template-81 | template | [[034 - 0 - Build Your Landing Page With AI (#1 EASIEST METHOD)]] | unknown | found in: lesson_body |
| https://fissionagency.com/ | https://fissionagency.com/ | other | [[035 - 1 - Landing Pages 101]] | unknown | found in: lesson_body |
| https://hire-ua.com/ | https://hire-ua.com/ | other | [[035 - 1 - Landing Pages 101]] | unknown | found in: lesson_body |
| https://knowledgex.us/ | https://knowledgex.us/ | other | [[035 - 1 - Landing Pages 101]] | unknown | found in: lesson_body |
| https://kucreatives.com/ | https://kucreatives.com/ | other | [[035 - 1 - Landing Pages 101]] | unknown | found in: lesson_body |
| https://rocketeermedia.co/ | https://rocketeermedia.co/ | other | [[035 - 1 - Landing Pages 101]] | unknown | found in: lesson_body |
| https://www.copylinemedia.com/ | https://www.copylinemedia.com/ | other | [[035 - 1 - Landing Pages 101]] | unknown | found in: lesson_body |
| https://www.jhbdigital.com/ | https://www.jhbdigital.com/ | other | [[035 - 1 - Landing Pages 101]] | unknown | found in: lesson_body |
| https://www.leadbird.io/ | https://www.leadbird.io/ | other | [[035 - 1 - Landing Pages 101]] | unknown | found in: lesson_body |
| https://www.onindustries.io/ | https://www.onindustries.io/ | other | [[035 - 1 - Landing Pages 101]] | unknown | found in: lesson_body |
| https://www.revfuel.co/ | https://www.revfuel.co/ | other | [[035 - 1 - Landing Pages 101]] | unknown | found in: lesson_body |
| https://heartl1ne.notion.site/ChatGPT-Landing-Page-Copy-Generation-abb527eb18d94aabb8a44065537899df | https://heartl1ne.notion.site/ChatGPT-Landing-Page-Copy-Generation-abb527eb18d94aabb8a44065537899df | notion | [[038 - 4 - ChatGPT Landing Page Copy]] | unknown | found in: lesson_body |
| https://calendly.com/copylinemedia/template-customization | https://calendly.com/copylinemedia/template-customization | tool-signup | [[040 - Options #1 - Framer Landing Page Template Walkthrough]] | unknown | found in: lesson_body |
| https://framer.com/projects/new?duplicate=wLTJpSAegSJTuf9HwSPQ | https://framer.com/projects/new?duplicate=wLTJpSAegSJTuf9HwSPQ | tool-signup | [[040 - Options #1 - Framer Landing Page Template Walkthrough]] | unknown | found in: lesson_body |
| https://www.youtube.com/watch?v=P5H7zs0RsUM&pp=ygUGZnJhbWVy | https://www.youtube.com/watch?v=P5H7zs0RsUM&pp=ygUGZnJhbWVy | youtube | [[040 - Options #1 - Framer Landing Page Template Walkthrough]] | unknown | found in: lesson_body |
| https://carrd.co/build/436341635eda4d12 | https://carrd.co/build/436341635eda4d12 | tool-signup | [[041 - Options #2 - Carrd Landing Page Template Walkthrough]] | unknown | found in: lesson_body |
| https://carrd.co/build/675c255ed117f832 | https://carrd.co/build/675c255ed117f832 | tool-signup | [[041 - Options #2 - Carrd Landing Page Template Walkthrough]] | unknown | found in: lesson_body |
| https://carrd.co/templates/436341635eda4d12 | https://carrd.co/templates/436341635eda4d12 | tool-signup | [[041 - Options #2 - Carrd Landing Page Template Walkthrough]] | unknown | found in: lesson_body |
| https://carrd.co/templates/675c255ed117f832 | https://carrd.co/templates/675c255ed117f832 | tool-signup | [[041 - Options #2 - Carrd Landing Page Template Walkthrough]] | unknown | found in: lesson_body |
| https://catest.site/ | https://catest.site/ | other | [[042 - Options #3 - WordPress Landing Page Template Walkthrough]] | unknown | found in: lesson_body |
| https://drive.google.com/file/d/1AE8Ug3todKzla0FoTBJToOUYGvsYlr4G/view?usp=share_link | https://drive.google.com/file/d/1AE8Ug3todKzla0FoTBJToOUYGvsYlr4G/view?usp=share_link | gdrive-file | [[042 - Options #3 - WordPress Landing Page Template Walkthrough]] | unknown | found in: lesson_body |
| https://webflow.com/ai-site-builder | https://webflow.com/ai-site-builder | tool-signup | [[043 - BONUS Build Your WebFlow Site With AI]] | unknown | found in: lesson_body |
| https://gamma.app/docs/Video-Sales-Letters-AIAA-ni3k1qge0ejad9t | https://gamma.app/docs/Video-Sales-Letters-AIAA-ni3k1qge0ejad9t | gamma | [[045 - VSL's Intro]], [[046 - VSL Structure & Elements]], [[047 - VSL Examples + Templates]] | unknown | found in: lesson_body. 3 occurrences |
| https://gamma.app/docs/Cold-Email-Setup-Offer-V3-ListKit-tzlzg6ds723z31n | https://gamma.app/docs/Cold-Email-Setup-Offer-V3-ListKit-tzlzg6ds723z31n | gamma | [[047 - VSL Examples + Templates]] | unknown | found in: lesson_body |
| https://gamma.app/docs/Easy-Video-Recording-gi7zq5wulb5lw8c | https://gamma.app/docs/Easy-Video-Recording-gi7zq5wulb5lw8c | gamma | [[048 - Easy Video Recording by Chris Shupe]] | unknown | found in: lesson_body |
| https://sdh6ew39quv.typeform.com/to/RxylwZ6L | https://sdh6ew39quv.typeform.com/to/RxylwZ6L | typeform | [[050 - IMPORTANT How to Submit Your VSL For Review]] | unknown | found in: lesson_body |
| https://drive.google.com/drive/folders/12xuB0AdokwCKm2qlFkiyZMBqebN0-kGT | https://drive.google.com/drive/folders/12xuB0AdokwCKm2qlFkiyZMBqebN0-kGT | gdrive-folder | [[051 - #1 How To Create A Banger VSL For Your B2B Service Offer]] | unknown | found in: lesson_body |
| https://docs.google.com/document/d/1kzgipZ7SuJoV1nittwuazuFHQhelflxTgQ4d1sTDXSs/edit?usp=sharing | https://docs.google.com/document/d/1kzgipZ7SuJoV1nittwuazuFHQhelflxTgQ4d1sTDXSs/edit?usp=sharing | gdoc | [[052 - #2 What You MUST Do Before You Write Your VSL Script And Produce Your VSL]], [[053 - #3 Creating A VSL Creative Brief LIVE]] | unknown | found in: lesson_body. 2 occurrences |
| https://docs.google.com/document/d/1daC-sxCXVQxO46ETxoUBSq_Zms9X3biga5rPlODlVxI/edit?usp=sharing | https://docs.google.com/document/d/1daC-sxCXVQxO46ETxoUBSq_Zms9X3biga5rPlODlVxI/edit?usp=sharing | gdoc | [[054 - #4 How To Write A VSL Script That Speaks To Your Prospects Desires + Pain Points]], [[055 - #5 Writing A VSL Script LIVE]] | unknown | found in: lesson_body. 2 occurrences |

### Module 04 — Client Acquisition (58 links)

| Anchor text | URL | Type | Lessons | Access | Notes |
|---|---|---|---|---|---|
| https://gamma.app/docs/D100-101-ki1z1k2zrzaih02?mode=doc | https://gamma.app/docs/D100-101-ki1z1k2zrzaih02?mode=doc | gamma | [[063 - Full D100 Masterclass (90 Minutes)]] | unknown | found in: lesson_body |
| https://gamma.app/docs/D100-Email-Tech-Setup-6otwxg88icylpfc?mode=doc | https://gamma.app/docs/D100-Email-Tech-Setup-6otwxg88icylpfc?mode=doc | gamma | [[064 - Dream 100 Tech Setup]] | unknown | found in: lesson_body |
| https://gamma.app/docs/How-To-Pick-Your-D100-Tool-i9m8lgt9og0jqxv?mode=doc | https://gamma.app/docs/How-To-Pick-Your-D100-Tool-i9m8lgt9og0jqxv?mode=doc | gamma | [[065 - How to Pick Your Dream 100 Tool]] | unknown | found in: lesson_body |
| https://gamma.app/docs/How-To-Create-Winning-Gamma-Docs-Full-Guide-lcwj4m63219b6ej?mode=doc | https://gamma.app/docs/How-To-Create-Winning-Gamma-Docs-Full-Guide-lcwj4m63219b6ej?mode=doc | gamma | [[066 - How to Create Winning Dream 100 Gamma Docs]] | unknown | found in: lesson_body |
| https://gamma.app/docs/2bslhmxaj6v5oz8 | https://gamma.app/docs/2bslhmxaj6v5oz8 | gamma | [[067 - How to Do D100 For Multiple Stakeholders]] | unknown | found in: lesson_body |
| https://gamma.app/docs/p5he85jz7ylotkl | https://gamma.app/docs/p5he85jz7ylotkl | gamma | [[068 - How to Do D100 Bottleneck Analysis & D100 Signals]] | unknown | found in: lesson_body |
| https://gamma.app/docs/D100-Email-Best-Practices-hhunh53bvhez9fv | https://gamma.app/docs/D100-Email-Best-Practices-hhunh53bvhez9fv | gamma | [[069 - D100 Email Best Practices]] | unknown | found in: lesson_body |
| https://gamma.app/docs/rkoxy3yb2fr0hv7 | https://gamma.app/docs/rkoxy3yb2fr0hv7 | gamma | [[070 - D100 Winning Gamma Doc Templates & Examples]] | unknown | found in: lesson_body |
| https://gamma.app/docs/p84rhzfaigrofuw | https://gamma.app/docs/p84rhzfaigrofuw | gamma | [[071 - How to Create Winning Looms At Your Desk]] | unknown | found in: lesson_body |
| https://gamma.app/docs/auq3p2y0tdcqffq | https://gamma.app/docs/auq3p2y0tdcqffq | gamma | [[072 - How to Create 50+ Looms Per Day]] | unknown | found in: lesson_body |
| https://gamma.app/docs/D100-Super-Looms-o12nll18gtjqt0d | https://gamma.app/docs/D100-Super-Looms-o12nll18gtjqt0d | gamma | [[073 - How To Create Super Looms & Close Any Prospect]] | unknown | found in: lesson_body |
| https://gamma.app/docs/rpiyrhvtjvz13nh | https://gamma.app/docs/rpiyrhvtjvz13nh | gamma | [[074 - How To Analyse The Strength of Your D100]] | unknown | found in: lesson_body |
| https://gamma.app/docs/D100-Hot-Seat-6x6ve4y36v3vae2?mode=doc | https://gamma.app/docs/D100-Hot-Seat-6x6ve4y36v3vae2?mode=doc | gamma | [[075 - Dream 100 Hot Seat]] | unknown | found in: lesson_body |
| https://gamma.app/docs/D100-Automated-8g7t185siyakmq1 | https://gamma.app/docs/D100-Automated-8g7t185siyakmq1 | gamma | [[076 - How To Use Ai to Create D100s FAST]] | unknown | found in: lesson_body |
| https://gamma.app/docs/6u5rmqanzipf8ov | https://gamma.app/docs/6u5rmqanzipf8ov | gamma | [[077 - How To Create No-Brainer D100 Offers]] | unknown | found in: lesson_body |
| https://gamma.app/docs/lvwckhs1qqfynqd | https://gamma.app/docs/lvwckhs1qqfynqd | gamma | [[078 - D100 KPI's]] | unknown | found in: lesson_body |
| https://gamma.app/docs/cosziyfoap5z433 | https://gamma.app/docs/cosziyfoap5z433 | gamma | [[079 - How To Create D100s for Your Specific Offer]] | unknown | found in: lesson_body |
| https://gamma.app/docs/D100-Lead-List-2mlm4ty4zip27p5?mode=doc | https://gamma.app/docs/D100-Lead-List-2mlm4ty4zip27p5?mode=doc | gamma | [[080 - Creating a Dream 100 Lead List]] | unknown | found in: lesson_body |
| https://gamma.app/docs/D100-DMs-dp3uof8s5fpq0ag?mode=doc | https://gamma.app/docs/D100-DMs-dp3uof8s5fpq0ag?mode=doc | gamma | [[081 - How to Send Dream 100 DM's]] | unknown | found in: lesson_body |
| https://gamma.app/docs/How-to-do-D100-publicly-7l98jsrnoqvczy1?mode=doc | https://gamma.app/docs/How-to-do-D100-publicly-7l98jsrnoqvczy1?mode=doc | gamma | [[082 - How to Do Dream 100 Publicly]] | unknown | found in: lesson_body |
| https://gamma.app/docs/amluxgwpt52ty2e | https://gamma.app/docs/amluxgwpt52ty2e | gamma | [[083 - What to Do Once Your D100 Call is Booked]] | unknown | found in: lesson_body |
| https://gamma.app/docs/60jvnu5j8dbaxrt | https://gamma.app/docs/60jvnu5j8dbaxrt | gamma | [[084 - How to Convert Your D100 Into A Sale]] | unknown | found in: lesson_body |
| https://gamma.app/docs/D100-Mentality-f51l7sgntjss19a?mode=doc | https://gamma.app/docs/D100-Mentality-f51l7sgntjss19a?mode=doc | gamma | [[085 - Dream 100 Mentality (MUST WATCH)]] | unknown | found in: lesson_body |
| https://gamma.app/docs/D100-sc567nez31edzzq?mode=doc | https://gamma.app/docs/D100-sc567nez31edzzq?mode=doc | gamma | [[087 - D100 Hall of Fame]] | unknown | found in: lesson_body |
| https://docs.google.com/document/d/1lTLfJA7Y6ZPkcZSnm-v3tIxwnwOqb6CJS1Br1nUGdBQ/edit?usp=sharing | https://docs.google.com/document/d/1lTLfJA7Y6ZPkcZSnm-v3tIxwnwOqb6CJS1Br1nUGdBQ/edit?usp=sharing | gdoc | [[088 - BONUS Dream 100 Claude Project Setup]] | unknown | found in: lesson_body |
| CLICK HERE TO SIGN UP FOR PEEKER | https://www.peeker.ai/?via=clientascension | tool-signup | [[093 - How To Set Up Domains & Inboxes]] | unknown | found in: lesson_body |
| https://drive.google.com/file/d/1TjIs48pwv6UdJt24q26ET2nxdLlFtYz8/view?usp=sharing | https://drive.google.com/file/d/1TjIs48pwv6UdJt24q26ET2nxdLlFtYz8/view?usp=sharing | gdrive-file | [[094 - Leads List Building 101 Before You Start]] | unknown | found in: lesson_body |
| https://gamma.app/docs/List-Building-101-1qi1hbf0dwune0i?mode=doc | https://gamma.app/docs/List-Building-101-1qi1hbf0dwune0i?mode=doc | gamma | [[094 - Leads List Building 101 Before You Start]] | unknown | found in: lesson_body |
| https://gamma.app/docs/Understanding-Your-ICP-slg7egzvdqeze8p?mode=doc | https://gamma.app/docs/Understanding-Your-ICP-slg7egzvdqeze8p?mode=doc | gamma | [[095 - Leads List Building 101 Understanding Your ICP]] | unknown | found in: lesson_body |
| https://gamma.app/docs/List-Building-Two-Types-of-Lists-mv02memf27z7cat?mode=doc | https://gamma.app/docs/List-Building-Two-Types-of-Lists-mv02memf27z7cat?mode=doc | gamma | [[096 - Leads List Building 101 Two Types Of Lists]] | unknown | found in: lesson_body |
| https://docs.google.com/spreadsheets/d/1BkTHzTSabWDhStn5GsjInf_Eefy-TGtYZU4MMZCqjhA/edit?usp=sharing | https://docs.google.com/spreadsheets/d/1BkTHzTSabWDhStn5GsjInf_Eefy-TGtYZU4MMZCqjhA/edit?usp=sharing | gsheet | [[099 - Leads List Building 101 Google Maps Scraping]] | unknown | found in: lesson_body |
| https://gamma.app/docs/Custom-Scraping-nlate5m6a78mei3?mode=doc | https://gamma.app/docs/Custom-Scraping-nlate5m6a78mei3?mode=doc | gamma | [[100 - Leads List Building 101 Custom Scraping]] | unknown | found in: lesson_body |
| https://gamma.app/docs/Cleaning-Lists-si09qsg575du4fn?mode=doc | https://gamma.app/docs/Cleaning-Lists-si09qsg575du4fn?mode=doc | gamma | [[101 - Leads List Building 101 Cleaning Your Lists]] | unknown | found in: lesson_body |
| https://gamma.app/docs/List-Building-KPIs-655154yaathzhz3?mode=doc | https://gamma.app/docs/List-Building-KPIs-655154yaathzhz3?mode=doc | gamma | [[102 - Leads List Building 101 KPIs]] | unknown | found in: lesson_body |
| https://docs.google.com/document/d/1810Ii0jyAuisGY7jwJRkLlozKZkW4ZRqcQngzxe-QkI/edit?usp=sharing | https://docs.google.com/document/d/1810Ii0jyAuisGY7jwJRkLlozKZkW4ZRqcQngzxe-QkI/edit?usp=sharing | gdoc | [[103 - How to Write a High-Converting Cold Email Script]] | unknown | found in: lesson_body |
| https://drive.google.com/drive/folders/1q263PqsMxNbrxuEaaOdI3IvihxnCYEYl?usp=sharing | https://drive.google.com/drive/folders/1q263PqsMxNbrxuEaaOdI3IvihxnCYEYl?usp=sharing | gdrive-folder | [[106 - Claude Skills For Cold Email]] | unknown | found in: lesson_body |
| "The Vault" - 100 cold email conversations that converted to a sales call / https://drive.google.com/drive/folders/1NuNaAaFJNlA3cMmExkv6yBKJmM9fwADr?usp=sharing | https://drive.google.com/drive/folders/1NuNaAaFJNlA3cMmExkv6yBKJmM9fwADr?usp=sharing | gdrive-folder | [[108 - Inbox Management & Booking Sales Calls from Cold Email]], [[275 - Inbox Management & Response Handling]] | unknown | found in: lesson_body. 2 occurrences |
| https://gamma.app/docs/Loom-Video-Cold-Email-Strategy-Guide-jd52isf0c68b1s4 | https://gamma.app/docs/Loom-Video-Cold-Email-Strategy-Guide-jd52isf0c68b1s4 | gamma | [[110 - Filming Loom Videos for Cold Outreach]] | unknown | found in: lesson_body |
| https://docs.google.com/spreadsheets/d/1ks96GGfKuGTu54-39hJJijKGFogIIQtMPOExyA6eAvY/edit?usp=sharing | https://docs.google.com/spreadsheets/d/1ks96GGfKuGTu54-39hJJijKGFogIIQtMPOExyA6eAvY/edit?usp=sharing | gsheet | [[111 - Financial Modeling for Lead Gen Systems]] | unknown | found in: lesson_body |
| Definitive Guide to Creating an Optimized Upwork Profile | https://docs.google.com/document/d/1yg8zDU4sI1IHZrE-dOAS8ngWbMxV3bqobzZl75WHbmE/edit?usp=sharing | gdoc | [[114 - UpWork Profile Optimisation]], [[115 - UpWork Keyword Maxxing]] | unknown | found in: lesson_body. 2 occurrences |
| Upwork Keyword Maxxing Guide | https://docs.google.com/document/d/1PrA0kWcUBqXA_fD4rx6kHVs7JwuSc0gVoLNA1P2N0wI/edit?tab=t.0#heading=h.qd30virluwdg | gdoc | [[115 - UpWork Keyword Maxxing]] | unknown | found in: lesson_body |
| UpWork Proposal Prompt | https://docs.google.com/document/d/1ae7bad2IVGzvUFtE5D6bM4fiQ6iyQWyKTJLXBQ770V0/edit?usp=sharing | gdoc | [[118 - Intro to Proposal Mastery]], [[119 - Finding Jobs on UpWork]], [[120 - Speed to Lead on UpWork]], [[121 - Winning Proposals on UpWork]], [[122 - UpWork Proposal Prompts]] | unknown | found in: lesson_body. 5 occurrences |
| UpWork Search Terms | https://docs.google.com/document/d/1iFxOehRqVB8MuWcRyj04QgV1XyfePRUgypKjPruoT9o/edit?tab=t.0 | gdoc | [[118 - Intro to Proposal Mastery]], [[119 - Finding Jobs on UpWork]], [[120 - Speed to Lead on UpWork]], [[121 - Winning Proposals on UpWork]], [[122 - UpWork Proposal Prompts]] | unknown | found in: lesson_body. 5 occurrences |
| Cold Call Roadmap | https://docs.google.com/document/d/1tzBtt3uzLyxWxVU4ogb85-pPjjSSHmcFkLv3KEd_TfM/copy | gdoc | [[130 - 1 - Cold Call Roadmap]], [[131 - 2 - Cold Calling Overview]], [[132 - 3 - Cold Calling - Intro (Pattern Interrupt)]], [[133 - 4 - Cold Calling - The Hook]], [[134 - 5 - Cold Call Script Writing - Intro]], [[135 - 6 - Cold Call Script Writing - Hook]], [[136 - 7 - Cold Call Script Writing - Objections]], [[137 - 8 - Understanding The Unscripted Sections of a Cold Call - Impact & Commitment]], [[138 - 9 - Understanding The Unscripted Sections of a Cold Call - Qualifying]], [[139 - 10 - Cold Calling Tech Stack]], [[140 - 11 - How to Practice Your Cold Call Intro & Hook]], [[141 - 12 - How To Practice Everything After Your Cold Call Intro & Hook]], [[143 - 14 - How To Make Improvements Cold Calling]] | unknown | found in: lesson_body. 13 occurrences |
| Get phone numbers from ListKit | https://www.listkit.io/ | tool-signup | [[130 - 1 - Cold Call Roadmap]], [[131 - 2 - Cold Calling Overview]], [[132 - 3 - Cold Calling - Intro (Pattern Interrupt)]], [[133 - 4 - Cold Calling - The Hook]], [[134 - 5 - Cold Call Script Writing - Intro]], [[135 - 6 - Cold Call Script Writing - Hook]], [[136 - 7 - Cold Call Script Writing - Objections]], [[137 - 8 - Understanding The Unscripted Sections of a Cold Call - Impact & Commitment]], [[138 - 9 - Understanding The Unscripted Sections of a Cold Call - Qualifying]], [[139 - 10 - Cold Calling Tech Stack]], [[140 - 11 - How to Practice Your Cold Call Intro & Hook]], [[141 - 12 - How To Practice Everything After Your Cold Call Intro & Hook]], [[142 - 13 - Tracking Your Cold Call Metrics]], [[143 - 14 - How To Make Improvements Cold Calling]] | unknown | found in: lesson_body. 14 occurrences |
| Cold Call Activity Tracker | https://docs.google.com/spreadsheets/u/2/d/1tpe6D2A_QU18CKAdNl3wL3to9jIkr2VKvzvWOelRQOo/copy | gsheet | [[142 - 13 - Tracking Your Cold Call Metrics]] | unknown | found in: lesson_body |
| HERE | https://twitter.com/linkedin_legend | social | [[154 - BONUS Top 8 Mistakes Preventing You From Generating Leads From LinkedIn]] | unknown | found in: lesson_body |
| https://gamma.app/docs/How-B2B-Companies-Can-Print-Meetings-With-LinkedIn-In-2026-z5zzmuicvnctwmw?mode=doc | https://gamma.app/docs/How-B2B-Companies-Can-Print-Meetings-With-LinkedIn-In-2026-z5zzmuicvnctwmw?mode=doc | gamma | [[155 - How B2B Companies Can Print Meetings With LinkedIn In 2026]] | unknown | found in: lesson_body |
| https://calendly.com/inovativ/client-ascension-poppy-board-setup-call | https://calendly.com/inovativ/client-ascension-poppy-board-setup-call | tool-signup | [[157 - “Make Viral Content & Generate Leads With AI” with Naz & Amaanath (Founders of Poppy AI)]] | unknown | found in: lesson_body |
| https://drive.google.com/drive/u/3/folders/1kdvh8Lf32CYLPOrG4CC_I73Mios3nZXQ | https://drive.google.com/drive/u/3/folders/1kdvh8Lf32CYLPOrG4CC_I73Mios3nZXQ | gdrive-folder | [[157 - “Make Viral Content & Generate Leads With AI” with Naz & Amaanath (Founders of Poppy AI)]], [[462 - Poppy.ai Overview]], [[463 - POPPY TEAM VIDEO Basics of Poppy AI]], [[464 - Easy Sales Call Analysis & Improvements]], [[465 - The Four-Group System For Content Creation]], [[466 - Supercharged Dream 100 Prospect Analysis]], [[467 - Writing YouTube Scripts With Poppy AI]] | unknown | found in: lesson_body. 7 occurrences |
| https://start.getpoppy.ai/clientascension | https://start.getpoppy.ai/clientascension | tool-signup | [[157 - “Make Viral Content & Generate Leads With AI” with Naz & Amaanath (Founders of Poppy AI)]], [[462 - Poppy.ai Overview]], [[463 - POPPY TEAM VIDEO Basics of Poppy AI]], [[464 - Easy Sales Call Analysis & Improvements]], [[465 - The Four-Group System For Content Creation]], [[466 - Supercharged Dream 100 Prospect Analysis]], [[467 - Writing YouTube Scripts With Poppy AI]] | unknown | found in: lesson_body. 7 occurrences |
| https://youtu.be/LpNFNverylM | https://youtu.be/LpNFNverylM | youtube | [[160 - How To Actually Record YouTube Videos]] | unknown | found in: lesson_body |
| https://youtu.be/OAUnfCv2N3U | https://youtu.be/OAUnfCv2N3U | youtube | [[160 - How To Actually Record YouTube Videos]] | unknown | found in: lesson_body |
| https://youtu.be/W16bvJvcTLk | https://youtu.be/W16bvJvcTLk | youtube | [[160 - How To Actually Record YouTube Videos]] | unknown | found in: lesson_body |
| https://youtu.be/aSdn-lLZ-og | https://youtu.be/aSdn-lLZ-og | youtube | [[160 - How To Actually Record YouTube Videos]] | unknown | found in: lesson_body |
| https://youtu.be/deAzlMzvhRU | https://youtu.be/deAzlMzvhRU | youtube | [[160 - How To Actually Record YouTube Videos]] | unknown | found in: lesson_body |
| https://obsproject.com/download | https://obsproject.com/download | tool-signup | [[163 - BONUS Should I use OBS or Loom Why and HOW]] | unknown | found in: lesson_body |
| CLICK HERE FOR THE FULL GUIDE | https://docs.google.com/document/d/1yuGRTe9GLF39hmHZa41buztZ53b_EVOnELm0Csv_tds/edit?usp=share_link | gdoc | [[164 - BONUS YouTuber Equipment & Setup Guide]] | unknown | found in: lesson_body |

### Module 05 — Sales (16 links)

| Anchor text | URL | Type | Lessons | Access | Notes |
|---|---|---|---|---|---|
| https://gamma.app/docs/Video-1-The-Mindset-of-a-High-Performing-Closer-zbg8ntsig9vksih | https://gamma.app/docs/Video-1-The-Mindset-of-a-High-Performing-Closer-zbg8ntsig9vksih | gamma | [[167 - Introduction The Mindset of a High Performing Closer]] | unknown | found in: lesson_body |
| https://gamma.app/docs/Video-2-Bullet-Proof-Discovery-Structure-5w6ut60kzngbzmh | https://gamma.app/docs/Video-2-Bullet-Proof-Discovery-Structure-5w6ut60kzngbzmh | gamma | [[168 - Bullet Proof Discovery Structure]] | unknown | found in: lesson_body |
| https://gamma.app/docs/Video-3-The-Million-Dollar-Pitch-Architecture-gif5bwfwwcrit9d | https://gamma.app/docs/Video-3-The-Million-Dollar-Pitch-Architecture-gif5bwfwwcrit9d | gamma | [[169 - Million Dollar Pitch Architecture]] | unknown | found in: lesson_body |
| https://gamma.app/docs/Video-4-ROI-Based-Closing-Logic-Objection-Handling-r72v4ldfjevei4v?mode=doc | https://gamma.app/docs/Video-4-ROI-Based-Closing-Logic-Objection-Handling-r72v4ldfjevei4v?mode=doc | gamma | [[170 - ROI Based Closing Logic + Objection Handling]] | unknown | found in: lesson_body |
| https://gamma.app/docs/Video-5-The-Perfect-Flow-Conversation-Method-3ed3tcfg1ocetwh | https://gamma.app/docs/Video-5-The-Perfect-Flow-Conversation-Method-3ed3tcfg1ocetwh | gamma | [[171 - Perfect Flow Conversation Method (how to get back in the sale when things are going sideways)]] | unknown | found in: lesson_body |
| https://docs.google.com/document/d/1_cGqIvdptppZv3IzasIeD4pXO2Fdpow-cPD1xwexLy8/edit?usp=sharing | https://docs.google.com/document/d/1_cGqIvdptppZv3IzasIeD4pXO2Fdpow-cPD1xwexLy8/edit?usp=sharing | gdoc | [[172 - Complete Script Template Breakdown]] | unknown | found in: lesson_body |
| https://gamma.app/docs/How-to-Win-On-Follow-Ups-ayp04y6aum9xxn3 | https://gamma.app/docs/How-to-Win-On-Follow-Ups-ayp04y6aum9xxn3 | gamma | [[173 - Follow Up + Automation example in GHL]] | unknown | found in: lesson_body |
| https://docs.google.com/document/d/1loPhEC5oJnBjKk1fwWF-d7RejkAG5tklwaHz6i670Ck/edit?usp=sharing | https://docs.google.com/document/d/1loPhEC5oJnBjKk1fwWF-d7RejkAG5tklwaHz6i670Ck/edit?usp=sharing | gdoc | [[177 - Pre-Call Copy to Maximize Show Rates]] | unknown | found in: lesson_body |
| Squarespace.com | https://Squarespace.com | tool-signup | [[188 - Buying a Domain & Business Email]] | unknown | found in: lesson_body |
| https://admin.google.com | https://admin.google.com | other | [[188 - Buying a Domain & Business Email]] | unknown | found in: lesson_body |
| https://workspace.google.com/ | https://workspace.google.com/ | other | [[188 - Buying a Domain & Business Email]] | unknown | found in: lesson_body |
| https://www.gohighlevel.com/?fp_ref=454um | https://www.gohighlevel.com/?fp_ref=454um | tool-signup | [[189 - How to Sign Up To GoHighLevel]] | unknown | found in: lesson_body |
| https://affiliates.gohighlevel.com/?fp_ref=client_ascension&share=YUOq3ugMVgIXAv8Ms77v | https://affiliates.gohighlevel.com/?fp_ref=client_ascension&share=YUOq3ugMVgIXAv8Ms77v | tool-signup | [[190 - Installing the GoHighLevel Snapshot]], [[230 - Funnel Templates (Import These)]] | unknown | found in: lesson_body. 2 occurrences |
| https://gamma.app/docs/AIAA-ROI-Calculators-ilzu084jkdfyz87 | https://gamma.app/docs/AIAA-ROI-Calculators-ilzu084jkdfyz87 | gamma | [[198 - 1 - What's an ROI Calculator]], [[199 - 2 - ROI Calculator Logic]], [[200 - 3 - Prompt Engineering ROI Calculators]], [[201 - 4 - Deploying an ROI Calculator]] | unknown | found in: lesson_body. 4 occurrences |
| https://claude.ai/public/artifacts/2abfc18e-3406-48dc-ae5c-52799104e76f | https://claude.ai/public/artifacts/2abfc18e-3406-48dc-ae5c-52799104e76f | tool-signup | [[202 - 5 - ROI Calculators Simplified by Daniel]] | unknown | found in: lesson_body |
| https://claude.ai/public/artifacts/f30e0b02-9888-4d12-be0a-2642f8502d71 | https://claude.ai/public/artifacts/f30e0b02-9888-4d12-be0a-2642f8502d71 | tool-signup | [[202 - 5 - ROI Calculators Simplified by Daniel]] | unknown | found in: lesson_body |

### Module 06 — AI Dashboard (4 links)

| Anchor text | URL | Type | Lessons | Access | Notes |
|---|---|---|---|---|---|
| https://ai.clientascension.com / ACCESS DASHBOARD | https://ai.clientascension.com | course-app | [[203 - AI Dashboard Overview]], [[204 - Chat With AI Clones]], [[205 - Create & Review Offers]], [[206 - Create & Review VSL's]], [[207 - Sales Checklists & Call Reviewer]], [[208 - Cold Email Scriptwriter & Script Reviewer]], [[209 - Landing Page Copywriter & Hiring Scorecard Creator]], [[232 - WORKFLOW Funnel Outline & Strategy Agent]], [[233 - WORKFLOW Funnel Copywriter]], [[234 - WORKFLOW Facebook Ad Library Analysis Automation]], [[235 - WORKFLOW VSL Funnel Writer Agent]], [[236 - WORKFLOW Dream 100 Instagram Personalized DM Automation]], [[237 - WORKFLOW Webinar Funnel Generator Agent]], [[238 - WORKFLOW Static Ad Generator Automation]], [[239 - WORKFLOW Social Media Pain Point Scraper & Ad Script Generator]], [[240 - WORKFLOW Landing Page CRO Analyzer]], [[292 - WORKFLOW Domain Health Analyzer & Alerting Tool]], [[293 - WORKFLOW AI Client Onboarding Automation]], [[294 - WORKFLOW Automated Prospecting GHL CRM]], [[295 - WORKFLOW Cold Email Mass Personalizer Workflow]], [[296 - WORKFLOW Cold Email Scriptwriter]], [[297 - WORKFLOW Booked Meeting Notification + Prospect Research Doc Creator]], [[298 - WORKFLOW Daily Campaign Reports, Health Metrics & Bounce Rate Alerts]], [[339 - WORKFLOW YouTube Script Creator]], [[340 - WORKFLOW RSS-to-Content Pipeline]], [[397 - WORKFLOW Email Flow Writer]], [[398 - WORKFLOW Email Campaign Generator]], [[399 - WORKFLOW AI Content Calendar Generator]], [[400 - WORKFLOW AI Product Photoshoot Generator]] | unknown | found in: lesson_body, course_sidebar. course-level link. 30 occurrences |
| AI Dashboard / https://ai.clientascension.com | https://ai.clientascension.com/ | course-app | [[210 - [IMPORTANT] TROUBLE LOGGING INTO DASHBOARD]], [[319 - WORKFLOW AI Customer Onboarding Automation]] | unknown | found in: lesson_body. 2 occurrences |
| Replit.com | https://replit.com | tool-signup | [[210 - [IMPORTANT] TROUBLE LOGGING INTO DASHBOARD]] | unknown | found in: lesson_body |
| the form HERE. | https://sdh6ew39quv.typeform.com/to/WfpiikFi?typeform-source=learn.clientascension.com | typeform | [[210 - [IMPORTANT] TROUBLE LOGGING INTO DASHBOARD]] | unknown | found in: lesson_body |

### Module 07 — Ads/Funnels/Copywriting Agency [BUSINESS MODEL] (38 links)

| Anchor text | URL | Type | Lessons | Access | Notes |
|---|---|---|---|---|---|
| https://docs.google.com/document/d/1vGeLb-ogOomMe9ESBuFPvOukYg8RYpcna_I5wpcCeSI/edit?tab=t.0 | https://docs.google.com/document/d/1vGeLb-ogOomMe9ESBuFPvOukYg8RYpcna_I5wpcCeSI/edit?tab=t.0 | gdoc | [[215 - What Makes a Good Ad]] | unknown | found in: lesson_body |
| https://www.clickfunnels.com/signup-flow?aff=2bc65466-a90d-4de5-a42b-fdfba4445d77 | https://www.clickfunnels.com/signup-flow?aff=2bc65466-a90d-4de5-a42b-fdfba4445d77 | tool-signup | [[225 - 1 - Workplace Settings & Style Sheets]], [[226 - 2 - Basic Landing Page Elements & Settings]], [[227 - 3 - Live Page Edit]], [[228 - 4 - Quick Page from Scratch]], [[229 - 5 - Stylesheets]], [[230 - Funnel Templates (Import These)]] | unknown | found in: lesson_body. 6 occurrences |
| https://sharing.myclickfunnels.com/funnels/claim/lot/fc9ec | https://sharing.myclickfunnels.com/funnels/claim/lot/fc9ec | template | [[230 - Funnel Templates (Import These)]] | unknown | found in: lesson_body |
| https://sharing.myclickfunnels.com/funnels/claim/vsl-call-funnel/7ff00 | https://sharing.myclickfunnels.com/funnels/claim/vsl-call-funnel/7ff00 | template | [[230 - Funnel Templates (Import These)]] | unknown | found in: lesson_body |
| https://sharing.myclickfunnels.com/funnels/claim/webinarfunnel/0df48 | https://sharing.myclickfunnels.com/funnels/claim/webinarfunnel/0df48 | template | [[230 - Funnel Templates (Import These)]] | unknown | found in: lesson_body |
| https://drive.google.com/file/d/1-p2T35uPVGFYveCL8Dk1_hd4MACZWe5d/view?usp=drive_link | https://drive.google.com/file/d/1-p2T35uPVGFYveCL8Dk1_hd4MACZWe5d/view?usp=drive_link | gdrive-file | [[232 - WORKFLOW Funnel Outline & Strategy Agent]] | unknown | found in: lesson_body |
| https://drive.google.com/file/d/1pgjwA-UdEW6t3xZuEYcq5UNFRmf9Hi_H/view?usp=drive_link | https://drive.google.com/file/d/1pgjwA-UdEW6t3xZuEYcq5UNFRmf9Hi_H/view?usp=drive_link | gdrive-file | [[233 - WORKFLOW Funnel Copywriter]] | unknown | found in: lesson_body |
| https://drive.google.com/file/d/1P_gsWRobab6740nYaYL5kbJ15KYGwBgJ/view?usp=drive_link | https://drive.google.com/file/d/1P_gsWRobab6740nYaYL5kbJ15KYGwBgJ/view?usp=drive_link | gdrive-file | [[234 - WORKFLOW Facebook Ad Library Analysis Automation]] | unknown | found in: lesson_body |
| https://drive.google.com/file/d/1NWWpyx5ssLcbHF0KOgTdk48HMycCQVcL/view?usp=drive_link | https://drive.google.com/file/d/1NWWpyx5ssLcbHF0KOgTdk48HMycCQVcL/view?usp=drive_link | gdrive-file | [[235 - WORKFLOW VSL Funnel Writer Agent]] | unknown | found in: lesson_body |
| https://drive.google.com/file/d/1ee4R95QKNGArQAsA75f6QiirOaLayVEv/view?usp=drive_link | https://drive.google.com/file/d/1ee4R95QKNGArQAsA75f6QiirOaLayVEv/view?usp=drive_link | gdrive-file | [[236 - WORKFLOW Dream 100 Instagram Personalized DM Automation]] | unknown | found in: lesson_body |
| https://drive.google.com/file/d/1_2dxYt3YzAsqLEPCoUuhJX2XuTja4nD0/view?usp=drive_link | https://drive.google.com/file/d/1_2dxYt3YzAsqLEPCoUuhJX2XuTja4nD0/view?usp=drive_link | gdrive-file | [[237 - WORKFLOW Webinar Funnel Generator Agent]] | unknown | found in: lesson_body |
| https://drive.google.com/file/d/1EJHdN8zkZ_Sv8WmoWRRaS7Y2gm_-_5bO/view?usp=sharing | https://drive.google.com/file/d/1EJHdN8zkZ_Sv8WmoWRRaS7Y2gm_-_5bO/view?usp=sharing | gdrive-file | [[238 - WORKFLOW Static Ad Generator Automation]] | unknown | found in: lesson_body |
| https://drive.google.com/file/d/1HQ_IR5g8fFiptUmYQ2UkJFhuwMYYrokB/view?usp=drive_link | https://drive.google.com/file/d/1HQ_IR5g8fFiptUmYQ2UkJFhuwMYYrokB/view?usp=drive_link | gdrive-file | [[239 - WORKFLOW Social Media Pain Point Scraper & Ad Script Generator]] | unknown | found in: lesson_body |
| https://drive.google.com/file/d/1C1zkhP8FR76lP1XB27_kHkq3FxBPHkA_/view?usp=drive_link | https://drive.google.com/file/d/1C1zkhP8FR76lP1XB27_kHkq3FxBPHkA_/view?usp=drive_link | gdrive-file | [[240 - WORKFLOW Landing Page CRO Analyzer]] | unknown | found in: lesson_body |
| https://docs.google.com/document/d/1c0mjvR_JQ4-YcFOPFXA5111CVwTGO8YKi7v6hEFPk9U/edit?usp=sharing | https://docs.google.com/document/d/1c0mjvR_JQ4-YcFOPFXA5111CVwTGO8YKi7v6hEFPk9U/edit?usp=sharing | gdoc | [[241 - Introduction to AI Copywriting]] | unknown | found in: lesson_body |
| https://gamma.app/docs/AI-Copywriting-gwgsihlkdz9mmfv | https://gamma.app/docs/AI-Copywriting-gwgsihlkdz9mmfv | gamma | [[241 - Introduction to AI Copywriting]], [[242 - Automated Market Research (with & without sales call transcripts)]], [[243 - AI Sales Page Copy]], [[244 - AI VSL Scripts (Gamma Doc VSL's + Talking Head VSL's)]], [[245 - Writing Optin Sequences with AI]], [[246 - Writing Broadcast Emails with AI]], [[247 - Writing Breakout Videos & Pre-call Emails with AI]], [[248 - Writing Video Ad Scripts with AI]], [[249 - Making Static Ads with AI]] | unknown | found in: lesson_body. 9 occurrences |
| https://manus.im/invitation/SHB7TJXNNQJY | https://manus.im/invitation/SHB7TJXNNQJY | tool-signup | [[241 - Introduction to AI Copywriting]] | unknown | found in: lesson_body |
| https://manus.im/share/Kqtc6cVvluCFlDmQU225gb?replay=1 | https://manus.im/share/Kqtc6cVvluCFlDmQU225gb?replay=1 | tool-signup | [[241 - Introduction to AI Copywriting]] | unknown | found in: lesson_body |
| https://docs.google.com/document/d/1PzYNxKtyAA-tLfQBhT6515OToTBziowA0xtBNQ74_Gg/edit?usp=sharing | https://docs.google.com/document/d/1PzYNxKtyAA-tLfQBhT6515OToTBziowA0xtBNQ74_Gg/edit?usp=sharing | gdoc | [[242 - Automated Market Research (with & without sales call transcripts)]] | unknown | found in: lesson_body |
| https://manus.im/share/81o6nANasNVkIbgFWYxeiF?replay=1 | https://manus.im/share/81o6nANasNVkIbgFWYxeiF?replay=1 | tool-signup | [[242 - Automated Market Research (with & without sales call transcripts)]] | unknown | found in: lesson_body. 2 occurrences |
| https://manus.im/share/AgPSTtk3HseYLW49YhXENu?replay=1 | https://manus.im/share/AgPSTtk3HseYLW49YhXENu?replay=1 | tool-signup | [[242 - Automated Market Research (with & without sales call transcripts)]], [[243 - AI Sales Page Copy]], [[244 - AI VSL Scripts (Gamma Doc VSL's + Talking Head VSL's)]], [[249 - Making Static Ads with AI]] | unknown | found in: lesson_body. 4 occurrences |
| https://b2bsales-lezypn.manus.space/ | https://b2bsales-lezypn.manus.space/ | other | [[243 - AI Sales Page Copy]] | unknown | found in: lesson_body |
| https://docs.google.com/document/d/1XKx6Yh3CgOK5s9fGSfjRRe9xzllA7NyEzGJbOWO5iP4/edit?usp=sharing | https://docs.google.com/document/d/1XKx6Yh3CgOK5s9fGSfjRRe9xzllA7NyEzGJbOWO5iP4/edit?usp=sharing | gdoc | [[243 - AI Sales Page Copy]] | unknown | found in: lesson_body |
| https://docs.google.com/document/d/1z2pHfNEKywh0w3MAkgqZqXTfxTLyRjlIOjmFx6oQPfM/edit?usp=sharing | https://docs.google.com/document/d/1z2pHfNEKywh0w3MAkgqZqXTfxTLyRjlIOjmFx6oQPfM/edit?usp=sharing | gdoc | [[244 - AI VSL Scripts (Gamma Doc VSL's + Talking Head VSL's)]] | unknown | found in: lesson_body |
| https://gamma.app/docs/AI-Gamma-Doc-VSL-Example-nis9f6ujvhkfbh1 | https://gamma.app/docs/AI-Gamma-Doc-VSL-Example-nis9f6ujvhkfbh1 | gamma | [[244 - AI VSL Scripts (Gamma Doc VSL's + Talking Head VSL's)]] | unknown | found in: lesson_body |
| https://manus.im/share/dTosS9dLOUeZxXboO3H4qm?replay=1 | https://manus.im/share/dTosS9dLOUeZxXboO3H4qm?replay=1 | tool-signup | [[244 - AI VSL Scripts (Gamma Doc VSL's + Talking Head VSL's)]] | unknown | found in: lesson_body |
| https://docs.google.com/document/d/1HcfL9r4PyN342cf-iejUf5X_BcZwYtt821swTOkE2FY/edit?usp=sharing | https://docs.google.com/document/d/1HcfL9r4PyN342cf-iejUf5X_BcZwYtt821swTOkE2FY/edit?usp=sharing | gdoc | [[247 - Writing Breakout Videos & Pre-call Emails with AI]] | unknown | found in: lesson_body |
| https://docs.google.com/document/d/1MmnC88WYzIlZIMecfrDn7ItHfXKLuty8I46WgU8zTco/edit?usp=sharing | https://docs.google.com/document/d/1MmnC88WYzIlZIMecfrDn7ItHfXKLuty8I46WgU8zTco/edit?usp=sharing | gdoc | [[247 - Writing Breakout Videos & Pre-call Emails with AI]] | unknown | found in: lesson_body |
| https://docs.google.com/document/d/1WismnZ7oBllzbeuc2QKnbknnYpW-wWvqvc9eTQM2Pug/edit?usp=sharing | https://docs.google.com/document/d/1WismnZ7oBllzbeuc2QKnbknnYpW-wWvqvc9eTQM2Pug/edit?usp=sharing | gdoc | [[247 - Writing Breakout Videos & Pre-call Emails with AI]] | unknown | found in: lesson_body |
| https://docs.google.com/document/d/1csHTlXXAP7mob-250WpOEKni7RLn9Isfz4-HSaECBhM/edit?usp=sharing | https://docs.google.com/document/d/1csHTlXXAP7mob-250WpOEKni7RLn9Isfz4-HSaECBhM/edit?usp=sharing | gdoc | [[247 - Writing Breakout Videos & Pre-call Emails with AI]] | unknown | found in: lesson_body |
| https://docs.google.com/document/d/1pFp3Y41fDnsJ5ZZeRddBs5g9m9u4fW3dhzLttXMdL0Y/edit?usp=sharing | https://docs.google.com/document/d/1pFp3Y41fDnsJ5ZZeRddBs5g9m9u4fW3dhzLttXMdL0Y/edit?usp=sharing | gdoc | [[247 - Writing Breakout Videos & Pre-call Emails with AI]] | unknown | found in: lesson_body |
| https://go.clientascension.ai/precall-info | https://go.clientascension.ai/precall-info | other | [[247 - Writing Breakout Videos & Pre-call Emails with AI]] | unknown | found in: lesson_body |
| https://docs.google.com/document/d/1vGeLb-ogOomMe9ESBuFPvOukYg8RYpcna_I5wpcCeSI/edit?usp=sharing | https://docs.google.com/document/d/1vGeLb-ogOomMe9ESBuFPvOukYg8RYpcna_I5wpcCeSI/edit?usp=sharing | gdoc | [[248 - Writing Video Ad Scripts with AI]] | unknown | found in: lesson_body |
| https://www.adbrownie.com/ | https://www.adbrownie.com/ | other | [[248 - Writing Video Ad Scripts with AI]] | unknown | found in: lesson_body |
| https://docs.google.com/document/d/1fchqhX56uZeDPofeTdQQa2jHFRL0aY7vLkjrUCYTHuI/edit?usp=sharing | https://docs.google.com/document/d/1fchqhX56uZeDPofeTdQQa2jHFRL0aY7vLkjrUCYTHuI/edit?usp=sharing | gdoc | [[249 - Making Static Ads with AI]] | unknown | found in: lesson_body |
| https://www.canva.com/design/DAGSqdMfze0/fpHSzroGX8JjxRo_P9orSw/edit?utm_content=DAGSqdMfze0&utm_campaign=designshare&utm_medium=link2&utm_source=sharebutton | https://www.canva.com/design/DAGSqdMfze0/fpHSzroGX8JjxRo_P9orSw/edit?utm_content=DAGSqdMfze0&utm_campaign=designshare&utm_medium=link2&utm_source=sharebutton | canva | [[251 - 1 - Dream 100 Overview]] | unknown | found in: lesson_body |
| https://docs.google.com/document/d/111LoWza9u0E0UqXTlQuukJnrur2ZsELTmF2aOVtgITs/edit?usp=sharing | https://docs.google.com/document/d/111LoWza9u0E0UqXTlQuukJnrur2ZsELTmF2aOVtgITs/edit?usp=sharing | gdoc | [[255 - 4 - How I Landed Gym Launch]] | unknown | found in: lesson_body |
| https://docs.google.com/document/d/1URDbBlASf95Z2o9Hu23_AtNQq5555CzNJJqw6IO0yBs/edit?tab=t.0 | https://docs.google.com/document/d/1URDbBlASf95Z2o9Hu23_AtNQq5555CzNJJqw6IO0yBs/edit?tab=t.0 | gdoc | [[265 - BONUS The Ultimate Dream 100 Implementation Guide]] | unknown | found in: lesson_body |

### Module 08 — Cold Email Lead Gen Agency [BUSINESS MODEL] (15 links)

| Anchor text | URL | Type | Lessons | Access | Notes |
|---|---|---|---|---|---|
| https://drive.google.com/file/d/1wVU4RG2RmlRZTIw8oRFP4uP9g5JpH4Yc/view?usp=sharing | https://drive.google.com/file/d/1wVU4RG2RmlRZTIw8oRFP4uP9g5JpH4Yc/view?usp=sharing | gdrive-file | [[271 - How to Write Cold Emails 101]] | unknown | found in: lesson_body |
| https://drive.google.com/file/d/1iYoZj-SFJ9i8iZPFyDxdPQji_Y0kl7HA/view?usp=sharing | https://drive.google.com/file/d/1iYoZj-SFJ9i8iZPFyDxdPQji_Y0kl7HA/view?usp=sharing | gdrive-file | [[272 - Real Cold Email Examples]] | unknown | found in: lesson_body |
| https://www.smartlead.ai/?via=43ab79 | https://www.smartlead.ai/?via=43ab79 | tool-signup | [[274 - How to Setup Smartlead]] | unknown | found in: lesson_body |
| https://drive.google.com/file/d/1liAmxZQ6prJUtKLThXkvaAWmwH-L6vmz/view?usp=sharing | https://drive.google.com/file/d/1liAmxZQ6prJUtKLThXkvaAWmwH-L6vmz/view?usp=sharing | gdrive-file | [[278 - Executing the Loom Video Strategy]] | unknown | found in: lesson_body |
| https://docs.google.com/document/d/14tJ_R-VD0NlBtRH3iNV8-4Zob9GKVJO0UFJ3mK2_CAo/edit#heading=h.vo8eue7rr9op | https://docs.google.com/document/d/14tJ_R-VD0NlBtRH3iNV8-4Zob9GKVJO0UFJ3mK2_CAo/edit#heading=h.vo8eue7rr9op | gdoc | [[279 - How to Mass Personalize Your Cold Email Campaigns]] | unknown | found in: lesson_body |
| https://drive.google.com/file/d/11iGljrGDy8nvc_3Z8tuNsbBjJLrLPKbW/view?usp=sharing | https://drive.google.com/file/d/11iGljrGDy8nvc_3Z8tuNsbBjJLrLPKbW/view?usp=sharing | gdrive-file | [[281 - Course Overview]], [[282 - Module 1 - Onboarding]], [[283 - Module 2 -Infrastructure]], [[284 - Module 3 -Billing Ops]], [[285 - Module 4 -The Campaign Engine]], [[286 - Module 5 -Inbox Management]], [[287 - Module 6 -Client Communication]], [[288 - Module 7 -Quick Wins]], [[289 - Module 8 -Scaling]], [[290 - Module 9 -Hiring]], [[291 - Assets Pack]] | unknown | found in: lesson_body. 11 occurrences |
| https://drive.google.com/file/d/1UaQ2WjmCRiVbtzkrGzD--ESJO8_y9dwl/view?usp=sharing | https://drive.google.com/file/d/1UaQ2WjmCRiVbtzkrGzD--ESJO8_y9dwl/view?usp=sharing | gdrive-file | [[281 - Course Overview]], [[282 - Module 1 - Onboarding]], [[283 - Module 2 -Infrastructure]], [[284 - Module 3 -Billing Ops]], [[285 - Module 4 -The Campaign Engine]], [[286 - Module 5 -Inbox Management]], [[287 - Module 6 -Client Communication]], [[288 - Module 7 -Quick Wins]], [[289 - Module 8 -Scaling]], [[290 - Module 9 -Hiring]], [[291 - Assets Pack]] | unknown | found in: lesson_body. 11 occurrences |
| https://gamma.app/docs/Module-2-Infrastructure-g8i8dkxozi0mwse | https://gamma.app/docs/Module-2-Infrastructure-g8i8dkxozi0mwse | gamma | [[281 - Course Overview]], [[282 - Module 1 - Onboarding]], [[283 - Module 2 -Infrastructure]], [[284 - Module 3 -Billing Ops]], [[285 - Module 4 -The Campaign Engine]], [[286 - Module 5 -Inbox Management]], [[287 - Module 6 -Client Communication]], [[288 - Module 7 -Quick Wins]], [[289 - Module 8 -Scaling]], [[290 - Module 9 -Hiring]], [[291 - Assets Pack]] | unknown | found in: lesson_body. 11 occurrences |
| https://drive.google.com/file/d/1KwDIcQ3mAzIfG-Z92YK3ZtzMfkgkjrws/view?usp=drive_link | https://drive.google.com/file/d/1KwDIcQ3mAzIfG-Z92YK3ZtzMfkgkjrws/view?usp=drive_link | gdrive-file | [[292 - WORKFLOW Domain Health Analyzer & Alerting Tool]] | unknown | found in: lesson_body |
| https://drive.google.com/file/d/1Sns74dIHPalN-d6n-VAu_ABYwwbIgTdC/view?usp=drive_link | https://drive.google.com/file/d/1Sns74dIHPalN-d6n-VAu_ABYwwbIgTdC/view?usp=drive_link | gdrive-file | [[293 - WORKFLOW AI Client Onboarding Automation]] | unknown | found in: lesson_body |
| https://drive.google.com/file/d/1r8kv81mAxeiSmMV7DGlwaLnr1wjnXJol/view?usp=drive_link | https://drive.google.com/file/d/1r8kv81mAxeiSmMV7DGlwaLnr1wjnXJol/view?usp=drive_link | gdrive-file | [[294 - WORKFLOW Automated Prospecting GHL CRM]] | unknown | found in: lesson_body |
| https://drive.google.com/file/d/12JyVPJUDHntAm60tFj2_qyW8phBdUKzc/view?usp=drive_link | https://drive.google.com/file/d/12JyVPJUDHntAm60tFj2_qyW8phBdUKzc/view?usp=drive_link | gdrive-file | [[295 - WORKFLOW Cold Email Mass Personalizer Workflow]] | unknown | found in: lesson_body |
| https://drive.google.com/file/d/1QERDPljOzHTEI-NJjxmpjokTiwVUX142/view?usp=drive_link | https://drive.google.com/file/d/1QERDPljOzHTEI-NJjxmpjokTiwVUX142/view?usp=drive_link | gdrive-file | [[296 - WORKFLOW Cold Email Scriptwriter]] | unknown | found in: lesson_body |
| https://drive.google.com/file/d/1m6O65o0dh9Cm1Zk2mzQDtCU6aEZzWii7/view?usp=drive_link | https://drive.google.com/file/d/1m6O65o0dh9Cm1Zk2mzQDtCU6aEZzWii7/view?usp=drive_link | gdrive-file | [[297 - WORKFLOW Booked Meeting Notification + Prospect Research Doc Creator]] | unknown | found in: lesson_body |
| https://drive.google.com/file/d/168quIIeTvAJ6kqpgoCo0V3h5iAgjIWtU/view?usp=drive_link | https://drive.google.com/file/d/168quIIeTvAJ6kqpgoCo0V3h5iAgjIWtU/view?usp=drive_link | gdrive-file | [[298 - WORKFLOW Daily Campaign Reports, Health Metrics & Bounce Rate Alerts]] | unknown | found in: lesson_body |

### Module 09 — AI Automation Agency [BUSINESS MODEL] (2 links)

| Anchor text | URL | Type | Lessons | Access | Notes |
|---|---|---|---|---|---|
| https://drive.google.com/drive/folders/1vad8UYv-riNTITgrVELIcHEZN_1Yhvt4?usp=sharing | https://drive.google.com/drive/folders/1vad8UYv-riNTITgrVELIcHEZN_1Yhvt4?usp=sharing | gdrive-folder | [[299 - 1 - The Automation Agency Model In A Nutshell]], [[300 - 2 - What Do You Sell]], [[301 - 3 - Who Do You Sell To]], [[302 - 4 - Tools Of The Trade]], [[303 - 5 - Automation Agency Offers]], [[304 - 6 - Lead Gen - Ads]], [[305 - 7 - Lead Gen - Cold Email]], [[306 - 8 - Lead Gen - LinkedIn]], [[307 - 9 - Lead Gen - Network]], [[308 - 10 - Lead Gen - Upwork]], [[309 - 11 - Lead Gen - TLDR]], [[310 - 12 - Sales - Part 1]], [[311 - 13 - Sales - Part 2]], [[312 - 14 - Sales - Example Discovery Call]], [[313 - 15 - Sales - Example Scoping Call]], [[314 - 16 - Onboarding Process]], [[315 - 17 - Client Management]], [[316 - 18 - Project Scoping]], [[317 - 19 - Scoping Process Breakdown]], [[318 - 20 - Product Design Underlying Principles]] | unknown | found in: lesson_body. 20 occurrences |
| https://drive.google.com/file/d/1W0bSkRy7B_MfYx6yV1B4nHnzgm4dVfiz/view?usp=sharing | https://drive.google.com/file/d/1W0bSkRy7B_MfYx6yV1B4nHnzgm4dVfiz/view?usp=sharing | gdrive-file | [[319 - WORKFLOW AI Customer Onboarding Automation]] | unknown | found in: lesson_body |

### Module 10 — Content Marketing Agency [BUSINESS MODEL] (15 links)

| Anchor text | URL | Type | Lessons | Access | Notes |
|---|---|---|---|---|---|
| https://gamma.app/docs/Content-Ideas-That-Get-Results-foggp4q6voirvr8 | https://gamma.app/docs/Content-Ideas-That-Get-Results-foggp4q6voirvr8 | gamma | [[321 - Content Ideas That Get Results]] | unknown | found in: lesson_body |
| https://gamma.app/docs/How-To-Write-YouTube-Scripts-That-Actually-Get-Results-wvzwmxx6a06ieza | https://gamma.app/docs/How-To-Write-YouTube-Scripts-That-Actually-Get-Results-wvzwmxx6a06ieza | gamma | [[322 - How to Write YouTube Scripts That Drive Client Results]] | unknown | found in: lesson_body |
| https://www.opus.pro/?via=d34b2c | https://www.opus.pro/?via=d34b2c | tool-signup | [[323 - Maximizing Content Value With Opus AI]] | unknown | found in: lesson_body |
| https://chatgpt.com/g/g-68d2c9b047d88191a216475e5c0aa5cb-thumbnail-ideas-gpt | https://chatgpt.com/g/g-68d2c9b047d88191a216475e5c0aa5cb-thumbnail-ideas-gpt | tool-signup | [[324 - Designing High-Converting Thumbnails]] | unknown | found in: lesson_body |
| https://gamma.app/docs/Thumbnails-That-Get-Clicks-if7knkea85njqdr | https://gamma.app/docs/Thumbnails-That-Get-Clicks-if7knkea85njqdr | gamma | [[324 - Designing High-Converting Thumbnails]] | unknown | found in: lesson_body |
| CLICK HERE | https://pikzels.com?via=clientascension | tool-signup | [[325 - Creating Thumbnails With Pikzels AI]] | unknown | found in: lesson_body |
| https://gamma.app/docs/Hiring-Video-Editors-9ibg007kgwliiu3 | https://gamma.app/docs/Hiring-Video-Editors-9ibg007kgwliiu3 | gamma | [[327 - How to Hire Video Editors]] | unknown | found in: lesson_body |
| https://h50va7su58c.typeform.com/to/ng04g5hn | https://h50va7su58c.typeform.com/to/ng04g5hn | typeform | [[327 - How to Hire Video Editors]] | unknown | found in: lesson_body |
| https://chatgpt.com/g/g-68357927192881919ce556d9ff3cfde3-buyer-avatar-gpt | https://chatgpt.com/g/g-68357927192881919ce556d9ff3cfde3-buyer-avatar-gpt | tool-signup | [[330 - Research Document Creation Part 2]] | unknown | found in: lesson_body |
| https://docs.google.com/document/d/1dGyyRNRG8A6smCty_vbBZqqMApxTtEM9DZeMnSi1WI0/edit?usp=sharing | https://docs.google.com/document/d/1dGyyRNRG8A6smCty_vbBZqqMApxTtEM9DZeMnSi1WI0/edit?usp=sharing | gdoc | [[331 - Making Ad Scripts Fast With Poppy AI]] | unknown | found in: lesson_body |
| https://chatgpt.com/g/g-68cc0612c8448191a78bb4ee34321595-static-ad-headline-gpt | https://chatgpt.com/g/g-68cc0612c8448191a78bb4ee34321595-static-ad-headline-gpt | tool-signup | [[333 - How to Make Static Ads]] | unknown | found in: lesson_body |
| https://www.canva.com/design/DAGxf-85px0/2-Zm0f9b3Lyv8V9W3z5w_A/view?utm_content=DAGxf-85px0&utm_campaign=designshare&utm_medium=link&utm_source=publishsharelink&mode=preview | https://www.canva.com/design/DAGxf-85px0/2-Zm0f9b3Lyv8V9W3z5w_A/view?utm_content=DAGxf-85px0&utm_campaign=designshare&utm_medium=link&utm_source=publishsharelink&mode=preview | canva | [[333 - How to Make Static Ads]] | unknown | found in: lesson_body |
| https://drive.google.com/file/d/1xoYPUPbS-GkShu55XblOK8IWKLV8sjsx/view?usp=drive_link | https://drive.google.com/file/d/1xoYPUPbS-GkShu55XblOK8IWKLV8sjsx/view?usp=drive_link | gdrive-file | [[338 - WORKFLOW Zoom Call Multi Content Copywriter + Scheduler]] | unknown | found in: lesson_body |
| https://drive.google.com/file/d/1wByqkGDVABQLWGBA0GtGp9Sm_K3pL22Y/view?usp=drive_link | https://drive.google.com/file/d/1wByqkGDVABQLWGBA0GtGp9Sm_K3pL22Y/view?usp=drive_link | gdrive-file | [[339 - WORKFLOW YouTube Script Creator]] | unknown | found in: lesson_body |
| https://drive.google.com/file/d/1Y94n_K9soj-lQeR2VrIit4mJuDQ4_ANo/view?usp=drive_link | https://drive.google.com/file/d/1Y94n_K9soj-lQeR2VrIit4mJuDQ4_ANo/view?usp=drive_link | gdrive-file | [[340 - WORKFLOW RSS-to-Content Pipeline]] | unknown | found in: lesson_body |

### Module 11 — E-Com Email Marketing Agency [BUSINESS MODEL] (9 links)

| Anchor text | URL | Type | Lessons | Access | Notes |
|---|---|---|---|---|---|
| https://gamma.app/docs/What-TF-Is-Ecommerce-Email-Marketing--kurkskzbho8vodr | https://gamma.app/docs/What-TF-Is-Ecommerce-Email-Marketing--kurkskzbho8vodr | gamma | [[350 - What is E-Commerce Email Marketing]] | unknown | found in: lesson_body |
| https://gamma.app/docs/Email-Marketing-Agency-Operations-and-Fulfillment--6gbznxqmxdnxdnq | https://gamma.app/docs/Email-Marketing-Agency-Operations-and-Fulfillment--6gbznxqmxdnxdnq | gamma | [[351 - Email Marketing Agency Operations & Fulfillment]] | unknown | found in: lesson_body |
| https://gamma.app/docs/Agency-Marketing-8esu2vitap2ka9j | https://gamma.app/docs/Agency-Marketing-8esu2vitap2ka9j | gamma | [[352 - Agency Marketing]] | unknown | found in: lesson_body |
| https://gamma.app/docs/Sales-Process-bepvrw1af1auhpr | https://gamma.app/docs/Sales-Process-bepvrw1af1auhpr | gamma | [[353 - Sales Process]] | unknown | found in: lesson_body |
| https://drive.google.com/embeddedfolderview?id=1lJs-NZKx9b7Q-VSQjQtETr3Glq49zJaK#list | https://drive.google.com/embeddedfolderview?id=1lJs-NZKx9b7Q-VSQjQtETr3Glq49zJaK#list | gdrive-file | [[371 - Campaign Strategy]] | unknown | found in: lesson_body |
| https://drive.google.com/file/d/1z7JYvmulvVx9ooJiLzsuN7eZXOfxUY36/view?usp=drive_link | https://drive.google.com/file/d/1z7JYvmulvVx9ooJiLzsuN7eZXOfxUY36/view?usp=drive_link | gdrive-file | [[397 - WORKFLOW Email Flow Writer]] | unknown | found in: lesson_body |
| https://drive.google.com/file/d/15cz8ItPTrOPAYk8ZWomINmw3zuC9Ncqn/view?usp=drive_link | https://drive.google.com/file/d/15cz8ItPTrOPAYk8ZWomINmw3zuC9Ncqn/view?usp=drive_link | gdrive-file | [[398 - WORKFLOW Email Campaign Generator]] | unknown | found in: lesson_body |
| https://drive.google.com/file/d/1hh8zgvHts64yWj30VcwPhP6QOlos_DVd/view?usp=drive_link | https://drive.google.com/file/d/1hh8zgvHts64yWj30VcwPhP6QOlos_DVd/view?usp=drive_link | gdrive-file | [[399 - WORKFLOW AI Content Calendar Generator]] | unknown | found in: lesson_body |
| https://drive.google.com/file/d/1YT29l8dnGAtH_61chL8OiKxzqVs4uLnk/view?usp=drive_link | https://drive.google.com/file/d/1YT29l8dnGAtH_61chL8OiKxzqVs4uLnk/view?usp=drive_link | gdrive-file | [[400 - WORKFLOW AI Product Photoshoot Generator]] | unknown | found in: lesson_body |

### Module 12 — Onboarding, Operations & Systems (16 links)

| Anchor text | URL | Type | Lessons | Access | Notes |
|---|---|---|---|---|---|
| https://ai.clientascension.com/chat-with-andre | https://ai.clientascension.com/chat-with-andre | course-app | [[401 - Quick intro by Andre Haykal Jr]] | unknown | found in: lesson_body |
| https://gamma.app/docs/Basic-Finance-Accounting-Tax-Investing-symx1ewot1h1t5s | https://gamma.app/docs/Basic-Finance-Accounting-Tax-Investing-symx1ewot1h1t5s | gamma | [[402 - Basic Finance Accounting, Tax, Investing]] | unknown | found in: lesson_body |
| https://docs.google.com/document/d/11WOHXqPvH_cU3DKAmWKBEuzibnPm2_Ta8wV4mj7iMBg/preview?usp=embed_googleplus | https://docs.google.com/document/d/11WOHXqPvH_cU3DKAmWKBEuzibnPm2_Ta8wV4mj7iMBg/preview?usp=embed_googleplus | gdoc | [[403 - Client Fulfillment, Operations, & Systems with Andre Haykal Jr]] | unknown | found in: lesson_body |
| https://gamma.app/docs/Client-Fulfillment-Operations-Systems-4dmxhj488x68woh | https://gamma.app/docs/Client-Fulfillment-Operations-Systems-4dmxhj488x68woh | gamma | [[403 - Client Fulfillment, Operations, & Systems with Andre Haykal Jr]] | unknown | found in: lesson_body |
| https://docs.google.com/document/d/1LmspqXY_okkNtspr-QbDl_AsfjmRArU6Ix1uIkPpSNo/edit?usp=sharing | https://docs.google.com/document/d/1LmspqXY_okkNtspr-QbDl_AsfjmRArU6Ix1uIkPpSNo/edit?usp=sharing | gdoc | [[405 - Client Contracts]] | unknown | found in: lesson_body |
| https://docs.google.com/document/d/1q-PB4k_IWUDhGYqO3ky3rgDmIwOaHB3ZigKsQq3PuPc/edit?usp=sharing | https://docs.google.com/document/d/1q-PB4k_IWUDhGYqO3ky3rgDmIwOaHB3ZigKsQq3PuPc/edit?usp=sharing | gdoc | [[405 - Client Contracts]] | unknown | found in: lesson_body |
| https://trello.com/invite/b/SIFIKgGU/f5aade09e094757c45fbaac62e285962/client-x-knowledgex | https://trello.com/invite/b/SIFIKgGU/f5aade09e094757c45fbaac62e285962/client-x-knowledgex | tool-signup | [[406 - Onboarding Process For New Clients]] | unknown | found in: lesson_body |
| https://docs.google.com/document/d/1Uv7UwxL4zokCOPQxbD7qbTpJCpDXKiwLlzZ4nZIbPcc/edit?tab=t.0#heading=h.53s53gua3c1d | https://docs.google.com/document/d/1Uv7UwxL4zokCOPQxbD7qbTpJCpDXKiwLlzZ4nZIbPcc/edit?tab=t.0#heading=h.53s53gua3c1d | gdoc | [[415 - How To Hire a Designer & Other Project-Based Roles]] | unknown | found in: lesson_body |
| https://www.loom.com/share/6afb124a15e84f15b2d8f32950599ba5?sid=d605045e-7266-43be-add5-5287f82b003b | https://www.loom.com/share/6afb124a15e84f15b2d8f32950599ba5?sid=d605045e-7266-43be-add5-5287f82b003b | loom | [[415 - How To Hire a Designer & Other Project-Based Roles]] | unknown | found in: lesson_body |
| https://www.remotelyx.com/ | https://www.remotelyx.com/ | other | [[415 - How To Hire a Designer & Other Project-Based Roles]] | unknown | found in: lesson_body |
| https://x.com/thedanielfazio/status/1975569502789149015 | https://x.com/thedanielfazio/status/1975569502789149015 | social | [[415 - How To Hire a Designer & Other Project-Based Roles]] | unknown | found in: lesson_body |
| https://aliabdaal.notion.site/We-re-Hiring-a-Content-Exec-bccb3ef6c4c94cdfb85bf6d25926a9d5 | https://aliabdaal.notion.site/We-re-Hiring-a-Content-Exec-bccb3ef6c4c94cdfb85bf6d25926a9d5 | notion | [[416 - Perfect Example Of An A-Player Hiring Funnel]] | unknown | found in: lesson_body |
| https://docs.google.com/forms/d/e/1FAIpQLSejhkyuP6DWkL8Mf6JMc3X7vYQOvrM-9RXUpWZIwpr6vYUuDA/viewform | https://docs.google.com/forms/d/e/1FAIpQLSejhkyuP6DWkL8Mf6JMc3X7vYQOvrM-9RXUpWZIwpr6vYUuDA/viewform | gform | [[416 - Perfect Example Of An A-Player Hiring Funnel]] | unknown | found in: lesson_body |
| https://twitter.com/AliAbdaal/status/1696889334433985011 | https://twitter.com/AliAbdaal/status/1696889334433985011 | social | [[416 - Perfect Example Of An A-Player Hiring Funnel]] | unknown | found in: lesson_body |
| https://clientascension.slack.com/archives/C02LJL5AA11/p1716824648380769 | https://clientascension.slack.com/archives/C02LJL5AA11/p1716824648380769 | community | [[426 - CEO Dashboard]] | unknown | found in: lesson_body |
| https://docs.google.com/spreadsheets/d/1B-hWGoN7XhL7rFEdg4aoWkrW5RtGYePibXHVk8Uzn4A/edit?usp=sharing | https://docs.google.com/spreadsheets/d/1B-hWGoN7XhL7rFEdg4aoWkrW5RtGYePibXHVk8Uzn4A/edit?usp=sharing | gsheet | [[426 - CEO Dashboard]] | unknown | found in: lesson_body |

### Module 13 — AI Development & Workflows (23 links)

| Anchor text | URL | Type | Lessons | Access | Notes |
|---|---|---|---|---|---|
| https://docs.google.com/document/d/1iw_cCbGQNsbmJVCctoSPrRZycJCEBufyRANGK9AR58k/edit?usp=sharing | https://docs.google.com/document/d/1iw_cCbGQNsbmJVCctoSPrRZycJCEBufyRANGK9AR58k/edit?usp=sharing | gdoc | [[427 - Hermes Agent Masterclass]] | unknown | found in: lesson_body |
| https://gamma.app/docs/Hermes-Agent-AI-That-Works-For-You-wy2n0qcleazfo98 | https://gamma.app/docs/Hermes-Agent-AI-That-Works-For-You-wy2n0qcleazfo98 | gamma | [[427 - Hermes Agent Masterclass]] | unknown | found in: lesson_body |
| https://www.demanddynasty.com/ | https://www.demanddynasty.com/ | other | [[428 - BONUS AI Dream 100 Machine]] | unknown | found in: lesson_body |
| https://docs.google.com/document/d/17n-1RObHemPusv2lXf3EaZp9RH98OEmNPX3sStewBYQ/edit?tab=t.0 | https://docs.google.com/document/d/17n-1RObHemPusv2lXf3EaZp9RH98OEmNPX3sStewBYQ/edit?tab=t.0 | gdoc | [[429 - START HERE How To Use AI Agents To Capitalize On Sales Velocity]] | unknown | found in: lesson_body |
| https://gamma.app/docs/How-to-Use-AI-to-Capitalize-on-Your-Sales-Velocity-327h4z7xylrlj4z | https://gamma.app/docs/How-to-Use-AI-to-Capitalize-on-Your-Sales-Velocity-327h4z7xylrlj4z | gamma | [[429 - START HERE How To Use AI Agents To Capitalize On Sales Velocity]] | unknown | found in: lesson_body |
| https://code.visualstudio.com/ | https://code.visualstudio.com/ | other | [[430 - [DO NOT SKIP] VSCode Setup - OpenCode Claude Access Removed]] | unknown | found in: lesson_body |
| https://docs.google.com/document/d/17n-1RObHemPusv2lXf3EaZp9RH98OEmNPX3sStewBYQ/edit?usp=sharing | https://docs.google.com/document/d/17n-1RObHemPusv2lXf3EaZp9RH98OEmNPX3sStewBYQ/edit?usp=sharing | gdoc | [[431 - 1 - Intro + Claude Code Setup]], [[432 - 2 - Claude Code Workspace Setup]], [[433 - 3 - Connecting API Keys + Ad Creation Workflow]], [[434 - 4 - Claude Code & Meta Ads]], [[435 - 5 - MCP Servers, CLI Tools, & Email Marketing Design]], [[436 - 6 - Skills Workflows]], [[437 - 7 - Cheap Alternative AI Models]] | unknown | found in: lesson_body. 7 occurrences |
| https://opencode.ai/download | https://opencode.ai/download | tool-signup | [[431 - 1 - Intro + Claude Code Setup]], [[432 - 2 - Claude Code Workspace Setup]], [[433 - 3 - Connecting API Keys + Ad Creation Workflow]], [[434 - 4 - Claude Code & Meta Ads]], [[435 - 5 - MCP Servers, CLI Tools, & Email Marketing Design]], [[436 - 6 - Skills Workflows]], [[437 - 7 - Cheap Alternative AI Models]] | unknown | found in: lesson_body. 7 occurrences |
| https://drive.google.com/file/d/1uuXpEIUX0vo1tK4D01pH03GJHkxbCZkj/view?usp=sharing | https://drive.google.com/file/d/1uuXpEIUX0vo1tK4D01pH03GJHkxbCZkj/view?usp=sharing | gdrive-file | [[432 - 2 - Claude Code Workspace Setup]], [[433 - 3 - Connecting API Keys + Ad Creation Workflow]], [[434 - 4 - Claude Code & Meta Ads]], [[435 - 5 - MCP Servers, CLI Tools, & Email Marketing Design]], [[436 - 6 - Skills Workflows]], [[437 - 7 - Cheap Alternative AI Models]] | unknown | found in: lesson_body. 6 occurrences |
| https://fal.ai/ | https://fal.ai/ | tool-signup | [[433 - 3 - Connecting API Keys + Ad Creation Workflow]] | unknown | found in: lesson_body |
| https://kimi.com/coding | https://kimi.com/coding | tool-signup | [[437 - 7 - Cheap Alternative AI Models]] | unknown | found in: lesson_body |
| https://platform.minimax.io/subscribe/coding-plan | https://platform.minimax.io/subscribe/coding-plan | other | [[437 - 7 - Cheap Alternative AI Models]] | unknown | found in: lesson_body |
| https://z.ai/subscribe | https://z.ai/subscribe | tool-signup | [[437 - 7 - Cheap Alternative AI Models]] | unknown | found in: lesson_body |
| https://gamma.app/docs/SYSTEMS-THINKING-101-The-Foundation-of-Agency-Success-032i3qm9bvqio18 | https://gamma.app/docs/SYSTEMS-THINKING-101-The-Foundation-of-Agency-Success-032i3qm9bvqio18 | gamma | [[438 - Systems Thinking 101]] | unknown | found in: lesson_body |
| https://n8n.io/ | https://n8n.io/ | tool-signup | [[441 - N8N Hosting Cloud vs Self Host Setup Guide]] | unknown | found in: lesson_body |
| https://railway.com/ | https://railway.com/ | tool-signup | [[441 - N8N Hosting Cloud vs Self Host Setup Guide]] | unknown | found in: lesson_body |
| https://www.hostinger.com/ | https://www.hostinger.com/ | tool-signup | [[441 - N8N Hosting Cloud vs Self Host Setup Guide]] | unknown | found in: lesson_body |
| https://whimsical.com/n8n-example-JdABq9xcFdTfsTLW5PDvE8 | https://whimsical.com/n8n-example-JdABq9xcFdTfsTLW5PDvE8 | tool-signup | [[447 - First Win Working Automation in 10 Minutes]] | unknown | found in: lesson_body |
| https://n8n.io/workflows/ | https://n8n.io/workflows/ | tool-signup | [[448 - Where to Find More N8N Templates]] | unknown | found in: lesson_body |
| https://n8nworkflows.xyz/ | https://n8nworkflows.xyz/ | other | [[448 - Where to Find More N8N Templates]] | unknown | found in: lesson_body |
| https://zie619.github.io/n8n-workflows/ | https://zie619.github.io/n8n-workflows/ | other | [[448 - Where to Find More N8N Templates]] | unknown | found in: lesson_body |
| https://drive.google.com/drive/folders/1gjP9a7GeIg0FtlItF1mvqOiXnpa072QR?usp=sharing | https://drive.google.com/drive/folders/1gjP9a7GeIg0FtlItF1mvqOiXnpa072QR?usp=sharing | gdrive-folder | [[449 - 1 - Intro to N8N]], [[450 - 2 - N8N Interface]], [[451 - 3 - Basic Data & Logic]], [[452 - 4 - Trigger Types & Setup]], [[453 - 5 - Basic Flow Connections & Gmail Setup]], [[454 - 6 - Form Creation & Basic AI Agent Setup]], [[455 - 7 - API Masterclass]], [[456 - 8 - Webhooks & Flow Control]], [[457 - 9 - Booking Automation Example]], [[458 - 10 - Data Processing & Google Sheet Setup]], [[459 - 11 - Error Handling & Automation]], [[460 - 12 - Vector Stores For Agent Personalization & Data Retrieval]], [[461 - 13 - LIVE RAG Agent Build Walkthrough]] | unknown | found in: lesson_body. 13 occurrences |
| https://pastebin.com/usN5i5JJ | https://pastebin.com/usN5i5JJ | tool-signup | [[460 - 12 - Vector Stores For Agent Personalization & Data Retrieval]] | unknown | found in: lesson_body |

### Module 14 — Guest Coaching Calls (3 links)

| Anchor text | URL | Type | Lessons | Access | Notes |
|---|---|---|---|---|---|
| https://makeitryne.ai/ | https://makeitryne.ai/ | other | [[470 - Content Automation Mastery with Ryne Bandolik of MakeItRyne.ai]] | unknown | found in: lesson_body |
| https://www.instagram.com/makeitryne.ai/ | https://www.instagram.com/makeitryne.ai/ | social | [[470 - Content Automation Mastery with Ryne Bandolik of MakeItRyne.ai]] | unknown | found in: lesson_body |
| https://www.youtube.com/@makeitryne | https://www.youtube.com/@makeitryne | youtube | [[470 - Content Automation Mastery with Ryne Bandolik of MakeItRyne.ai]] | unknown | found in: lesson_body |

### Uncategorized (1 link)

| Anchor text | URL | Type | Lessons | Access | Notes |
|---|---|---|---|---|---|
| SUBMIT BUG REPORT | https://sdh6ew39quv.typeform.com/to/WfpiikFi | typeform | — | unknown | found in: course_sidebar. course-level link |
