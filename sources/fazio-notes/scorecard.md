# Fazio scorecard: our FOUNDER offer vs Client Ascension cold-traffic / cold-email criteria

Board #17518 (Fazio 2/3). LLM-augmented agency playbook built by Max from course notes; ours to publish (Tyler, 12-02). Written 2026-11-23.
Scope: what Daniel Fazio and the Client Ascension coaches teach in the captured text. No criterion below is invented; every one carries a verbatim quote and a file path. Where a criterion probably lives only in a video, that row says so.

## 0. Coverage and limits (read first)

- **Captured and read:** lesson bodies for Offers, Picking a Niche, Offer Packagings, Landing Pages, VSLs, VSLs Advanced, Dream 100, Cold Email, Cold Email 101, Cold Email Agency Delivery Playbook, Upwork Mastery, Cold Call, LinkedIn, ROI Calculators, AI System Builds; plus the linked Google Docs, PDFs and the 14 captured Gamma docs.
- **Not captured (Cloudflare 403 "Just a moment" on gamma.app, tried curl and Playwright 2026-11-23):** the Gamma docs that carry the core Offers, VSL, Niche and Follow-up teaching: `AIAA-Offers`, `Video-Sales-Letters-AIAA`, `How-to-Pick-a-Niche-as-a-Beginner`, `How-to-Sell-High-Ticket-Offers`, `How-to-Win-On-Follow-Ups`, `Loom-Video-Cold-Email-Strategy-Guide`, `D100-Email-Best-Practices`, `D100-Lead-List`, `D100-DMs`, `List-Building-KPIs`, `Module-2-Infrastructure` (the Delivery Playbook text). All are listed in `gamma-pending.txt`. Several Drive PDFs (Cold Email 101 "How to Write Cold Emails 101", "30 Scripts That Won", "The Vault", Loom Strategy Document) were never captured either.
- **Video only (no transcript):** every lesson in Offers (Claims & Guarantees, Authority/Evidence, Front-End Cold Traffic Offers, High Ticket), Landing Page Formula and Psychology, VSL Structure, the 3 types of VSLs, Cold Email KPIs, "Best pricing + offer structure for a lead gen agency", Upwork speed-to-lead. Rows that depend on these say **(likely video-only)**.
- **Example docs written by AI, not Fazio criteria:** `linked-google/1z2pHf...` (DFY Cold Email VSL script), `linked-google/1XKx6...` (B2B Sales Page Copy), `linked-gamma/AI-Gamma-Doc-VSL-Example...`. They contain invented stats ("500 clients", "3-5% positive response"). I use them only for page/VSL structure, never for numbers.
- **Two Fazio-school authors disagree on volume** (Bonnier "10 hyper-personalized beats 500 generic" vs Haykal "30,000 emails minimum"). Both are quoted; decision 4 resolves it.

Path key (all under `net/work/offers/fazio/text/`):
S1 `linked-google/1810Ii0jyAuisGY7jwJRkLlozKZkW4ZRqcQngzxe-QkI.md` (cold email scripts doc) · S2 `linked-google/1daC-sxCXVQxO46ETxoUBSq_Zms9X3biga5rPlODlVxI.md` (VSL Script Framework) · S3 `attachments/2163892529_How-to-Do-Cold-Email-in-2026.md` · S4 `linked-gamma/D100-101-ki1z1k2zrzaih02.md` · S5 `linked-gamma/6u5rmqanzipf8ov.md` (D100 Offers) · S6 `linked-gamma/cosziyfoap5z433.md` (D100 Deliverables) · S7 `linked-google/1URDbBlASf95Z2o9Hu23_AtNQq5555CzNJJqw6IO0yBs.md` (Dream 100 guide) · S8 `linked-gamma/2bslhmxaj6v5oz8.md` (Stakeholders) · S9 `linked-gamma/60jvnu5j8dbaxrt.md` (D100 on a sales call) · S10 `linked-gamma/auq3p2y0tdcqffq.md` (Cinematic Looms) · S11 `linked-google/1lTLfJA7Y6ZPkcZSnm-v3tIxwnwOqb6CJS1Br1nUGdBQ.md` (Marquee prompts) · S12 `linked-google/14tJ_R-VD0NlBtRH3iNV8-4Zob9GKVJO0UFJ3mK2_CAo.md` (mass personalization openers) · S13 `linked-gamma/Cold-Email-Setup-Offer-V4-ListKit-xex6lfg3nmy5pom.md` · S14 `linked-gamma/AIAA-AdsFunnelsCopywriting-Offers-Packaging-omkvifk251s621c.md` · S15 `linked-gamma/AIAA-ROI-Calculators-ilzu084jkdfyz87.md` · S16 `linked-google/1tzBtt3uzLyxWxVU4ogb85-pPjjSSHmcFkLv3KEd_TfM.md` (cold call roadmap) · S17 `attachments/2165154904_LinkedIn_Mastery_for_Client_Ascension_1_.md` · S18 `linked-google/1ae7bad2IVGzvUFtE5D6bM4fiQ6iyQWyKTJLXBQ770V0.md` (Upwork proposal prompt) · S19 `linked-google/1pFp3Y41fDnsJ5ZZeRddBs5g9m9u4fW3dhzLttXMdL0Y.md` (pre-call assets) · S20 `linked-google/1ks96GGfKuGTu54-39hJJijKGFogIIQtMPOExyA6eAvY.md` (financial model sheet) · S21 `linked-gamma/Cleaning-Lists-si09qsg575du4fn.md` · S22 `linked-google/1DU9z9d8UqZRudZd7dW00juMGRFWjMauknQPScY7tRPU.md` (niche prompt) · S24 `attachments/2162711058_How_to_Conduct_a_Case_Study_Interview.md` · S25 `linked-google/1MmnC88WYzIlZIMecfrDn7ItHfXKLuty8I46WgU8zTco.md` (no-show prevention).

