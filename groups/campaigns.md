<!-- Made by tools/groups.py from map.yaml. Change the entry there, then run: python3 tools/groups.py build -->

# Automatic campaigns

For letters and follow-ups a program writes and sends: copy, order, pace, the inbox. 21 plays, 56 more entries. In a terminal: `python3 tools/kit group campaigns`.

## At a glance
- **Name the job and that you want it, first** (measured): Say in the first two sentences which job at their company you want, by its exact name.
- **End with one question this reader can answer in a line** (measured): Ask one pointed question that only this reader can answer, and that takes them seconds.
- **Offer what you made before you ask for a meeting** (measured): Offer to send or hand over the thing you made, and leave the call for the second message.
- **50 to 90 words** (measured): Keep a first message between 50 and 90 words and cut every sentence that would fit another reader.
- **A plain subject of 3 to 6 words** (measured): Name the finding or the job in 3 to 6 plain words, without the reader's first name and without "quick question".
- **One nudge with something new in it, at most a second** (measured): Write once more after 4 to 7 days with one new piece of work in it, at most a second time, and stop at a no.
- **No good mail waits for a better hour** (measured): Send in the reader's working hours on the next working day and never hold a finished message for a better slot.
- **Two people at a small company, one after the other** (measured): At a company of about 30 people write to two, from different teams, on different days, with nothing in common but the job.
- **Write as if they were the right person** (first-hand): Give the reader the job and two or three reasons instead of asking them who else to talk to.
- **Plain beats polished** (first-hand): Take out every sentence that could stand in anybody's letter, because readers throw out mail that sounds machine-written.
- **Give an in-house recruiter five facts about one job** (opinion): Write to a company's recruiter about one named job and give the five facts they pass on: job, day you applied, two needs you meet, one proof, work permission.
- **No address from GitHub** (first-hand): Take an email address from the company's or the person's own site, never from commits or a GitHub profile.
- **No warm-up network** (first-hand): Never connect a mailbox to a warm-up service, and switch the function off in every sending tool.
- **A slow pace and a hard stop** (opinion): Write to 10 to 15 new people per mailbox a day, pause the mailbox at 2% bounces and the domain at the first complaint.
- **Your own domain, plain text, one link** (opinion): Send the few letters that matter from your own mailbox on your own domain, as plain text with at most one link, no tracking and no attachment.
- **A fact in place of every adjective** (opinion): Replace every adjective about yourself with one fact the reader can check.
- **Show that you already do this job, never say you are qualified** (opinion): Open with one sentence about the same work you run or built, then your finding in their product, then one question.
- **One reader, one point, one decision** (first-hand): Pick the one fact that matters most to this reader and ask them for one decision.
- **The words you would say aloud** (measured): Write each sentence the way you would say it to a friend, and keep only the technical words this reader uses too.
- **Cut everything before the point** (opinion): Delete the greeting phrase, the apology and every word whose loss changes nothing.
- **Eight questions before you send** (opinion): Read the mail aloud and send it only when all eight answers are yes.

## The plays

### Name the job and that you want it, first
`out-name-the-job`

**Use it when:** You write to anybody at a company you applied to or want to work for.

**The rule:** Say in the first two sentences which job at their company you want, by its exact name.

**Example** (a message really sent in the experiment, shortened; the paper states no reuse licence):
> I'm thinking of applying as an {POSITION} at {COMPANY NAME} and would really appreciate your advice. For instance, are there any qualities your company is particularly looking for in applicants?

**Worth:** measured. Random groups, 3,319 LinkedIn messages in 2022: about 28% answered this kind of message, about 13% a request for general career advice. The readers had already accepted a contact, and firms under 50 people were left out.

**Source:** <https://www.zew.de/fileadmin/FTP/dp/dp24069.pdf>

### End with one question this reader can answer in a line
`out-one-pointed-question`

**Use it when:** You reach the last line of a first message.

**The rule:** Ask one pointed question that only this reader can answer, and that takes them seconds.

**Example** (our own text):
> Do you replay real customer files in your import tests, or written ones?

**Worth:** measured. Random groups, about 10,000 professionals: pointed questions got 14 to 15% answers, a broad one 10%. The writers were students asking for advice, not applicants. Only 4 of 18 published mails that worked ask a direct question.

