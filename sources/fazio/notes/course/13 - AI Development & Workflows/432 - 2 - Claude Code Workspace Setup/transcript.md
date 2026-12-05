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
  method: host_captions
  source: "https://fast.wistia.com/embed/medias/dglqpenpz3.json#media.captions[0].text"
  language: eng
  duration_seconds: 418
  timestamps: false
source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2159641070/posts/2195708738"
synthesis: "[[README|Synthesis]]"
tags: [ai-assisted-agency, client-ascension, transcript, host-captions, ai-development-workflows]
---

# 432 - 2 - Claude Code Workspace Setup — Transcript

> Fetched from the host's own captions — **not** machine-transcribed.
> Source: `https://fast.wistia.com/embed/medias/dglqpenpz3.json#media.captions[0].text` (raw payload kept in `_sources/432 - 2 - Claude Code Workspace Setup/`).
> The source carried no timings, so this file has **no timestamps**. None have been inferred.
> For the curated synthesis of this lesson, see [[README]].

---

## Part 1

Okay. So in the first video, you've got OpenCode and Cloud Code set up. You've got your GitHub set up. It should be connected and good to go.

Now we are gonna actually set up your Cloud workspace. Now we could've done this in the first video, but I wanted you guys to get used to using Cloud and running your first few prompts at first. So now this is gonna be where you're going to continue to use Claude code ongoing, and this is the structure we're gonna use to organize all of our client information and projects and things like that. So if we go back to the Claude code prompt stock, which is linked below and was in the first video as well, You go to tab number eight.

You will see Claude workspace. As it says, this is your Claude workspace. It is a starter pack that includes the folder structure to follow and hooks to ensure that Claude operates the way it is meant to with this folder structure. You'll download the ZIP file below, place it in your documents folder wherever you keep work information, then you will extract the ZIP file, double click on Mac and right click or x or sorry.

Double click on Mac.

Then you'll extract the ZIP file, double click on Mac, or right click extract all on Windows. Then open the extracted folder in OpenCode by clicking the plus button in the sidebar and selecting your new extracted cloud workspace folder. After that, run the pomp below in OpenCode. So I have the, zip file downloaded, and then we're going to open this in OpenCode and run this prompt to get it all started. So here is my finder with my, Cloud workspace in my downloads folder. We're gonna double click it.

And you can see here the folder. Let's take a look at this very briefly before we move on to setting this up. You see we've got inbox, projects, areas, resources, archives, goals, Claude dot m d, hooks, and readme dot m d. And we've got a .claud

file here with a settings file. Now if you can't see this .claud and this .gitignore, that's okay.

You probably have files hidden on your computer. That's alright. On Mac, you're gonna press command, shift, and the full stop button or the period to show and hide hidden files. So you can see as I'm pressing the buttons here, these files are appearing and disappearing.

You don't really need to look at these, but it's just good to have an idea of what's in there. So inbox is where, the kind of short lived files are gonna live. You can drop any files in here, and then Cloud will sort them automatically. Projects is where your client information will be stored.

So you can see we've got here some sample of clients. Acme is one.

And then we've got in here a client dot m d with information about the client and then some, basic files in here showing read me, landing page, etcetera. These are all fake. These are just made for demonstration purposes. Same for Globex.

We got a client dot m d for this fake company and a website redesign projects. Right? So then we've got areas. This will include different areas of your work and different things like your, you know, goals and and the project setup and all that sort of stuff.

Resources where you can sort of things like templates or tutorials or information for Claude to use. Archives is where are where finished projects get moved to for reference later on. And goals are obviously where you set goals and things you want Claude to do and the things you're aiming to do, and it will help you along with those as well. Now, again, Cloud will organize all this itself.

You don't need to organize this. But let's get this opened in OpenCode.

So we're on OpenCode. If you already have a a project open in OpenCode, you can just click the plus button up here, or you can click open project here.

And now we're going to open that downloaded workspace.

## Part 2

Now when you open this, there was a number of files listed over here. There's a readme dot m d, and this is what really explains, what you need to do and how this works. And then there is a claw dot m d. So first of we're gonna go to the readme dot m d by clicking it over here.

It'll open up here. And we're going to copy this line. This is the initialization prompt. We're gonna paste this in here and hit enter.

Now while that's running, I know it'll probably ask you some questions momentarily.

We're going to open the Claude dot m d. Now this goes into detail on how Claude is meant to act. These are instructions for Claude to follow. You don't have to read this, but it's good to know.

So the first thing it's gonna do is gonna create a it's gonna make sure that certain tools are installed in order to make sure that our hooks work. And I'll explain what hooks are momentarily.

Then it is going to create a dot ENV file. Now the ENV file is where you're gonna store all of your API keys. Cloud can do this for you, but you can also add your API keys yourself if you want.

Then, it is gonna create a git ignore so that your, ENV that has your API keys is not stored on GitHub. So someone else is definitely not able to access it. Then it's gonna set you up with GitHub and get you logged in and create a new repo to store all of this information.

And this is the explanation of the folder structure. As I was saying before, inbox is quick capture and sort of files, new client assets, ending not yet processed, processed regularly into the correct folder. Projects, active client work with the deadlines, deliverables organized by client, then by project. Each client folder contains a client MD with client wide context.

Now you can update this client wide context yourself. You can write in that MD file. An MD file opens in any text editor, text edit on Mac or Notepad on Windows, and that is where you will update information about, your client. Then, areas is ongoing responsibilities.

No end date. For example, internal tools, SOPs, recurring retainer work, agency operations. Then resources is reference materials, codes, tables, tutorials, design systems, boilerplate templates, reusable components. And archives are completed or inactive projects.

Move finished client work here. Never delete. Just archive. And goals are strategic planning, annual goals, quarterly road maps, sprint plans, weekly plans, daily logs, etcetera.

Then it's got some rules for it to follow, and we've got a map in here for Claude to follow of how all of these things are set up.

What's in the client MD, how to switch between clients, and this is all efficient for Claude. You don't have to know any of this. So this is loaded every time you start a new Claude session in this project, and now it'll understand everything about how your folder structure is set up.

So you can see now it has run through because I was already logged into GitHub, but you should be if you followed the first video as well. It has created my new GitHub workspace already. And you can see we've got all of our folders in here and everything backed up, and that's our README just displayed there.

That is the basic setup of this folder structure. That is all you need to do to get started. You are literally just gonna open this folder in OpenCode, then you're gonna run that setup prompt and you're ready to go. So from now on, you can operate directly out of this folder for all of your, client projects and your information, and it will run automatically the way it should every single time.

I mentioned hooks earlier. I'll just explain those briefly. If we go to hooks over here, as I said, ClauseMD is the instructions for your agent to follow. Agents don't always follow these instructions perfectly.

They usually do, but not always. So our hooks just enforce certain things that we want it to do each time. For instance, how it should operate with your API keys, how it should move files between the, folder structure, the Para folder structure. So this is just about, keeping Cloud in check and making sure it does what it's meant to do.

## Part 3

And, you can build these out for anything. You can ask Cloud to create hooks for whatever thing you wanted to always do every single time to ensure that it happens, but, we'll work about that, worry about that a bit later on.

And in the next video, I'm gonna be showing you how to start connecting some external services using API keys to Cloud Code and then, how you can create some workflows from that that are repeatable and happen every single time. So see you in the next one. Peace.