## 1-3. Criteria, our status, gap, exact fix

Status key: PASS / FAIL / UNKNOWN (UNKNOWN = we have not measured it, or the criterion is not visible in our spec).

| # | Criterion | Fazio verbatim + path | Our status and gap | Exact fix in Fazio's words |
|---|---|---|---|---|
| 1 | **Guarantee: result + timeframe, with money on it** | "We can help you accomplish X (calls, revenue, time, followers, leads) in Y timeframe, fully guaranteed." (S1). "I'll run your account for free for 14 days, and DM set for you, for $0. No catches. And I guarantee I'll book you a minimum of 5 quality calls or I'll send you $300." (S7, Step 3) | **FAIL (partial).** Ours is "two weeks risk-free, no cost if they don't like it": a satisfaction trial with no stated result and no number. Fazio also has a satisfaction type ("60 day satisfaction guarantee written between us in a contract", S19) but only after "stipulate that you actually follow the program to a reasonable degree. Not those contracts that have 35 stipulations". The 14-day free window itself matches his example. | "Only add a timeframe or guarantee you can deliver." (S17). State the deliverable and date: working component live on their staging in 14 days "or I'll send you $X". |
| 2 | **Free work, free implementation, dream state on a platter** | "Free Work", "Free Implementation", "Dream State On A Platter" (S5, "What Makes A D100 Offer?"). "Both of the offers are absolutely excellent, but the D100 offer is an even BETTER offer. Why...? Free work implemented with 0 risk / Giving the prospect EXACTLY what they want upfront" (S5). | **PASS.** A built component for their open req is free, specific work, with zero risk for them. He does not use the words "grand slam" anywhere in the captured text; the equivalent is "Free work implemented with 0 risk". | Keep. Say it on the page: "This is free work people normally pay for. Both you and the prospect need to be aware of this." (S5) |
| 3 | **Two offers: cold-traffic offer line AND D100 offer** | "There are 2 types of offers within AIAA. 1 Cold Traffic Offer 2 D100 Specific Offers. BOTH can & will work on cold traffic when doing D100." Example: "In 30 Days We Will Get Your YouTube Channel Booking Qualified Sales Calls - Completely Done-For-You (Even If You Have 0 Subscribers Now)" (S5) | **FAIL.** Our D100 offer exists (the component). Our cold-traffic offer line does not: "hire a 1099 senior engineer instead of a W-2" has no outcome, no timeframe, no "even if". | Write the headline in his pattern: "In [N] days we will have [outcome] ... Completely Done-For-You (Even If [their objection])". See section 4. |
| 4 | **Core outcome, not the labor** | "The core outcome we provide is NOT 'better ads' or 'ads that drop CPMs'." and "They don't want 'high quality editing'... They want money." (S7, Step 1). "'The more Done-for-you a service is, the easier it is to sell' - Daniel Fazio" (S4) | **FAIL.** "A 1099 senior engineer" sells an input (a person to manage). Their outcome is the shipped thing the job post asks for, and no 3-month hire. | Tie everything to "the core outcome the prospect ACTUALLY wants" (S7, commandment 8): their roadmap item shipped, not a headcount swap. Keep 1099 as the how, in the offer line. |
| 5 | **Specificity: only they can benefit** | "The only person on planet earth who should be able to benefit from that specific D100 is that prospect." (S4). "A lack of specificity will kill your D100 before you even start" (S4) | **PASS.** Component built from their job post is as specific as it gets. | Keep. Add the reason on the page (criterion 22). |
| 6 | **Give the solution, do not describe it** | "Never ever tell the prospect what the solution is, GIVE them the solution... complete end-to-end solution" (S4). "Push button easy. All the prospect has to do to get results with the free thing we give is to say yes." (S7) | **PASS** if the component runs without them doing work; **UNKNOWN** whether our component is "push button" (needs their data, keys, repo?). | Make the demo run on public/sample data so "All the prospect has to do ... is to say yes." |
| 7 | **Price band and anchoring** | "Pricing ranges from $2,400 to $10,000/mo depending on the sending volume." (S13). Packaging: "Setup + Management: $3,000 - $10,000/mo + 10% gross revenue share" (S14). Anchor: "What Would This Cost if You Did it Yourself?" table with line items (Doing it Yourself $3,084/mo vs Through ListKit $2,400/mo) (S13). Value stack: "you'd be looking at well over $11,000" (AI example, structure only, `linked-google/1z2pHf...`) | **FAIL (anchor) / PASS (band).** $9,000/mo is inside his $3,000-$10,000/mo band. No side-by-side W-2 vs us number exists. His own check: "If closing is too easy, pricing is too low. If booking is too hard, the offer is too weak." (S3) | Build the "Doing it yourself vs through us" table: W-2 loaded cost (salary, tax, benefits, recruiter fee, months vacant) vs $9,000. Source the W-2 numbers per role, do not guess. |
| 8 | ~~Month-to-month, no long contract~~ | REMOVED in review 2026-11-23: its only support was an AI-written example FAQ (`linked-google/1XKx6...`), not Fazio teaching. | n/a | n/a |
| 9 | **Front-end vs back-end offer / new money** | "Email management is not new money. Therefore, it's extremely difficult to get email marketing clients. In order to actually get them, you need to sell them SOMETHING ELSE FIRST." (S14). Lesson titled "Understanding Front-End Cold Traffic Offers" is video-only. | **UNKNOWN (likely video-only for the definition).** An open eng req means the budget exists (it is "new money" already allocated). $9k/mo is the whole offer; there is no smaller front-end step, no setup fee. | Decide whether the free component IS the front end (his D100 pattern: "Provide D100 / Call / D100 Implementation Call (Closing Call)", S5) and $9k/mo the back end. No change needed beyond naming it. |
| 10 | **Niche: one buyer at one type of company** | "One buyer at one type of company. 'Business owners' is not a target." and "Pick one where companies have margin to pay you, capacity for new clients, and a market bigger than one town." (S17). Segment: "C Suite, Founder, Co-founder at 1-50 (or even up to 200) headcount." (S21) | **PARTIAL.** Signals are sharp (funded in 90 days, open eng post). "<500 staff" is wider than his 1-200 band and spans very different buyers (founder vs VP Eng vs recruiter). | One role family, one buyer (founder or hiring manager), 1-200 staff first. Segment campaigns: "Create separate campaigns for different segments." (S21) |
| 11 | **Niche economics: client lifetime value** | "typical customer lifetime value exceeds $5,000, with strong preference for those exceeding $15,000" and "gross profit margin must be at least 50 percent" (S22, niche prompt). | **PASS on our side:** $9,000/mo month to month clears $15,000 at 2 months. **UNKNOWN** our retention and cost-to-serve margin (not in the offer text). | Measure month-2 retention in the first 10; record our margin. |
| 12 | **Qualify the buyer out loud** | "This offer is specifically for b2b companies who can afford to spend $3,000 - $10,000/mo ... If this is not you, leave this presentation." (S13) | **FAIL.** Our page has no "this is for / not for" line. | Add one line: "For funded startups with an open [role] who can spend $9,000/mo. If this is not you, close this page." |
| 13 | **Proof: people just like them, exact result** | "Highlight in granular detail people just like them who have benefited from your service. And say the EXACT result they got from it too." (S4). No proof: "If you have no social proof you can use other successful cases to explain why it will work... Do not pass off results of others as your own." (S4). "If you have no social proof, you MUST work on a performance basis." (S4) | **FAIL (fit).** Polymarket bot (Client A), AI consulting (Client B), 24/7 fleet are real but none is "a funded startup that needed an engineer". The 14-day free build is already the "performance basis" he asks for. | Label each proof for what it is. Run his case-study interview on Client A and Client B: "Try to get them to share specific revenue numbers, or at least another significant result" (S24). Add "Just so you know we're the real deal..." section (S7). |
| 14 | **Social proof on the page, near the offer** | D100 structure item 5: "Social proof (if possible)" before "Banger offer /w Calendly link" (S4, S6) | **FAIL.** Fourg copy has no proof block in our spec. | Insert proof block between diagram and offer line. |
| 15 | **Outcome-based headline** | Winning D100 doc item 1: "Outcome based headline". Example: "I'll Run Your X & Linkedin For 30 Days - No Catch. Leave your card at home." (S4, S7) | **FAIL.** "Prepared for {Company}" is a label, not an outcome. | "{Company}: your [role] component is already built. Live in 14 days. No catch." |
| 16 | **Page order (D100 doc / landing page)** | "1 Outcome based headline 2 Loom video 3 Why you reached out to them 4 Table of contents 5 Social proof 6 Banger offer /w Calendly link 7 Problem agitation (optional) 8 What problem you will help them solve & why it matters 9 Lots of specific solutions 10 FAQs (optional) 11 About me (optional) 12 Banger offer /w Calendly link (X2)" (S4). Prospect-side version: "Headline / Subheadline / Video / The Free Thing / How It Will Help Them / CTA To Implementation Call / Case Studies" (S7, Step 7). | **PARTIAL.** Fourg copy has header, video, calendar, component, diagram, offer line. Missing: outcome headline, "why you reached out", social proof, "how it will help" with money, second CTA, FAQ. | Use section 5 page order. |
| 17 | **Why we reached out** | "Tell the prospect why you specifically reached out to them. Note: You need to have this in, I tested removing this & my results tanked." (S10) | **PASS.** Tab 1 (their job post scrolling) is exactly this. | Say it in the first 10 seconds and in one line on the page. |
| 18 | **Call to action: hook in a call, tie the deliverable to it** | "You HAVE to 'hook in a call', which simply means give a REASON for somebody to actually book in a call to implement the thing you just gave them for free." (S7). "If you are 100% doing a free trial then you MUST tie it onto a second call. They are unable to get the deliverable unless they hop onto a second call. No exceptions ever" (S9). "If the prospect refuses to book a call after the implementation, IMMEDIATLY disqualify them." (S5) | **FAIL.** Our page says "open the component we built" with no reason to book. If the component is fully usable on the page, nothing is tied to a call. | Show it running; deploy into their stack on the call: "Let's meet up on zoom so you know I'm not a crazy guy, I'll get into your account, and I'll show you the strategy. No catch." (S7 pattern). |
| 19 | **CTA states the dream state and is bold** | "YOU MUST HIGHLIGHT THEIR DREAM STATE" and "Bold CTA ... 'I have your calendar I will book myself in'" (S10). "BAMFAM (Book a Meeting From A Meeting)" (S7, Step 10) | **UNKNOWN.** Our CTA text is not specified beyond "calendar". | CTA: "Pick a time: I deploy this to your staging on the call." Book the next meeting before hanging up. |
| 20 | **Make it easy to consume** | "Assume your prospect is hungover, sick and his girlfriend has cheated on him." "Make sure your D100 is below a grade 6 reading level." (S4) | **UNKNOWN.** Not checked. | Run the page copy through Hemingway grade 6. |
| 21 | **Density** | "AT LEAST 10+ pages if a doc" and "What are all the deliverables you would do for someone if they paid you $10,000?" (S4) | **UNKNOWN.** Our unit is one component + diagram, not a document. Different medium; the principle is that it must not feel basic ("they will not respond to something basic"). | Add a 3-line "what else I'd ship next" list tied to the open req. |
| 22 | **ROI calculator on the VSL page** | "A tool that shows prospects exactly how much money they'll make (or save) by working with you". "You are vague by talking about 'increased efficiency' instead of actually quantifying it." "According to the VSL framework you're learning, the third component is the ROI calculator." (S15) | **FAIL.** No quantified claim anywhere in our offer. | W-2 vs 1099 calculator: inputs salary, benefits, recruiter fee, months to hire; output cost of waiting vs $9,000/mo. |
| 23 | **VSL structure (7 parts)** | "State Your Offer + Guarantee / The IED Intro (identifier question, empathy-based question, direct benefit statement) / Why Is This Problem Happening? / What Is The Solution? / How Is This Solution Different? (unique mechanism ... the 1%) / Undeniable Proof / Direct Offer + Ask" (S2) | **PARTIAL.** Our three tabs cover solution, mechanism (diagram) and proof-by-demo. Missing: offer+guarantee in the first line, IED intro, "why this problem happens", proof, explicit ask. | Section 5 script. |
| 24 | **Video types and personalization** | "Looms At A Desk / Cinematic Looms / Super Looms". Cinematic steps: "Hook - Bespoke, Reason For Reaching Out - Bespoke, Value Shot 1 - Pre Recorded, Value Shot 2 - Pre Recorded, CTA - Pre Recorded". "It MUST be a maximum of 2 value shots" (S10) | **PASS (structure).** Job post = bespoke reason; component + diagram = two value shots; face bottom-right = desk loom. Bespoke hook missing. | Bespoke 5-second hook naming one line of their job post. Pre-record the CTA. |
| 25 | **Video length** | "Looms were typically ~7 minutes long." (S6, Philip Moldovanu). Upwork video proposal "aim for 45-70 seconds" (S18). Full VSL prompt "aim for 10 minutes total" (`linked-google/1c0mjv...`). | **UNKNOWN.** Our 90-115 s sits between his Upwork-proposal length and his loom length. No Fazio number for a cold VSL link page was captured (VSL Structure lesson is video-only). | Keep 90-115 s; test against the 7-minute loom on the first 10 only if replies lag. |
| 26 | **Video beats a document** | "Why Loom > Gamma Docs: Tested creating full Gamma docs, but: Took significantly more effort / Converted worse than Loom videos / Looms felt more personal and faster to produce." (S6) | **PASS.** Video-first page. | Keep. |
| 27 | **Free thing built before vs after reply** | Build-after: "The lead magnet doesn't have to exist yet. Only build it if they reply. This saves you hours of wasted effort." (S11). Philip: "Did not create the design upfront. Only made the design after: They watched the video / They explicitly asked to see the design" (S6). Build-before: "Build the automation (or mock it) / Record a Loom / Show them exactly what they'll get" (S6, AI automation) and "You can't easily 'build something upfront' like designers or devs." (S6). Fazio himself: "I don't even offer a free video anymore. I just close on the first call." (S5) | **MIXED, our choice is defensible for ~10 targets.** Fazio's AI-automation section is the closest analogue and says build or mock it first, then Loom. It will not scale past a handful. | Decision 3. |
| 28 | **Target list: Dream 100 size and cadence** | "Thou shalt send 100 dream 100s at a minimum before pivoting their messaging, strategy, deliverable, and target audience". "Thou shalt stick to a consistent outreach cadence for 100 days at a minimum" (S7). "I would send 15 new Dream 100 outreaches and deliverables per day, and also follow up with 35 people in my pipeline" (S7). Counter-view: "Volume is a vanity metric. 10 hyper-personalized messages will always outperform 500 generic ones." (S11) | **FAIL against S7, PASS against S11.** ~10 targets, first 10 measured, cannot support a conclusion under S7 or S3 ("Stop drawing conclusions from tiny sample sizes"). | Decision 4. |
| 29 | **Stakeholders** | "Send D100 to: CEO / CEO's Assistant / Head of relevant department / 3-5 relevant employees in the department". Wrong: "50+ irrelevant employees" (S8) | **UNKNOWN.** Spec says "their job post"; recipients not defined. | Per target: founder + head of eng or hiring manager + recruiter on the post + 1-2 engineers. |
| 30 | **Email: not salesy, personalized in a way they care about** | "Thou shalt not reach out to prospects with a 'salesy' message". "It needs to be personalized in a way that the prospect actually cares about and shows that you did real research on them." (S7) | **PASS (job post is real research); UNKNOWN wording.** | Template in section 5. |
| 31 | **Email: template, length, subject, CTA** | "Hey [Prospect], I noticed [What you noticed while doing research on then that] (sic, as in S7), so I made you [What you made], so that you can get [Sick result in a short and clear timeframe]" (S7). "Lowercase subject line (2-4 words, question or curiosity-based) / 3-5 sentences max / ... End with a soft 'mind if I share it?' CTA ... NEVER use the word 'I' to start a sentence / NO compliments that could apply to anyone / never pitch a call as the first ask" (S11). "I usually don't like the initial outreach messages to be that long." (S7) | **UNKNOWN.** Max's SalesBlaster copy not seen against these rules. Our offer line ($9k, 1099) in email 1 would be a "pitch" before the ask. | Email 1 = what we noticed + what we built + soft ask. Price lives on the page. |
| 32 | **Email: plain text, no images, no tracking** | "Plain Text Only: No HTML. No images. Plain text lands in inboxes. Fancy formatting lands in spam." "No Open Tracking Pixels" (S3) | **FAIL.** The GIF thumbnail in the email body is an image. | Link text only in email; GIF lives on the page and in LinkedIn DMs. Decision 5. |
| 33 | **Email infrastructure and list hygiene** | "Never send from your main domain". "Warm up at least 2 weeks. No exceptions." "Stick with validated emails - not catch-alls." "avoid emails with an SEG" (Barracuda, Proofpoint, Mimecast) (S3, S21) | **UNKNOWN.** Depends on SalesBlaster fleet setup. | Ask Max to confirm all four in writing; read from fleet config, not memory. |
| 34 | **Email follow-ups** | "334 Follow-Ups Per Sequence: Don't stop at one touch. Most replies come from follow-up emails." (S3; the PDF text extraction garbles the dash, it reads 3-4). Marquee: "Email 2 (Day 3) still have [LEAD MAGNET] pulled up for you. mind if i send it over? Email 3 (Day 7) last follow up on this" and "Same message, three times. Don't add more info. Don't apologize for following up. Don't change the offer." (S11). Dream 100 cadence, Step 9: Day 0 "Send initial message / Send a selfie video"; Days 1, 2, 3, 4 "Send value-based follow-up"; Day 5 secondary platform + selfie video; Days 7, 9 value-based; Day 12 all platforms + selfie video; "Day 14+ Place the prospect in Long-Term Follow-Up on a longer term drip sequence" (S7). "Thou shalt not get lazy with follow up (send value-based follow-up only)" (S7) | **UNKNOWN.** Follow-up plan not in our spec. Note S11 and S7 conflict (same message vs new value each time). | Section 5 sequence uses S7 value-based follow-ups on a S11 skeleton; decide in test. |
| 35 | **Multi-platform follow-up and selfie video** | "Thou shalt follow-up on multiple platforms". Day 0 "Send a selfie video (socials)", Day 3 "Add in another platform (send the deliverable there too)" (S7) | **PASS (channels exist: dialer, LinkedIn, post apply).** Selfie video touches UNKNOWN. | Use the existing three channels on his Day 3 / 5 / 12 schedule. |
| 36 | **Who opened it** | "Check Loom to see if a name is there. Check Gamma to see if a name is there." Else: "Saw one of you guys checked out the INSANE package we made for you guys." (S8) | **UNKNOWN.** Does our page log visitors by prospect? | Per-prospect URL with view logging; use the line above. |
| 37 | **Per-prospect URL** | "buy a $1 custom domain per prospect like freevideoforlistkit.com using ionos.com" (S7) | **UNKNOWN.** Fourg copy implies a per-company page; domain not specified. Cold email on a shared domain risks the sender domain's reputation. | One cheap domain per target for the page link. |
| 38 | **Scarcity must be real** | "I only work with 3 clients at any given time for this email service ... At the time of recording this video, I only have two spots remaining" (S2). "Don't manufacture scarcity." (`linked-google/1yg8zD...`, Upwork profile guide) | **FAIL (absent).** No capacity statement. | Only if true: "We take N new startups per month." Otherwise omit. |
| 39 | **Cold call (power dialer)** | Pattern interrupt: "I'm calling you out of the blue, but it'll take me 30 seconds to tell you why I called and then you can tell me if you even want to keep talking after that, does that sound fair?" Hook: "Typically we'll get invited in by companies like that for 1 of (2 or 3) reasons". Then pain, impact, commitment, meeting ask: "Booking a time → give two options". (S16, which uses a hiring-pain example.) "BONUS: How Dylan Rich Books 40-60 Meetings a Month (Cold Calling Repliers to Cold Emails)" (lesson title, video-only) | **UNKNOWN.** No dialer script in spec. | Section 5 call script. Call anyone who opens or replies first. |
| 40 | **LinkedIn** | "Then write your offer in one sentence: 'We help [buyer] get [specific outcome] through [what we do].'" "Cutoff: 2,000 active prospects. Under 2,000: don't build a cold LinkedIn program on that segment." (S17). Archetype: 'hey first name, do you know anyone who might ever need linkedin consulting?' (`attachments/2162118227...`) | **PARTIAL.** With ~10 targets LinkedIn is a D100 touch, not a program, so the 2,000 cutoff does not apply to it. We have no one-sentence offer. | Use the one-sentence offer in section 4 as the LinkedIn line. |
| 41 | **Hiring-pain opener (our exact ICP signal)** | "Congrats on COMPANY's recent funding round - it's super inspiring to see your recent growth!" and "As the founder of a fast-growing agency, I'm sure you know how hard it is to find motivated, experienced sales reps. We can place a commission-only sales rep on your team, meaning they only get paid a cut of the deals they close for you." and "it's best when you have a no-brainer offer!" (S12) | **PASS (signals).** Funding + open req are the two openers he teaches for exactly this. | Open with the job post line; funding is the second sentence. |
| 42 | **Upwork-style apply on the post** | "I am the most ideal candidate for this [specific gig/role] because..." then 3 traits, proof, process, CTA, "video script intro (aim for 45-70 seconds)". No past work: "Highlight 2-3 spec (sample) projects I've built specifically to demonstrate my skills" (S18). | **PASS (channel), UNKNOWN (script).** | Use S18 skeleton; the built component is the spec project. |
| 43 | **After booking** | "Once You Book The Call You Need To... 1 Confirm The Call 2 Send Them Sales Assets ASAP" (`linked-gamma/amluxgwpt52ty2e.md`). "the whole goal SHOULD be to actually get them to USE the free thing you gave them ... Don't go straight into a pitch." (S7). No-show: "Fear of High-Pressure Sales Tactics" ranked first (S25). | **UNKNOWN.** | Confirmation email + assets within minutes; on the call, deploy the component first. |
| 44 | **Volume, 90-day window, one lever** | "30,000+ emails/month minimum / 1 new campaign per day / 90 days before you decide 'it doesn't work'". "The Offer Is the Lever". "Optimizing Before They Have Data" is mistake 1 of 3 (S3). | **FAIL as a cold-email program; irrelevant to a 10-target D100 run.** | Decision 4: treat the first 10 as D100 proof-of-pulse, run the 30,000 program as a separate campaign for the same offer if it passes. |
| 45 | **Weekly review and KPIs** | "Which 2 campaigns won this week?" (Friday, 30 min). Sheet inputs: Response Rate 3.0%, Positive Response Rate 20%, Call Booking Rate on Positive Responses 20%, Close Rate 20% (S20, illustrative defaults for the model, not targets). Cold Email KPIs lesson is video-only. | **UNKNOWN.** "First 10 measured" has no metric defined. | Measure: opened, replied, positive, booked, closed per target; compare to the S20 funnel as a sanity model only. |

