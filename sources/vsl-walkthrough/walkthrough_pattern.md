# The walkthrough body pattern to copy, with a worked example

Prior art: copy-fazio, saraev-upwork-loom, uphunt-video-proposal-script, loom-video-prospecting-demo. Written 2026-11-30 by the Architect. Built only from `fazio_walkthrough_lines.md`, `outside_walkthrough_sources.md`, `upwork_video_proposals.md`, `loom_demo_scripts.md` and `pace_and_cursor_flow.md` in this folder. Every line below names the source lines it copies. Nothing is invented; where a point is our inference it says so.

Scope: the AI-voice part of a 45 to 70 second video that follows a founder-recorded intro of about 15 seconds. The intro ("I noticed X, so I made you Y, so that you can Z", Fazio first-line formula) is out of scope and unchanged.

## Why this exists
The first version of the body was written from the build's own facts and read as a parts list (library names and version numbers). No source in the kit, Fazio or outside, names a library or a version in a prospect video. Every proven walkthrough talks about the client's ask and outcome in the client's own words, shows one thing at a time and says why it helps them. The only tool names appear inside a step the client asked for, with a reason (Saraev, below).

## The template (8 lines, about 95 words)
Line numbers are for the body only. Each row: what is said, the source lines it copies (two or more where they exist), and the cursor script.

| # | Say | Copies | Cursor and screen |
|---|---|---|---|
| 1. ASK, 15 to 20 words | "You asked for [their outcome, using their words from the post]. Here it is, running." | Saraev Loom 2, 43:37 "I know you're looking for somebody to help you with [their phrase]"; Fazio 121 [5:46] "you're looking to have this built. This is how I was thinking about going at it"; UpHunt hook names the project they posted; Elliott 9:00 to 10:48 feeds the client's situation back in the first lines | App first screen. Cursor at rest, no movement, while the sentence is spoken. |
| 2. SHOW ONE, 8 to 12 words | "[Their customer or user] [does the thing the post describes], and this is what happens." | Atlassian Loom prospecting: type a realistic visitor question live and show the answer; Fazio 071 line 92 "the first thing that we've done for you is ..."; Saraev 44:28 "you finish a scan, we attach that to ..." | Cursor travels to the control as the verb is spoken, arrives before the noun, rests 0.3 to 0.5 s, then clicks. Hold the changed screen 0.5 to 1 s before the next line. |
| 3. WHY, 10 to 14 words | "It [how, in their words], so [their outcome]." | Fazio 071 lines 92 to 96 "The reason why ... work so well is ... it will help your ..."; Fazio 071 line 142 "I'm explaining why I'm doing things. I'm not asserting it."; Saraev 44:22 "my whole goal with systems like this is to ensure that they're maintainable" | Cursor still, resting on the result. No motion during this sentence. |
| 4. SHOW TWO (maximum two items on the app), 6 to 10 words | "[Second thing from the post], [state of it]." | Fazio 072 line 100 "It must be a maximum of two value shots"; UpHunt block 2 "name one specific thing" | Same glide, rest, click, hold as line 2. |
| 5. DIAGRAM BRIDGE, 8 to 12 words | "Behind the screen, [message or input] comes in and [first step]." | Fazio 121 [6:17] "go over each bubble quickly ... this is how I'm thinking about it"; Saraev 44:28 to 46:35 walks steps in the client's order: trigger, parse, match, create, notify | Switch to the diagram tab. First element highlighted as it is named; the others dimmed. |
| 6. DIAGRAM STEP, 10 to 14 words | "[Their step word], then [what happens], and if [it goes wrong], [what the client sees]." | Same two; Fazio 121 [6:17] "you've effectively started the job before you're hired" | Cursor moves to the next element as it is named; one element active at a time; rest 0.5 to 1 s after each. |
| 7. DIAGRAM END, 8 to 12 words | "[Outcome the client gets], [how they can see it]." | Saraev 46:35 "we could simply notify the client ... of the thing that we just generated for them"; Fazio 071 line 134 next steps after the last item | Cursor ends on the last element of the diagram and stays. |
| 8. CLOSE, 16 to 20 words | One question about their need, then "Reply here and we'll set up a call." | UpHunt close 1:00 to 1:15, one choice question; Fazio 121 [4:12] "reply to my proposal so we can schedule a call and get this solved"; Fazio 278 line 44 close; Saraev "I'd love it if you replied. Maybe we could set up a call." | No cursor movement. Hold on the diagram. |

Rules carried by the template, each traced:
- Name the client's ask first and in their words (Saraev, Fazio 121, UpHunt, Elliott).
- After each thing shown, one sentence of why it helps them (Fazio 071 lines 92 to 96, 142).
- At most two shown items on the app (Fazio 072 line 100).
- No library names or versions. No source has them. Allowed only: a tool the client named in the post, inside a step, with a reason (Saraev, Mistral OCR line).
- No "most ideal candidate", no borrowed proof, no price, no contact outside the platform (Fazio-applied rules; the lesson 121 oversell lines are not copied).
- No line that could be said unchanged about any client (Fazio-applied rubric item 6). The previous closer "This is a perfect match for what you posted" fails this.