**Source:** <https://static1.squarespace.com/static/57bdef2ecd0f687f9fbfec30/t/6aa192d94f719156e7403f47/1788973785458/GallenWasserman-CareerAdvice-202609.pdf> · <https://sriramk.com/coldemail>

### Offer what you made before you ask for a meeting
`out-offer-before-meeting`

**Use it when:** You have found, measured or built something for an engineer or a founder.

**The rule:** Offer to send or hand over the thing you made, and leave the call for the second message.

**Example** (our own text):
> Your importer drops the last row of a file without a final line break. I have a small fix with a test. Do you want it as a pull request?

**Worth:** measured. Counted, not tested: 1.3 million sales mails, 0.27% interested answers for an offer, 0.17% for a question, 0.11% for a meeting. People with something to offer may simply write better mails, and several published mails that got a job did ask to talk.

**Source:** <https://sales.co/research/cold-email-call-to-action> · <https://www.gong.io/blog/this-surprising-cold-email-cta-will-help-you-book-a-lot-more-meetings/>

### 50 to 90 words
`out-fifty-to-ninety-words`

**Use it when:** The draft is finished and you are tempted to add one more proof.

**The rule:** Keep a first message between 50 and 90 words and cut every sentence that would fit another reader.

**Example** (our own text):
> Before: a finding in their code, then a second story from an earlier job, then a question. After: the finding, then the question.

**Worth:** measured. Tested once with 7,002 people: the same request got 4.8% at 49 words and 2.7% at 127, but it was a survey. Vendors name best lengths from 20 to 200 words, and published mails that got a job run to about 145, so the direction is known and the exact number is not.

**Source:** <https://behavioralscientist.org/when-writing-for-busy-readers-less-is-more/> · <https://hunter.io/blog/cold-email-word-count/>

### A plain subject of 3 to 6 words
`out-plain-subject`

**Use it when:** You write the subject line, last.

**The rule:** Name the finding or the job in 3 to 6 plain words, without the reader's first name and without "quick question".

**Example** (our own text):
> Importer drops the last row

**Worth:** measured. Counted over 31 million mails: 5 to 6 words did best, quick-question subjects got 2.5% answers against 2.9%. The first-name trick was tested twice and did not hold the second time. Numbers on opens are worthless since mail programs open by themselves.

**Source:** <https://hunter.io/the-state-of-cold-email> · <https://ideas.repec.org/a/kap/mktlet/v34y2023i4d10.1007_s11002-023-09701-7.html>

### One nudge with something new in it, at most a second
`out-one-nudge-with-news`

**Use it when:** Nobody answered the first message.

**The rule:** Write once more after 4 to 7 days with one new piece of work in it, at most a second time, and stop at a no.

**Example** (a follow-up an engineer sent on 19 May 2025, shortened; short quotation, no licence stated):
> Since our chat in April, I've been actively contributing to Cal.com and exploring the codebase [...] Here's what I've worked on so far: #21379 – Added validation to limit event durations to a maximum of 24 hours across both frontend and backend.

**Worth:** measured. Tested on 24,651 people: each contact added answers and new wording raised the odds by 36%, but those were survey invitations. One applicant's first mail to a chief executive stayed unanswered and the second, three days later, brought calls. Whether the engineer quoted here was hired is not known.

**Source:** <https://michael-roach.com/wp-content/uploads/2022/01/sauermann-roach-respol-2013.pdf> · <https://suriya.cc/general/cold_email/> · <https://www.coldemails.world/hall-of-fame>

### No good mail waits for a better hour
`out-any-working-hour`

**Use it when:** A message is ready and somebody proposes to wait for Tuesday at ten.

**The rule:** Send in the reader's working hours on the next working day and never hold a finished message for a better slot.

**Example** (our own rule):
> Ready on Monday at 16:00 their time: it goes on Monday at 16:00.

**Worth:** measured. A test with 24,651 people found no significant difference by day or hour. Vendors who count sales mail name different best days, and one of them changed its best hour from late evening to morning within a year.

**Source:** <https://michael-roach.com/wp-content/uploads/2022/01/sauermann-roach-respol-2013.pdf> · <https://belkins.io/blog/cold-email-response-rates>

### Two people at a small company, one after the other
`out-two-people-at-a-small-company`

**Use it when:** You choose whom to write to at one company.

**The rule:** At a company of about 30 people write to two, from different teams, on different days, with nothing in common but the job.