## 4. Rewritten founder offer in Fazio's format

Pattern source: cold-traffic offer line + D100 offer + attraction claim (S5, S7 step 3). Bracketed items are filled per prospect or need a source before use; none are invented numbers.

**Core outcome (S7 step 1):** the thing their open job post is hiring for, shipped and running, without the hiring cycle.

**Cold-traffic offer line:**
"In 14 days we ship the [role] your team has been trying to hire for, and you meet it on a live link before we ever talk. Completely done-for-you (even if the job post has been open for months)."

**D100 offer (free work, free implementation, dream state on a platter):**
"I read your [exact job post title]. I built [named component] for {Company}, running here: [link]. It is free. If you like it, we deploy it into your stack on a call."

**One-sentence LinkedIn / dialer offer (S17 format):**
"We help funded startups with an open [role] get [named outcome] through a senior engineer who builds the first piece before you hire."

**Guarantee (attraction claim, S7 step 3; wording to be chosen in decision 1):**
"[Working component on your staging in 14 days] or I'll send you $[X]. After that, $9,000 a month, month to month. Cancel any time."

**Price and anchor (S13 table format):**

| | Hire a W-2 senior engineer | Us |
|---|---|---|
| Time to first shipped work | [months open req, from their post date] | 14 days |
| Cost per month | [loaded salary + benefits + payroll tax, sourced per role] | $9,000 |
| One-time cost | [recruiter fee, sourced] | $0 |
| Contract | Employment | Month to month |
| Risk | Bad hire is slow to undo | First two weeks free, then cancel any time |

