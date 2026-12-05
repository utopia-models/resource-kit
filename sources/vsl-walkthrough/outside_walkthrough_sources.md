# Outside sources for the walkthrough body of a short personalised demo video

Prior art: saraev-upwork-loom, uphunt-video-proposal-script, loom-video-prospecting-demo, copy-fazio. Written 2026-11-30 by the Architect. Public-source material and our analysis only. Quotes are short and attributed; everything else is summarised. Longer research notes from the same pass are alongside: `upwork_video_proposals.md`, `loom_demo_scripts.md`, `pace_and_cursor_flow.md`.

Outcome labels: MEASURED (counted by a named party, n stated), CLAIMED (the author says it, no data shown), UNKNOWN (no outcome stated).
Pace labels: wpm computed by us as caption words divided by caption seconds from YouTube auto-captions (about plus or minus 10 percent).

## Verdict first
- Nobody publishes a measured result for a specific sent walkthrough video. The strongest numbers are GigRadar's (n = 133,872 proposals) and they test offering a Loom, not the video itself.
- Only five real, spoken, sent-or-recorded videos with transcripts were found (two by Nick Saraev, one by Michael Elliott, one script by Ryan Ramshaw, one weak counter-example). None shows a built app over an architecture diagram.
- The nearest match to "I built this for you, here is how it works" is Saraev's second Loom, which walks a flow he drew from the client's own requirement list.
- No proven example names a library or a version. Saraev names tools only inside a step the client asked for, with a reason.
- The real human videos run 229 to 263 wpm. Our AI voice on job 7032 measured 221 wpm and the founder said it was too fast. His words win: do not copy the human rate (see `walkthrough_pattern.md`).

## The sources
| # | Source and link | Who and result | Length and pace | Walkthrough wording (short quotes) | Screen |
|---|---|---|---|---|---|
| 1 | Nick Saraev, "Watch me send Upwork apps & generate leads (real Loom vids)", [YouTube](https://www.youtube.com/watch?v=1Jn0gSxlT30) at 43:37 to 47:36 (Loom 2, digital mail scanning job) | Saraev, agency owner with a large channel. Outcome UNKNOWN (he says at the end he will see how it lands). | 239 s, about 1,050 words, about 263 wpm | Opens on their ask: "I know you're looking for somebody to help you with digital mail scanning and distribution." Then "I just whipped this up for you a moment ago." Walks the flow in the client's step order: "you need some sort of trigger for the new scan, right?", "we need to parse out the document", "notify the client". Names one tool inside a step with a reason: "extraordinarily high quality". Close: "I'd love it if you replied. Maybe we could set up a call." | His own typed step list copied from the post, then a drawn flow, walked left to right |
| 2 | Same video at 23:59 to 28:07 (Loom 1, GTM job) | Same | 248 s, about 255 wpm | Mostly his credentials and past campaigns; the weaker pattern: "I consider myself one of the foremost GTM engineers" | Board and campaign tables |
| 3 | Michael Elliott, "The Upwork Proposal System I Used to Make $500k (Live Applications)", [YouTube](https://www.youtube.com/watch?v=zvZLonQGXDY) at 8:40 | Elliott, Google Ads freelancer. CLAIMED large Upwork earnings and a 60 to 70 percent response rate for the method (illustrative, he halves it himself). Per-video outcome UNKNOWN. | 68 s, 260 words, about 229 wpm | Feeds the client's problem back in their words in the first lines; ends "Drop me a message. I will go through the landing pages with you." | Starts the recording on the client's job brief page and speaks from it |
| 4 | Ryan Ramshaw, ["How Loom Videos Got Me $10K/Month on Upwork in 47 Days"](https://www.youtube.com/watch?v=FZlS5nGJ37o) | Freelancer. CLAIMED one $4,000 a month client from a Loom and over a thousand sent. | not measured | Dictates proposal line one at 9:16 to 9:30: "Hey, client name. I made you a personalized ... Loom video ... check it out", link directly under it, then a personal P.S. | Screen recording over the client's job post, small face bubble bottom left |
| 5 | Fazio course lessons 071, 072, 121, 278 | See `fazio_walkthrough_lines.md`. Outcome CLAIMED, tiny counts. | lesson 121 timestamped | Item, what it is, why it helps them, repeat, one close | Document or flow chart walked one element at a time |
| 6 | GigRadar, [Upwork reply-rate analysis](https://gigradar.io/blog/upwork-proposal-template-reply-rate) | Vendor, MEASURED: 133,872 proposals; offering a one-minute Loom +3.7 points over a 7.45 percent base (n = 1,892). Does not test an attached video. | n/a | "Happy to send a 1-minute Loom with my approach." | n/a |
| 7 | UpHunt, [video proposals article](https://uphunt.io/blog/upwork-video-proposals-loom-reply-rates-2026) | Vendor, CLAIMED, no sample size. | 60 to 75 s in four blocks | Hook names the project, react names one thing you see, plan in three steps, close with one choice question | Switch to the client's own material |
| 8 | SmartRemoteGigs, [example proposal](https://smartremotegigs.com/upwork-proposal-example/) | Blog, CLAIMED one contract won, not tied to the video | 60 s: 0 to 10 s opener, 10 to 40 s screen, 40 to 60 s close | "I watched your job post ... and I wanted to walk you through how I'd approach it." | Screen share |
| 9 | Atlassian Loom, [video prospecting](https://www.atlassian.com/blog/loom/video-prospecting) | Vendor. Intercom reply rate +19 percent, vendor-cited, no base. | under 3 min | The demo is built for the prospect's site and the viewer types a real question into it | The prospect's own site with the tool inside it |
| 10 | Counter-example: a designer's Upwork video, [YouTube](https://www.youtube.com/watch?v=2w205qRH7vw) | UNKNOWN | 180 s | Walks the parts the post listed ("cost and timeline and portfolio and design process") without naming a client problem | Portfolio screens |

Rejected: pages with no real example or no outcome (generic template pages, vendor "reply rate" tables with no sample, pages behind a login).

## What each real sentence is doing (from sources 1, 3 and the Fazio desk loom)
1. Name their ask in their words (Saraev 43:37; Elliott's first lines; Fazio 121 at 5:46).
2. Say it exists and show it running (Saraev "I just whipped this up for you"; Fazio 121 at 6:17 "you've effectively started the job").
3. Per element: one sentence for what it is in their step names, one sentence for why it helps them (Fazio 071 lines 92 to 96; Saraev "my whole goal with systems like this is to ensure they're maintainable").
4. Tools: only inside a step the client asked for, with a reason, never a version.
5. Close: one next step (Saraev "reply"; UpHunt one choice question; Fazio 278 a call at an exact time).

## Gaps (not found, so not claimable)
- A measured reply or hire rate for one specific sent walkthrough.
- A published video of a built app plus an architecture diagram.
- Cursor behaviour in any real example (captions cannot show it; see `pace_and_cursor_flow.md` for guidance and what is inference).
