<!-- Made by tools/groups.py from map.yaml. Change the entry there, then run: python3 tools/groups.py build -->

# Hermes by hand

For one person writes to one person: first messages, answers, follow-ups. 35 plays, 83 more entries. In a terminal: `python3 tools/kit group hermes`.

## At a glance
- **Name the job and that you want it, first** (measured): Say in the first two sentences which job at their company you want, by its exact name.
- **End with one question this reader can answer in a line** (measured): Ask one pointed question that only this reader can answer, and that takes them seconds.
- **Offer what you made before you ask for a meeting** (measured): Offer to send or hand over the thing you made, and leave the call for the second message.
- **Bring a real fault in their product and offer the fix** (first-hand): Say what you tried with their product, what broke, and that you would build the repair.
- **Answer a need they stated in public this week** (first-hand): Write within a day of a public call for help and say in the first line that you answer it.
- **50 to 90 words** (measured): Keep a first message between 50 and 90 words and cut every sentence that would fit another reader.
- **A plain subject of 3 to 6 words** (measured): Name the finding or the job in 3 to 6 plain words, without the reader's first name and without "quick question".
- **One nudge with something new in it, at most a second** (measured): Write once more after 4 to 7 days with one new piece of work in it, at most a second time, and stop at a no.
- **No good mail waits for a better hour** (measured): Send in the reader's working hours on the next working day and never hold a finished message for a better slot.
- **Two people at a small company, one after the other** (measured): At a company of about 30 people write to two, from different teams, on different days, with nothing in common but the job.
- **Write as if they were the right person** (first-hand): Give the reader the job and two or three reasons instead of asking them who else to talk to.
- **Plain beats polished** (first-hand): Take out every sentence that could stand in anybody's letter, because readers throw out mail that sounds machine-written.
- **Be known by your work before you write** (first-hand): Land one small useful change in their open code first, then mention it in the message as a plain fact.
- **People who know your work come first** (measured): List twenty former colleagues, clients and open-source contacts, look up where they work now, and write to them before you write to strangers.
- **An introduction request that can be forwarded untouched** (first-hand): Write one new mail your friend can forward without changing a word: who you are, one proof with a link, why this person, one ask.
- **A stranger gets a question before a request for a referral** (first-hand): Ask somebody you do not know one real question about their work, and ask for a referral only after they have answered.
- **Give an in-house recruiter five facts about one job** (opinion): Write to a company's recruiter about one named job and give the five facts they pass on: job, day you applied, two needs you meet, one proof, work permission.
- **The first channel depends on the reader** (opinion): Write to founders and managers by email, to recruiters on LinkedIn, and meet engineers first where their work is public.
- **A second channel once, after two weeks** (opinion): If a mail and one follow-up stay silent for two weeks, use one other channel once with a different, shorter text, and then stop.
- **No address from GitHub** (first-hand): Take an email address from the company's or the person's own site, never from commits or a GitHub profile.
- **Ask in public while the founder is there** (first-hand): When a founder answers comments under their own launch or news, say one useful thing and ask there whether they are hiring.
- **After a reply: answer first, then offer times** (opinion): Answer the same day, their question first in two lines, then offer two or three times in their time zone.
- **After a no or a not now** (first-hand): After a no send one thank-you and stop until something real has changed; after a not now ask for a month and come back then with news.
- **Your own domain, plain text, one link** (opinion): Send the few letters that matter from your own mailbox on your own domain, as plain text with at most one link, no tracking and no attachment.
- **A fact in place of every adjective** (opinion): Replace every adjective about yourself with one fact the reader can check.
- **Show that you already do this job, never say you are qualified** (opinion): Open with one sentence about the same work you run or built, then your finding in their product, then one question.
- **One reader, one point, one decision** (first-hand): Pick the one fact that matters most to this reader and ask them for one decision.
- **The words you would say aloud** (measured): Write each sentence the way you would say it to a friend, and keep only the technical words this reader uses too.
- **Cut everything before the point** (opinion): Delete the greeting phrase, the apology and every word whose loss changes nothing.
- **Show that you used it instead of praising it** (opinion): Replace the compliment with something you noticed while using their product.
- **Say what still does not work** (opinion): Give one honest limit next to your result, and no apology.
- **Eight questions before you send** (opinion): Read the mail aloud and send it only when all eight answers are yes.
- **Build one small thing on the product of the company you want** (first-hand): Build something small and working on the company's product in two to four days, and send it the same day to a named engineer there.
- **One write-up about one narrow fault, with numbers** (first-hand): Write one article about a single fault you measured and repaired, and use it as the link in your mails.
- **The first five seconds show the thing working** (opinion): Open a proof video with the product doing its job, and keep it under 60 seconds.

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

