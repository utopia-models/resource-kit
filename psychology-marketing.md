# Psychology and marketing for our funnel

Tyler (12-02): "research and add to the resource kit, on psychology and marketing specifically for our use cases ... use proper terminology."
This file sets the shared terms for every job that writes a booking page, a one-shot, a reply or a reminder. Kit entries are in `map.yaml`, domain `psychology_marketing`. The Fazio course (`copy-fazio`, `sources/fazio/`) is still the source for wording; this file says *why* a pattern works and where the honest line is.

Evidence grades used below: **RCT/meta** (randomized trial or meta-analysis), **study** (peer-reviewed, not randomized or a single lab study), **practitioner** (a named framework or book, no controlled data), **vendor** (a company's own numbers about its own product; treat as a claim).

---

## Part 1. Glossary

### A. Decision and persuasion psychology

**Reciprocity** (Cialdini principle 1)
- Definition: people feel obliged to return a favor, even an unrequested one.
- Source: Regan (1971), J. Exp. Soc. Psych., a free Coke raised raffle-ticket purchases, https://doi.org/10.1016/0022-1031(71)90025-4 (study); Cialdini, *Influence, New and Expanded* (2021), https://www.influenceatwork.com/7-principles-of-persuasion/ (practitioner).
- How we use it: the founder one-shot and the Upwork one-shot give real work first (a resume tailored to their role, a VSL on their product). Give it before you ask for anything.
- Don't: attach a price or a condition to the "gift", or remind them they owe us. A gift with conditions is a pitch.

**Commitment and consistency** (Cialdini 2)
- Definition: after a small, voluntary and public commitment, people act in ways that fit it.
- Source: Cialdini (2021), above (practitioner); Cialdini, Cacioppo, Bassett and Miller (1978), the low-ball study, https://doi.org/10.1037/0022-3514.36.5.463 (study).
- How we use it: the $10 deposit and a one-line "what do you want out of this call?" field at booking. Both are small, active commitments.
- Don't: low-ball, meaning showing one price and then raising it after they agree. Cialdini 1978 shows that low-balling works, so it is a known trap; we never use it.

**Foot-in-the-door (FITD)**
- Definition: agreeing to a small request makes people more likely to agree to a larger one later.
- Source: Freedman and Fraser (1966), JPSP, https://doi.org/10.1037/h0023552 (study).
- How we use it: the steps go reply → 15-min call ($10 deposit) → paid scope. Every step asks for a little more than the last.
- Don't: skip a step. A cold lead asked to sign a 4-hour block is a door-in-the-face by accident.

**Social proof** (Cialdini 3)
- Definition: when people are unsure, they copy what similar others do.
- Source: Goldstein, Cialdini and Griskevicius (2008), hotel-towel field experiment, J. Consumer Research, https://doi.org/10.1086/586910 (study; the norm worked best when it was "guests in this room").
- How we use it: use the closest match we can truthfully show, for example "founders at seed stage" or "other Upwork clients in AI automation". Real clients only, with their permission.
- Don't: invent testimonials or reviews, or present friends-and-family as clients. The FTC's 2024 rule on fake reviews and testimonials (16 CFR 465) makes this a civil-penalty offense: https://www.ecfr.gov/current/title-16/chapter-I/subchapter-D/part-465

**Authority** (Cialdini 4)
- Definition: people defer to credible experts, and visible signs of expertise transfer that credibility.
- Source: Cialdini (2021) (practitioner).
- How we use it: shown, not claimed. The one-shot is the proof: a working demo, an architecture diagram, "coding since 15". The Pharaoh team page shows each person's real role.
- Don't: use titles, logos or "as seen in" that we cannot document.

**Liking** (Cialdini 5)
- Definition: we say yes to people we like. Similarity, compliments and cooperation all raise liking.
- Source: Burger et al. (2004), incidental similarity, PSPB, https://doi.org/10.1177/0146167203262085 (study).
- How we use it: in roost replies and founder one-shots, name the real thing you share (the same school, the same stack, the same city). The Tyler Youk brand is personal on purpose.
- Don't: make up a shared trait, or flatter in a generic way.

**Scarcity** (Cialdini 6)
- Definition: people value an item more when it is scarce, and most of all when it is scarce *because others want it*.
- Source: Worchel, Lee and Adewole (1975), cookie-jar study, JPSP, https://doi.org/10.1037/0022-3514.32.5.906 (study; cookies that became scarce through demand were rated highest).
- How we use it: only *real* limits. Tyler has a set number of call hours a week; the calendar shows the real open slots.
- Don't: use countdown timers, "2 spots left", or blocking out empty slots to look busy. See Part 3.

**Unity** (Cialdini 7, added 2016/2021)
- Definition: shared identity ("one of us": family, place, tribe) persuades more than liking does.
- Source: Cialdini, *Pre-Suasion* (2016) and *Influence* (2021), https://www.influenceatwork.com/7-principles-of-persuasion/ (practitioner).
- How we use it: roosts (friends and family) run on unity. Use "we" framing, and lead the work for them. In the Egypt and Cairo network, the shared place is the unity.
- Don't: use the relationship as leverage to collect money. Roost terms are stated plainly, just as for any client.

**Loss aversion / prospect theory**
- Definition: a loss is felt about twice as strongly as a gain of the same size, and outcomes are judged against a reference point.
- Source: Kahneman and Tversky (1979), Econometrica, https://doi.org/10.2307/1914185 (study).
- How we use it: in PAS copy, say what the delay costs them ("each week without X is Y lost leads"), using numbers taken from their own business.
- Don't: invent fear or threats. Base the cost on their numbers or leave it out.

**Endowment effect**
- Definition: people value something more once they feel they own it.
- Source: Kahneman, Knetsch and Thaler (1990), J. Political Economy, https://doi.org/10.1086/261737 (study).
- How we use it: send the one-shot already built and named for them ("your onboarding bot"). A working thing they can click feels like theirs.
- Don't: build it on their brand without labeling it as a demo, or hold it hostage.

**IKEA effect**
- Definition: people value things more when they helped build them.
- Source: Norton, Mochon and Ariely (2012), J. Consumer Psych., https://www.hbs.edu/faculty/Pages/item.aspx?num=41121 (study).
- How we use it: on a call, let the client pick or change one thing in the demo (copy, a field, a colour). In roosts, "we lead and they give access", so their part is real input.
- Don't: hand them labor we should do. The effect needs the task to be *completed* successfully; a failed DIY step lowers the value.

**Labor illusion** (operational transparency)
- Definition: people value a service more when they can see the work that went into it.
- Source: Buell and Norton (2011), Management Science, https://www.hbs.edu/ris/Publication%20Files/11-091.pdf (study).
- How we use it: the VSL shows the work being done (the screen, the diagram, the run), not only the finished result.
- Don't: fake effort, for example claiming hours we did not spend.

**Sunk-cost effect**
- Definition: once people have paid, they are more likely to follow through, even when they shouldn't be.
- Source: Arkes and Blumer (1985), OBHDP, the theater season-ticket field study, https://doi.org/10.1016/0749-5978(85)90049-4 (study; people who paid full price attended more often).
- How we use it: the $10 deposit. A small payment made up front makes it more likely they turn up (evidence in Part 2).
- Don't: use sunk cost to keep a bad-fit client paying. If the fit is wrong, refund and part ways.

**Mental accounting / price framing**
- Definition: people sort money into mental "accounts", so the same dollars feel different depending on the label.
- Source: Thaler (1985), Marketing Science, https://doi.org/10.1287/mksc.4.3.199 (study); Gourville (1998), "pennies-a-day" temporal framing, J. Consumer Research, https://doi.org/10.1086/209517 (study).
- How we use it: "a $10 deposit, credited to the work" moves the money from a *fee* account to a *progress* account. Show it as a line on the invoice: "Deposit credited, -$10".
- Don't: fail to credit it, or bury the conditions. If the deposit can be lost on a no-show, say so in one plain line at booking.

**Endowed progress effect**
- Definition: people finish more often when they are told they have already started, for example a loyalty card with 2 of 10 stamps already given.
- Source: Nunes and Drèze (2006), J. Consumer Research, https://doi.org/10.1086/500480 (study).
- How we use it: "your $10 is already on the project" and "step 1 of 3 done (the demo)". The deposit and the one-shot both count as progress already made.
- Don't: show progress that has not happened.

**Anchoring**
- Definition: the first number someone sees pulls their later estimates toward it.
- Source: Tversky and Kahneman (1974), Science, https://doi.org/10.1126/science.185.4157.1124 (study).
- How we use it: price a scope by showing the full build value first, then the offer ("a $1k build plus $100/mo", against what an agency charges; see `copy-agencies`).
- Don't: show a made-up "was $X" price. A struck-through reference price has to be one someone really paid.

**Choice overload** (too much choice)
- Definition: too many options can lower the chance of choosing at all and lower satisfaction.
- Source: Iyengar and Lepper (2000), JPSP, 6 vs 24 jams, https://doi.org/10.1037/0022-3514.79.6.995 (study). Meta-analyses show the effect is *conditional*: Scheibehenne, Greifeneder and Todd (2010), mean effect close to zero, https://doi.org/10.1086/651235; Chernev, Böckenholt and Goodman (2015), it grows when choices are complex, preferences are unclear and the choice is hard, https://doi.org/10.1016/j.jcps.2014.08.002 (meta).
- How we use it: a cold lead has unclear preferences, which is exactly when overload bites. Show **3 durations** on a direct link (15 min / 1 h / 2 h), with longer blocks (up to 4 h) only on scoped or client links. Show the next 3 to 5 open slots, then "more times".
- Don't: show every 15-minute increment from 15 min to 4 h.

**Compromise effect / decoy**
- Definition: people tend to pick the middle option, and adding an option that is clearly worse (a decoy) shifts their choice toward the option it is placed next to.
- Source: Simonson (1989), J. Consumer Research, https://doi.org/10.1086/209205; Huber, Payne and Puto (1982), https://doi.org/10.1086/208899 (studies).
- How we use it: put the duration we want most booked (1 h) in the middle and mark it as the default.
- Don't: add fake tiers that nobody can buy.

**Halo effect**
- Definition: one good trait colors how people judge everything else about a person or brand.
- Source: Nisbett and Wilson (1977), JPSP, https://doi.org/10.1037/0022-3514.35.4.250 (study).
- How we use it: the team page and a polished booking page in the live.utopiamodels.ai style make the whole brand look capable. The public-lane rules (screenshot check) protect this.
- Don't: let the page look better than the work. A halo the work cannot live up to becomes a broken promise.

**"Greyed-out unavailable" pattern** (demand signal)
- Definition: showing real team members as unavailable reads as demand (Worchel's "scarce because of demand") and as a bigger team (halo).
- Source: no direct study of this UI pattern exists (we searched). It is the combination of scarcity (Worchel 1975) and social proof (Goldstein 2008). The legal line is the FTC deception standard, the "net impression" a reasonable consumer takes away (15 U.S.C. 45, https://www.law.cornell.edu/uscode/text/15/45).
- How we use it: real people who consented, each with a true label such as "Not taking calls this month", and each with their real role.
- Don't: label them "Fully booked" unless they really are booked, or imply they will work on the client's project if they won't. "Unavailable" is true; "booked solid" is a demand claim that has to be true. Part 3 covers this.

**Peak-end rule**
- Definition: people remember an experience mostly by its most intense moment and by its end, not by its length.
- Source: Redelmeier and Kahneman (1996), Pain, colonoscopy patients, https://doi.org/10.1016/0304-3959(96)02994-6 (study); Chase and Dasu (2001), HBR, applying it to service design, https://hbr.org/2001/06/want-to-perfect-your-companys-service-use-behavioral-science (practitioner).
- How we use it: plan the peak (the live demo built on *their* problem) and the end (a clear next step plus one small extra, such as a written summary or a fix delivered before the call ends). Finish on time or a little early.
- Don't: end a call on price haggling or on admin.

**Implementation intentions**
- Definition: a concrete "when, where, how" plan raises follow-through.
- Source: Gollwitzer (1999), American Psychologist, https://doi.org/10.1037/0003-066X.54.7.493 (study); Milkman et al. (2011), PNAS, writing down a date and time raised flu-shot uptake, https://doi.org/10.1073/pnas.1103170108 (RCT).
- How we use it: the confirmation asks them to add the call to their calendar and reply with one thing they want covered. That is a plan plus a commitment.
- Don't: send confirmations with no action in them.

### B. Funnel and marketing frameworks

**AIDA** (Attention, Interest, Desire, Action)
- Definition: the oldest sales-path model: get attention, build interest, create desire, ask for action.
- Source: attributed to E. St. Elmo Lewis (1898); E.K. Strong, *The Psychology of Selling* (1925). Summary: https://en.wikipedia.org/wiki/AIDA_(marketing) (practitioner).
- How we use it: the shape of a VSL and a booking page: hook on their problem (A), the demo (I), the outcome for them (D), one booking link (A).
- Don't: put more than one call to action on a page.

**PAS** (Problem, Agitate, Solve)
- Definition: a copy formula: name the problem, make its cost felt, then present the solution.
- Source: direct-response copywriting tradition, https://www.copyblogger.com/problem-agitate-solve/ (practitioner).
- How we use it: in the opening lines of an Upwork proposal and a cold email, quote their own words from the job post or their site as the problem.
- Don't: over-agitate (loss aversion used as a threat), or guess at a pain they did not state.

**TOFU / MOFU / BOFU** (top, middle and bottom of the funnel)
- Definition: awareness content (TOFU), consideration and evaluation (MOFU), decision (BOFU).
- Source: HubSpot inbound methodology, https://www.hubspot.com/flywheel (practitioner).
- How we use it: Pharaoh and Tyler Youk content is TOFU; the one-shot and the VSL are MOFU; the booking page with the deposit and the scope or invoice are BOFU. Each link carries a UTM tag for its stage.
- Don't: put a BOFU ask (deposit, invoice) on a TOFU post.

**BANT** (Budget, Authority, Need, Timing)
- Definition: IBM's lead-qualification checklist.
- Source: https://blog.hubspot.com/sales/bant (practitioner).
- How we use it: the reply classifier (Reply-to-paid stage 1) tags each positive reply B/A/N/T as known or unknown. A 15-min call fills in the unknowns.
- Don't: turn away a reply for missing budget. Tyler's rule is that any reply that isn't "never contact me" is positive.

**CHAMP** (Challenges, Authority, Money, Prioritization)
- Definition: BANT reordered so that the problem comes first.
- Source: InsightSquared / sales practitioner literature; overview in https://blog.hubspot.com/sales/bant (practitioner).
- How we use it: the order of the founder one-shot and the discovery call: challenge first, money last.
- Don't: open with price.

**MEDDIC** (Metrics, Economic buyer, Decision criteria, Decision process, Identify pain, Champion)
- Definition: an enterprise deal-qualification framework (from PTC, 1990s).
- Source: https://meddic.academy/ (practitioner).
- How we use it: only for the "one big remote contract" and larger company-list deals. Name the champion and the economic buyer in the job brief.
- Don't: run it on $1k one-shots; it is too heavy.

**Speed-to-lead**
- Definition: how fast you respond to an inbound lead decides whether you qualify it.
- Source: Oldroyd, McElheran and Elkington (2011), "The Short Life of Online Sales Leads", HBR, https://hbr.org/2011/03/the-short-life-of-online-sales-leads, record at https://scholarsarchive.byu.edu/facpub/9711. Firms that contacted a lead within 1 hour were **~7x** more likely to qualify it than firms that waited even one hour more, and **60x+** more likely than after 24 h. Of 2,241 US firms, 23% never responded. The often-quoted "5-minute, 21x" figure comes from the earlier InsideSales / Lead Response Management study (Oldroyd, 2007), which was vendor-presented and not peer-reviewed; it is often wrongly credited to MIT (study + vendor).
- How we use it: the resume-in-5-minutes target for founder one-shots, and the Reply-to-paid catch every 30 minutes, which should go faster where a seat has room. Aim for 5 minutes; under 60 minutes is the line the research supports.
- Don't: send a fast but generic reply. Speed matters, but only if the reply is still relevant to them.

**Dream 100**
- Definition: choose the 100 best-fit buyers (or the people who reach them) and work on them over and over, with value.
- Source: Chet Holmes, *The Ultimate Sales Machine* (2007), https://www.penguinrandomhouse.com/books/295929/the-ultimate-sales-machine-by-chet-holmes/ ; Fazio module 04 (kit `copy-fazio`) (practitioner).
- How we use it: the cold company lists and Max's 1,000 get split into a Dream 100 that receives full one-shots, with the rest getting lighter touches.
- Don't: spread one-shot effort evenly over 1,000.

**Value ladder**
- Definition: a series of offers rising in price and value; each step qualifies the buyer for the next.
- Source: Russell Brunson, *DotCom Secrets* (2015), https://www.dotcomsecrets.com/ (practitioner).
- How we use it: free one-shot → $10-deposit call → $1k build → $100/mo retainer (client autopilot) → the big contract.
- Don't: skip rungs with a cold lead.

**Hormozi value equation / Grand Slam Offer**
- Definition: Value = (Dream outcome × Perceived likelihood of achievement) / (Time delay × Effort and sacrifice). A Grand Slam Offer stacks bonuses, guarantees, scarcity and urgency until saying no feels foolish.
- Source: Alex Hormozi, *$100M Offers* (2021), https://www.acquisition.com/training/offers (practitioner); see also kit `copy-hormozi-others`.
- How we use it: the one-shot raises *perceived likelihood* because the thing already works. Resume-in-5 and a demo on the call cut *time delay*. "We lead, you give access" cuts *effort*. Name each of the four in every offer.
- Don't: add Hormozi's scarcity and urgency bonuses unless they are true (Part 3).

**Show-up rate / no-show reduction sequence**
- Definition: the share of booked calls that happen, and the reminder sequence that raises it.
- Source: Guy et al. (2012), meta-analysis, SMS reminders raised clinic attendance, pooled RCT effect **OR 1.48 (95% CI 1.23-1.72)**, https://pubmed.ncbi.nlm.nih.gov/22091980/ (meta); Cochrane, RR 1.14 for text vs no reminder, https://www.cochrane.org/CD007458 (meta); Calendly (vendor) automated reminders cut no-shows **28%** on average, https://calendly.com/blog/reduce-no-show-rates-sales ; Reply.io (vendor), 2,900 demos: **13.3%** no-shows on average, **6.9%** same-day, **23%** when booked 8+ days out, https://reply.io/fight-demo-no-shows/
- How we use it: confirm right away (with a calendar file and a one-question reply) → reminder 24 h before (email) → 1 h before (SMS or WhatsApp, on the channel they used) → a "starting now" link at the start. Offer the soonest slots first.
- Don't: book cold leads more than about 7 days out, or send more than 3 reminders.

**UTM attribution**
- Definition: utm_source / medium / campaign / content / term tags on a link, recorded by analytics.
- Source: Google Analytics help, https://support.google.com/analytics/answer/10917952 (practitioner).
- How we use it: every booking link carries tags: `utm_source` = email-signature | upwork-oneshot | founder-oneshot | campaign-<list> | roost; `utm_medium` = email | sms | whatsapp | linkedin; `utm_campaign` = the list or campaign id; `utm_content` = the VSL variant. Upwork stays on Upwork, so no booking link goes there.
- Don't: tag links in a way that leaks private names into the URL.

**Multi-touch attribution**
- Definition: credit for a conversion is spread over every touch (first, last, linear, time-decay, data-driven).
- Source: Google Ads attribution models, https://support.google.com/google-ads/answer/6259715 (practitioner).
- How we use it: record the first touch (UTM at first booking) and the last touch (the reply channel) on the deal, and look at both when deciding where to put effort. With our volume, a rule-based model (first + last) is enough.
- Don't: credit only the last touch. The VSL that warmed the lead would show as zero.

**Booked-call conversion benchmarks**
- Definition: typical rates of visitor → booking and booked → closed.
- Source: First Page Sage, B2B conversion rates by industry, https://firstpagesage.com/reports/b2b-conversion-rates-by-industry-fc/ (vendor; landing pages convert in the low single digits); Reply.io show-rate data above (vendor). No peer-reviewed benchmark exists.
- How we use it: start from these numbers, then replace them with our own measured rates from the board after 30 bookings.
- Don't: report a vendor benchmark as our own result.

---

## Part 2. Deposit and no-show evidence (what we actually know)

| Finding | Number | Grade | Source |
|---|---|---|---|
| Deposit for sleep studies, Singapore hospital QI project | no-shows **9.1% → 4.3%** (-51% relative); lab use 80.6% → 89.2% | study (internal QI, not peer-reviewed) | https://child.chi.sg/learn/child-collection/projects/deposit-collection-reduces-no-show-rates-for-sleep-studies/ |
| Paying up front raises use (sunk cost) | full-price season tickets → more plays attended | study | Arkes and Blumer 1985, https://doi.org/10.1016/0749-5978(85)90049-4 |
| SMS reminders | attendance OR **1.48** (RCTs pooled) | meta | https://pubmed.ncbi.nlm.nih.gov/22091980/ |
| Calendly reminders | no-shows **-28%** | vendor | https://calendly.com/blog/reduce-no-show-rates-sales |
| Sales-demo no-show base rate | **13.3%** avg; same-day 6.9%; 8+ days 23% | vendor (n=2,900) | https://reply.io/fight-demo-no-shows/ |
| Fees for missed appointments in medicine | widely used; critics note they hit vulnerable patients hardest | review | CMAJ 2020, https://www.cmaj.ca/content/192/6/E151 |
| Fines RCT (Danish orthopaedic clinic, 2014-17) | registered; results not found | RCT (protocol) | https://www.isrctn.com/ISRCTN61925912 |
| Vendor guidance | "a deposit of 10-25% of the price" | vendor, no data | https://cal.com/blog/reduce-no-show-appointments |

**Reading:** no peer-reviewed RCT has measured a *small* booking deposit for sales calls. The best direct number is the hospital project (about half the no-shows). The mechanisms behind it (sunk cost, commitment, mental accounting) are all well supported. **Our policy:** $10, credited to the work, refunded if *we* reschedule. Whether it is kept on a no-show is stated in one line at booking. Measure our own show rate before and after the deposit; the board is the proof, not these papers.

---

## Part 3. Ethics guardrails (the line we do not cross)

Sources: FTC Act Section 5, unfair or deceptive acts, https://www.law.cornell.edu/uscode/text/15/45 ; FTC staff report "Bringing Dark Patterns to Light" (Sept 2022), which names *false scarcity, false low-stock and high-demand claims, and fake countdown timers* as dark patterns, https://www.ftc.gov/system/files/ftc_gov/pdf/P214800%20Dark%20Patterns%20Report%209.14.2022%20-%20FINAL.pdf ; FTC Endorsement Guides, 16 CFR 255, https://www.ecfr.gov/current/title-16/chapter-I/subchapter-B/part-255 ; FTC rule on consumer reviews and testimonials (2024), 16 CFR 465, https://www.ecfr.gov/current/title-16/chapter-I/subchapter-D/part-465 ; Mathur et al. (2019), "Dark Patterns at Scale", 11K shopping sites, https://arxiv.org/abs/1907.07032 ; EU Unfair Commercial Practices Directive, Annex I no. 7 (falsely saying an offer is available only for a very limited time), https://eur-lex.europa.eu/eli/dir/2005/29/oj

**The test:** is the *net impression* a reasonable person takes away true? If a claim would be false when read literally, or misleading by what it implies, it is out.

| Legitimate (do) | Dark pattern (don't) |
|---|---|
| Show real open slots; Tyler's real weekly cap | Hiding open slots to look booked; "only 2 spots left" when untrue |
| Team members who consented, labelled "Not taking calls" with their real role | "Fully booked" when they are not; implying they will do the client's work when they won't; stock photos or made-up people |
| A deadline that is real (the end of a quoted price, the end of a cohort) | Countdown timers that reset; "today only" that repeats |
| $10 deposit with the terms in one plain line, credited to the work | A forfeit clause hidden in fine print; a deposit not credited; extra fees added at checkout |
| Real client results with permission; friends and family named as friends and family | Invented testimonials; family presented as clients; reviews we paid for or wrote ourselves |
| A one-shot labelled as an unsolicited demo | Presenting a demo as if they had commissioned it; using their brand publicly without permission |
| One easy "no" (Tyler's rule: "never contact me" ends it) | Confirmshaming ("No, I don't want more clients"); making it hard to opt out |

---

## Part 4. Our use cases mapped to principles

**Booking funnel: "Pharaoh / Utopia Models" team page**
- Halo (team + live.utopiamodels.ai style), social proof (the size of the team), the greyed-out demand signal (true labels only), authority (real roles).
- AIDA page order; one CTA; 3 durations with 1 h as the middle default (choice overload, compromise effect).
- Guardrail: each greyed-out person consented, and the label states a true status (Part 3).

**Booking funnel: "Tyler Youk" personal (job hunt)**
- Liking and unity (the personal story), authority shown through the VSL and the resume, speed-to-lead.
- Fewer options than the team page: 15 min / 30 min, because a hiring manager wants a short screen.
- No team page. The personal brand stands alone.

**$10 deposit per call block, credited to the work**
- Commitment and consistency, sunk cost, mental accounting ("credited"), endowed progress ("your $10 is already on the project"), FITD (a small first payment).
- Evidence: Part 2. Pair it with a reminder sequence (OR 1.48) for the biggest effect on show-up rate.

**Calls from 15 min to 4 h**
- FITD: a cold lead sees 15 min / 1 h / 2 h; the 4 h block appears only on scoped or client links (value ladder).
- Peak-end: plan the demo as the peak and the summary plus next step as the end, on every call length.
- Implementation intention: a one-question field at booking ("what must this call answer?").

**Direct, campaign and email-signature links**
- UTM on each (`utm_source` = direct | campaign-<id> | email-signature); multi-touch (first + last) stored on the deal.
- TOFU links (signature, content) go to the soft 15-min option; BOFU links (after a scope) go straight to a long block.
- Upwork stays on Upwork: no off-platform booking link there.

**Founder one-shots (resume in 5 min + VSL)**
- Speed-to-lead (aim for 5 min; under 1 h is the research line), reciprocity (real work given first), endowment and IKEA (built for them, one thing they can change), labor illusion (the VSL shows the work), PAS opening in their own words, CHAMP order.
- Dream 100: full one-shots go to the top 100; the rest get lighter touches.

**Upwork one-shots with VSL variants**
- Reciprocity, labor illusion, authority shown; PAS in the opening lines; the Hormozi value equation named in the offer.
- VSL variants are tagged in `utm_content` equivalents (Upwork has no UTM, so the variant id is logged on the job) for A/B learning.

**Cold company lists (e.g. Max's 1,000)**
- Dream 100 split; BANT tags from the first reply; speed-to-lead on every reply; FITD (reply → 15-min call).
- Social proof matched to their segment.

**Roosts (friends and family; we lead, they give access)**
- Unity and liking are the base; IKEA (their access and input are real work); reciprocity runs both ways.
- Guardrail: terms stated plainly; no pressure from the relationship; family is never presented as clients.

**Client autopilot (a close-friend client)**
- Value ladder (the retainer rung), peak-end on each monthly report (lead with the best result, end with the next win), commitment (a monthly check-in).
- Endowed progress ("month 3 of the build plan").

**Inbound replies (SMS, WhatsApp, email, Upwork) and reply cards**
- Speed-to-lead (the Reply-to-paid catch runs every 30 min; aim faster); answer on the channel they used (a lower-effort term in the value equation).
- BANT/CHAMP tags; any reply that isn't "never contact me" is positive and moves to an FITD next step (book 15 min, $10).
- Reminder sequence on the same channel.

---

## Part 5. The 10 we lean on most

1. **Speed-to-lead**: reply within 5 min, never later than 1 h (7x qualification).
2. **Reciprocity**: the one-shot gives real work first.
3. **Foot-in-the-door**: reply → 15 min/$10 → scope → retainer.
4. **Sunk cost + commitment**: the $10 deposit cuts no-shows (about -51% in the hospital data).
5. **Mental accounting**: "credited to the work" turns a fee into progress.
6. **Reminder sequence**: confirmation + 24 h + 1 h on their channel (OR 1.48).
7. **Choice overload / compromise**: 3 durations, 1 h in the middle as default; the soonest slots first.
8. **Hormozi value equation**: a working demo raises likelihood and cuts delay and effort.
9. **Halo + honest scarcity**: the team page and real labels; never fake availability.
10. **Peak-end**: the demo is the peak, a written next step is the end.

---

## Part 6. Sales conversation psychology (added 12-07)

Evidence grades: **RCT/meta** = randomized trial or meta-analysis; **study** = peer-reviewed, not randomized; **dataset** = a vendor's own message corpus (n given, correlational); **practitioner** = a named book or framework with no controlled data. Entries are in `map.yaml` and carry the tag `sales-psychology`.

| Idea | Entry | Grade |
|---|---|---|
| "But you are free": one plain line that restores their choice | `psy-but-you-are-free` | RCT/meta (52 experiments, g = 0.44) |
| Labels, calibrated What/How questions, accusation audit (Voss) | `psy-voss-labels-calibrated`, `psy-voss-accusation-audit` | practitioner |
| SPIN questions; Gong talk ratio and question count | `sales-spin-implication`, `sales-gong-talk-ratio-questions` | study; dataset |
| Poke the bear (Braun); Gap Selling (Keenan); Challenger (Dixon, Adamson) | `sales-braun-poke-the-bear`, `sales-gap-selling`, `sales-challenger-teach-tailor` | practitioner; practitioner; study |
| JOLT: judge, offer, limit, take risk off | `sales-jolt-indecision` | dataset (2.5M calls) |
| Interest CTA cold, specific CTA in a deal | `cold-gong-interest-cta` | dataset |
| 40-125 words, grade 5 or below, 1-3 questions, no ROI promise | `cold-length-readability` | dataset |
| Follow-ups: 3-5 steps, new value each time, close the file | `cr-belkins-follow-up-cap`, `cr-gong-follow-up-data`, `cr-dean-jackson-nine-word-email`, `cr-hubspot-close-file` | dataset; practitioner |
| Referral ask at the peak; Pre-Suasion opener | `roosts-referral-ask`, `psy-pre-suasion-opener` | study |
| Upwork-safe feedback ask; Upwork platform rules | `roosts-upwork-safe-review-ask`, `hunt-upwork-platform-rules` | doc |

### Upwork rules every entry respects

- **Contact rule.** No phone, email, booking link or off-platform channel is shared or asked for before a contract starts. A demo page linked from a proposal shows none of them either. Propose calls "here on Upwork". Sources: Upwork Help, "Communicating on and outside of Upwork", https://support.upwork.com/hc/en-us/articles/360052511133 ; community announcement, https://community.upwork.com/t5/Announcements/Communicating-On-and-Outside-of-Upwork-Terms-of-Service-Changes/m-p/753920
- **Feedback rule.** Asking for honest feedback, respectfully and without pressure, is allowed. Asking for a rating, or tying feedback to payment, a refund or free work, is "feedback building". Never write "5 stars". Sources: https://support.upwork.com/hc/en-us/articles/7180643124243-What-is-feedback-building ; https://support.upwork.com/hc/en-us/articles/4402143896851
- **Boosted proposals.** https://www.upwork.com/resources/how-to-boost-proposal

Like the FTC pages in Part 3, these Upwork help pages and the Challenger Inc. summary of JOLT (https://challengerinc.com/losing-to-customer-indecision/) return 403 to automated checks, so they are listed here and the map entries point at pages that answer 200.

### Honesty

Honest scarcity and urgency only (Part 3). JOLT's "limit the options" and any risk reversal use real constraints: a real slot, a real start date, a milestone we can deliver. A guarantee never creates a refund we cannot cover.