**Who it is for (S13 qualifier):** "For funded startups with an open [role] who can spend $9,000 a month. If this is not you, close this page."

**Proof block ("Just so you know we're the real deal...", S7):** Client A (Polymarket bot, paid via Upwork), Client B (AI consulting), the 24/7 agent fleet, each with the exact result and labelled as ours. Run the case-study interview first (S24). No result of anyone else's as ours (S4).

**Scarcity:** only if true and stated as a capacity (S2). Otherwise omit.

## 5. Cold-email sequence and VSL page, as he teaches, adapted to us

**Sequence (per target; Dream 100 schedule from S7, email skeleton from S11, openers from S12):**

| Day | Channel | Content |
|---|---|---|
| 0 | Email (plain text, link text only) | Subject: lowercase, 2-4 words ("your backend role"). Body 3-5 sentences: "noticed [line from the job post / the X or Reddit post] ... so we built [component] for {Company}, live here: [link], so you can [14-day outcome]. mind if i share the walkthrough?" No price, no GIF, no pitch. Add founder + head of eng on the same email (S8). |
| 0 | LinkedIn | Selfie video or the GIF thumbnail + same one-line offer (S7 "Send a selfie video (socials)"). |
| 1, 2 | Email | Value-based follow-up: one new insight on their component or stack, not "just checking in" (S7). |
| 3 | Second channel | Dialer call with the S16 script; or LinkedIn DM with the page link (S7: "Add in another platform"). Apply on the post with the S18 45-70 s video. |
| 4 | Email | Value-based follow-up. |
| 5 | Second channel | Follow-up + selfie video (S7). |
| 7, 9 | Email | Value-based follow-up. If no name on the view log: "Saw one of you guys checked out the package we made for you guys" (S8). |
| 12 | All channels | Follow-up + selfie video (S7). |
| 14+ | Long-term | Move to a slower drip, follow-up every 7 days (S7 step 6). |