### Bring a real fault in their product and offer the fix
`out-bring-a-fault-and-a-fix`

**Use it when:** The company is small, its product can be tried by anybody, and you really tried it.

**The rule:** Say what you tried with their product, what broke, and that you would build the repair.

**Example** (a mail a 17-year-old freelance developer sent to a founder of Lovable on 7 March 2025, shortened; short quotation, no licence stated):
> Recently had a client who needed a simple website that showcased his products, so I tried to quickly set something up with Lovable & Shopify. But it didn't work well at all. [...] I'd be happy to take on the task of implementing this during my internship, or with something else if it suits better. Would that work?

**Worth:** first-hand. The writer got the job and shipped the integration, by their own account; it is one success they chose to publish, and youth and an internship made the yes easier.

**Source:** <https://www.the-ai-corner.com/p/ai-startup-cold-email-kit> · <https://elliotl.co>

### Answer a need they stated in public this week
`out-answer-a-public-need`

**Use it when:** A founder or a team has just posted that they need somebody, or invited people to write.

**The rule:** Write within a day of a public call for help and say in the first line that you answer it.

**Example** (the first line of a mail to a co-founder of GitHub, 12 February 2010; short quotation, no licence stated):
> So I'm doing the whole replying-to-your-tweet about needing a Rails guy.

**Worth:** first-hand. The writer was hired a couple of weeks later. Eight of 18 published mails that worked answered a stated need, but people publish only what worked.

**Source:** <https://zachholman.com/posts/cold-email> · <https://x.com/jeff_weinstein/status/1313993136486576128>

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

### Be known by your work before you write
`out-known-before-you-write`

**Use it when:** The company's product is open source and you use it.

**The rule:** Land one small useful change in their open code first, then mention it in the message as a plain fact.

**Example** (an engineer on X about earlier pull requests to Segment, 15 October 2020; short quotation, no licence stated):
> This was how Calvin already knew me when I reached out.

**Worth:** first-hand. Five open-source companies say they hired contributors, but most of those accounts date from 2022, before the flood of machine-written changes. A founder ranks a change made only to stand out below one from a real user.

**Source:** <https://x.com/tejasmanohar/status/1316582016633106434> · <https://news.ycombinator.com/item?id=32862672>

### People who know your work come first
`rec-people-who-know-your-work`

**Use it when:** You start a search, or a company you want has nobody you know.

**The rule:** List twenty former colleagues, clients and open-source contacts, look up where they work now, and write to them before you write to strangers.

**Example** (our own text):
> Hi {name}, we worked together on {project} in {year}. I am looking for a remote engineering job and saw that you are at {company} now. Is your team one you would join again?

**Worth:** measured. About 500 engineers ranked the ways in: a referral from somebody they know was best overall, one from a stranger harmed more than it helped at small startups. They chose to answer, and the site sells interview practice. Loose acquaintances with about 10 shared contacts led to more new jobs than close friends in a very large LinkedIn experiment.

**Source:** <https://interviewing.io/blog/how-to-get-in-the-door-at-top-companies-part-1> · <https://news.mit.edu/2022/weak-ties-linkedin-employment-0915>