**Example** (our own rule):
> Monday: the engineer whose code the finding is about. After four silent working days: the person who leads that team, with another finding.

**Worth:** measured. Compared inside the same campaigns, 6.3 million companies: one person written to, 1.61% of the companies answered; two or more, 3.35%. It was sales mail, and nobody measured how colleagues feel who compare notes.

**Source:** <https://hunter.io/blog/should-you-email-more-than-one-person-per-company/>

### Write as if they were the right person
`out-write-to-the-right-person`

**Use it when:** You do not know who hires for the job.

**The rule:** Give the reader the job and two or three reasons instead of asking them who else to talk to.

**Example** (our own text):
> Before: "Would it be possible to point me to whoever is responsible for this role?" After: "I applied for AI Engineer. Why I fit: [two must-haves with proof]. Is there anything you need from me to move this forward?"

**Worth:** first-hand. Among more than 35 founders, managers and recruiters read, none said they like the question who to talk to, one recruiter ignores a bare request to forward a resume, and another passes people on once they send the job link and 3 to 5 reasons. It is what they say, not what they were seen to do.

**Source:** <https://www.linkedin.com/posts/amymil_a-common-message-i-receive-multiple-times-activity-7082425218605989888-v8u1> · <https://joshfullmer.substack.com/p/this-email-landed-him-an-interview> · <https://news.ycombinator.com/item?id=9055670>

### Plain beats polished
`out-sound-like-a-person`

**Use it when:** You read the draft for the last time.

**The rule:** Take out every sentence that could stand in anybody's letter, because readers throw out mail that sounds machine-written.

**Example** (the first text is shortened from a published applicant mail that led nowhere; the second is our own):
> Out: "I hope this email finds you well! I've been following your impressive work, and I'm genuinely inspired by how you're revolutionizing billing." In: "I applied for Software Engineer on Monday. Your importer drops the last row of a file without a final line break. I have a fix."

**Worth:** first-hand. Seven of the founders, managers and recruiters read say they drop mail with a machine tone. They cannot know how many such mails they missed, and one startup operator recommends such tools.

**Source:** <https://news.ycombinator.com/item?id=37761045> · <https://posthog.com/newsletter/how-to-get-job-startup> · <https://nextplayso.substack.com/p/23-recruiters-from-top-startups-on>

### Give an in-house recruiter five facts about one job
`rec-one-job-five-facts`

**Use it when:** The reader is a recruiter employed by the company.

**The rule:** Write to a company's recruiter about one named job and give the five facts they pass on: job, day you applied, two needs you meet, one proof, work permission.

**Example** (our own text):
> Hi {name}, I applied for {job} on {date}: {link}.
>
> You ask for {need 1} and {need 2}. I did both at {company}: {one result}.
>
> I am authorized to work in {country} and need no sponsorship. Is there anything you need from me to move this forward?

**Worth:** opinion. Recruiters say this gets a look. Engineers ranked mailing recruiters as useless or worse at small startups, so write to the founder or manager first there.

**Source:** <https://nextplayso.substack.com/p/23-recruiters-from-top-startups-on> · <https://interviewing.io/blog/how-to-get-in-the-door-at-top-companies-part-1>

### No address from GitHub
`out-addresses-not-from-github`

**Use it when:** You look for an engineer's address.

**The rule:** Take an email address from the company's or the person's own site, never from commits or a GitHub profile.