**Call script (S16):** "{Name}? Hey, this is [name] from [us], we haven't spoken before, I'm calling you out of the blue, but it'll take me 30 seconds to tell you why I called and then you can tell me if you even want to keep talking after that, does that sound fair?" Then the 30-second hook with 2-3 reasons ("most funded startups tell me their open [role] is stuck on one of three things"), pain, impact ("Why does that matter?"), commitment, meeting ask with two time options, BAMFAM.

**VSL (90-115 s, cinematic-loom structure S10 mapped to the 7-part framework S2):**

| Time | Beat | Fazio source |
|---|---|---|
| 0-8 s | Bespoke hook + offer and guarantee in one line: "I built [component] for {Company} so your [role] can ship in 14 days, or I'll send you $[X]." | S2 "State Your Offer + Guarantee"; S10 "Hook - Bespoke" |
| 8-20 s | Tab 1, their job post scrolling. IED intro: identifier ("You're hiring a [role]?"), empathy ("filling it is taking longer than the roadmap can wait"), benefit ("so you meet the engineer's first piece before we talk"). Why we reached out. | S2 IED Intro; S10 "Reason For Reaching Out - Bespoke" |
| 20-55 s | Tab 2, the component running (value shot 1: the solution, given not described). | S2 "What Is The Solution?"; S4 "GIVE them the solution" |
| 55-75 s | Tab 3, architecture diagram (value shot 2: why it holds up, our mechanism: senior engineer plus 24/7 agent fleet). | S2 "How Is This Solution Different?"; S10 max 2 value shots |
| 75-95 s | Proof: Client A, Client B, fleet, labelled as ours. | S2 "Undeniable Proof" |
| 95-115 s | Offer + dream-state CTA: "$9,000 a month, month to month, first two weeks free. Pick a time on the page; I deploy it into your staging on the call." | S2 "Direct Offer + Ask"; S10 "Bold CTA"; S9 tie to a call |