## Pace
Measured, same method (caption or render words over seconds):
| Source | wpm |
|---|---|
| Saraev Loom 2, 239 s | about 263 |
| Saraev Loom 1, 248 s | about 255 |
| Elliott, 68 s | about 229 |
| Job 7032 AI voice, 153 words over 41.6 s of speech (render timeline) | 221, with the closing row at 299 |
| Fazio planning rate (lesson 055 line 88) | 140 |
| Presentations scored 8 or higher, 32,809 samples (VirtualSpeech) | median 138 |
| Slower for new information (E-learning guidance, aphasia study, as summarised in `pace_and_cursor_flow.md`) | 120 to 150 |

The proven human videos are fast, but they are a person freestyling; the founder reviewed the AI voice at 221 wpm and said it was too fast. His words win over the human examples.

Target: 130 wpm of speech (range 125 to 135), at most 95 body words, a 0.6 s pause between lines (0.5 to 1 s after an on-screen action, Clueso), generated one line at a time and stitched with measured silence (ElevenLabs pause guidance). Budget: 95 words at 130 wpm is 44 s, plus 7 pauses of 0.6 s is about 48 s; with a 15 s intro the video is about 63 s, inside 45 to 70. This is arithmetic from Fazio's 140 and the measured sources, not a sourced optimum (`pace_and_cursor_flow.md` says so too).

## Cursor script in one paragraph (human flow)
Inferred from `pace_and_cursor_flow.md` (Clueso, Packt, Podfeet, Screen Studio, Fitts) and Fazio 121 "each bubble quickly"; no source measured it on a real demo, so treat it as the best available, not proven. The cursor sits still while the line that frames the screen is spoken. It leaves for the next target just before the word that names it, on a curved path that eases in and out (about 1.3 to 2 times slower than a working user, Fitts), rests 0.3 to 0.5 s on the target, clicks, then holds the changed screen 0.5 to 1 s before the next sentence starts. It never wanders while a key sentence is spoken. On the diagram one element is active at a time.

## Worked example: job 7032 (a post asking for a system that replies to customers on Instagram and WhatsApp and gives them information about the poster's services)
Only facts from that job's package: the post text, the app screens named in its action script (Conversations, Channels, Service Notes), the architecture (customer message in, drafted from service notes, checked, one retry, handoff to a person, sender, reply log) and the letter's own question.

### Before (what the fleet wrote; 153 words; 221 wpm measured)
> You want a system that replies to customers and gives them information about your services. It's React 19.2.5, so this screen changes without a full page reload. The build sets Vite 8.0.8, the tool that packs the app for browsers. Open Conversations and you see each customer's replies on Instagram and WhatsApp. Open Channels and you see Instagram and WhatsApp marked connected, ready to answer. Service Notes holds the services, hours and answers each reply is built from. Each chat message comes in encrypted over HTTPS, and Zod 4.3.6 rejects bad shapes. A reply that fails the services check gets one retry, then it's handed to a person. Approved replies go out on Instagram and WhatsApp. PostgreSQL logs each one with its question. This is a perfect match for what you posted. Feel free to respond to my proposal and we can set up a quick call to get this solved for you.

Faults against the pattern: two lines name a library and a version (no source does); the app shown is described by what it is built on, not by what it does for them; no why-line after any screen; the diagram lines list parts (HTTPS, Zod, PostgreSQL) instead of walking the client's steps; the closer is generic.

### After (95 words, about 48 s at 130 wpm)
| # | Line | Screen and cursor |
|---|---|---|
| 1 | You asked for customer replies on Instagram and WhatsApp, with answers about your services. Here it is, running. | App first screen, cursor still. |
| 2 | A customer asks a question, and this is the reply. | Glide to Conversations, rest, click, hold on the reply. |
| 3 | It answers from your service notes, so it matches what you offer. | Glide to Service Notes, rest, hold. |
| 4 | Instagram and WhatsApp are both connected. | Glide to Channels, rest, click, hold. |
| 5 | Behind it, each message gets a draft from your notes. | Switch to the diagram; first element lit. |
| 6 | A failed check gets one retry, then a person takes over. | Cursor to the check, then to the handoff; rest after each. |
| 7 | Approved replies go out and are logged for your team. | Cursor to the sender, then the log; stay. |
| 8 | Do you need replies sent without a person checking first? Reply here and we'll set up a call. | No movement; hold on the diagram. |

Line trace: 1 = template 1 (the post's own words); 2 = template 2; 3 = template 3 (the diagram's own detail "answers from service notes"); 4 = template 4 (Channels screen); 5 to 7 = template 5 to 7 using the architecture file's own step names; 8 = template 8 with the question taken from the letter text already written for this job.
Not used, because they are not facts of this package or no source supports them: any leads-in-a-spreadsheet claim (the post asks for it, the package does not show it), any price or budget line, any library or version.
Word count 95 including the closer; body time about 44 s of speech plus 4 s of pauses.