### An introduction request that can be forwarded untouched
`rec-forwardable-introduction`

**Use it when:** Somebody you know knows a founder, a manager or an investor you want to reach.

**The rule:** Write one new mail your friend can forward without changing a word: who you are, one proof with a link, why this person, one ask.

**Example** (our own text):
> Subject: Intro to {founder} at {company}?
>
> Hi {friend}, would you be comfortable asking {founder} if they are open to a short chat? You can just forward this.
>
> I build AI agents and voice systems. Most recently I {one result}, which you can try here: {link}. {Company} is working on {specific thing}, and I have solved {closest problem}. I would like to ask whether they need help with it now.
>
> If you do not know them well enough, no problem at all.

**Worth:** first-hand. Two founders describe what they forward themselves. Nobody measured it. They disagree on whether to address the friend or the final reader.

**Source:** <https://waseem.substack.com/p/forwardable-email> · <https://www.alexiskold.net/2015/06/24/how-to-write-a-forwardable-introduction-email/>

### A stranger gets a question before a request for a referral
`rec-question-before-referral`

**Use it when:** An engineer at the company does not know you.

**The rule:** Ask somebody you do not know one real question about their work, and ask for a referral only after they have answered.

**Example** (our own text):
> Hi {name}, I build voice agents too. When a caller talks over your agent, do you stop the sentence or finish it? We ended up stopping at the next word: {link}.

**Worth:** first-hand. Insiders say so, and engineers ranked a stranger's referral as harmful at small startups. One engineer reports 20 referrals from direct requests, mostly at very large companies, so it can work there.

**Source:** <https://interviewing.io/blog/how-to-get-in-the-door-at-top-companies-part-1>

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

### The first channel depends on the reader
`out-first-channel-by-reader`

**Use it when:** You know who you want to reach and choose where.

**The rule:** Write to founders and managers by email, to recruiters on LinkedIn, and meet engineers first where their work is public.