Founder face bottom-right = desk loom (S10 "Looms At A Desk"). No S10 rule on face placement was captured.

**Link page order (S4 winning D100 structure, S7 step 7):** 1 outcome headline · 2 video (GIF thumbnail) · 3 why we reached out (one line, their post quoted) · 4 social proof block · 5 offer line + calendar (first CTA) · 6 "open the component we built for {Company}" · 7 diagram · 8 how it helps (W-2 vs us table, ROI calculator, S15) · 9 FAQ (month to month, who owns the code, what if I don't like it) · 10 who it's for · 11 offer line + calendar (second CTA, "(X2)"). Grade-6 copy (S4). One cheap domain per target (S7).

## 6. Decisions for Tyler (card-ready, recommended first, each cites its quote)

**1. What exactly do we guarantee?**
- A. (Recommended) Result and date, with money on it: "working component live on your staging in 14 days or we send you $[X]; then $9,000 a month, month to month." Quote: "We can help you accomplish X ... in Y timeframe, fully guaranteed." (S1) and "...or I'll send you $300." (S7).
- B. Keep "two weeks risk-free, no cost if you don't like it" as is. Quote: "60 day satisfaction guarantee ... Not those contracts that have 35 stipulations" (S19).
- C. Add a longer promise: "work free until [result]" (S13-style pipeline guarantee, AI example).

**2. Is the component fully open on the page, or does implementation require the call?**
- A. (Recommended) Live demo on the page; deploying it into their stack happens on the call. Quote: "If you are 100% doing a free trial then you MUST tie it onto a second call." (S9)
- B. Fully open, they can use it without us. Quote: "Never ever tell the prospect what the solution is, GIVE them the solution." (S4)
- C. Gate the whole component behind a booked call.

**3. Build before contact, or only after a reply?**
- A. (Recommended) Build first for the ~10 hand-picked targets; for any list beyond 10, build only after a reply. Quote: "Build the automation (or mock it) / Record a Loom / Show them exactly what they'll get" (S6) and "The lead magnet doesn't have to exist yet. Only build it if they reply." (S11).
- B. Build first for everyone.
- C. Build after reply for everyone, including the 10.

**4. How many targets before we judge the offer?**
- A. (Recommended) Run the 10 as a pulse check, then scale to 100 with reusable component templates and judge at 100. Quote: "Thou shalt send 100 dream 100s at a minimum before pivoting their messaging, strategy, deliverable, and target audience" (S7) and "15 templates that a full-time designer would rotate between" (S7).
- B. Stay at 10 and judge on 10. Quote against it: "1,000 emails is peanuts." (S3). Quote for it: "10 hyper-personalized messages will always outperform 500 generic ones." (S11).
- C. Run the 30,000 emails per month program in parallel on the same offer. Quote: "30,000+ emails/month minimum" (S3).

**5. What goes in the email body: GIF or plain text?**
- A. (Recommended) Plain text with a link, no GIF, no tracking pixel; the GIF lives on the page and in LinkedIn. Quote: "Plain Text Only: No HTML. No images." (S3)
- B. Keep the GIF in the email and accept the deliverability risk.
- C. Text email plus the GIF only for repliers.

**6. Lead with the outcome or with "1099 instead of W-2"?**
- A. (Recommended) Outcome headline first ("[role] shipped in 14 days"), 1099 vs W-2 as the price anchor table. Quote: "The core outcome we provide is NOT 'better ads'..." (S7) and "What Would This Cost if You Did it Yourself?" (S13).
- B. Keep "1099 senior engineer instead of a W-2" as the headline.
- C. Lead with price: "$9,000 a month for a senior engineer".

**7. How do we present proof we do not have in this niche?**
- A. (Recommended) Run the case-study interview on Client A and Client B and show exact results, labelled as ours. Quote: "Highlight in granular detail people just like them ... And say the EXACT result they got from it too." (S4) and "Do not pass off results of others as your own." (S4).
- B. Show only the build (no client proof) and rely on the free work. Quote: "Competence = Calls" (S4).
- C. Use the fleet as the proof and skip client stories.

**8. How tight is the first target segment?**
- A. (Recommended) One role family, one buyer (founder or head of eng), 1-200 staff, in the first 10. Quote: "One buyer at one type of company. 'Business owners' is not a target." (S17) and "1-50 (or even up to 200) headcount" (S21).
- B. Keep "<500 staff, any open engineering post".
- C. Founders only, ignore the post, use X/Reddit signals first.

## Top gaps (summary order)

1. No result-and-date guarantee with money on it (rows 1, 3).
2. Offer sells a person, not the outcome (row 4).
3. No price anchor or ROI math (rows 7, 22).
4. Sample size: 10 targets cannot judge the offer under S7 or S3 (rows 28, 44).
5. GIF in a cold email breaks the plain-text rule (row 32).
6. Nothing ties the free component to a call (row 18).
7. Proof is not "people just like them" and no proof block on the page (rows 13, 14).
8. No outcome headline, no "who it's for", no follow-up plan on the page or in the sequence (rows 12, 15, 34).

## Review log (Fazio 3/3, #17516, 2026-11-23, reviewer: nova, a different master than 2/3)

Method: every double-quoted string of 18+ characters in rows 1-45 was normalised (case, punctuation, curly quotes, line breaks) and searched across all of `text/`; every miss was then read by hand against its source file. Result: all Fazio-attributed quotes exist; the misses were our own wording (offer text, fixes, bracketed templates) or slash-joined bullet lists. Rows touched:

| Row | Finding | Action |
|---|---|---|
| 2 | Heading said "Grand-slam style"; `grep -ril "grand slam" text/` returns nothing. The term is not in the course. | Heading renamed to the course's own words ("Free work, free implementation, dream state on a platter"). |
| 8 | Sole support is an AI-written example FAQ, which section 0 already says is not a Fazio criterion. | REMOVED. |
| 34 | The Dream 100 cadence quote was a compressed paraphrase presented as one verbatim string. | Replaced with the real Step 9 list (S7, "Step 9: Follow-Up Cadence"). |
| 7 | Value-stack line quotes an AI example doc; the anchor table itself is real (S13). | Kept; the AI example is marked structure-only already. |
| 56 note | "334 Follow-Ups" is a PDF extraction artifact; text kept with the note that it reads 3-4. | Kept, flagged. |
| 11, 20, 40 | Hemingway, the 2-month LTV arithmetic and "deploy it into their staging" are our additions, not Fazio's. | Kept in the "our status / fix" columns only, never as a Fazio quote. |

Disagreements flagged, not resolved by editing: S11 ("same message, three times") vs S7 (value-based follow-up each time) on follow-ups; S11 (10 hyper-personalized beat 500 generic) vs S3 (30,000 emails minimum) on volume. Both are cards (decision 4) and row 34 notes the follow-up conflict.

Not verifiable from captured text (Gamma 403, video-only): front-end offer definition (row 9), VSL length for a cold link (row 25), KPI targets (row 45). Cards do not rest on them.

## Verification log (Fazio 2/3, #17518, 2026-11-23)

Scripted check of rows 1-45: every double-quoted string of 18+ characters, normalised and searched across `text/`. 146 fragments, 2 real misses fixed (rows 5, 31); the rest were slash-joined list items or our own wording. Every FAIL row carries a fix column.
