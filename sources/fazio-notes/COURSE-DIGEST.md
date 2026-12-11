# Daniel Fazio course: what the whole course teaches (UTO-13258, ask 6084)

This is the "entire zip file" Tyler asked the fleet to understand: Client Ascension's *AI Assisted Agency* course by
Daniel Fazio, the same material Max sent as "AI Assisted Agency - Client Ascension.zip". The full course is held in
`sources/fazio/`: **14 modules, 470 lessons, 129.1 hours, every lesson with a transcript and a synthesis.** This page is the
understanding layer on top of it. Each module section below was written by reading every lesson synthesis in that module,
and every point cites the lesson it comes from as a `[[NNN - Lesson]]` link, which resolves to
`sources/fazio/notes/course/<module>/<NNN - Lesson>/` (README.md = synthesis, transcript.md = every word).

- One line per lesson: [COURSE-MAP.md](COURSE-MAP.md)
- Short copy and client-relations rules: [FAZIO-PRINCIPLES.md](FAZIO-PRINCIPLES.md). Our offer graded against the course: [scorecard.md](scorecard.md)
- Rules the fleet applies today (VSL, cold email, Upwork, offer): `fazio-applied/`
- Kit entry: `copy-fazio` in `map.yaml`; `kit lookup fazio` (or any of its keywords) lands here.

## The course in one page

**The thesis.** Sell a cold-traffic *offer*, not a service and not "AI". An offer is a specific, quantifiable result plus a guarantee,
in the niche's own words ([[019 - Understanding Front-End Cold Traffic Offers]]). AI is a delivery method that makes the work cheaper
and faster, not the thing you sell ([[001 - Welcome Start Here]], [[020 - Product-Market Fit]]). Only sell what others are visibly
making money with, and only builds that create new money for the client ([[020 - Product-Market Fit]]).

**The order he teaches it in, which is the order to build the business:**
1. *Mindset and bottlenecks* (01): find the one constraint, fix it, repeat ([[003 - Mindset & Bottleneck Thinking]]).
2. *Offer* (02): result + guarantee on the furthest-right outcome you can control ([[021 - Claims & Guarantees]]); client LTV at least
   5-10x CAC, so a ~$15k LTV client ([[028 - The $15,000 LTV Rule]]); price defended by ROI calculator, dollar case studies and an
   itemized deck ([[023 - How to Sell High Ticket Offers]]).
3. *Website and VSL* (03): one page with an embedded calendar and an on-camera video sales letter that every channel points to
   ([[036 - 2 - Landing Page Formula]], [[046 - VSL Structure & Elements]]).
