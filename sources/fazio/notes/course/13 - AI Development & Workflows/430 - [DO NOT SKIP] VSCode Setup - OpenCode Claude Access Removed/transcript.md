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
  duration_seconds: 500
  timestamps: true
source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2159641070/posts/2195972876"
synthesis: "[[README|Synthesis]]"
tags: [ai-assisted-agency, client-ascension, transcript, machine-transcribed, ai-development-workflows]
---

# 430 - [DO NOT SKIP] VSCode Setup - OpenCode Claude Access Removed — Transcript

> Machine-transcribed by mlx-whisper `mlx-community/whisper-large-v3-mlx` from `_sources/430 - [DO NOT SKIP] VSCode Setup - OpenCode Claude Access Removed/audio.m4a`.
> Proper nouns and the course's coined terms are the likeliest errors; check the source before quoting.
> For the curated synthesis of this lesson, see [[README]].

---

## [0:00]

**[0:00]** Okay, welcome to the Cloud Code course. Now, this is a video I'm recording actually after I finished the rest of the modules because, as you probably know, AI news and updates and changes have been happening at a rapid pace in recent weeks and months. Nowadays, it seems that, you know, even within 24 hours, a method that worked before will not work the next day, or there's a new update or a new feature, something like that. So what happened with this course is that I instructed

**[0:30]** everyone to use the OpenCode IDE as their main driver for accessing Cloud Code. The OpenCode IDE is still very, very good and I use regularly, but there is a major update that happened in the past, I'd say, 48 hours or so over the weekend or so, and that is that Cloud has pulled support for using its subscription within the OpenCode IDE. You can still access Cloud using the API key, which is significantly more expensive, but your own Cloud subscription will not work. So as a result, I'm not going to re-record all the videos. It still works the exact same way as

**[1:05]** the alternative I'm going to show you now. We need to use a different IDE and I'm going to break that down in a moment, but follow the exact same methods that are outlined in the video and you'll be totally fine. And now I'm going to run through setting this up with a different IDE. So what we're going to be using is going to be Visual Studio Code. Now, why am I more confident this will not suffer the same fate? Well, for a few different reasons. Visual Studio Code has been around for quite a bit longer and is made by Microsoft and is largely supported by all the AI coding models out there. The way you access Cloud via this is not by a built-in system, but by a extension made by

**[1:41]** Cloud themselves. So I don't expect that they will remove support for that anytime soon. Also, you can very easily access the official Cloud code harness via the terminal in VS Code, meaning that that 100% will never lose access because you are still using the Cloud product via VS Code. So the reason this is happening, I think, is that Anthropic really wants to crack down on people using their models outside of their own apps. This wouldn't be a major problem except for the fact that the Cloud desktop app sucks ass and Cloud code runs in the terminal, which most people are scared of. So instead, we're going to show you how to set this

**[2:14]** up via Visual Studio Code. I don't expect this to change anytime soon in terms of not being able to access Cloud via VS Code. It should be totally fine. If that does happen, I'll make a new video. But for now, let's get started. So you're going to go to the link in the description, which is for Visual Studio Code, code.visualstudio.com. I'm on Mac, so we're going to download from Mac OS, but there is obviously support for Windows and other platforms out there. So we're going to walk through the actual install here. I've purposely uninstalled VS Code, so I can install it here with you guys now.

**[2:46]** So we're going to open the download link, and we're going to drag this into our applications. And then I should be able to type Visual Studio Code. Still copying. All right. Now we're going to open. Visual Studio Code is supposed to be found in your applications folder.

**[3:33]** Just going into applications. Click Open. And let's get rid of this by doing File. Object. Great. OK. So this is Visual Studio Code. Now as you can see on the right here, they have their own chat style situation here. You can choose the different... Agents and models and things like that. But we're not going to use that. We are going to use Claude within Visual Studio Code.

**[4:05]** So how do we do that? We're going to go over to the left here to the bottom of these five icons. And we're going to click Manage Extensions. Then here, we're simply going to type in Claude. And you'll see here the first one, Claude Code for VS Code, as you see, is actually the creator is Anthropic themselves. This is why I'm more confident this will not be affected by any updates. We're going to click Install. We're going to trust the publisher and install. There we go. It actually has a walkthrough then explaining to you how to use this.

**[4:38]** Right. But you can see basically up here now we have a little Claude Code symbol. And before we go through and click that, what we're going to do is we're going to go over here to the search and click the little settings gear here. We're going to go into settings. And we're going to turn on this first one. And we're going to go into settings. And we're going to turn on this first one. Allow dangerously skipped permissions. Right. That's the only thing we need to set up. That is the this allows us to basically use Claude without having to constantly approve every single thing that it wants to do. Right.

## [5:09]

**[5:09]** So that's the only setting we need to change. And now we can click the little Claude button. And we can actually close this here. And we should be good to go. Now, I don't know if I need to log in. We can just check. There we go. So we click slash login. We're going to use our Claude.ai subscription. We're going to click this. It'll ask us to open this website. Open. It'll bring you to a page like this. It might ask you to sign in. If you're not signed in, I'm signed in already. So I just click authorize. And we're all good.

**[5:39]** We're now logged in. I just type test. There we go. We're good to go. So quick explainer then of Visual Studio code. I'm going to close this settings pane. We've got Claude on the right here. And over here in the left, we have our file explorer. As you can see, this has not yet opened a folder. So if I click open folder, I can go to our Claude workspace that we'll set up in the second part of the video. And click open. And I'll click yes, I trust the authors.

**[6:11]** And now over here, we can just go to Claude code. And Claude code is now running here. In order to turn on the bypass permissions mode so it doesn't keep asking you to approve things, just click down here. And click bypass permissions. You can also set the effort level for the thinking. I just set that to max or high. And you're good to go. Now you can operate inside this folder and this project as you would normally in open code.

**[6:41]** But you've got Claude set up here. Now later on the video, I talk about using other AI providers like Kimmy Code and Minimax. Some of these are extensions pre-made. So if I go to extensions and I type in Kimmy. You can see here there's one from Moonshot AI themselves. We're the makers of Kimmy Code. And we can click install. And trust publisher and install. And it'll take a moment. And then over here in the left, you can actually see we have a little Kimmy Code icon. And if I click that, here we go. It'll take a few seconds to start up.

**[7:12]** And then we'll have access to Kimmy Code, which is an alternative model to Claude code that is much cheaper. Also within our projects. Now Kimmy Code is set up. So a lot of this might not make sense to be talking about these different models and things like that. Because you haven't watched the rest of the course yet. So what you need to do is go through, watch the rest of the course. See how I use open code. And have VS Code set up and installed, ready to go. And follow the same steps that I follow using open code using VS Code. It's very similar. You're literally only going to be opening folders and using Claude code or one of the alternatives to perform certain actions instead of workflows and things.

**[7:49]** So simply follow through with that. And you should be good to go. Any questions, please come to my calls. I'm happy to go through all this with you guys on our weekly Q&A's and the AI Automations call. And yeah, this is the basic idea behind it. Again, this is very annoying. Should have happened. Open code should work. But unfortunately, Anthropic has been getting very, very strict lately. So hopefully we won't face this again in the future. And we should be safe now using VS Code as our primary IDE. So let me know if there's any issues. And I'll see you guys in the next one.

**[8:19]** Peace.
