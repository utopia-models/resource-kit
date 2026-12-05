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
  duration_seconds: 319
  timestamps: true
source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158842981/posts/2189336010"
synthesis: "[[README|Synthesis]]"
tags: [ai-assisted-agency, client-ascension, transcript, machine-transcribed, model-ai-automation]
---

# 319 - WORKFLOW AI Customer Onboarding Automation — Transcript

> Machine-transcribed by mlx-whisper `mlx-community/whisper-large-v3-mlx` from `_sources/319 - WORKFLOW AI Customer Onboarding Automation/audio.m4a`.
> Proper nouns and the course's coined terms are the likeliest errors; check the source before quoting.
> For the curated synthesis of this lesson, see [[README]].

---

## [0:00]

**[0:00]** What's up guys, Lucas here. So today I'm going to be going over the AI client onboarding agent. This is going to be useful regardless of what type of agency you run. Essentially, what it's going to allow you to do is input the client details, get their information, turn it into tasks inside of your Go high level, and add your client to Slack along with a welcome email. So as usual, let's break down what you're going to need to have set up for this and what each node does. So first of all, you're going to have to have Go high level set up. You're going to want to watch the video I break down in the N8n course where I tell you exactly how to sort of

**[0:31]** Go high level as it is a little bit complicated to connect Go high level to N8n. So we're going to make sure that's done. You want your Google Drive set up. As mentioned in other previous videos, if you're self-hosting, you'll use the Google OAuth method, which I break down in another video. And if you are using N8n Cloud, you will simply just log in with Google. Then you will need OpenRouter, your OpenRouter API key for all of our AI agents, as we've talked about in other videos. And you will have to have Slack. So if you're using Google Drive, you will need to have Slack set up and Gmail. So the way this works is it's a simple form input. This is your client

**[1:03]** onboarding form. Now you need to put in the client name, the client's email, their company name, their website, and then you have a choice of either uploading a PDF proposal or a scope document that you may have created for what you're going to do for the client, or just filling out here client information and tasks. So this is going to be input very briefly, just, you know, going to do this, this, this, and this. Then once that's submitted, it will check to see if we have uploaded a PDF proposal. We'll get the information from there. If not, we'll go directly to creating the main client folder inside of your client's folder in Google Drive. So as I mentioned

**[1:36]** before, you always need to have a client's folder in Google Drive. That's the way a lot of these workflows are set up. We look for the client's folder in there. Then we're just going to rename the folder ID. This is just taking the ID of the folder and naming a Drive folder ID. Then we're going to create the contact in your Go high level CRM. And then if this is again, is checking if we have uploaded a PDF or not, or if it's just coming directly from what your input here in client information and tasks here, I'll put some basic information using myself as an example, just said paid 50% of $10,000 starting fee, creating new website and BSL for them,

**[2:11]** setting up funnel for them, setting up Google Analytics for them, need to get Google account login details, need to write copy documents based on their current products. Then this will check to see if we've uploaded CSV. If we haven't, it'll run this agent. And if we have, it'll run this agent. The next thing we're going to do is going to create a number of tasks based on the provided information. So you can see credit client payment schedule, request Google account access, create website project beef product analysis review, BSL script outline, initial copy framework, website wireframe design, it's going to break down all the things you're gonna have to do for them. Then

**[2:44]** we're going to split this out. And we're going to send it to a loop agent. What this does is going to our loop tool is loop tool is going to create all of those things we see listed here all of these 26 or so tasks here. It is going to create them inside Go high level only we can see these and go high level in the 鬼 level. You're going to see here that we've created this tool for this project. We're going to go high level only we can see these and go high level is for our internal uh project management for each client and it'll also be for your team that are in go high level so that you can keep track of what needs to be done for each client so we'll create the tasks in there uh you can see it's created uh 25 of them in total um and then when it's done we're just gonna send it to aggregate

**[3:14]** just so we don't get a bunch of uh items going to our slack create channel sends one item and we're just going to create the channel with the client name so we just do the client name and then this is set to name it client name underscore channel so you can see their innovative underscore channel uh based on the company uh name they've input and then we post a message to that channel just saying big welcome to name we're excited to cover this project channel serves our central place for communication updates during the sale on throughout the journey next up checklist give off calls next steps we've got you covered let's crush it you can obviously change this to whatever you want

**[3:46]** um the only thing they have there is the name is the only variable we have in there uh so then we are going to send them a welcome email again you're going to want to edit this so uh obviously connect your gmail account this will go to the the email address you put in on the onboarding form welcome to agency name obviously put your name in there and then it has their name so welcome to innovative lucas and your onboarding is complete and then this message here you'll want to modify this a little bit too hi name welcome aboard uh your project works with us live uh you should receive the most of the following slack

**[4:17]** google drive next steps about any relevant documentation here google drive folder and then you've got their google drive folder linked let's build the space there uh schedule your onboarding call you're going to replace this with your calendar link obviously join the slack channel you're going to want to replace this url with your slack url uh this should work perfectly though this should be the channel id should be in there and then obviously put in your name uh name your agency and your title and your website and that will send the email to them so that's basically how it works uh again it's a form

**[4:47]** submission uh form looks like this you put in their name email company website and then either uh just description of the tasks and information about the client and then this will run and we'll uh basically create a folder in google drive add them to go high level create tasks for them add those tasks to to go high level create a slack channel send a message in that slack channel and send them a welcome email so uh hardest part about this program connected to dhl check out that video in the n8n module and hope this is helpful and i will see you in the next one peace