4. *Client acquisition* (04): his own method is the **Dream 100**: do real, specific work for a hand-picked prospect and send it before
   asking for anything (a Gamma doc or Loom, tracked) ([[063 - Full D100 Masterclass (90 Minutes)]]). Coaches add volume cold email,
   Upwork (video in the proposal, within ~15-20 min of the post), cold calling, LinkedIn and content. First clients: test obscure niches
   by hand, then Dream 100, and add automated cold email only after ~5 clients ([[031 - How you'll be signing clients (the map forward)]]).
5. *Sales* (05): the one-call close, frame, show rates, follow-up and an ROI calculator built on the prospect's own numbers.
6. *Business models* (07-11): five worked agency models (ads/funnels/copy, cold-email lead gen, AI automation, content, e-com email),
   each with its offer, pricing, outreach and delivery playbook.
7. *Operations and AI builds* (12-13): contracts, onboarding, retention, hiring, CEO dashboard; Claude Code, n8n, RAG agents, Poppy AI.
8. *Tools and calls* (06, 14): the member AI Dashboard's creator-reviewer tools and three guest coaching calls.

**The numbers that recur.** A guarantee booked ~6x more calls (198 vs 33) with a 2-3% refund rate ([[021 - Claims & Guarantees]]).
Expect about 1 client per 1,000-3,000 prospects for a demand-generation offer and about 1 per 50 for Dream 100
([[025 - Demand Capture Vs. Demand Generation Offers]]). Cold email's "golden KPI" is 1 closed deal per 1,000 prospects, and open rate
is ignored ([[092 - Cold Email KPIs and What to Look For]]).

**Where the course argues with itself.** The modules are taught by different coaches and do not always agree: inbox daily send
limits (about 30 vs 20), domain choice (.info vs .com only), and volume (10 hyper-personalized sends vs tens of thousands of
generic ones). The sections below flag these where they appear; `scorecard.md` records which side we take.

**What this means for our work** (the Upwork one-shot, founder offer, VSLs, cold email): read 02 Offers, the Dream 100 and Upwork
parts of 04, 03 for the VSL, and 05 for the call. The Dream 100 "build it first, then give it" model is the one-shot itself.

---

## 01 - Introduction (18 lessons)
**What this module is for:** Orientation and operator mindset before any tactics. It sets the course order (tools, offer, business model, acquisition, sales, operations), explains the support system (coaches, Slack, the 28-day roadmap, biweekly audits), and runs an eight-part series by guest coach Mario Lanzarotti on the founder patterns that cap growth.

**Core teaching:**
- Watch every video twice, mindset first. Once an offer converts, keep selling it. The two main failure modes are fear of client results and shiny-object chasing. Do not advertise "AI" in a standard agency offer: it sounds low-effort and lowers what you can charge. [[001 - Welcome Start Here]]
- Bottleneck drill: state the block in one sentence, ask "why" until it can't be broken down, then sort it as mechanical (do the smallest concrete task) or mental (name the fear). Certainty test: if it were guaranteed to work, would you do it? A "no" means fear. Then write "the juice" (what the money buys) against "the squeeze" (what it costs). [[003 - Mindset & Bottleneck Thinking]]
- The 8-step arc: pick a model, build the offer, pick ~10-20 test niches, set up cold email, VSL, landing page, Dream 100 outreach, then run the Trello board daily. Do each step by hand before automating it: "if you automate what you don't understand, you will build a broken system you can't fix." [[005 - Onboarding Module]]
- Take payments through Whop (2.4% fee) rather than Stripe (2.9%). Card is the default; turn on ACH (no chargebacks, slow settlement) only for specific high-ticket deals. [[006 - How to Accept Payments]]
- Protect a 6-10 a.m. deep-work block in three or four 50-minute blocks: lead gen, then content, then sales-call review. Calls, fires and meetings go after 10 a.m. [[007 - How To Maximize Productivity & Scale Your Agency]]
- Lanzarotti's diagnostic map ties each symptom to a root cause. Slow decisions come from control retention, repeat mistakes from conflict avoidance (standards), chaos from firefighting (operations), doing everything yourself from execution attachment (leverage), weak sales from permission-seeking (authority), and founder dependency from over-responsibility. Run a Sunday review and fix the single top constraint. [[016 - 7 - How to Identify What’s Actually Slowing You Down]]
- Rules from the series: "If something happens more than once, it should not be solved more than twice." Write the standard, build the system, give it an owner. Repeated problems are standards you have tolerated, so fix one per day for 7 days. [[014 - 5 - Why Your Business Feels Chaotic (And How to Fix It)]], [[013 - 4 - What You Tolerate Is What You Scale]]
- On sales calls, stop explaining features and ask cost-of-inaction questions ("What is you not having my solution really costing you? Tell me more"). Call frame: preview, problem, cost, what they've tried, solution plus price. [[015 - 6 - Why Signing Clients Feels Harder Than It Should]]

**Key frameworks and templates:**
- Five-question bottleneck self-check, plus juice vs. squeeze. [[003 - Mindset & Bottleneck Thinking]]
- 28-day Trello roadmap and Business Health Audit (numbers logged to a Google Sheet every 14 days). [[005 - Onboarding Module]]
- Six-bucket founder-pattern map. [[016 - 7 - How to Identify What’s Actually Slowing You Down]]
- Four "tolerance" questions and the 7-day challenge. [[013 - 4 - What You Tolerate Is What You Scale]]
- AIAA Operator Transformation workbook: a 2-hour handwritten first pass, a 5-10 minute reread each morning, and a full redo every 90 days. [[018 - BONUS The AIAA Operator Transformation System]]

**Numbers he quotes:**
- 98% of failures are the operator's own fault. Refund cases are legitimate under 1% of the time, and 90% of refund requests come from scammers. [[001 - Welcome Start Here]]
- 95% of self-asked "strategy" questions are smokescreens (about 80% hide a mindset issue). Put 80% of daily effort on the immediate bottleneck. [[003 - Mindset & Bottleneck Thinking]]
- Roadmap milestones: Dream 100 starts on day 10, cold email launches on day 18, and 150+ Dream 100 messages are sent by day 30. No paid ads before $30k MRR or before you can spend $2,500-$4,000 per acquired customer. The north-star metric is $1M cash collected, typically in 12-24 months. [[005 - Onboarding Module]]
- Pre-empt an objection in the VSL once it comes up on 80% of calls. Refresh the landing page and VSL every 3-6 months. [[007 - How To Maximize Productivity & Scale Your Agency]]

**Read first:**
- [[003 - Mindset & Bottleneck Thinking]]: Fazio's core diagnostic habit, reused all through the course.
- [[005 - Onboarding Module]]: the operating cadence, day-by-day milestones and the ads gate.
- [[016 - 7 - How to Identify What’s Actually Slowing You Down]]: the whole Lanzarotti series compressed into one map.
- [[007 - How To Maximize Productivity & Scale Your Agency]]: the concrete daily schedule.

## 02 - Offers (15 lessons)
**What this module is for:** How to turn a service into a cold-traffic offer that books calls, how to price it and defend the price on a call, and how a beginner picks and tests a market. It ends with the order of channels for signing the first clients.

**Core teaching:**
- An offer is not your service. It is a quantifiable promise plus a guarantee, written in the niche's own words: "[specific result] + guaranteed or you don't pay." Charge more by taking on more "logistical intensity" inside one deliverable, not by stacking extra services. [[019 - Understanding Front-End Cold Traffic Offers]]
- Never invent an offer. Sell only categories you can see others making money with (become a "noticer"), and check that the build creates new money for the client. Reorganizing assets the client already has (for example database reactivation) is an upsell, not a cold offer. [[020 - Product-Market Fit]]
- Guarantee the furthest-right outcome on the client's results timeline (clients, not views or appointments). Protect it with state/action stipulations in the contract. Prefer performance-based guarantees over money-back. Keep stipulations off the headline and save them for the call. [[021 - Claims & Guarantees]]
- The business exists to turn each client into a case study. A case study names the client plus a money result; a testimonial is not one. Strongest format first: interview, then video testimonial, then screenshots. Always ask; clients rarely offer. [[022 - Authority, Evidence, Case Studies]]
- Defend high-ticket prices with three assets: an ROI calculator built on the client's own numbers (quote the biggest defensible multiple), case studies in dollars only ("pipeline generated" reads as zero revenue), and a deck ordered results, delivery, itemized deliverables, price range. [[023 - How to Sell High Ticket Offers]]
- "Slinging deals": sell whatever solves the prospect's problem (consulting, DFY, done-with-you). On a price objection, first check they want the concept, then remove deliverables rather than cutting the price. Below $100k/month, keep making custom deals. [[024 - Slinging Deals, Upsells, and Cross-Sells]], [[033 - Offer Packagings for AdsFunnels Agency]]
- Demand capture vs. generation: capture offers need volume, repositioning, or targeting capture signals (hiring, tech adoption, engagement). Sell the generation offer first and upsell conversion work later. Offers decay from generation into capture over time. [[025 - Demand Capture Vs. Demand Generation Offers]]
- Beginners should not pick an industry niche. Filter by economics instead, and avoid coaches and consultants (little "status delta"). [[026 - Intro How to Pick a Niche as a Beginner]]
- The $15,000 LTV rule: client LTV must be at least 5x CAC, ideally 10x. High-ticket ad CAC runs $1,500-$4,500, so the client needs about $15k LTV, a $5k-$10k front-end price and 50%+ gross margin. [[028 - The $15,000 LTV Rule]]
- Map for signing clients: test 10 obscure niches with 20 direct messages a day for 10 days per niche, follow up indefinitely, then Dream 100 in the hundreds. Add automated cold email only after the first ~5 clients. Keep the landing page and VSL generic. [[031 - How you'll be signing clients (the map forward)]]

**Key frameworks and templates:**
- Offer formula and USP test (specific result / risk reversal / unique feature). [[019 - Understanding Front-End Cold Traffic Offers]]
- Guarantee decision tree, results timeline, and the disqualification line "I'm not confident in my ability to sell this to cold traffic... What I do think is possible for you is X." [[021 - Claims & Guarantees]]
- v2 niche-generation prompt and 17-part niche research prompt. [[029 - Using AI to Find & Analyze Niches]]
- Manus lead-list brief and tone-coaching loop for outreach copy. [[030 - Using AI to Build Test Batch Lead Lists]]
- Dream 100 doc prompt: sales page, VSL page, opt-in sequence, and 20 ad scripts across 4 angles. [[031 - How you'll be signing clients (the map forward)]]
- Two-column "client does / we do" chart, the "What do you want?" reframe, and the price-objection line "What do you want to lose access to?" [[024 - Slinging Deals, Upsells, and Cross-Sells]], [[033 - Offer Packagings for AdsFunnels Agency]]

**Numbers he quotes:**
- A guarantee books about 5.5-6x more calls (198 vs. 33 over 6 months). Expected refund rate is 2-3%, under 1% with updates about 3x a week. Guaranteeing clients instead of appointments: $270k/mo vs. $10k/mo. [[021 - Claims & Guarantees]]
- A good ROI calculator should show 10x-50x. A fully itemized funnel build is worth $25k-$50k, vs. ~$10k for the same work pitched vaguely. [[023 - How to Sell High Ticket Offers]]
- Conversion rates: 1 client per 1,000-3,000 prospects for a generation offer, 1 per 5,000-20,000 for a capture offer, and about 1 per 50 for Dream 100. [[025 - Demand Capture Vs. Demand Generation Offers]]
- Funnel builds: $2k-$15k setup, or $3k-$10k/mo plus 10%. Challenge funnels: $6k-$25k. Email management: $2.5k-$5k/mo, sold only as an upsell. Disqualify any prospect under $10k/mo revenue. [[033 - Offer Packagings for AdsFunnels Agency]]

**Read first:**
- [[021 - Claims & Guarantees]]: the guarantee logic that the rest of the course builds on.
- [[019 - Understanding Front-End Cold Traffic Offers]]: the offer formula.
- [[028 - The $15,000 LTV Rule]]: the economic filter for picking clients.
- [[031 - How you'll be signing clients (the map forward)]]: the concrete first-client sequence.

## 03 - Website & VSL (29 lessons)
**What this module is for:** Building the two assets every outreach channel points to: a one-page landing page with an embedded calendar, and an on-camera video sales letter. It covers page structure and psychology, several builder options, the beginner Gamma-doc VSL, and guest coach Nick Verge's sub-course on creative briefs and scripts.

**Core teaching:**
- Default build path: remix an aura.build template, edit it by chat, embed the Wistia VSL, export the HTML and deploy on static.app. Always check the mobile view. [[034 - 0 - Build Your Landing Page With AI (#1 EASIEST METHOD)]]
- The calendar embed carries the page, so prospects can book without replying. Embed it on the page; do not link out, and do not use a form. [[035 - 1 - Landing Pages 101]], [[036 - 2 - Landing Page Formula]]
- Page order: headline ("achieve X within Y, or work for free"), subheadline, VSL, CTA, logos, 3 pain points, why choose you, proof, process, itemized deliverables, CTA, metrics, about, 3-5 FAQs, calendar. This follows AIDA, with Cialdini's six principles mapped onto the same sections. [[036 - 2 - Landing Page Formula]], [[037 - 3 - Landing Page Psychology]]
- Get on camera, because a faceless brand is not trusted by cold traffic. Fazio's beginner method, used for ~90% of his own VSLs: write the offer in Gamma, screen-record yourself narrating it (Loom/OBS), and use the same doc as your sales-call deck. [[045 - VSL's Intro]]
- VSL sections in order: headline, a quick sales argument (Dan Kennedy framework), proof ("study of a case", labeled if it is not yours), ROI calculator, system diagram, an exhaustive deliverables list ("sell a car not tires"), CTA, FAQ. Hold back the exact price early on. [[046 - VSL Structure & Elements]]
- Add a DIY-comparison section only if your own calls show prospects are comparing you to doing it themselves. Cold Email Setup and Olympia skeletons are in Gamma; expect to re-shoot often. [[047 - VSL Examples + Templates]]
- Build a creative brief before writing the script. Split time about 60% brief and 40% script/production, with a 1-2 day deadline. "Lazy writing is really just lazy research." [[052 - #2 What You MUST Do Before You Write Your VSL Script And Produce Your VSL]]
- Script structure: Lead, Argument, Close, about 5 minutes long. Open with the offer and guarantee, then the IED intro (Identifier question, Empathy question, Direct-benefit statement), why the problem happens, the solution, how it differs, proof, then one offer with one ask. [[054 - #4 How To Write A VSL Script That Speaks To Your Prospects Desires + Pain Points]]
- Live drafting: upload the brief to Claude and ask for "a piece of copy", not a "script". Target word count is 140 wpm x minutes. Edit by reading aloud against a timer; the first draft is only 20-50% done. [[055 - #5 Writing A VSL Script LIVE]]
- Format choice: Loom+Gamma if you are camera-shy, OBS+Gamma (the default for 80-90% of students), and teleprompter direct-to-camera only with a DSLR, a mic and an editor. [[056 - #6 The 3 Different Types Of VSLs + Which Is Best For You And Your Personality Type]]
- Case-study interviews: ask right after a win, find the client's unique angle, record 20-30 minutes on Riverside, follow a fixed 8-question order, then repurpose it everywhere. [[049 - HOW TO CONDUCT A CASE STUDY INTERVIEW]]

**Key frameworks and templates:**
- 15-block landing page formula. [[036 - 2 - Landing Page Formula]]
- AIDA plus Cialdini mapping. [[037 - 3 - Landing Page Psychology]]
- ChatGPT section-by-section copy prompt chain. [[038 - 4 - ChatGPT Landing Page Copy]]
- Creative brief prompt chain (first-person avatar, "think bigger picture", journal-entry prompt, 10 identifier/empathy/opportunity questions). [[053 - #3 Creating A VSL Creative Brief LIVE]]
- Chris Shupe's low-budget recording rig; speak 10-20% more energetically than feels natural. [[048 - Easy Video Recording by Chris Shupe]]
- Builder template walkthroughs (Framer, Carrd, WordPress, Webflow AI), the OBS/Gamma recording setup, and four finished example VSLs fill the rest of the module (lessons 040-043, 057-062).

**Numbers he quotes:**
- Carrd costs ~$10/yr and gets a site live in ~2 hours; ClickFunnels costs $147/mo. [[035 - 1 - Landing Pages 101]]
- ROI demo: $30k spend, $300/call, 20% close rate, giving a $1,500 CAC, $24k LTV and ~12:1 LTGP:CAC. [[046 - VSL Structure & Elements]]
- Rewriting only the intro took one client from 3% to 6% conversion and $300 to $150 cost per call. Keep VSLs to 5-10 minutes, since 25-minute B2B VSLs failed. [[054 - #4 How To Write A VSL Script That Speaks To Your Prospects Desires + Pain Points]]
- A bank of 65 split tests, of which 2-3 usually produce the lift. Example conversion gains: 3% to 11.6% and 2% to 16%. [[062 - BONUS Behind The Scenes Of A High End VSL Production]]

**Read first:**
- [[036 - 2 - Landing Page Formula]]: the page structure.
- [[046 - VSL Structure & Elements]]: Fazio's VSL blueprint.
- [[054 - #4 How To Write A VSL Script That Speaks To Your Prospects Desires + Pain Points]]: the IED intro and Lead-Argument-Close.
- [[056 - #6 The 3 Different Types Of VSLs + Which Is Best For You And Your Personality Type]]: how to pick a VSL format in one minute.

## 04 - Client Acquisition (104 lessons)

**What this module is for:** It teaches how to get prospects onto sales calls through six channels: Dream 100 (D100), mass cold email with list building, Upwork, cold calling, LinkedIn, and organic content/YouTube. Fazio's own method is D100, which means doing real, specific work for a hand-picked whale before you ever contact them. Specialist coaches teach the other channels, and the module's stance is to never rely on a single channel [[112 - UpWork Mastery Introduction]].

**Core teaching:**

*Dream 100*
- Pick about 100 top-of-market prospects and send the finished work unprompted, never "do you want this?". The Gamma doc follows a fixed order: outcome headline, Loom, why we reached out, table of contents, social proof, offer + booking link, problems and specific solutions, FAQ, and the booking link again. Write at Hemingway grade 6 [[063 - Full D100 Masterclass (90 Minutes)]] [[070 - D100 Winning Gamma Doc Templates & Examples]].
- Use tracked assets (Gamma or Loom, never Google Docs). Before the open, an email has one job: get the click. Keep it under 100 words, use a pattern interrupt and make the link the only CTA. Once the open notification fires, follow up immediately with a reply-or-call ask. Diagnose a stalled campaign by stage: not opened, opened but no reply, replied but not booked, no-show, no close. Each stage has a different fix [[068 - How to Do D100 Bottleneck Analysis & D100 Signals]] [[069 - D100 Email Best Practices]].
- Match the asset to how hard it is to get the prospect's attention. Regular prospects get a Gamma doc. Heavily pitched whales get a bespoke cinematic "Super Loom" (hook, at most 2 value shots, bold CTA). For volume, use cinematic looms: a bespoke hook spliced onto a prerecorded template [[065 - How to Pick Your Dream 100 Tool]] [[072 - How to Create 50+ Looms Per Day]] [[073 - How To Create Super Looms & Close Any Prospect]].
- A D100 offer takes one of three forms: free work, free implementation, or "dream state on a platter". Try to close on call one. Never hand over the free deliverable unless a second call is booked, and disqualify anyone who refuses that call [[077 - How To Create No-Brainer D100 Offers]] [[084 - How to Convert Your D100 Into A Sale]].
- Get quality right first, then speed it up. Don't send anything that scores below 7-8/10. Automate (Poppy AI prompts, a VA paid per doc) only once a manual D100 is getting responses [[075 - Dream 100 Hot Seat]] [[076 - How To Use Ai to Create D100s FAST]] [[085 - Dream 100 Mentality (MUST WATCH)]].

*Cold email and list building*
- Volume and the offer matter more than technique. Before judging a campaign, hit 1,000+ emails/day, launch one new campaign a day and run it for 90 days. Use plain text, no open tracking, 3-4 follow-ups, and never send from your main domain. Warm inboxes for at least 2-3 weeks [[091 - How to Do Cold Email in 2026]] [[093 - How To Set Up Domains & Inboxes]].
- Measure total replies (deliverability), positive replies (copy, offer and audience), meetings booked (sales and follow-up), and the "golden KPI" of 1 closed deal per 1,000 prospects. Ignore open rate [[092 - Cold Email KPIs and What to Look For]].
- Check the size of the total addressable market (TAM) before building a list. Filter databases against an AI-checked ICP file, and scrape niche sources (Google Maps, associations) to reach less-contacted lists. Re-verify every email and strip contacts behind secure email gateways [[094 - Leads List Building 101 Before You Start]] [[100 - Leads List Building 101 Custom Scraping]] [[101 - Leads List Building 101 Cleaning Your Lists]].
- Script: two sentences max, offering a small free deliverable or a guaranteed result, and always ending in a yes/no question ("Mind if I share the video here?"). Test one piece at a time (icebreaker, CTA or offer noun) and move volume to the winning angle [[103 - How to Write a High-Converting Cold Email Script]] [[109 - Testing New Cold Email Strategies]].

*Upwork*
- Treat Upwork as a keyword search engine. Complete the profile to 100% and repeat the core keyword 50-100+ times. Apply within roughly 15-20 minutes of a post going up. Proposal: a hook line saying you made a video for this job, the custom video, then a cover letter. Send 2+ a day [[115 - UpWork Keyword Maxxing]] [[120 - Speed to Lead on UpWork]] [[121 - Winning Proposals on UpWork]] [[128 - UpWork - Landing your First Job]].

*Cold calling (coach Jake; guest Dylan Rich)*
- You are selling the meeting, not the service. Opener: confirm identity as a question, admit it's a cold call, ask for 27-29 seconds, then "does that sound fair?". Hook: a 30-45 second commercial with 2 name-drops and 2-3 felt pain points. Handle objections with Acknowledge, Answer, Ask. Drill each section until you get 10 clean reps in a row [[132 - 3 - Cold Calling - Intro (Pattern Interrupt)]] [[133 - 4 - Cold Calling - The Hook]] [[136 - 7 - Cold Call Script Writing - Objections]] [[140 - 11 - How to Practice Your Cold Call Intro & Hook]].

*LinkedIn and content*
- Use LinkedIn only for B2B where the ICP is executives, and start at the lowest time tier [[147 - The Definitive Guide to Who Should Focus On LinkedIn Marketing, How Much, and Why]]. Connection note: "Hi [name], [common ground], would love to connect" [[151 - [STEP #4] How to Write a Good LinkedIn Automation Campaign]]. Organic content is the slow but "infinite" channel: 3 posts plus 10 comments a day for 120 days without a break [[156 - Exert Shit Out Into The World (Legendary RANT by Daniel Fazio)]]. YouTube is treated as search: one video a week, vidIQ-scored, with an offer plug at about 30% [[159 - Daniel's System For Creating YouTube Videos]].

**Key frameworks and templates:**
- D100 doc order and 8-point checklist [[070 - D100 Winning Gamma Doc Templates & Examples]]
- Headline: "How [Company] could [provable outcome] with [our mechanism]" [[075 - Dream 100 Hot Seat]]
- Super Loom script and shot list [[073 - How To Create Super Looms & Close Any Prospect]]
- Multi-stakeholder emails and "reveal yourself" follow-ups [[067 - How to Do D100 For Multiple Stakeholders]]
- 3-question D100 package self-audit [[079 - How To Create D100s for Your Specific Offer]]
- Post-booking reconfirmation video and asset stack [[083 - What to Do Once Your D100 Call is Booked]]
- Social proof deck and objection doc [[089 - Social Proof Deck Creation]]
- D100 Claude Project ("run step 0") [[088 - BONUS Dream 100 Claude Project Setup]]
- ListKit cold-email Claude skill (4 inputs to a 3-step sequence) [[106 - Claude Skills For Cold Email]]
- TAM math: companies × 3 contacts × verified rate × emails per sequence ÷ daily volume [[094 - Leads List Building 101 Before You Start]]
- SmartLead build with spintax prompt [[107 - Setting Up A Campaign From Scratch (Scripts + Leads)]]
- Cold email vs free-work financial model [[111 - Financial Modeling for Lead Gen Systems]]
- Upwork video-proposal prompt [[122 - UpWork Proposal Prompts]]
- Reply-to-call opener ("just got your email, figured I'd save you the back and forth") [[144 - BONUS How Dylan Rich Books 40-60 Meetings a Month (Cold Calling Repliers to Cold Emails)]]
- Ty Frankel's "what do you mean" DM method [[152 - BONUS “How to Sign 3-5 High-Ticket Clients on LinkedIn a Month” Guest Coaching Call with Ty Frankel]]
- SIMPLE prompting framework [[157 - “Make Viral Content & Generate Leads With AI” with Naz & Amaanath (Founders of Poppy AI)]]
- Scroll Stopper and 4A content ideas [[158 - How to Generate 100 Pieces of Content in 30 Minutes]]
- YouTube funnel build order: bottom of funnel first, then middle, then top [[166 - BONUS YouTube Sales Funnel Masterclass With Helmi Hasan]]

**Numbers he quotes:**
- Loom tiers: desk 150 sent/1 close, cinematic 60/2, super 5/5 (small sample) [[073 - How To Create Super Looms & Close Any Prospect]]. On 300 D100 sends: 50% consume, 30% respond, 20% book, 10% close [[078 - D100 KPI's]]. VA makes D100 docs at $1 each [[076 - How To Use Ai to Create D100s FAST]].
- Cold email: 2-4% total replies, 0.25-0.5% positive, about $120 per 1,000 prospects, so about $120 CAC at the golden KPI [[092 - Cold Email KPIs and What to Look For]]. Minimum TAM is 10,000 companies [[094 - Leads List Building 101 Before You Start]]. Bounce rate should stay ≤1% [[102 - Leads List Building 101 KPIs]].
- The lessons conflict on per-inbox caps (30/day in [[064 - Dream 100 Tech Setup]], 20/day in [[092 - Cold Email KPIs and What to Look For]]) and on domains (.info favored in [[091 - How to Do Cold Email in 2026]], .com only in [[093 - How To Set Up Domains & Inboxes]]).
- Upwork: connects cost $0.15 each, Freelancer Plus is $20/month, the fee is up to 15%. $245 spent returned $8,000 [[112 - UpWork Mastery Introduction]]. About 1 in 10 proposals closes [[124 - UpWork - Volume & Reps]].
- Cold calling: connect rate 6-10%, connect-to-conversation 40-65%, show rate target 85%+ [[143 - 14 - How To Make Improvements Cold Calling]]. Calls booked 40-60 meetings/month versus 15-20 from email alone [[144 - BONUS How Dylan Rich Books 40-60 Meetings a Month (Cold Calling Repliers to Cold Emails)]].
- LinkedIn: safe limits are 25 connection requests/day and 40 InMails/day, targeting companies with $10M+ revenue [[155 - How B2B Companies Can Print Meetings With LinkedIn In 2026]].
- YouTube: change the thumbnail if CTR falls below 8%. Don't publish below a vidIQ score of 40 [[162 - YouTube SEO and Thumbnails Strategies]].

**Read first:**
- [[063 - Full D100 Masterclass (90 Minutes)]]: the core D100 method and doc structure.
- [[069 - D100 Email Best Practices]]: the click, then reply, then call sequencing.
- [[077 - How To Create No-Brainer D100 Offers]]: the three D100 offer shapes and the second-call rule.
- [[092 - Cold Email KPIs and What to Look For]]: cold email benchmarks and which fix each weak metric points to.
- [[103 - How to Write a High-Converting Cold Email Script]]: the reusable two-sentence, yes/no script.

## 05 - Sales (36 lessons)
**What this module is for:** Turns booked calls into signed clients. It covers the one-call-close script, frame, follow-up and show rates, a GoHighLevel (GHL) CRM build, and AI-built ROI calculators. Most lessons are taught by the Client Ascension sales team and guest coaches; Daniel Fazio teaches the final ROI-calculator lesson.

**Core teaching:**
- Discovery order: rapport, agenda ("if it's a fit, we'll set you up today"), "What motivated you to book this call today?", business background, current efforts, quantified goal, pain duration, opportunity cost, recap for permission to pitch. Get exact numbers, not ranges. [[168 - Bullet Proof Discovery Structure]]
- Sell the mechanism before the offer: give credibility, kill one limiting belief, show a 3-4 point delivery visual, sell the first 30-60 days of quick wins rather than the whole transformation, then tie down and state the price. [[169 - Million Dollar Pitch Architecture]]
- Close on belief before price ("any reason we wouldn't get you to [goal]?"). An uncertain yes counts as a no. Isolate objections ("money aside..."), run a 0-10 temperature check, and ask "problem or symptom?" [[170 - ROI Based Closing Logic + Objection Handling]]
- Ask implication questions (past, present and future status) right after each problem surfaces so the prospect states the cost themselves. [[184 - Implication Questions]]
- Emotion curve: drive the prospect below neutral (problem, co-created goal, "valley of despair"), then above it before pitching. Closing someone who is still negative causes refunds. [[187 - flow of the discovery call]]
- Three-pillar pitch under 2 minutes (setup, core deliverable, ongoing work), using "We do X, which results in Y". Leave out the "how". Drill it 2-3x a day for a week. [[185 - Three 3 Pillars Pitch]] [[186 - 3 Pillars Pitch Walkthrough With Orrett Davis]]
- Respond to the frame, not the content. Seven frames each have a named counter. Qualify on four things: quantifiable pain, actively shopping, able to pay, decision-maker present. [[178 - Frame – Part 1]] [[179 - Frame – Part 2]]
- Frame the call mostly around loss, present at most 2 options, offer "which" instead of "whether", use Goldilocks 3-tier pricing, and add an opt-out line. [[181 - Buyer Psychology]]
- Without the decision-maker, don't reflexively reschedule. Build "mental scaffolding" with open contrast questions so the champion can make the case themselves. [[182 - How to Sell to Non Decision Makers]]
- Follow-up: book the next meeting before leaving this one (BAMFAM), send a recap email the same day, use every channel, break patterns with Loom videos or a "re-offer". [[173 - Follow Up + Automation example in GHL]]
- Pipeline: Lead, Meeting Booked, No Show, Hot List, Follow-up (within 30 days), Holding & Nurturing, Closed Won, Closed Lost. Work Hot List by hand; automate only Holding & Nurturing. [[175 - Creating Your Pipeline in GHL]]
- Show rate: 30-min slots, a 15-min buffer, a 3-day booking window, emails at 24h and 1h, a text right after booking (a question, no link), and a call on the morning of the meeting if they're silent. [[176 - Setting Up Your Calendar + Automations in GHL]] [[177 - Pre-Call Copy to Maximize Show Rates]]

**Key frameworks and templates:**
- Service-driven closer mindset [[167 - Introduction The Mindset of a High Performing Closer]]
- Acknowledge, Associate, Ask loop [[171 - Perfect Flow Conversation Method (how to get back in the sale when things are going sideways)]]
- Full one-call-close script (Google Doc), closed with a Stripe link [[172 - Complete Script Template Breakdown]]
- Four-part one-call close with a nonnegotiables list [[183 - The One Call Close]]
- GHL snapshot workflows: new-lead SMS nurture, demo confirmations with auto-cancel for leads unwilling to invest [[192 - Edit Snapshot Workflows]]
- GHL setup chain, from domain purchase through A2P (via A2P Wizard) to funnel rebuild [[188 - Buying a Domain & Business Email]] to [[197 - Customizing Website & Funnels]]
- Opt-out line without the word "STOP" [[194 - Conversations Tab Breakdown]]
- SCAPE prompt for ROI calculators (Situation, Components, Actionable requirements, Prevention, Experience) [[200 - 3 - Prompt Engineering ROI Calculators]]
- Plain-English ROI calculator published as a Claude Artifact [[202 - 5 - ROI Calculators Simplified by Daniel]]

**Numbers he quotes:**
- Close-rate target 30-40% [[170 - ROI Based Closing Logic + Objection Handling]]
- Show rate in the mid-60s% from cold traffic, 80%+ from warm; texting right after booking lifts it from 60% to 80% [[177 - Pre-Call Copy to Maximize Show Rates]]
- Rep talk time under 10%; frame-reclaim drill on recorded calls [[180 - The Power Frame Max Alexander & LeadHawks Call Review]]
- Rescheduling for the decision-maker loses 50-60% of deals [[182 - How to Sell to Non Decision Makers]]
- GHL $97/mo vs $297; A2P fee $24 [[189 - How to Sign Up To GoHighLevel]] [[193 - A2P Registration & A2P Wizard]]

**Read first:**
- [[172 - Complete Script Template Breakdown]] - the whole call script in one place.
- [[170 - ROI Based Closing Logic + Objection Handling]] - the belief check and objection isolation.
- [[187 - flow of the discovery call]] - the model behind every call.
- [[177 - Pre-Call Copy to Maximize Show Rates]] - the show-rate cadence.
- [[202 - 5 - ROI Calculators Simplified by Daniel]] - Fazio's quickest calculator build.

## 06 - AI Dashboard (8 lessons)
**What this module is for:** A tour of Client Ascension's member AI Dashboard (ai.clientascension.com, Standard tier only). It holds chat clones of the founders plus paired "creator and reviewer" tools for offers, VSLs, sales calls, cold email, landing page copy and hiring scorecards. The lessons show how to chain the tools and why thin inputs produce thin output.

**Core teaching:**
- Fill out the JSON Context Profile first (~20 questions about the business). Paste it into every other tool so each one starts with your business context. Other sections are My Content, Progress, CEO Dashboard (monthly targets with weekly entries), Growth Calculator ("wildly important goal" and MRR scenarios) and a built-in CRM. [[203 - AI Dashboard Overview]]
- The Fazio clone (offers, cold email, outreach) and a co-founder clone (operations and team) are trained on ~2M words and support voice calls. Brief them like a consultant: give the offer, channel, niche, KPIs and what is slipping, or you get a generic framework. [[204 - Chat With AI Clones]]
- Chain the tools: JSON profile into Offer Creation, then Offer Review, then VSL Script Creator (add desired situation, USP, USP details, reasons to believe, sales argument), then VSL Script Reviewer. [[205 - Create & Review Offers]], [[206 - Create & Review VSL's]]
- Offer Review flags vague outcome language ("meaningful uplift"), segments that are too broad, a service presented as an offer, and a missing "why". It suggests a fixed-term intensive with optional continuation instead of a pure retainer. [[205 - Create & Review Offers]]
- Use a sales checklist, not a script. Keep it on a second screen and work through it in order. Run every call transcript through the Call Reviewer so recurring gaps show up. [[207 - Sales Checklists & Call Reviewer]]
- Cold email: the Creator drafted 8 emails from thin inputs. Given real audience and baseline open/reply rates, the Reviewer cut it to 5 emails, each with one distinct angle. [[208 - Cold Email Scriptwriter & Script Reviewer]]
- Treat every generated guarantee, KPI and case-study figure as a draft. Demo inputs were placeholders and must be replaced with real proof. [[208 - Cold Email Scriptwriter & Script Reviewer]], [[209 - Landing Page Copywriter & Hiring Scorecard Creator]]
- Login is through Replit, using the same email as your Stripe purchase. If that fails, use the form. [[210 - [IMPORTANT] TROUBLE LOGGING INTO DASHBOARD]]

**Key frameworks and templates:**
- JSON Context Profile. [[203 - AI Dashboard Overview]]
- The co-founder clone's motivation diagnosis (no clarity, no path, or no stakes) and its comp-plan skeleton: pay per script, +$10 on-time bonus, -50%/day late penalty, weekly 15-minute 1:1, public scoreboard, reset every 2 weeks. [[204 - Chat With AI Clones]]
- Demo offer pattern: +24% revenue in 90 days guarantee, conditions (10k+ subscribers, changes made within 30 days), and a Dream 100 Loom play to 100 Shopify brands. [[205 - Create & Review Offers]]
- Five VSL Creator input fields. [[206 - Create & Review VSL's]]
- Sales checklist structure: pre-call prep and frame, discovery (15-20 min), three-pillar pitch with tie-downs, objection frames, post-call. [[207 - Sales Checklists & Call Reviewer]]
- Six Landing Page Copywriter fields (product, audience, competitors, outcome, CTA, price/offers). Hiring Scorecard output: mission, outcomes/KPIs, responsibilities, competencies, compensation, environment. [[209 - Landing Page Copywriter & Hiring Scorecard Creator]]

**Numbers he quotes:**
- Demo offer priced at $8,000 for 90 days, then $2,000/mo. [[205 - Create & Review Offers]]
- The two-tool VSL flow takes ~15 minutes vs. at least 2 hours by hand. [[206 - Create & Review VSL's]]
- Cold email sequence capped at 5 emails, with 4/3/5/21-day delays. Membership includes 3-4 cold email strategy calls per week. [[208 - Cold Email Scriptwriter & Script Reviewer]]
- The clones cover the gap between the one-hour weekly live calls with the founders. [[204 - Chat With AI Clones]]

**Read first:**
- [[203 - AI Dashboard Overview]]: the context profile every other tool depends on.
- [[205 - Create & Review Offers]]: the offer tool and the critique criteria it applies.
- [[206 - Create & Review VSL's]]: the full creator-reviewer chaining pattern.
- [[207 - Sales Checklists & Call Reviewer]]: the checklist-over-script approach and post-call review.

## 07 - Ads Funnels Copywriting Agency [BUSINESS MODEL] (55 lessons)
**What this module is for:** How to run a full-stack paid-acquisition agency that owns the ads, funnel pages, backend email and even the client's sales process, not just the media buying. Guest coach Evan Siech teaches most of it (client selection, Meta setup, funnel types, ClickFunnels builds, Dream 100 outreach). Daniel Fazio teaches a block on AI copywriting in Manus and Gamma, and nine n8n workflow demos automate strategy, copy and ad research.

**Core teaching:**
- Only take clients who pocket $5K+ per sale (ideally $10K+ LTV) and can spend at least $250/day on ads, preferably businesses already doing $30-50K+/month. Vet the person as well as the business, and warn them up front that ads take 14-30 days to work. [[212 - What Type of Clients to Work With]]
- Run the agency as a daily bottleneck loop: pull the full KPI stack for every account (CTR, CPM, visitors, application rate, book-call rate, cost per call, show rate, close rate, AOV, ROAS), find the metric that is lagging and assign a fix. Audit accounts that already run ads on 7/14/30-day data. Ad fatigue shows as cost per result rising while volume falls. [[213 - Day to Day Operations]]
- Ad copy follows hook → body → CTA. The hook names a specific pain the prospect has right now, or leads with proof. Spend on audio before camera, and shoot in the platform's native ratio (9:16 or 4:5 for Meta, 16:9 for YouTube). For testing, write 3 creatives with 5 hooks each, where only the first 2-5 seconds change. [[215 - What Makes a Good Ad]] [[248 - Writing Video Ad Scripts with AI]]
- A funnel runs from click to close. Check four things: congruent messaging at every stage, the "power of one" (one avatar, one pain, one solution), a crisp mobile-first design, and a conversion mechanism that matches how much education the offer needs. [[216 - Anatomy of a Winning Funnel]]
- Use the VSL call funnel 80-90% of the time. Add low-ticket ascension, live webinar (never evergreen), lead magnet or challenge funnels when the call funnel plateaus. Fire the pixel only on the qualified confirmation page. On ClickFunnels 2.0 the event code goes in the footer. [[217 - Every Funnel Type Explained]] [[223 - How to Set Up Pixel and Standard Event Code]]
- In Meta, use CBO to test audiences and ABO to force spend onto a proven combination; the choice matters less than the creative and the offer. Turn off Audience Network and most Advantage+ enhancements, label batches (DCT101+), keep copy variants below Meta's maximum, and publish from campaign level. [[220 - ABO vs CBO]] [[221 - Building an ABO]] [[222 - Launching Ads]]
- Sell the outcome, not the deliverable, and widen the market before blaming the ads. Accounts spending under $500/day need lower funnel friction so Meta gets enough conversions to settle. [[224 - BONUS 3 things you need to make ads run on easy mode by Evan Seech]]
- Copywriting is about 90% of fulfillment, and AI cuts a funnel's copy from about 80 hours to a couple of hours. Every AI copy tool is just a model plus a context profile. Build everything in one Manus thread, starting from market research mined from sales call transcripts, with confidence scores and disclosure of anything the model invented. [[241 - Introduction to AI Copywriting]] [[242 - Automated Market Research (with & without sales call transcripts)]] [[243 - AI Sales Page Copy]]
- For email, tell the AI never to invent proof and to copy the structure of example emails but not their voice. Rotate broadcast cadences and go back to value-heavy emails when bookings slow. Raise show rate with about 10 breakout videos on the thank-you page and 1-2 pre-call emails a day. [[245 - Writing Optin Sequences with AI]] [[246 - Writing Broadcast Emails with AI]] [[247 - Writing Breakout Videos & Pre-call Emails with AI]]
- Plain-text static ads win at low spend but stop scaling past about $100/day. Static traffic produces more no-shows, so add friction to booking. [[249 - Making Static Ads with AI]]
- Dream 100 outreach: list 100 qualified prospects, research a specific gap for each, build the finished fix, and send it unasked on every channel. Then run at least 10 follow-ups on a Kanban board, about every 2 days. [[251 - 1 - Dream 100 Overview]] [[253 - 2 - The Dream 100 Process]] [[257 - 6 - The Follow-Up Process]] [[258 - 7 - Mistakes to Avoid]]
- Layer channels by revenue: Dream 100 alone at $0-10K/month, add cold email at $10-25K, and add paid ads at $30K+ while Dream 100 narrows to "whales." [[263 - 12 - Path to Scaling Your Agency With Dream 100]]

**Key frameworks and templates:**
- Five funnel structures with a qualified/disqualified pixel split. [[217 - Every Funnel Type Explained]]
- 8-point offer checklist (cognitive fluency, painkiller, push-button ease, timeframe, outcome, explained how, believable, risk reversal). [[224 - BONUS 3 things you need to make ads run on easy mode by Evan Seech]]
- Webinar funnel: "masterclass" framing, objection-handling confirmation page, personal "finishing up the deck" SMS. [[219 - Webinar Funnel Structure]]
- Three importable ClickFunnels templates (call, low-ticket/challenge, webinar) plus an opt-in page block. [[230 - Funnel Templates (Import These)]] [[231 - Funnel Templates Adding in Optin Page to VSL Funnel]]
- Per-client stylesheets in ClickFunnels. [[225 - 1 - Workplace Settings & Style Sheets]] [[229 - 5 - Stylesheets]]
- n8n agents: funnel strategy doc [[232 - WORKFLOW Funnel Outline & Strategy Agent]], full funnel copy [[233 - WORKFLOW Funnel Copywriter]], Ad Library swipe file [[234 - WORKFLOW Facebook Ad Library Analysis Automation]], 4-agent VSL writer [[235 - WORKFLOW VSL Funnel Writer Agent]], Dream 100 IG DMs [[236 - WORKFLOW Dream 100 Instagram Personalized DM Automation]], 5-agent webinar generator [[237 - WORKFLOW Webinar Funnel Generator Agent]], static ad images [[238 - WORKFLOW Static Ad Generator Automation]], Reddit pain points to Villain-Hero/PAS/BAB scripts [[239 - WORKFLOW Social Media Pain Point Scraper & Ad Script Generator]], CRO report [[240 - WORKFLOW Landing Page CRO Analyzer]]
- Research persona line: "act as a direct response copywriter who…has generated billions of dollars of sales through advertising." [[242 - Automated Market Research (with & without sales call transcripts)]]
- Gamma-doc VSL and talking-head VSL mega-prompts. [[244 - AI VSL Scripts (Gamma Doc VSL's + Talking Head VSL's)]]
- Broadcast cadences: Trust-then-Strike, Gentle Drip, Enduring Pitch, Freestyle. [[246 - Writing Broadcast Emails with AI]]
- Dream 100 outreach doc and message anatomy (observation, named problem, completed deliverable, confidence line, no-pitch line, low-friction ask). [[254 - 3 - Dream 100 Deliverables]] [[256 - 5 - Reaching Out to Prospects]]
- Day 1-5 multi-channel follow-up cadence [[259 - 8 - Common FAQs]]; 18 escalation tactics [[262 - 11 - Increasing Response Rates]]

**Numbers he quotes:**
- Agency pricing: $15K/month plus 10% net revenue share; under 10% annual churn; about 5 hrs/week inside ad accounts. [[213 - Day to Day Operations]]
- Low-ticket products cost $7-97; webinars go direct to checkout only at $3K or less. [[217 - Every Funnel Type Explained]] Webinar follow-up is 7-10 emails, and the presenter stays live 30-45 min after the pitch. [[219 - Webinar Funnel Structure]]
- Meta wants about 50 conversions/week to stabilise; a booked call costs $150-300+. [[224 - BONUS 3 things you need to make ads run on easy mode by Evan Seech]]
- A full funnel in Manus costs $5-10 in credits. [[241 - Introduction to AI Copywriting]] A talking-head VSL runs 12-15 min, paced at 160-180 wpm. [[244 - AI VSL Scripts (Gamma Doc VSL's + Talking Head VSL's)]]
- Breakout videos lift show rate by 10-30 points. [[247 - Writing Breakout Videos & Pre-call Emails with AI]]
- Dream 100 KPIs: 40% response, 30% booked, 50% consume the deliverable, 10% close as the floor. [[260 - 9 - KPIs & Targets]] Commit 2-3 hrs/day for 90 days. [[264 - 13 - Your Action Items]]
- Deliverable effort: 3-5 hrs each, 2-3 a week (case-study route), or 1-2 hrs each, 1-2 a day (money route). [[254 - 3 - Dream 100 Deliverables]]

**Read first:**
- [[217 - Every Funnel Type Explained]]: the funnel decision rules everything else builds on.
- [[213 - Day to Day Operations]]: what the agency actually does each day and how it prices.
- [[224 - BONUS 3 things you need to make ads run on easy mode by Evan Seech]]: the offer checklist and small-account mechanics.
- [[242 - Automated Market Research (with & without sales call transcripts)]]: the research doc that feeds every AI copy asset.
- [[254 - 3 - Dream 100 Deliverables]]: how to build the free work that wins clients.

## 08 - Cold Email Lead Gen Agency [BUSINESS MODEL] (33 lessons)
**What this module is for:** The full cold-email lead-gen agency model. The first half covers selling and running cold email: KPIs, pay-per-call pricing, copy, Smartlead, inbox handling and testing. The second half is a delivery playbook (onboarding to hiring) built on ListKit, plus n8n workflows. The North Star metric is calls booked per client per month.

**Core teaching:**
- Charge per booked call, not on commission. Ask the prospect's LTV and close rate, then set the price so acquiring a client costs about 10-20% of its value. Add a tech fee and optionally a setup fee, both above your cost. [[270 - THE Best Pricing + Offer Structure for a Lead Generation Agency]]
- Volume before optimization: send at least 1,000 emails/day, launch at least one new campaign weekly, and run it for 90 days before judging. Never send from your main domain. [[267 - How to Do Cold Email in 2026]]
- Read the funnel by stage: reply rate shows deliverability, positive reply rate shows the offer, reply-to-book rate shows the inbox work. Don't track opens. Golden KPI: 1 deal per 1,000 prospects contacted. [[268 - Cold Email KPIs - What does a successful campaign look like]]
- A cold email has two load-bearing parts: the offer (an outcome, not the service name) and a small-yes CTA (video or sample, not a call). [[271 - How to Write Cold Emails 101]]
- Campaign spec: a list of at least 1,000 leads, 3 steps, at least 4 variants per step, spintax, plain text with no links or images. [[285 - Module 4 -The Campaign Engine]] [[274 - How to Setup Smartlead]]
- Inbox: reply within 5 minutes, follow up until they book or opt out (sometimes 30-40 touches), and add phone, LinkedIn, colleagues and cold calls. Target a 50%+ reply-to-book rate. [[286 - Module 5 -Inbox Management]]
- Judge angles on relative performance: kill losers, scale winners, and simplify vague CTAs into a concrete number plus a yes/no ask. [[276 - How to Audit & Optimize Your Cold Email Campaigns]] [[277 - Testing New Strategies]]
- Onboarding is a speed race: a welcome email with a Loom, a form as a hard gate, a 60-minute call, and a Slack channel with alerts. Feed a per-client Claude project continuously. [[282 - Module 1 - Onboarding]] [[283 - Module 2 -Infrastructure]]
- Billing: get leads-list sign-off, give a 24-hour window to challenge a booking, charge weekly, and run a post-call feedback bot. Reframe pushback as CAC. [[284 - Module 3 -Billing Ops]]
- Quick wins during warm-up: a CRM reactivation campaign (about 10x cold reply rates) plus Dream 100 outreach. [[288 - Module 7 -Quick Wins]]
- Scale volume before adding services and measure churn by revenue. Past 10 clients, hire an inbox manager (paid per call), then a strategist, then a CSM. [[289 - Module 8 -Scaling]] [[290 - Module 9 -Hiring]]

**Key frameworks and templates:**
- Unit-economics glossary [[269 - Key Cold Email Terms You Need to Know]]
- Hook, toppings, CTA email shape [[272 - Real Cold Email Examples]]
- AI script chatbot (offer, audience, proof, CTA) [[273 - Writing Cold Email Scripts Using AI]]
- Loom video strategy with 8 follow-up templates [[278 - Executing the Loom Video Strategy]]
- Four personalization openers: fan, ego-stroke, pain point, rapport [[279 - How to Mass Personalize Your Cold Email Campaigns]]
- Friday KPI report sent by Loom [[287 - Module 6 -Client Communication]]
- 7-step setup and assets pack [[291 - Assets Pack]]
- Nick Abraham's 2026 stack: service lead magnets, retargeting past repliers [[280 - BONUS How to get cold email clients & how to scale ops by Nick Abraham]]
- n8n workflows: domain health, onboarding, prospecting, personalizer, scriptwriter, call research, bounce alerts [[292 - WORKFLOW Domain Health Analyzer & Alerting Tool]] to [[298 - WORKFLOW Daily Campaign Reports, Health Metrics & Bounce Rate Alerts]]

**Numbers he quotes:**
- Reply rate 2-4%, positive replies 0.25-0.5%, at most 20 emails per inbox per day [[268 - Cold Email KPIs - What does a successful campaign look like]]
- Own price per call rose $250, then $300, then $350 [[270 - THE Best Pricing + Offer Structure for a Lead Generation Agency]]
- About $597-600/mo tech fee per 1,000 emails/day; pre-warmed domains go live in 2-3 days vs 2-3 weeks [[283 - Module 2 -Infrastructure]]
- Target CAC about $1,500 [[284 - Module 3 -Billing Ops]]
- Churn 10-20% a month is normal [[289 - Module 8 -Scaling]]
- Inbox manager paid 5-10% per booked call [[290 - Module 9 -Hiring]]
- Retargeting past repliers: 9% reply rate [[280 - BONUS How to get cold email clients & how to scale ops by Nick Abraham]]

**Read first:**
- [[270 - THE Best Pricing + Offer Structure for a Lead Generation Agency]] - the offer math.
- [[268 - Cold Email KPIs - What does a successful campaign look like]] - benchmarks and diagnosis.
- [[267 - How to Do Cold Email in 2026]] - current stack and cadence.
- [[284 - Module 3 -Billing Ops]] - turning bookings into cash.
- [[286 - Module 5 -Inbox Management]] - turning replies into bookings.

## 09 - AI Automation Agency [BUSINESS MODEL] (21 lessons)
**What this module is for:** A full playbook for an AI automation agency: what to sell, to whom, with which tools, how to get leads, close on a two-call process, onboard, manage clients and scope builds. Guest coach Shenny opens the module. The core message is to productize one outcome-based system for one niche and stop acting as a technician who takes custom work.

**Core teaching:**
- The model: find a client losing money or time, sell the fix as a lump sum or retainer, build it to be repeatable, hand it off and stay on for maintenance. Then resell the same build into the same niche and keep the offer for at least 6 months. Sell the outcome, never "AI agents." [[299 - 1 - The Automation Agency Model In A Nutshell]]
- Five sellable offers: sales systems, ops systems, GTM systems, chatbots/voice agents and vibe-coded infrastructure. Sell the last one only as an upsell. Pick one. [[300 - 2 - What Do You Sell]]
- Choose a niche that already pays staff, vendors or ad platforms to solve the problem. With no relevant background, default to agencies, local home services or professional services. Commit for 90 days and sell one system to 5-10 clients. SaaS ranks last because annual contracts are small. [[301 - 3 - Who Do You Sell To]]
- You need only 2-3 tools to close the first client. Make is the default, and n8n is cheaper and better for AI (don't self-host it). Match the stack to the build type. [[302 - 4 - Tools Of The Trade]]
- Offer ladder: an intro offer at about $2-3K delivered in 7-14 days (above $250/hr effective), then a main project or retainer, then a maintenance retainer. The client should get 5-10x the fee in value. Pitch a quantified before/after, not the build. [[303 - 5 - Automation Agency Offers]]
- Lead-gen order by proof: network (50+ names, 20 messages) → Upwork (5-10 Loom proposals/day) → LinkedIn (20-40 connections/day) → cold email (once the offer is demand-gen) → Meta ads (only at $15-30K/month). [[309 - 11 - Lead Gen - TLDR]] [[307 - 9 - Lead Gen - Network]]
- Upwork: bid only on jobs with fewer than 20 proposals, apply within about 2 hours of posting, reply with a 2-3 minute Loom and book the meeting the moment the client answers. [[308 - 10 - Lead Gen - Upwork]]
- LinkedIn: fix the 5-part profile first and send connection requests with no note. Cold email: about 10 sends per inbox per day, 1-2 follow-ups, never say "AI agent," and move every reply to a call. [[306 - 8 - Lead Gen - LinkedIn]] [[305 - 7 - Lead Gen - Cold Email]]
- Ads only after a 20%+ close rate, 2-3 recorded case studies, a delivery team and $5-10K you can afford to burn. [[304 - 6 - Lead Gen - Ads]]
- Two-call close. Call one: set the frame in 30 seconds, run BANT discovery, dig with SPIN implication questions, use a tie-down, give the three-pillar pitch and book the scoping call (never send a cold proposal). Call two: map the process (remove, simplify, then automate), price it, handle objections, then send the agreement and take payment on the call. [[310 - 12 - Sales - Part 1]] [[311 - 13 - Sales - Part 2]] [[312 - 14 - Sales - Example Discovery Call]] [[313 - 15 - Sales - Example Scoping Call]]
- Onboarding: the signed contract triggers automations (Slack, CRM, email, Drive), followed by a long intake form with tool access and a recorded 45-60 min call. Client management: a call every 2 weeks with a fixed agenda, done/next/needed updates 2-3x a week, replies within 2-4 hrs, out-of-scope work quoted separately, and a handover in short Looms. Treat the handover as a sales call. [[314 - 16 - Onboarding Process]] [[315 - 17 - Client Management]] [[319 - WORKFLOW AI Customer Onboarding Automation]]
- Scope before you build. Write the goal statement, inventory what the client already has ("effectual reasoning"), then flowchart input → black box → output with decisions and error handling. Check trigger fields in the API docs and test a single module first. Build product-first, eliminate steps, send failures to Slack and chunk large automations. [[316 - 18 - Project Scoping]] [[317 - 19 - Scoping Process Breakdown]] [[318 - 20 - Product Design Underlying Principles]]

**Key frameworks and templates:**
- Four leverage types, with code leverage as the agency's lever, and the technician vs. business-owner contrast. [[299 - 1 - The Automation Agency Model In A Nutshell]]
- Problem-solution loop (horizontal vs. vertical) behind the intro → main → retainer ladder. [[303 - 5 - Automation Agency Offers]]
- Cold email angle formula: "selling [solution] to [ICP] looking to solve [problem] so that they can focus on [X]." [[305 - 7 - Lead Gen - Cold Email]]
- LinkedIn profile checklist and the "sandwich" connection message. [[306 - 8 - Lead Gen - LinkedIn]]
- Network referral ask ("who do you know that would be a great fit for this") and direct-pitch message. [[307 - 9 - Lead Gen - Network]]
- Four-beat Loom proposal. [[308 - 10 - Lead Gen - Upwork]]
- BANT + SPIN discovery; three pillars (Build, Handover, Manage & Customize). [[310 - 12 - Sales - Part 1]]
- "I need to think about it" diagnosis (four root causes) and the disqualification close. [[311 - 13 - Sales - Part 2]]
- Four-page Lucidchart scoping template, broken down as department → function → steps. [[313 - 15 - Sales - Example Scoping Call]]
- Onboarding form access section and the "One Thing" focusing question. [[314 - 16 - Onboarding Process]]
- Five-part catch-up agenda; done/next/needed update. [[315 - 17 - Client Management]]
- Eight product-design principles and an HTTP status-code cheat sheet. [[318 - 20 - Product Design Underlying Principles]]
- n8n onboarding workflow (form → GHL contact and tasks, Drive, Slack, Gmail). [[319 - WORKFLOW AI Customer Onboarding Automation]]

**Numbers he quotes:**
- A sales-system build starts at an easy $5K one-time; GTM scope is 50-100 inboxes and about 50,000 contacts. [[300 - 2 - What Do You Sell]]
- Main project: $5K-50K; retainer: $2K-10K+/month; a full three-offer sequence earns $30-60K per client. Businesses under about $30K/month balk at these prices. [[303 - 5 - Automation Agency Offers]]
- Intro offer $500-3K; main project $5K-20K+; customization retainer $500-1,500/month. Worked example: $8,750 in month one from about 10 hours of work. Deals under $10K split over no more than 2 months. [[311 - 13 - Sales - Part 2]]
- Cold email costs at least $200/month; 20 inboxes reach about 1,000 contacts/week and book about 1 call/week. [[305 - 7 - Lead Gen - Cold Email]]
- LinkedIn: 20-40% response rate; 500+ connections. [[306 - 8 - Lead Gen - LinkedIn]] Upwork Connects: $50-100/month. [[308 - 10 - Lead Gen - Upwork]]
- About 90% of calls need a separate scoping call; scoping calls run 45-60 min. [[310 - 12 - Sales - Part 1]]
- Scoping is "95 percent of the work"; feature-first builds break 30% of the time. [[318 - 20 - Product Design Underlying Principles]]

**Read first:**
- [[303 - 5 - Automation Agency Offers]]: the offer ladder and pricing math that drive the business.
- [[309 - 11 - Lead Gen - TLDR]]: the whole lead-gen decision tree in four minutes.
- [[310 - 12 - Sales - Part 1]]: the discovery-call framework.
- [[311 - 13 - Sales - Part 2]]: scoping, objections, payment terms and closing.
- [[316 - 18 - Project Scoping]]: the design method that the instructor says drives about 90% of sales.

## 10 - Content Marketing Agency [BUSINESS MODEL] (30 lessons)
**What this module is for:** How to run an agency that sells brands "traffic" as video and image content: long-form YouTube, short-form clips and ad creatives. Lessons 320-340 (guest coach Camillo, plus Lucas on n8n workflows) cover production. Lessons 341-349 (guest coach Eamon, a content-agency owner) cover the offer, ICP, outreach, pricing, tools and delivery.

**Core teaching:**
- Sell the result, not editing. Bundle strategy, scripting, thumbnails, SEO and posting into a monthly retainer. Start at $1,500-$2,500/month and add $250-$500 for every two clients closed. [[342 - What is a Content Marketing Agency]]
- Pitch as high on the "results triangle" as you can back (deliverables, views, leads, calls, clients, guaranteed money): "I'm going to get you [end result] in [timeframe], or you don't pay." Never guarantee leads. [[343 - How to Position Your Offer]]
- ICP: coaches, consultants, agency owners and info sellers with a $3K+ product, $20K+/month revenue, 1-2 decision-makers, selling online. Retainer is about 10% of their monthly revenue. [[344 - ICP + Lead Generation Methods]]
- Dream 100: crawl a seed prospect's "following" list to about 100 names, track them in a free Trello CRM, make one free asset per prospect, and send a three-line message ("first video on the house"). Follow up at roughly 2, 3, 4, 5, 10, 15, 20 and 30 days. [[344 - ICP + Lead Generation Methods]]
- Plan ideas by awareness stage, in reverse: most-aware conversion content first so new clients get booked calls fast. Mine 10 closed and 10 lost sales calls. Split production 70/20/10 between proven, adjacent and new ideas. [[321 - Content Ideas That Get Results]]
- Script: Hook, CTA, Body 1, CTA, Body 2, Outro. Hook uses Promise/Proof/Plan. Write at a third-grade reading level. First CTA at 30-45 seconds. The outro plugs a related video ("Gav Fav"). [[322 - How to Write YouTube Scripts That Drive Client Results]]
- Tier list: S = client interviews, case-study breakdowns, free-course videos; D = vlogs. Start clients at 1 video/week. [[346 - What Makes a Good YouTube Video]]
- Thumbnails: three elements max, text that adds tension rather than repeating the title, and 2-3 versions A/B tested. [[324 - Designing High-Converting Thumbnails]]
- Hire editors through a Typeform that requires timezone, three niche samples and a Loom walkthrough, then a paid trial ($20 short-form, $50 long-form), then probation. [[327 - How to Hire Video Editors]]
- Onboarding: contract signature triggers Slack, folders and email. The kickoff call is at least 2-3 business days out so ideas are already built. [[328 - Onboarding Clients]]
- Ads: research doc, then 3 personas, then adapt a proven ad to ONE persona in Poppy. Keep AI UGC deliberately "iPhone-grade" (720p). [[331 - Making Ad Scripts Fast With Poppy AI]] [[335 - Creating UGC with Seedance 2.0 🎬]]

**Key frameworks and templates:**
- Results triangle + guarantee sentence: [[343 - How to Position Your Offer]]
- 3P hook + Gav Fav outro: [[322 - How to Write YouTube Scripts That Drive Client Results]]
- Thumbnail Ideas GPT: [[324 - Designing High-Converting Thumbnails]]
- Editor Typeform + paid trial: [[327 - How to Hire Video Editors]]
- Research doc (GigaBrain, reviews, TikTok) + Buyer Avatar GPT: [[329 - Research Document Creation Part 1]] [[330 - Research Document Creation Part 2]]
- Template-based static ads: [[333 - How to Make Static Ads]]
- n8n: one call transcript into four content pieces [[338 - WORKFLOW Zoom Call Multi Content Copywriter + Scheduler]]; multi-agent script [[339 - WORKFLOW YouTube Script Creator]]; RSS to LinkedIn [[340 - WORKFLOW RSS-to-Content Pipeline]]

**Numbers he quotes:**
- Average retainer is $3,500 with 75-80% margin. Outreach is 5 messages/day and closes 1-2 clients per 100. [[342 - What is a Content Marketing Agency]]
- Growth was $15K/month at 82 days and $132K at 24 months. [[341 - Introduction]]
- Short-form costs $20-30 per reel and gets pushed down to $50-60 in price, at 20-60 shorts/month versus about 4 long-form videos. Long-form-first runs at about 65% margin. [[347 - Selling Long Form vs Short Form Content]]
- An early CTA "doubled" opt-ins. [[322 - How to Write YouTube Scripts That Drive Client Results]]
- 300-1,000 views/video is enough to get clients. [[349 - How to Make Content That Gets Clients]]
- Editing costs $200-$250 for long-form and $20-$50 for short-form. [[326 - How to Choose Your Client's Editing Style]]
- Move from Trello to Airtable at about $50-60K/month. [[345 - Tools & Platforms]]

**Read first:**
- [[344 - ICP + Lead Generation Methods]]: the full acquisition system.
- [[342 - What is a Content Marketing Agency]]: model, pricing, margins.
- [[321 - Content Ideas That Get Results]]: content that books calls, not views.
- [[328 - Onboarding Clients]]: delivery SOP for all three sub-models.

## 11 - E-Com Email Marketing Agency [BUSINESS MODEL] (51 lessons)
**What this module is for:** How to run a Klaviyo email/SMS agency for e-commerce brands, taught by guest coach Max, who cites $300K/month from his own agency. It covers offers, operations, marketing and sales, then delivery: list growth, flows, campaigns, copy, design, deliverability, testing and segmentation. Lucas adds four n8n workflows.

**Core teaching:**
- Two offers: a flow rebuild (30-40 emails, for example $5,000) or full management (for example $3,000/month). Cap scope in the contract (for example 12 campaigns / 4 flows). Communicate in Slack only, with 1-hour replies and a Monday update. Grow from solo (1-4 clients) to pods of 6-10 clients each. [[351 - Email Marketing Agency Operations & Fulfillment]]
- Start on Upwork plus manual outreach: rebuild a prospect's welcome email for free and send the before/after to the owner and staff. Add ads only after 2-3 case studies. [[352 - Agency Marketing]]
- Sales takes two calls: discovery plus a free audit, then the audit deck with a day-by-day plan and the price, then explicitly ask for the business. [[353 - Sales Process]]
- 3.5 pillars: list growth, flows, campaigns and "half" a pillar for deliverability. Ignore everything else below $1M/month. Aim for a roughly 50/50 flow/campaign revenue split. [[355 - The 3.5 Pillars of Email Marketing]]
- Growth rate beats list size. Pop-ups: 4-12 second delay, 75%+ of the screen, under 10 words, percent-off below $100 AOV and dollar-off above, a text "close form" link instead of an X. [[361 - How to Create an Effective Pop-Up Form]]
- Welcome flow: 8 emails over 7-14 days, one job each, filtered on 0 orders. [[363 - Welcome Flow]]
- Site abandon is one email after 2-4 hours. Browse abandon is 5 emails. Winback is 3 emails, 7 days apart. [[365 - Site Abandon Flow]] [[367 - Browse Abandon Flow]] [[369 - Winback Flow]]
- Campaigns go out 3-4x/week, one idea per email, about 5:1 education to promotion. "Education plus positioning equals sales without discounts." [[371 - Campaign Strategy]] [[376 - 29 Non-Discount Campaign Frameworks]]
- Subject lines are 2-5 words in Title Case. Judge every test on revenue and placed-order rate, not opens. [[373 - Subject Lines & Preview Texts]]
- Design: a large centered button above the fold, layouts copied from Milled or Really Good Emails, and 2x JPEG slices. [[380 - Email Design Core Principal #1 - Ease of Click]] [[385 - How to Upload Email Designs to Klaviyo]]
- Add 400-500 words of invisible footer text to image-only emails. [[389 - Deliverability Footer Trick]]
- Set up SPF/DKIM/DMARC plus a dedicated sending domain. To recover deliverability, send 3x/week to a 14-day engaged segment and widen once opens hold at 50%+. [[388 - 6 Week Deliverability Protocol]]
- Volume before segmentation. Core segments: engaged, VIP (5+ orders), suppression, and a resend to non-openers. [[394 - Key Segments]]

**Key frameworks and templates:**
- Two-prompt ChatGPT copy framework: [[375 - ChatGPT Copywriting Framework]]
- 29 non-discount frameworks: [[376 - 29 Non-Discount Campaign Frameworks]]
- SCE copy principles: [[377 - Copywriting Core Principal #1 - Skimmability]]
- Campaign calendar method (anchor dates first): [[372 - Campaign Calendars]]
- n8n: 7-flow writer [[397 - WORKFLOW Email Flow Writer]]; 5-campaign generator [[398 - WORKFLOW Email Campaign Generator]]; calendar [[399 - WORKFLOW AI Content Calendar Generator]]; product photoshoot [[400 - WORKFLOW AI Product Photoshoot Generator]]

**Numbers he quotes:**
- Starter retainers are $2,000-$5,000 for 10-20 emails. Email+SMS brings 40-60% of revenue at top brands. [[350 - What is E-Commerce Email Marketing]]
- A 60-day rebuild sells for $5,000-$7,000. [[353 - Sales Process]]
- Targets: opens >45%, clicks >1%, bounces <1%, unsubscribes <0.5%. [[357 - Deliverability Metrics]]
- Forms should convert 6-12%. [[359 - Klaviyo Walkthrough]]
- A centered button lifted revenue from $15K to $19.9K. [[380 - Email Design Core Principal #1 - Ease of Click]]
- In a cart-email test, about 100 words beat about 1,000. [[391 - Flow AB Tests]]
- Opens went from 20-30% to about 60% in 60 days. [[388 - 6 Week Deliverability Protocol]]
- The win-back trigger is 60+ days in [[362 - Intro to Flows]] but 90-120 in [[369 - Winback Flow]]. Lessons 364/366/368/370 have no narration.

**Read first:**
- [[355 - The 3.5 Pillars of Email Marketing]]: the priority model.
- [[351 - Email Marketing Agency Operations & Fulfillment]]: offers and scaling.
- [[353 - Sales Process]]: the two-call close.
- [[388 - 6 Week Deliverability Protocol]]: fixing failing accounts.

## 12 - Onboarding, Operations & Systems (26 lessons)
**What this module is for:** This module covers the agency's back office. Most of it is taught by Andre Haykal Jr (ListKit / Client Ascension) for students who now sign clients faster than they can fulfil them. Topics: contracts, onboarding, retention, hiring, CSMs, finance and a CEO dashboard.

**Core teaching:**
- Never pause sales to catch up on fulfilment. At 10-20% monthly churn, 50 clients means re-signing 5 a month just to stay flat. [[403 - Client Fulfillment, Operations, & Systems with Andre Haykal Jr]]
- Buyer's remorse peaks in the first 24 hours. Send the onboarding email on signing day: no work until the invoice clears, plus four tasks (form, call, Slack, Trello). [[406 - Onboarding Process For New Clients]]
- The onboarding call (~30 minutes, camera on) comes last, after contract, payment, workspace and form. Expectations get their own separate 5-15 minute alignment call. [[409 - How To Structure New Client Onboarding Calls]] [[422 - How To Retain Clients FOREVER]]
- Plan the journey around 3-5 controllable "activation points" and make net revenue retention (NRR) the north star, not raw churn. [[404 - How To Deliver World-Class Service & Hire CSMs to Scale by Andre Haykal Jr]]
- Weekly rhythm: an open check-in early in the week, then a Friday KPI report (counts → conversion → dollars). Ask for wins weekly. Never explain underperformance in writing. Set a 24-hour SLA that is slower than your real turnaround. [[410 - How To Effectively Communicate With Clients]]
- Slack: a separate client workspace, an announcements channel only admins can post in, and one private channel per client. [[407 - How To Set Up Slack Channels For Client Fulfillment]]
- Hire with a scorecard (mission, KPIs, competencies, position, comp) instead of a job description, and run it as a funnel tracked on a Trello hiring CRM. [[413 - Creating Your 1st Hiring Scorecard]] [[414 - How To Systemize Your Hiring Processes]]
- Hire project roles from a paid-sized test project with no interview, and pay per deliverable. [[415 - How To Hire a Designer & Other Project-Based Roles]]
- Put every role on performance pay. Score attitude, competency and experience 1-10, and never hire below 6 on any of them. [[412 - Hiring Masterclass by Andre Haykal Jr]]
- Keep the CSM role separate from delivery and pay base plus a percentage of revenue under management. Train a new CSM in 23 days: study, then mocks, then supervised calls. [[418 - The 23-Day Customer Success Manager (CSM) Onboarding Framework]]
- 72-hour task audit: sort tasks into energizing or draining, automate the repeatable ones and delegate the teachable ones, cheapest $/hour first. Never delegate billing. [[423 - How to Optimize Operations Using AI (72-Hour Task Audit)]]
- Finance: favour variable costs, set aside ~25% for tax, and move to an S-corp above ~$75k profit. Put at least 10% of after-tax profit into an S&P 500 fund and never sell. [[402 - Basic Finance Accounting, Tax, Investing]]

**Key frameworks and templates:**
- 24 Activation Framework - [[403 - Client Fulfillment, Operations, & Systems with Andre Haykal Jr]]
- Five-phase retention framework - [[422 - How To Retain Clients FOREVER]]
- Retainer and performance-guarantee contracts - [[405 - Client Contracts]]
- Three-section onboarding form - [[408 - Create Your New Client Onboarding Form]]
- End-of-day form - [[412 - Hiring Masterclass by Andre Haykal Jr]]
- A-player hiring funnel - [[416 - Perfect Example Of An A-Player Hiring Funnel]]
- CSM interview bank and scoring bands - [[417 - How to Hire a Customer Success Manager (CSM)]]
- CSM health-score sheet and weekly rhythm - [[419 - How to Manage a Customer Success Manager (CSM)]]
- Contractor agreement - [[420 - Example Contracts For Hiring Independent Contractors]]
- AI capacity bots and 72-hour team audit - [[421 - How To Use AI To Increase Your Capacity For Client Fulfillment]]
- Case-study interview spine - [[424 - What To Do When Your Clients Are Getting Results]]
- CEO Dashboard (metric, target, status, owner, source) - [[425 - How to Step Into The Role of a CEO Who Actually Runs Shit]] [[426 - CEO Dashboard]]

**Numbers he quotes:**
- Fulfilment cost: 20-25% of client revenue. [[404 - How To Deliver World-Class Service & Hire CSMs to Scale by Andre Haykal Jr]]
- CSM client load: high-touch 20-35, mid-touch 50-70, low-touch up to 100. Back-end pay of at least 5%. [[417 - How to Hire a Customer Success Manager (CSM)]]
- CSM targets: ~75% retention, ~80% NRR, NPS +70. [[419 - How to Manage a Customer Success Manager (CSM)]]
- Cold-email benchmarks: 50% open, 10% reply, 20% close. [[410 - How To Effectively Communicate With Clients]]
- Dashboard targets: $400k monthly income, 60% margin, churn under 10%. [[426 - CEO Dashboard]]

**Read first:**
- [[403 - Client Fulfillment, Operations, & Systems with Andre Haykal Jr]] - the whole system in one talk.
- [[404 - How To Deliver World-Class Service & Hire CSMs to Scale by Andre Haykal Jr]] - NRR and CSM pay.
- [[410 - How To Effectively Communicate With Clients]] - retention cadence and scripts.
- [[412 - Hiring Masterclass by Andre Haykal Jr]] - the hiring funnel.
- [[426 - CEO Dashboard]] - running the company from one sheet.

## 13 - AI Development & Workflows (41 lessons)
**What this module is for:** The AI build track, taught mostly by Lucas Synnott (head of AI at Client Ascension). It covers Claude Code as a no-code builder, n8n automations and RAG agents, Poppy AI boards for content, and Hermes, a self-hosted always-on agent.

**Core teaching:**
- Don't automate a process you haven't run by hand. Ask first: "Does this speed up getting clients or delivering on what I sold?" Automate one bottleneck at a time. [[429 - START HERE How To Use AI Agents To Capitalize On Sales Velocity]]
- Use a Claude subscription rather than the API ($200 Max ≈ $5,000 of tokens). Run Claude Code in VS Code with both permission-bypass toggles on. [[430 - [DO NOT SKIP] VSCode Setup - OpenCode Claude Access Removed]] [[431 - 1 - Intro + Claude Code Setup]]
- Work inside the starter workspace: CLAUDE.md holds the rules and hooks enforce them. Keep keys in a git-ignored `.env`, and archive old work rather than deleting it. [[432 - 2 - Claude Code Workspace Setup]]
- Turn a working prompt into a slash-command skill, then chain refined per-stage skills into one workflow skill. [[433 - 3 - Connecting API Keys + Ad Creation Workflow]] [[436 - 6 - Skills Workflows]]
- MCPs can burn 60-80k of a 200k context window. Keep only desktop-app MCPs and turn the rest into CLI tools. [[435 - 5 - MCP Servers, CLI Tools, & Email Marketing Design]]
- Use Meta's official Marketing API and publish ads paused. Third-party Facebook Ads MCPs get accounts banned. [[434 - 4 - Claude Code & Meta Ads]]
- Put human approval before public or high-stakes actions. For Hermes, connect accounts through Composio and secure it with Tailscale. [[427 - Hermes Agent Masterclass]] [[445 - Triggers, Agents, HTTP Request, Authorization (LIVE Walkthrough)]]
- Ask which relationship between two parts broke. Map the client journey and fix the weakest link. [[438 - Systems Thinking 101]]
- Choose n8n over Zapier/Make. Self-host on Railway, or build it yourself and have clients import into their own n8n Cloud. [[441 - N8N Hosting Cloud vs Self Host Setup Guide]] [[449 - 1 - Intro to N8N]]
- n8n habits: save by hand, activate trigger workflows, use OpenRouter with small models for small tasks, add an output parser, and put an Aggregate node after Merge. [[447 - First Win Working Automation in 10 Minutes]] [[458 - 10 - Data Processing & Google Sheet Setup]]
- Route failures to one shared Error Workflow that alerts Slack, and force a failure to test it. [[446 - Error Handling & Alerting]] [[459 - 11 - Error Handling & Automation]]
- RAG: Supabase plus `text-embedding-3-small`, and tell the agent it has a vector store. [[460 - 12 - Vector Stores For Agent Personalization & Data Retrieval]]
- Poppy boards use four groups: skill, about-you, brand voice, output rules. [[465 - The Four-Group System For Content Creation]]

**Key frameworks and templates:**
- Five Claude Code fulfilment prompts - [[429 - START HERE How To Use AI Agents To Capitalize On Sales Velocity]]
- Dream 100 Machine - [[428 - BONUS AI Dream 100 Machine]]
- Cheap-model fallbacks (Kimi, Minimax, GLM) - [[437 - 7 - Cheap Alternative AI Models]]
- n8n agent prompt: role + tool rules + date injection - [[439 - What is N8N]]
- Node categories and trigger reference - [[440 - Core Workflow Building Blocks]] [[452 - 4 - Trigger Types & Setup]]
- Google OAuth and GoHighLevel credential setup - [[442 - N8N Self Hosted Google oAuth Setup]] [[443 - N8N GoHighLevel Setup]]
- Importing and swapping nodes - [[444 - How to Import & Modify Workflows]] [[448 - Where to Find More N8N Templates]]
- n8n basics series - [[450 - 2 - N8N Interface]] [[451 - 3 - Basic Data & Logic]] [[453 - 5 - Basic Flow Connections & Gmail Setup]] [[454 - 6 - Form Creation & Basic AI Agent Setup]]
- Curl import for HTTP requests - [[455 - 7 - API Masterclass]]
- Webhooks and booking-to-CRM pipeline - [[456 - 8 - Webhooks & Flow Control]] [[457 - 9 - Booking Automation Example]]
- Live RAG debugging - [[461 - 13 - LIVE RAG Agent Build Walkthrough]]
- Poppy boards and templates - [[462 - Poppy.ai Overview]] [[463 - POPPY TEAM VIDEO Basics of Poppy AI]] [[464 - Easy Sales Call Analysis & Improvements]] [[466 - Supercharged Dream 100 Prospect Analysis]] [[467 - Writing YouTube Scripts With Poppy AI]]

**Numbers he quotes:**
- Kimi: $39/month vs Claude Max $100-$200. [[437 - 7 - Cheap Alternative AI Models]]
- n8n on Railway costs ~$26/month. Cloud Starter allows 2,500 executions. [[441 - N8N Hosting Cloud vs Self Host Setup Guide]]
- A Paper email flow is ~89% ready in ~10 minutes. [[435 - 5 - MCP Servers, CLI Tools, & Email Marketing Design]]

**Read first:**
- [[429 - START HERE How To Use AI Agents To Capitalize On Sales Velocity]] - the filter for what to automate.
- [[436 - 6 - Skills Workflows]] - chaining skills.
- [[435 - 5 - MCP Servers, CLI Tools, & Email Marketing Design]] - controlling context cost.
- [[447 - First Win Working Automation in 10 Minutes]] - the first n8n build.
- [[465 - The Four-Group System For Content Creation]] - the Poppy structure.

## 14 - Guest Coaching Calls (3 lessons)
**What this module is for:** Three recorded guest calls from operators. One shows how to grow an existing ecom client's lifetime value without new outreach, and two show agents and Claude-built systems automating Dream 100 deliverables and content production. The common rule is to prove the manual version first, then automate it or reprice it.

**Core teaching:**
- Andrej Tumachowitsch's "uncapped client": your revenue ceiling is pricing you set yourself. Move 1: replace a flat retainer with tiered ad-spend percentages, a performance bonus on a base that covers delivery cost, or a scope-based fee. Never go pure performance. [[468 - How To Turn $3k Ecom Clients Into $100k+ Relationships Guest Coaching Call with Andrej Tumachowitsch]]
- Move 2: climb from vendor to consultant to advisor. Report business numbers (revenue, new customers, margin), not channel metrics. Bring one unprompted, numbers-backed recommendation to every check-in, and sometimes advise against work that would pay you. [[468 - How To Turn $3k Ecom Clients Into $100k+ Relationships Guest Coaching Call with Andrej Tumachowitsch]]
- Move 3: expand into the next adjacent area you have earned, in-house, white-label or by referral. Price only the new scope, pitch it right after a win, and lead with the client's wins. [[468 - How To Turn $3k Ecom Clients Into $100k+ Relationships Guest Coaching Call with Andrej Tumachowitsch]]
- Jake Mamrak's Dream 100 Machine: earn the right to automate first. Send the deliverable by hand, get a coach to approve it and get positive replies. Then rebuild it in Claude Code as a template that fills from prospect data, plus a one-time HTML version of the Gamma doc. [[469 - The D100 Machine with Jake Mamrak]]
- Mamrak's pipeline: a Kanban intake form per prospect auto-fills the deliverable, which is pushed via GitHub to Vercel (one project, one path per client, custom domain). An open triggers a database log and a Slack ping, followed by a manual Loom. [[469 - The D100 Machine with Jake Mamrak]]
- Ryne Bandolik's content studio: provision an always-on server, then "reverse prompt" (state the goal and let the AI interview you), sort features into must/nice/later, and ship the core idea-to-video loop first. Use the strongest model for architecture and cheaper models later, and run a daily cost agent that suggests swaps. [[470 - Content Automation Mastery with Ryne Bandolik of MakeItRyne.ai]]

**Key frameworks and templates:**
- Uncapped client, three moves plus the loop (prove, earn trust, expand, reprice). [[468 - How To Turn $3k Ecom Clients Into $100k+ Relationships Guest Coaching Call with Andrej Tumachowitsch]]
- Four-part recommendation message: the number you noticed ("I noticed your number is doing this"), dollar sizing, 2-3 steps, and an optional offer to take it on. [[468 - How To Turn $3k Ecom Clients Into $100k+ Relationships Guest Coaching Call with Andrej Tumachowitsch]]
- Three-piece Dream 100 automation pattern: deliverable template, HTML document template, and intake/tracking front-end. [[469 - The D100 Machine with Jake Mamrak]]
- Content studio stack: Claude/Fable, OpenRouter, Higgsfield, Runway, Whisper, ManyChat, Plausible. [[470 - Content Automation Mastery with Ryne Bandolik of MakeItRyne.ai]]

**Numbers he quotes:**
- A flat $3k/mo for 16 months totals $48k; an ad-spend-percentage structure crosses $100k+ over the same period. Typical tiers run 10%, then 7%, then 5% as spend scales. Holo Growth's 12-month LTV is $46k vs. an estimated ~$25k industry average. Start at a $500-$1,000/mo base if you have no case studies. A "growth advisor" fee should be at least $10k/mo. [[468 - How To Turn $3k Ecom Clients Into $100k+ Relationships Guest Coaching Call with Andrej Tumachowitsch]]
- Dream 100 output rose 5-10x. Limits: 25 LinkedIn requests a day, 5-10 deliverables a day (~20 possible), ~5 minutes of Loom per prospect, and 1-2 hours a day to run the pipeline. The build took under 10 hours. Vercel costs ~$20/mo plus usage. [[469 - The D100 Machine with Jake Mamrak]]
- The studio took 2-3 weeks to build, handles ~90% of shooting and editing, and gets a week of content batched in 1-2 hours. [[470 - Content Automation Mastery with Ryne Bandolik of MakeItRyne.ai]]

**Read first:**
- [[468 - How To Turn $3k Ecom Clients Into $100k+ Relationships Guest Coaching Call with Andrej Tumachowitsch]]: the most transferable material, on pricing and retention.
- [[469 - The D100 Machine with Jake Mamrak]]: a concrete way to scale Dream 100 once it is validated.
- [[470 - Content Automation Mastery with Ryne Bandolik of MakeItRyne.ai]]: the build process for an AI content system.