**Example** (GitHub's Acceptable Use Policies, short quote):
> You may not use information from the Service (whether scraped, collected through our API, or obtained otherwise) for spamming purposes, including for the purposes of sending unsolicited emails to users

**Worth:** first-hand. This is the platform's own rule, and a GitHub employee says accounts are banned for it. It does not say whether one hand-written mail counts, and some engineers welcome one.

**Source:** <https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies> · <https://news.ycombinator.com/item?id=47165084>

### No warm-up network
`box-no-warm-up-network`

**Use it when:** You set up a mailbox or a sending tool, or a guide tells you to warm up first.

**The rule:** Never connect a mailbox to a warm-up service, and switch the function off in every sending tool.

**Example** (Spamhaus, Sender Guidelines, short quote):
> Do not use warm-up services

**Worth:** first-hand. The rule of two blocklists. Since September 2026 Validity lists a domain after one proven warm-up message, and time alone does not remove it. How much such a listing hurts delivery is not measured yet. Vendors who sell warm-up say the opposite.

**Source:** <https://www.spamhaus.org/sender-guidelines/> · <https://lookup.validity.tools/listing-policy>

### A slow pace and a hard stop
`box-slow-pace-hard-stop`

**Use it when:** A program sends for you.

**The rule:** Write to 10 to 15 new people per mailbox a day, pause the mailbox at 2% bounces and the domain at the first complaint.

**Example** (our own text):
> Mailbox A, day 12: 12 new people, 9 follow-ups, 0 bounces, 0 complaints. Tomorrow: 12.

**Worth:** opinion. The pace is our reading. Vendors stop at 25 to 30 mails a day with follow-ups, and copy each other. Google wants complaints below 0.10%; Spamhaus wants bounces below 5%. No provider names a safe number of cold mails.

**Source:** <https://www.smartlead.ai/faq/daily-sending-limits> · <https://support.google.com/a/answer/81126?hl=en> · <https://www.spamhaus.org/sender-guidelines/>

### Your own domain, plain text, one link
`box-own-domain-plain-text`

**Use it when:** You write 3 to 15 personal mails a day.

**The rule:** Send the few letters that matter from your own mailbox on your own domain, as plain text with at most one link, no tracking and no attachment.

**Example** (our own text):
> {two or three short paragraphs}
>
> {Name}
> {job title}, {one link}

**Worth:** opinion. Google asks every sender for SPF or DKIM; set up both and DMARC. That tracking and attachments hurt is what several vendors report, without a clean test.

**Source:** <https://support.google.com/a/answer/81126?hl=en> · <https://www.spamhaus.org/sender-guidelines/>

### A fact in place of every adjective
`copy-fact-not-adjective`

**Use it when:** A draft says strong, extensive, passionate, robust or proven.

**The rule:** Replace every adjective about yourself with one fact the reader can check.

**Example** (our own text):
> Before: I have strong experience with low-latency voice agents.
> After: My voice agent answers in {N} ms at the median, measured over {N} calls. The log is public: {link}

**Worth:** opinion. Hopkins said it in 1923 from sales results, today's copywriters say it too, and nobody tested it on job mail. A number only helps when this reader knows what is normal, and when you can explain it in an interview.

**Source:** <https://www.thegaryhalbertletter.com/Products_&_Affiliates/ScientificAdvertisingUnMarked.html> · <https://marketingexamples.com/copywriting/tips>

### Show that you already do this job, never say you are qualified
`copy-show-qualified-by-what-you-run`

**Use it when:** The reader hires for work you already do, and the resume does not show it well enough.

**The rule:** Open with one sentence about the same work you run or built, then your finding in their product, then one question.

**Example** (our own text):
> For a job on coding agents: I build and run {what} every day: {what it does}, and {how it is checked}.
> For a job on voice agents: At {company} I built {the part of the product} and cut {the problem} from {N} to {M}.
> Then: {your finding in their product}. {One question they can answer in a line}

**Worth:** opinion. Nobody tested this order. Take only the half that fits the job and at most one number about yourself; where the finding already proves it, take none. Each person at one company gets other words. A sentence you cannot explain in an interview does not go in.

**Source:** <https://marketingexamples.com/copywriting/tips>

### One reader, one point, one decision
`copy-one-reader-one-point`

**Use it when:** Your draft holds three achievements and two requests.

**The rule:** Pick the one fact that matters most to this reader and ask them for one decision.

**Example** (our own text):
> Before: I'd love to chat, get your advice, and hear about any openings.
> After: Is the agents role still open to somebody working from another time zone?

**Worth:** first-hand. Patrick McKenzie, who gets a great many such mails, wants one paragraph and one decision. He had invited strangers to write; most readers have not.

**Source:** <https://www.kalzumeus.com/standing-invitation/> · <https://churnkey.co/subscription-heroes/joanna-wiebe/>

### The words you would say aloud
`copy-plain-words`

**Use it when:** A sentence sounds like a brochure, or you stumble when you read it aloud.

**The rule:** Write each sentence the way you would say it to a friend, and keep only the technical words this reader uses too.

**Example** (our own text):
> Before: I architected a robust, scalable orchestration layer leveraging LLMs.
> After: I wrote the part that decides which agent runs next. It has run daily since {month}.

**Worth:** measured. In experiments readers thought writers less intelligent when the words were needlessly complicated. Those were essays, not job mails, and we read the summary only.

**Source:** <https://doi.org/10.1002/acp.1178> · <http://www.paulgraham.com/talk.html> · <https://theamericanscholar.org/writing-english-as-a-second-language/>

### Cut everything before the point
`copy-cut-the-warm-up`

**Use it when:** The draft is finished and you are about to send it.

**The rule:** Delete the greeting phrase, the apology and every word whose loss changes nothing.

**Example** (our own text):
> Before: I just wanted to reach out to see whether you might possibly be open to taking a look at a demo that I have built.
> After: Here is the demo: {link}

**Worth:** opinion. Old advice from Orwell and Zinsser. In one test of a request 49 words beat 127, but not for a job. Do not cut the reason why you write.

**Source:** <https://www.orwellfoundation.com/the-orwell-foundation/orwell/essays-and-other-works/politics-and-the-english-language/> · <http://sites.gatech.edu/higinbotham/wp-content/uploads/sites/359/2016/06/Zinsser.pdf>

### Eight questions before you send
`copy-check-before-sending`

**Use it when:** Every first message, before it leaves.

**The rule:** Read the mail aloud and send it only when all eight answers are yes.

**Example** (our own text):
> 1. Could no other applicant have sent this?
> 2. Is every number true, and can you explain it?
> 3. Does the first line work alone?
> 4. Does the subject say what is inside?
> 5. Is there one question, answered in a line?
> 6. Is there one link, with its result already in the text?
> 7. Are these gone: hope, passionate, excited, robust, leverage, quick call, sorry?
> 8. Is it under about 90 words?

**Worth:** opinion. Put together from the other plays. A matched letter is a weaker signal now: on one job platform its link with callbacks fell by 51% once an AI wrote letters for everybody. The work you show counts more than the wording.

**Source:** <https://marketingexamples.com/copywriting/tips> · <https://www.thegaryhalbertletter.com/Products_&_Affiliates/ScientificAdvertisingUnMarked.html>

## Also on this shelf
- `copy-doctrine` [COPY, NEVER INVENT doctrine](https://github.com/utopia-models/knowledge/blob/main/wi/registry/organization.yaml)
- `copy-agencies` [Competitor agencies (Alovate, Designjoy, Conversion Factory, Gigabit, Red Leg, Superside, uSERP and others)](https://alovate.ai/premium)
- `copy-fazio` [Daniel Fazio course (AI Assisted Agency, all 470 lessons held; start at sources/fazio-notes/COURSE-DIGEST.md)](https://ocp.wiki/docs)
- `gigradar-reply-rate-data` [GigRadar "Upwork proposal template reply rate" (data from 133,872 proposals, Dec 2025-Feb 2026)](https://gigradar.io/blog/upwork-proposal-template-reply-rate)
- `instantly-benchmark-2026` [Instantly 2026 Cold Email Benchmark Report](https://instantly.ai/cold-email-benchmark-report-2026)
- `gigradar-winning-proposals` [GigRadar "5 real Upwork jobs: winning proposals"](https://gigradar.io/blog/5-real-upwork-jobs-winning-proposals)
- `gigradar-ai-vs-handwritten` [GigRadar "why hand-written templates beat GPT-4o on Upwork"](https://gigradar.io/blog/ai-proposals-upwork)
- `gigradar-monthly-report` [GigRadar monthly Upwork market report](https://gigradar.io/upwork/reports/2026/03/all-industries)
- `copy-hormozi-others` [Hormozi, Charlie Morgan, Enns, Stark, Dunn, Gadzhi](https://www.acquisition.com/)
- `ottley-first-client` [Liam Ottley - "How to make your first $1,000 online with AI" (Upwork profile, proposals) and "I signed 3 AAA clients in 2 days"](https://www.youtube.com/@LiamOttley)
- `nate-herk-ai-automation` [Nate Herk - AI Automation Society (free community, Upwork and outreach videos)](https://www.youtube.com/@nateherk)
- `saraev-upwork-loom` [Nick Saraev - "Watch me send Upwork apps & generate leads (real Loom vids)" and his Upwork automation videos](https://www.youtube.com/@nicksaraev)
- `lemlist-template-library` [lemlist 21 cold email templates / Close cold email templates / Woodpecker template gallery](https://lemlist.com/blog/cold-email-templates)
- `lemlist-cold-email-benchmarks` [lemlist cold email benchmarks](https://lemlist.com/blog/cold-email-benchmarks/)
- `cold-instantly-soft-cta` [Instantly "20% reply rate cold email hack" (soft CTA, Template 4 short video)](https://instantly.ai/blog/20-reply-rate-cold-email-hack)
- `cold-growthexe-loom-permission` [Growth.exe "Loom outreach masterclass" (Divyanshi Sharma, 2025-07-28)](https://growthexe.substack.com/p/loom-outreach-masterclass)
- `cold-instantly-sequence-cadence` [Instantly "cold email sequence" guide (3-4 emails, day 1 / 3-4 / 6-8 / 10-14)](https://instantly.ai/blog/cold-email-sequence/)
- `cold-instantly-slow-ramp` [Instantly "slow ramp plan for new cold email domains"](https://instantly.ai/blog/slow-ramp-plan-for-new-cold-email-domains-deliverability/)
- `cold-google-yahoo-sender-rules` [Google and Yahoo bulk sender requirements (SPF, DKIM, DMARC, one-click unsubscribe, spam rate)](https://support.google.com/a/answer/81126)
- `cold-instantly-platform` [Instantly (sending platform - unlimited accounts, warmup, sequences, reply inbox)](https://instantly.ai/pricing)
- `cold-smartlead-platform` [Smartlead (sending platform, unlimited mailboxes)](https://www.smartlead.ai/pricing)
- `cold-lemlist-platform` [lemlist (sending platform with lemwarm and video personalization)](https://www.lemlist.com/pricing)
- `cold-listmonk-campaigns` [listmonk (self-hosted campaign manager, open source)](https://github.com/knadh/listmonk)
- `cold-postal-mta` [Postal (self-hosted mail delivery platform, open source)](https://github.com/postalserver/postal)
- `cold-mautic-sequences` [Mautic (open source marketing automation with drip campaigns)](https://github.com/mautic/mautic)
- `cold-mailwizz-platform` [MailWizz (self-hosted email campaign application)](https://www.mailwizz.com/)
- `cold-listkit-all-in-one` [ListKit (all-in-one cold email stack - domains, inboxes, warmup, leads, verification, AI scripts, sending)](https://www.listkit.io/)
- `cold-leadbird-nick-abraham` [LeadBird (Nick Abraham's done-for-you cold email agency) and his 2026 scale-ops keynote in the Fazio course](https://www.leadbird.io/)
- `cold-instantly-infrastructure` [Instantly "Cold email infrastructure - how to build and scale safely" (Hans Dekker, updated 2026-12-04)](https://instantly.ai/blog/cold-email-infrastructure/)
- `cold-n8n-workflows` [n8n workflow library (n8n.io templates and the Zie619/n8n-workflows collection) for cold email ops](https://github.com/Zie619/n8n-workflows)
- `outbound-artisan-cost-per-outcome` [Artisan Ava cost per positive reply metric (11x counter-example)](https://www.saastr.com/artisans-ava-2-0-what-a-fully-autonomous-ai-bdr-actually-looks-like-in-production-with-ceo-jaspar-carmichael-jack/)
- `outbound-upwork-hunt-response-and-close` [Upwork funnel as measured and seven changes: send timing, detection, text fallback, Connects spend, letter wording, category, end-to-end measurement](https://gigradar.io/blog/upwork-proposal-template-reply-rate)
- `psy-ikea-labor-illusion` [IKEA effect (Norton, Mochon and Ariely 2012) and labor illusion (Buell and Norton 2011): why the one-shot and its VSL work](https://www.hbs.edu/faculty/Pages/item.aspx?num=41121)
- `mkt-speed-to-lead` [Speed-to-lead: Oldroyd, McElheran and Elkington, The Short Life of Online Sales Leads (HBR 2011)](https://hbr.org/2011/03/the-short-life-of-online-sales-leads)
- `mkt-qualification-bant-champ-meddic` [Lead qualification: BANT (IBM), CHAMP, MEDDIC](https://blog.hubspot.com/sales/bant)
- `mkt-dream-100` [Dream 100 (Chet Holmes, The Ultimate Sales Machine, 2007)](https://www.penguinrandomhouse.com/books/295929/the-ultimate-sales-machine-by-chet-holmes/)
- `mkt-value-ladder-grand-slam` [Value ladder (Brunson, DotCom Secrets) and the value equation / Grand Slam Offer (Hormozi, $100M Offers)](https://www.dotcomsecrets.com/)
- `sales-braun-poke-the-bear` [Josh Braun, '10 principles of selling' and Poke the Bear](https://www.joshbraun.com/principles/)
- `sales-gap-selling` [Mike Keenan, Gap Selling (2018): current state, future state, the gap; problem, impact, root cause](https://www.gong.io/blog/gap-selling)
- `sales-challenger-teach-tailor` [Dixon and Adamson, The Challenger Sale (2011): teach, tailor, take control (CEB survey of 6,000+ reps)](https://www.penguinrandomhouse.com/books/309666/the-challenger-sale-by-matthew-dixon/)
- `cold-gong-interest-cta` [Gong Labs CTA study: 304,174 emails, success = a meeting booked within 10 days](https://www.gong.io/blog/this-surprising-cold-email-cta-will-help-you-book-a-lot-more-meetings)
- `cold-length-readability` [Message length and reading-level data: Boomerang (40M+ emails), Hunter (34M cold emails), Gong, Lavender (231,818 cold emails)](https://blog.boomerangapp.com/2016/02/7-tips-for-getting-more-responses-to-your-emails-with-data/)
- `sales-berman-cold-email` [Alex Berman, cold email frameworks (Experiment 27)](https://www.youtube.com/@AlexBerman)
- `hunt-upwork-platform-rules` [Upwork Terms of Service: contact sharing, feedback building, Boosted Proposals](https://community.upwork.com/t5/Announcements/Communicating-On-and-Outside-of-Upwork-Terms-of-Service-Changes/m-p/753920)
- `vol-google-workspace-send-limits` [Gmail sending limits in Google Workspace + HubSpot sales email send limits (Google, HubSpot, date read 2026-12-11)](https://knowledge.workspace.google.com/admin/gmail/gmail-sending-limits-in-google-workspace)
- `vol-bulk-sender-thresholds-google-microsoft-yahoo` [Bulk-sender spam-rate and volume thresholds (Google, Microsoft Defender for Office 365 team, Yahoo, date read 2026-12-11)](https://support.google.com/a/answer/14229414)
- `vol-smartlead-per-mailbox-benchmark` [Smartlead daily-sending-limits FAQ and per-mailbox benchmark (Smartlead, date read 2026-12-11)](https://www.smartlead.ai/faq/daily-sending-limits)
- `vol-lemlist-instantly-mailbox-caps` [lemlist and Instantly per-account sending-limit help articles (lemlist, Instantly, date read 2026-12-11)](https://help.lemlist.com/en/articles/4508367-understand-sending-limits-in-lemlist)
- `vol-linkedin-invitation-limit` [LinkedIn Help 'Invitation limit reached' + PhantomBuster observed weekly numbers (LinkedIn, PhantomBuster, date read 2026-12-11)](https://www.linkedin.com/help/billing/answer/a550555)
- `vol-bridge-group-sdr-activity-2025` [Bridge Group 2025 SDR Models & Metrics Report + Gong Engage benchmarks (The Bridge Group, Gong, date read 2026-12-11)](https://www.bridgegroupinc.com/research/2025-sdr-models-metrics-report-the-bridge-group)
- `jp-theharvester` [theHarvester (laramies/theHarvester): OSINT email, name and subdomain gathering for a domain](https://github.com/laramies/theHarvester)
- `followups-hubspot-sequences` [HubSpot Sequences: unenroll on reply](https://knowledge.hubspot.com/sequences/unenroll-from-sequence)
- `followups-outreach-sequence-states` [Outreach sequence states and reply rulesets](https://support.outreach.io/hc/en-us/articles/211861917)
- `followups-salesforce-cadence-exits` [Salesforce Sales Engagement cadence exit rules](https://trailhead.salesforce.com/content/learn/modules/standard-cadences-for-sales-engagement/build-a-standard-cadence)
- `followups-apollo-sequences` [Apollo sequences: manual steps and sending schedules](https://knowledge.apollo.io/hc/en-us/articles/4409237165837)
- `followups-instantly-stop-on-reply` [Instantly: why follow-ups still send after a reply](https://help.instantly.ai/en/articles/13886841-why-follow-ups-are-still-sending-to-leads-who-replied)