**Example** (our own text, under LinkedIn's 200 characters):
> Hi {name}, I applied for {job}. I built {one thing} and it {one result}. Is there anything you need from me?

**Worth:** opinion. No study compares channels for people looking for a job. In sales data HR people answered most on LinkedIn (10.9%) and founders less (6.4%). A free LinkedIn account has three notes a month, and LinkedIn forbids software that acts on its site.

**Source:** <https://belkins.io/blog/linkedin-outreach-study> · <https://wellfound.com/blog/how-to-cold-email-a-startup-founder-for-a-job>

### A second channel once, after two weeks
`out-second-channel-once`

**Use it when:** Somebody has not answered two mails.

**The rule:** If a mail and one follow-up stay silent for two weeks, use one other channel once with a different, shorter text, and then stop.

**Example** (our own text):
> Hi {name}, I build voice agents. I measured how your demo handles interruptions and wrote it up. Glad to share it if useful.

**Worth:** opinion. The days are our own pick. A hiring columnist called three contacts within two weeks two too many. Vendors report more replies with two channels, but they put the extra step where they hope most.

**Source:** <https://web.archive.org/web/2023/https://www.askamanager.org/2015/05/reaching-out-to-an-employer-multiple-times-after-applying-i-ended-my-last-job-on-bad-terms-and-more.html> · <https://smirnovartem.com/blog/multichannel-outreach-data>

### No address from GitHub
`out-addresses-not-from-github`

**Use it when:** You look for an engineer's address.

**The rule:** Take an email address from the company's or the person's own site, never from commits or a GitHub profile.

**Example** (GitHub's Acceptable Use Policies, short quote):
> You may not use information from the Service (whether scraped, collected through our API, or obtained otherwise) for spamming purposes, including for the purposes of sending unsolicited emails to users

**Worth:** first-hand. This is the platform's own rule, and a GitHub employee says accounts are banned for it. It does not say whether one hand-written mail counts, and some engineers welcome one.

**Source:** <https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies> · <https://news.ycombinator.com/item?id=47165084>

### Ask in public while the founder is there
`out-public-answer-to-a-founder`

**Use it when:** A company you want is on the front page of Hacker News or has just launched.

**The rule:** When a founder answers comments under their own launch or news, say one useful thing and ask there whether they are hiring.

**Example** (RangerScience on Hacker News, 2017, the whole message; they were hired about two months later):
> Are you hiring?

**Worth:** first-hand. One case, told by the person hired. Nobody counts the questions that got no answer. The timing carried it.

**Source:** <https://news.ycombinator.com/item?id=15650313> · <https://news.ycombinator.com/item?id=36161065>

### After a reply: answer first, then offer times
`out-answer-the-same-day`

**Use it when:** Somebody has answered your mail.

**The rule:** Answer the same day, their question first in two lines, then offer two or three times in their time zone.

**Example** (our own text):
> Short answer: {one or two lines}. It is easier to show than to write. I am free Wednesday 10:00 to 12:00 or Thursday 15:00 to 17:00 your time. If one suits, I will send the invite.

**Worth:** opinion. Nobody measured how a candidate's speed changes the result. In the published exchanges founders answered within minutes or a day and named one time in a few words.

**Source:** <https://www.coldemails.world/hall-of-fame> · <https://sriramk.com/coldemail>

### After a no or a not now
`out-after-a-no`

**Use it when:** They said no, or not at the moment.

**The rule:** After a no send one thank-you and stop until something real has changed; after a not now ask for a month and come back then with news.

**Example** (our own text):
> Understood, thank you for telling me. Would it be all right if I write again in {month}?

**Worth:** first-hand. One person was hired after a not now and a rejection, and not as an engineer. We found no engineer's published text for this.

**Source:** <https://thepostcards.substack.com/p/one-year-working-in-a-startup>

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

### Show that you used it instead of praising it
`copy-use-it-instead-of-praise`

**Use it when:** Your first line says you love, admire or follow them.

**The rule:** Replace the compliment with something you noticed while using their product.

**Example** (our own text):
> Before: I'm truly inspired by your mission.
> After: I called your demo line and cut in twice; it talked over me both times. Mine now stops within {N} ms.

**Worth:** opinion. Copywriters disagree: one says flattery works. No founder or recruiter we read praised a bare compliment. Name a fault only if you met it yourself, and say it kindly.

**Source:** <https://x.com/21prnv/status/2108185698079740212> · <https://marketingexamples.com/sales/step-by-step>

### Say what still does not work
`copy-name-what-is-not-solved`

**Use it when:** You show a number or a demo to an engineer or a founder.

**The rule:** Give one honest limit next to your result, and no apology.

**Example** (our own text, with made-up numbers):
> Before: Sorry to bother you, I'm probably not what you're looking for, but...
> After: It stops in time in 47 of 50 test calls. The other three are background noise I have not solved.

**Worth:** opinion. Our own conclusion. Patrick McKenzie says not to apologise and not to play yourself down; that an open limit makes the rest easier to believe is not tested.

**Source:** <https://www.kalzumeus.com/standing-invitation/>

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

### Build one small thing on the product of the company you want
`mkt-build-on-their-product`

**Use it when:** A company you want has a product you can use.

**The rule:** Build something small and working on the company's product in two to four days, and send it the same day to a named engineer there.

**Example** (Jordan Coeyman on X, April 2026, first lines; Cloudflare wrote to them and they joined about five weeks after the post):
> Cloudflare shipped a pile of agent primitives during agents week.. time to start exploring with them! I wanted to see if I could wire a bunch together in one small example

**Worth:** first-hand. Several people were hired this way, some with fewer than 700 followers. All are winners telling their story, most from one company that is known for it. Nobody counts those who built something and heard nothing.

**Source:** <https://x.com/acoyfellow/status/2045265136143765924> · <https://x.com/irvinebroque/status/2125731138757181574> · <https://dev.to/opensauced/how-open-source-landed-me-a-job-in-a-yc-company-50ck>

### One write-up about one narrow fault, with numbers
`mkt-write-up-one-fault`

**Use it when:** You have built something and want it to work for you longer.

**The rule:** Write one article about a single fault you measured and repaired, and use it as the link in your mails.

**Example** (our own text, with made-up numbers):
> Why our voice agent talked over callers in 9 of 50 test calls, and the 40 lines that stopped it

**Worth:** first-hand. Some articles led straight to a job, others after years, and in the same discussion several people say theirs brought nothing. A blog as a habit takes too long for a search of a few weeks.

**Source:** <https://news.ycombinator.com/item?id=35200190> · <https://news.ycombinator.com/item?id=41656015>

### The first five seconds show the thing working
`vid-the-thing-working-first`

**Use it when:** You record a demo for a mail, a post or a page.

**The rule:** Open a proof video with the product doing its job, and keep it under 60 seconds.

**Example** (our own text):
> 0 to 5 seconds: a caller interrupts and the agent stops.
> 5 to 20: the fault before the repair, with its number.
> 20 to 45: the repair, before and after.
> End: the link, and one sentence on the job you want.
> No logo, no life story.

**Worth:** opinion. Our own plan. We found no engineer who credits a video with an interview, and no study of the first seconds. The clips that were seen most show a product, not a face.

**Source:** <https://x.com/mattsimpsn/status/2004677855201079502> · <https://github.com/PennyroyalTea/gibberlink>

## Also on this shelf
- `roosts-fin-guidance` [Intercom Fin Guidance](https://www.intercom.com/help/en/articles/13177409-customize-fin-ai-agent-tone-of-voice-and-answer-length)
- `roosts-levitate` [Levitate (nurture cadence)](https://www.levitate.ai/)
- `roosts-openclaw` [OpenClaw](https://github.com/openclaw/openclaw)
- `roosts-claude-cowork` [Claude Cowork](https://claude.com/product/cowork)
- `roosts-clawhub` [ClawHub (OpenClaw skill and plugin registry)](https://github.com/openclaw/clawhub)
- `roosts-memory-layers` [Mem0 and Graphiti (agent memory layers)](https://github.com/mem0ai/mem0)
- `roosts-personal-crm-monica` [Monica and Twenty (personal CRM, relationship records)](https://github.com/monicahq/monica)
- `roosts-openclaw-alternatives` [OpenClaw-class personal agents (Hermes Agent, NanoClaw, nanobot, ZeroClaw, IronClaw, PicoClaw)](https://github.com/NousResearch/hermes-agent)
- `roosts-terms-copilot-autopilot` [Copilot versus Autopilot naming (Intercom Fin AI Copilot vs Fin AI Agent, GitHub Copilot CLI autopilot, Salesforce assistive vs autonomous agents)](https://www.intercom.com/blog/announcing-fin-ai-copilot)
- `roosts-terms-delegated-send` [Delegated sending (Google Workspace mail delegation; Microsoft Send As vs Send on Behalf)](https://support.google.com/a/answer/7223765)
- `roosts-terms-sales-cadence-touchpoint` [Sales engagement terms (touchpoint, cadence, sequence)](https://www.salesforce.com/sales/cadence/)
- `roosts-weclone-letta` [WeClone and Letta memory blocks](https://github.com/xming521/WeClone)
- `roosts-poke-lindy-sierra` [Poke, Lindy, Sierra, Decagon, Ada, Zendesk AI](https://techcrunch.com/2026/04/08/poke-makes-ai-agents-as-easy-as-sending-a-text/)
- `gigradar-proposal-library` [GigRadar "Upwork proposal library guide"](https://gigradar.io/blog/upwork-proposal-library-guide)
- `gigradar-upwork-funnel` [GigRadar "funnel / pipeline ops for Upwork agencies" (stage model + timed follow-up rules)](https://gigradar.io/blog/a-funnel-for-upwork-agencies)
- `attio` [Attio](https://attio.com/pricing)
- `gainsight` [Gainsight](https://www.gainsight.com/customer-success/)
- `churnzero` [ChurnZero](https://www.churnzero.com/blog/customer-health-score/)
- `vitally` [Vitally](https://docs.vitally.io/)
- `planhat` [Planhat](https://www.planhat.com/)
- `hubspot-cs` [HubSpot Customer Success workspace](https://blog.hubspot.com/service/customer-health-score)
- `salesforce-accounts` [Salesforce account plans](https://www.salesforce.com/sales/account-based-selling/)
- `clay` [Clay](https://clay.com/pricing)
- `close` [Close](https://www.close.com/pricing)
- `twenty` [Twenty CRM (open source, self-host via Docker Compose, Postgres/NestJS/GraphQL)](https://github.com/twentyhq/twenty)
- `folk` [Folk](https://www.folk.app/pricing)
- `hubspot-free` [HubSpot free CRM](https://www.hubspot.com/products/crm)
- `cold-reacher-verify` [Reacher check-if-email-exists (open-source email verifier)](https://github.com/reacherhq/check-if-email-exists)
- `cold-hunter-finder` [Hunter (Email Finder, Domain Search, Verifier)](https://hunter.io/email-finder)
- `roosts-tailscale-join-flows` [Tailscale node sharing, auth keys and the Windows MSI for a friend joining our tailnet](https://tailscale.com/kb/1084/sharing)
- `cr-grammarly-follow-up` [Grammarly: how to write a follow-up email](https://www.grammarly.com/blog/follow-up-email/)
- `cr-lemlist-cadence` [lemlist blog: follow-up cadence playbooks](https://www.lemlist.com/blog)
- `cr-calendly-scheduling` [Calendly help: scheduling and meeting requests](https://help.calendly.com/)
- `cr-proposify-proposal` [Proposify: how to write a proposal](https://www.proposify.com/blog/how-to-write-a-proposal)
- `cr-asana-project-proposal` [Asana: project proposal structure](https://asana.com/resources/project-proposal)
- `cr-freshbooks-payment-reminder` [FreshBooks: payment reminder email](https://www.freshbooks.com/hub/accounting/payment-reminder-email)
- `cr-bonsai-onboarding` [Bonsai: client onboarding](https://www.hellobonsai.com/blog/client-onboarding)
- `cr-honeybook-onboarding` [HoneyBook: client onboarding](https://www.honeybook.com/blog/client-onboarding)
- `cr-helpscout-phrases` [Help Scout: customer service phrases](https://www.helpscout.com/blog/customer-service-phrases/)
- `cr-hubspot-service-templates` [HubSpot: customer service email templates](https://blog.hubspot.com/service/customer-service-email-templates)
- `cr-podium-text-messaging` [Podium: SMS best practices for local businesses](https://www.podium.com/article/sms-marketing-best-practices/)
- `cr-close-call-voicemail` [Close blog: call and voicemail playbooks](https://www.close.com/blog)
- `cr-gong-call-openers` [Gong blog: call opener and follow-up research](https://www.gong.io/blog/)
- `cr-salesgravy-voicemail-scripts` [Sales Gravy: voicemail scripts that get calls returned](https://salesgravy.com/7-voicemail-scripts-that-get-your-prospecting-calls-returned/)
- `cr-kixie-voicemail-scripts` [Kixie: effective sales voicemail scripts](https://www.kixie.com/sales-blog/5-most-effective-sales-voicemail-scripts/)
- `cr-podium-text-templates` [Podium: text message templates](https://www.podium.com/article/text-message-templates/)
- `sales-hubspot-lifecycle-model` [HubSpot lifecycle stage model (person stage, deals separate)](https://www.sybill.ai/blogs/hubspot-lifecycle-stages)
- `psy-deposit-sunk-cost` [Booking deposit and no-shows: sunk cost (Arkes and Blumer 1985) plus the hospital deposit project (no-shows 9.1% to 4.3%)](https://doi.org/10.1016/0749-5978(85)90049-4)
- `psy-noshow-reminder-sequence` [Show-up rate: reminder sequence (SMS reminders RCT meta-analysis; Calendly and Reply.io no-show data)](https://www.cochrane.org/CD007458)
- `psy-peak-end-calls` [Peak-end rule (Redelmeier and Kahneman 1996) applied to service design (Chase and Dasu 2001, HBR)](https://doi.org/10.1016/0304-3959(96)02994-6)
- `sales-spin-selling` [Neil Rackham, SPIN Selling (Huthwaite; 35,000 sales calls studied)](https://www.huthwaiteinternational.com/)
- `sales-challenger-reframe` [Matthew Dixon and Brent Adamson, The Challenger Sale (CEB/Gartner; 6,000 reps studied)](https://en.wikipedia.org/wiki/The_Challenger_Sale)
- `psy-voss-labels-calibrated` [Chris Voss, Never Split the Difference (2016): tactical empathy, labels and calibrated questions](https://www.blackswanltd.com/newsletter/the-alternative-to-tell-me-more)
- `psy-voss-accusation-audit` [Chris Voss: the accusation audit (say the worst thing they may think first)](https://www.blackswanltd.com/the-edge/how-to-disarm-the-attack)
- `sales-spin-implication` [Neil Rackham, SPIN Selling (1988): Situation, Problem, Implication, Need-payoff questions (Huthwaite, 35,000 observed sales calls)](https://www.huthwaiteinternational.com/spin-selling)
- `sales-gong-talk-ratio-questions` [Gong Labs, talk-to-listen ratio (2025 analysis of 326K calls of 10 minutes or more)](https://www.gong.io/blog/talk-to-listen-conversion-ratio)
- `cr-belkins-follow-up-cap` [Belkins, sales follow-up statistics (7.53M emails, 2025)](https://belkins.io/blog/sales-follow-up-statistics)
- `cr-gong-follow-up-data` [Gong Labs, seven tips for the perfect follow-up email (304,174 emails)](https://www.gong.io/blog/7-tips-for-writing-the-perfect-follow-up-sales-email-according-to-science)
- `cr-dean-jackson-nine-word-email` [Dean Jackson, the 9-word email](https://deanjackson.com/blog/the-9-word-email/)
- `cr-hubspot-close-file` [HubSpot, close-the-file email template](https://blog.hubspot.com/sales/close-file-email-template)
- `acct-reschedule-missed-call` [Rescheduling a missed or moved call with a recruiter or hiring manager (The Muse, Workable, Indeed Employer Guide, Breezy HR)](https://www.themuse.com/advice/email-template-reschedule-job-interview)
- `acct-correction-after-wrong-email` [Correcting our own wrong or stray email to a recruiter, then asking for the next step (Rontar disregard-email samples, Coursera recruiter follow-up samples)](https://www.rontar.com/blog/please-disregard-my-previous-email/)
- `acct-partner-list-share-or-buy` [Asking a partner or vendor to share their full list or data export, and for a quote to buy or license the whole list (Fyxer partnership templates, Maestro Labs quotation email samples)](https://www.fyxer.com/blog/partnership-email-templates)
- `acct-business-request-email` [Routine business email to a vendor, platform or partner: a support or account-change request, a thank-you that carries one question, a status question (Hostinger business email examples, Grammarly professional email examples)](https://www.hostinger.com/tutorials/business-email-examples/)
- `acct-follow-up-after-silence` [Following up after silence from a recruiter or hiring manager (Ask a Manager, The Muse with a former recruiter)](https://askamanager.org/2013/10/what-to-say-when-following-up-on-a-job-interview.html)
- `acct-thank-you-after-interview` [Thank-you note after a call or interview with a recruiter or hiring manager (The Muse, Robert Half)](https://www.themuse.com/advice/heres-a-great-interview-thank-you-note-template-thatll-work-for-just-about-anyone)
- `acct-scheduling-slots-and-time-zones` [Scheduling etiquette with a recruiter: two or three slots with time zones, versus a booking link (Workable, Adobe Acrobat guide, Calendly, LinkedIn Talent Solutions)](https://resources.workable.com/?p=16386)
- `acct-client-check-in` [Client check-in emails: one specific question tied to their work (Hunter customer check-in templates, Yesware)](https://hunter.io/templates/sales/check-in)
- `sales-jolt-indecision` [Dixon and McKenna, The JOLT Effect (2022): 2.5M recorded sales calls](https://www.penguinrandomhouse.com/books/690653/the-jolt-effect-by-matthew-dixon-and-ted-mckenna/)
- `roosts-referral-ask` [Schmitt, Skiera and Van den Bulte, 'Referral Programs and Customer Value', Journal of Marketing 75 (2011)](https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/Schmitt-Skiera-vandenBulte-2011-Referral-Programs-Customer-Value.pdf)
- `roosts-upwork-safe-review-ask` [Upwork feedback rules plus Cialdini consistency](https://www.influenceatwork.com/7-principles-of-persuasion/)
- `acct-success-plan-single-source` [GitLab Handbook, CSM Success Plans (one work item per request or workstream; the plan is the single source of truth per account)](https://handbook.gitlab.com/handbook/customer-success/csm/success-plans/)
- `acct-health-red-yellow-green` [Account health rating: GitLab Handbook health triage (Green, Yellow, Red with named signals) plus HubSpot health score inputs](https://handbook.gitlab.com/handbook/customer-success/csm/health-score-triage/)
- `acct-executive-review` [GitLab Handbook, Executive Business Reviews (outcomes and ROI review with the account, prepared from the success plan)](https://handbook.gitlab.com/handbook/customer-success/csm/ebr/)
- `pcrm-monica-contact-schema-and-markdown-brief` [Monica main branch: contacts, contact_rhythms, life_events, reminders, relationships migrations and the ExportContactMarkdown document (monicahq, date read 2026-12-11)](https://github.com/monicahq/monica/blob/main/database/migrations/2026_08_09_000007_create_contacts_table.php)
- `pcrm-monica-mcp-agent-read-tools` [Monica MCP server: contact tools, annotations and call audit table (monicahq, date read 2026-12-11)](https://github.com/monicahq/monica/blob/main/docs/MCP_ANNOTATIONS.md)
- `pcrm-twenty-person-timeline-model` [Twenty standard objects: Person, Note, Task, TimelineActivity, Message entities (twentyhq/twenty, date read 2026-12-11)](https://github.com/twentyhq/twenty/blob/main/packages/twenty-server/src/modules/person/standard-objects/person.workspace-entity.ts)
- `pcrm-attio-interaction-attributes` [Attio People object and interaction attributes (Attio, date read 2026-12-11)](https://attio.com/help/reference/managing-your-data/enriched-data.md)
- `pcrm-dex-keep-in-touch-and-mcp` [Dex keep-in-touch rule and Dex MCP server tool list (Dex, date read 2026-12-11)](https://getdex.com/docs/workflows/keep-in-touch)
- `pcrm-sivers-database-of-people` [Why you need a database (Derek Sivers, 2018-02-09, date read 2026-12-11)](https://sive.rs/dbt)
- `jp-tally-forms` [Tally forms (free tier)](https://tally.so/pricing)
- `jp-formbricks` [Formbricks (formbricks/formbricks): open-source forms and surveys, self-host](https://github.com/formbricks/formbricks)
- `jp-cap` [Cap (CapSoftware/Cap): open-source Loom alternative for async screen video](https://github.com/CapSoftware/Cap)
