---
artifact_type: note
type: source
role: video_transcript
status: active
version: 1.0
tenant: personal
created: 2026-09-11
updated: 2026-09-11
transcription:
  method: stt
  engine: mlx-whisper
  model: mlx-community/whisper-large-v3-mlx
  language: en
  duration_seconds: 402
  timestamps: true
source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2159184305/posts/2198130055"
synthesis: "[[README|Synthesis]]"
tags: [ai-assisted-agency, client-ascension, transcript, machine-transcribed, ai-development-workflows]
---

# 428 - BONUS AI Dream 100 Machine — Transcript

> Machine-transcribed by mlx-whisper `mlx-community/whisper-large-v3-mlx` from `_sources/428 - BONUS AI Dream 100 Machine/audio.m4a`.
> Proper nouns and the course's coined terms are the likeliest errors; check the source before quoting.
> For the curated synthesis of this lesson, see [[README]].

---

## [0:00]

**[0:00]** Hey, how's it going client ascension? Hope you guys are doing well. Wanted to record this super quick video to go over my dream 100 automated system or what I like to call my dream 100 machine. Now, the reason why I'm recording this now is because I showed this to Daniel James on one of his dream 100 calls. He freaked out, said this was one of the craziest things he's ever seen inside of one of his channels. He tagged me and I got a ton of different messages and questions. So figured I'd record this quick video going through what this thing is and how it was built from a

**[0:31]** very high level for a little bit of background. This dream 100 automation is for the ads in funnel space. This specifically will spin up a funnel with the ads and then also publish my landing page that the prospects will get. This is in place of a gamma doc. So that's essentially what this thing does. This is the homepage. This is the Kanban where I'll put my new dream 100 prospects in. And I'll be able to track them and we'll get into this a little bit more in a second. So say I want

**[1:02]** to create a new dream 100. Essentially what I would do is go to the prospects website and I'd gather this information. Keep in mind, I'm sure that this also can be automated and we could use agents to actually do all this stuff or even just scrape the page to get all this info. But for now, I'm just manually entering it. So put in the point of contact, business name, website, LinkedIn. URL, put in their logo, put in the positioning and then a little bit of client research here based on their about section. Something else that I added that was pretty cool is I can actually find emails

**[1:38]** based on their website and their name. It will dynamically look them up on their website and boom, it pulled this back. So now what I'll do at this point, I have all this information. I'm going to click generate 10 ads and build page. And it's going to say I added this client and I can view the Kanban. So we will go back there and you will see now the funnel is deploying. The live page is deploying. Both of these things actually auto deployed to GitHub and then Vercel. And you can actually check out the live page here that was built on my computer. And this was all done in seconds. And you'll see here this is just kind of the draft

**[2:13]** before everything is actually filled out. But this is where the looms going to go. This is the this is going to be the note that was built. This is going to be the whole gamma doc here. This is going to be where the funnel is going to go. When it generates it takes about you know a minute or two to do and then it's gonna put in the adds here once those are generated and actually what all do is I've created this based on it client that I've already sent us on so you can see a full one built out so will view this live landing page and you'll see how this thing was done.

**[2:44]** This is essentially the result that I would've gotten but I want to make you guys wait so have everything here I always record about a five minute Loom video going through the hot Robert 댓 geme You're gonna see all this then you're gonna see the actual quiz funnel that was generated on autopilot I'll get into that in a second. You'll see all of the different sections here Then you'll see the ads that were generated here super beautiful And then I'll show you really quick what was actually built So this is the full quiz funnel that was built on autopilot

**[3:17]** Essentially, I can spin these up and you know seconds now that I have this all so I'll put in all this information here boom boom and Essentially all this was built on autopilot and yeah, so I'm able to send these documents out You know within minutes now when this would have taken, you know an hour plus in the past So this is it from a very high level something else that I've just introduced is a dashboard so that I can view metrics Some of these things are a little skewed. I'm still working on these

**[3:47]** However, what I will say is, you know, it's a great way to track my metrics Something else that I have on here is I do have Notifications so when somebody views one of these Documents it actually shows me that there's viewers something I'm working through right now is I'm getting a lot of data center slash cloud IP Visits which I'm working on filtering out. But yeah, this is the system from a very high level This is all going to populate in here and I can track follow-ups and everything like that So how was this system built? Well, the system is built on cloud code primarily. That's what I used to build out all

**[4:25]** eggs Inside of Claude code So you'll see that this actually appear is a localhost build But the pages are actually deployed tuber sell So that clients can see them So you'll see when I go to here You'll see the funnel is live and the live page is live here So if we click on that You'll see that these are hosted So the Claude code this instance here of this dashboard is local on my computer in Claude code I have it spun up so that when I publish these things, they go actually live onto Vercel.

## [5:00]

**[5:00]** And the way that I actually went ahead and created these is I went ahead, I had a cloud code instance, and I had, first of all, a template of what I wanted to be built. So I had this quiz funnel here. I already had this built out. So step number one is to build out what you're trying to build out. First, start off with that. So you have a template to tell AI to fill in. After that, what I did is I fed it my GammaDoc. So I fed it my GammaDoc to give me this sort of document for this page here.

**[5:33]** And essentially what I did is I said, hey, here is this funnel that I want you to replicate. Here is this GammaDoc that I want you to replicate. I want you to build a system so that when I give you all of these different parameters here under new business, when I give you things like the name, when I give you the business name, the email, website, LinkedIn URL, I want you to dynamically spin up the funnel here. And then I also want you to dynamically spin up this page here. So this all happens in the background.

**[6:05]** And then I also want a UI on top of this so that I can track my client's progress. Something else that I have inside of here is I have it so that I can actually go ahead and edit these pages. So this is fully built out so I can go in and edit and add new clients. So you really can go in and plug in. You can play with this thing all that you want. But what I will say is this is able to be automated. And there's a lot of small things on the back end that I can spend hours talking about. But I wanted to give you a overview from a very, very high level just so you could see what this thing is and understand what technologies it was built on.

**[6:40]** All right. Thanks, guys.
