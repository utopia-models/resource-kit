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
  source: "https://fast.wistia.com/embed/medias/d4wgoyv018.json#media.captions[0].text"
  language: eng
  duration_seconds: 1251
  timestamps: false
source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2159641070/posts/2195742751"
synthesis: "[[README|Synthesis]]"
tags: [ai-assisted-agency, client-ascension, transcript, host-captions, ai-development-workflows]
---

# 435 - 5 - MCP Servers, CLI Tools, & Email Marketing Design — Transcript

> Fetched from the host's own captions — **not** machine-transcribed.
> Source: `https://fast.wistia.com/embed/medias/d4wgoyv018.json#media.captions[0].text` (raw payload kept in `_sources/435 - 5 - MCP Servers, CLI Tools, & Email Marketing Design/`).
> The source carried no timings, so this file has **no timestamps**. None have been inferred.
> For the curated synthesis of this lesson, see [[README]].

---

## Part 1

Yo. What's up, guys? So today, we're gonna be taking a look at MCPs. MCP stands for model context protocol. And all you really need to know about this is it is a way for Cloud Code to interact with other apps or services. Now I am not always a huge fan of MCPs, and I'll give a brief explainer on why.

Every time that you have start a new chat with ClaudeCode, you've got something called a context window. This is how many tokens can be generated or used by the model during that conversation. For most, it's two hundred thousand. Now different actions have larger, token usage. So writing, you know, a book chapter will use more tokens than writing a tweet.

And similarly, when the AI has got to access, files or or, you know, perform an action, that also uses tokens. And that is, usually totally fine. These usually stay well within that two hundred k window.

Then when you go over the two hundred k window, it does something called compacting where it kind of summarizes what you've just said during that that session, and then it just kind of smoothly moves into a new session, but you will lose some key details and facts. Now, the reason I'm not a huge fan of MCPs, if you have a lot of MCPs loaded, they load a ton of context on how to use those MCPs right at the beginning of every single session. So if you've got ten, twenty MCPs installed, say you've got one that connects to a YouTube transcript API, and, it has all the instructions on how to use their API to transcribe YouTube videos.

When you start a new session, that information is loaded in immediately and uses up some of your context window. I've seen people that have a ton installed and they're straight away using up sixty, eighty k tokens of their two hundred k context window right from the beginning, making their chats much shorter with the AI. So what I do is I selectively use MCPs. The only ones that I really use are the ones that interact with an actual app on my desktop.

The other ones, that I would maybe need access to, like, you know, API or something like that, I, will sometimes ask, Cloud Code to turn the MCP into what's called a CLI tool, a command line tool.

And then basically that's a tool that exists on your computer that the AI can choose to use whenever it wants, and it's got a list of commands it can run to interact with the API, but it does not need to load it in every single session. It basically, instead of loading that information right away when you start a new chat, it can if you it'll only load it when you tell it to go and use our YouTube API CLI, something like that. Of course, you can also just do most of this by making singular scripts like we've already done earlier when we made some workflows. When we asked it to, for instance, connect to file dot ai, it wrote a script to do that.

So therefore, it didn't have to use an MCP that would have given it all the details on how to use File dot ai. We would have used up our context window even if we weren't using File dot ai in that session. Instead, the AI wrote a script to access File dot ai that it can use only when it needs to access File dot AI. So that is why I'm not a huge fan of them overall, but there are places where they are useful, as I said, when it comes to interacting with desktop apps.

And today I wanna show you something pretty cool. It's a recently released MCP that solves a major problem that people have had with AI for a while, design. One of the biggest issues that AI has had is that it's not great at designing. It's gotten better over time.

We saw in the landing page prompt we used that it did a really, really good job on the landing page, but that was still just coding HTML. And if I wanted to edit any of that, I'd have to edit the HTML or I would have to tell Claude to make changes. And all of that is, you know, not really particularly intuitive or easy to do or takes time or is using all your tokens on your usage limit on your mod AI model. So what if we could have AI design stuff for us, but not actually have to do it directly through HTML coding and so could use an actual design tool?

## Part 2

There is a Figma MCP, but I've seen mixed results with it. In comparison, this is tool I wanna show you now. It's called Paper.

This is Paper at paper dot design. And Paper is a Figma alternative that is really trying to dethrone Figma as like the, main kind of AI usage tool. Right? And the cool thing about Paper is they have built their own MCP and they definitely are going big on like using agents as like part of their marketing and stuff. See like a whole definitely gonna accomplish all new workflow.

Definitely is like the the big marketing part of it that it does connect all your apps and agents and repos and stuff. Right? Connect any agent to your Canvas, signing code in one language, etcetera, etcetera. So how do we interact with Paper?

The first thing you need to do is download the Paper app. Right? And you just go here, download it for whatever. And I have the Paper app already loaded here with a fresh page, nothing in here, ready to go.

You'll download paper here, and the next thing we need do then is click the paper MCP. Once we go there, we will go to a page like this where they explain to us what an MCP server is and how to use it. Now we are using Cloud Code. We're using Cloud Code through OpenCode.

So if we go down to connect to OpenCode, you can see that it's got instructions here on how to do it. So to do this, we're just gonna copy this here, all of this, and we are going to open OpenCode. Now in a new session, we are just going to paste in what we just copied, right, which says, we're gonna say connect this MCP server to OpenCode. And then we'll do shift enter to make new line and we will hit enter.

Now this will update our open code dot JSON file. So we're gonna allow Claude to access whatever needs access and it will add the MSP server configuration to open code.

Okay. So we'll probably have to restart OpenCode now. So we're just going to command q to close, and then I'll type in OpenCode again.

And we're open.

Now if you wanna check your MCPs, we go up here to status and click MCP. There is our paper MCP enabled. Right? So now I'm going to take a prompt that actually had AI from another session write me this prompt, and we are going to create some email designs in paper.

And to give you an idea of what's gonna happen, I'll paste the prompt in here, and then we will see the AI start to connect to the Paper desktop app, and we'll watch it build it in real time. So this is an AI prompt that I had the Cloud Code from another session where I was designing with Paper actually create. And the way this works is it will create an eight email welcome flow for us, and we are going to insert our brand website in here. So I'm gonna copy this and I'm gonna go to OpenCode.

I'm gonna paste this in.

I'm gonna scroll up to where that insert brand website here section is.

And we're gonna use RiseSupps.

I believe this is the site. Make sure RiseSupps. Yep. That's it. Rise Subs dot com.

So there's the gym brand. Right? So we're gonna make some stuff with, we're seeing emails for these guys. And we are going to hit enter.

Okay. So that is running.

And let's just hide this for a sec. We're gonna move this over here.

We're gonna bring up our paper window.

So it's got a little bit to do first. It's gonna research the brand, then it's gonna define the design system based on the brand's overall vibe and design. Then it's gonna generate eight hero images using File AI, and then it's gonna start building the emails in Paper.

So that is the process that's gonna happen now. We'll skip ahead a little bit as it goes, but I'll keep you updated every step of the way. Okay. So it's researched the brand and it has defined its design system.

## Part 3

Now it's gonna generate those eight hero images via File dot ai. Now as we've previously used File dot ai, we already have our API key in here, so it should have no issue doing this. So all the images have been generated successfully. It's gonna create the eight artboards and start building the emails.

So in a moment, we're gonna see Claude actually directly interact with Paper.

Here we go now. You can see it has begun to generate the artboards. It doesn't it's not as organized a little bit messily. Like, you know, they're not gonna be all, you know, perfectly laid out in terms of, like, just the positioning of the actual emails. I'm a kinda build on top of each other, but I'll move them as we go so we can view them properly.

So it's building email one, which is the welcome and discount hero section first.

There we go.

So let's move this.

Very nice initial hero image.

Zoom out of it here.

Now again, the copy on this might not be greater. I think we didn't give it any, you know, idea of how to write copy for this stuff. It really is going from scratch, but you can see it's actually pulled images from the brand. It's pulled it's generated some images with with Nano Banana, and it's gonna build out each of these emails.

And the cool thing is that because this is being done in paper rather than just coding direct HTML, all of this is editable. We can go in and change any of this text. Can replace images. We can change copy.

We can do whatever we want with it. It is a fully editable email design. Same as you would get if you had a designer in Figma, design you an email design.

So it actually screenshotted it and you can see there it actually called papers get screenshot. And it said email one looks great. So it's going along. Now we've got a bit of text cut off at the top part here, but again, because it's editable, that's something we can fix. So not a huge issue.

So now it's gonna do email two.

Gonna move this up here.

As you can see, I'm not doing anything here. This is doing handling all of this for us. Now Paper does give have a free plan, and then they, ask you to subscribe twenty bucks a month for a certain number of MCP tool calls. So, I will show you some previous stuff. I had Claude make with paper, and it did a pretty solid job. And I got through about three of them before then I had to subscribe in order to keep going. So you get a certain number of, tool calls, and then, it goes in to needing to pay the subscription to keep using it.

But, of course, if you are, say, running an ecom email agency, then twenty bucks a month for an AI that designs your emails and at least gets you, you know, eighty nine percent of the way there.

Definitely could be closer to a hundred with some actual training and some information, not just a single prompt, is absolutely nothing. You know, that's a a pretty good trade off. So let's just keep going, and we will take a look at what the final emails look like momentarily.

Okay. Looks like we're just about done. Now, Claude is gonna take a screenshot of each of the emails to verify their quality and or a few key emails to verify the quality, and then we should be good to go. And then we can start editing these if we want.

There you go. It's happy with the the outputs. Sounds like cohesive, well structured, visually polished. Let me now finish up.

So now it is finished working on the nodes, and we are done. So let's take a look at these. So, obviously, there's a few things like the the text cut off, the background image, but the cool thing is that this is, fully editable. So we can actually go in here.

We can take a look at the hero section. Let's see if this can be made. Yeah. It kinda.

## Part 4

So we can actually make this bigger or smaller so we can readjust the positioning on this.

We could bring it down a little bit and make it wider like this. There you go. Obviously you could add like a gradient to the background or move this further down. It's all fully editable. So I can go in here and change the, you know, the promo code to something else.

Change the twenty to twenty twenty six, then I can make it wider.

I can't even type twenty twenty six.

There we go. And you can do whatever you want. Can swap out the images. You can change anything. This is now works just like Figma. So we can do whatever we want with these. And it did a pretty solid job on the starting point.

These are pretty sick. And this took about ten minutes from me hitting the prompt for it to fully finish making these. So, you could sign a client and within ten minutes have the basis of their welcome email flows done. And then you just have to go in and do a bit of cleanup or have your, VA, go in do a bit of cleanup, and you're pretty much good to go.

And these are just based off a single prompt. If I wanted to make these even better, what I would do is I would go and get a bunch of YouTube transcripts from guys that run email marketing agencies. Maybe for instance, Max Sturtevant's fantastic YouTube channel. And I would take some of his transcripts on from there on, you know, making welcome flows and designing emails and stuff like that.

I will put those in. If we go back to open code and we go back to our folders here, in our resources section, I will put a folder in here that's like email marketing training. I would ask Cloud Code to go through there and create skills for making, you know, the best email designs possible and writing email copy. And then I would ask Claude, in that prompt that's gonna design the emails, to use its email marketing skills to write the copy and choose the design and stuff like that.

I also might go into projects and for Rise subs, I might add a new folder named email marketing, and then I would maybe give it some better instructions on Rise's brand and voice and market research and things like that. And, overall, give Claude all the context it needs to do a really, really good job on creating these. But we're also not just limited to email designs here. The very first test I did was I just asked, Claude to design in paper a nice kind of Spotify style music player and did a great job on that.

Then I said to it, I want you to create me a, personal portfolio page. I want you to go find out information about me, get images from me from my, ex or LinkedIn, and, create a personal portfolio page that explains me. And it went and got these images. It wrote the whole thing.

It designed the whole thing. And now I can go in and edit this. And what's cool is that with this, when it's done, I can actually copy this as React CSS or as Tailwind, and I can then get Cloud to, publish this to Bracel or any other web host out there.

These were some previous email designs I had Cloud make using the same brand. And, yeah, I mean, this took like, you know, ten minutes and we've got a pretty much our email marketing design started. Could be a lot better if it actually gave it the context with the brand and gave it some more information and some skills on actually writing good copy and, you know, maybe design hierarchy for email designs and what should be included and elements to include, things like that. But this is a pretty amazing first pass.

As you can see, it did a very, very good job on even pulling in the images of the products and getting everything in there accurately. So that is how you can design with Cloud Code, with designs you can actually edit and modify. This works really well for ads as well. If you want ads with edible text and stuff like that, you just have file generate the actual, you know, graphics of the ad and then have Cloud use paper to design the text and the layouts and stuff.

## Part 5

And then you can simply select your ad or your email and go to export and choose PNG and save it as an image file. So this is very powerful, and this was done using, as we said, MCP, a model context protocol. But that's not the only way we can use MCPs. MCPs can be used to access things like APIs and things like that.

But as I mentioned, I'm not a huge fan of that. Sometimes if it's a niche kind of, you know, platform or or something like that, I will use the MCP.

But let's get a YouTube transcript MCP and see how this works. So if we take a look at this YouTube MCP transcript, let us just copy this and we're gonna go back to OpenCode. We're gonna create a new session. We're gonna ask you to install this MCP for OpenCode.

Install this YouTube MCP server to OpenCode.

So it is going to read through the, GitHub, then it is going to figure out how to install, the mspd to obiko to find the obiko dot json config.

So it's going to install this for us.

Okay. It's done. It's been updated.

So let us restart OpenCode. So we're gonna close OpenCode. We're gonna open OpenCode.

And now on startup, if we click the little status button up here, give our MCPs a second to load.

There we go. Have paper on YouTube transcript. We're gonna say use the YouTube transcript MCP to get this transcript.

And we're gonna go to YouTube. And I was just watching a video on using Obsidian. So I'm gonna copy this and go back and paste that.

I will hit the enter button. And we'll watch as this then hopefully uses the MCP to get the transcript.

So there we go. It's got the transcript all done. But as I said, the issue that I found with this it's gonna give me a summary of the transcript. But the issue I found with this overall was that it is using a lot of context window at the beginning as it loads in the MCPs. So let's say, can we convert this MCP, this YouTube transcript MCP to a CLI tool?

So it's gonna research the source code and it's gonna design and build the CLI tool.

So it's building a standalone CLI tool. Where should I create the tool? Let's say ba ba ba.

Say I put it in the resources slash tools section.

So it can be used from anywhere once we have this workspace open.

So it's creating CLI tool as a single Python script. Let's go to install and test it.

It's installed. Let me test all three commands. It's testing the tool now.

So what we'll do is we'll go and get another YouTube video and we'll ask it to get the transcript using the CLI tool. We'll actually turn off the MCP server to make sure it's using the CLI tool.

So all three commands work.

Awesome. So now you can actually run this in your terminal, these commands now if you want it, but we can just have Cloud Code do it for us. So let's do two things. Let's go up here and let us go to MCP and turn off YouTube transcript.

And then let's go back here and we're going to search for a little known YouTuber. Many of you might not have heard of named Daniel Fazio. And we're going to copy his most recent video. We're going to open this. We're going to say, use the YouTube CLI to get this transcript and save it to our inbox folder.

Paste.

Already got the transcript.

Okay. It saves it to the inbox. And if we click this now, you should be able to actually see the full transcript of Daniel's latest YouTube video. There we go.

So the reason we did this again is because for a few reasons. One, CLIs are finding more reliable than MCPs. If you just tell it use the CLI, it will use the CLI. MCPs, it tries to text automatically to use them, but it doesn't always.

And the other reason is that this did not use up, as much of our token context window on a new session. When we start a new session with the MCP enabled, it loads that MCP at the beginning and uses up some of the tokens in that, in the context window. Whereas when we use the CLI, that isn't loaded at all until we tell Claude to use it and it runs one command. The CLI does all the work and just returns the output.

## Part 6

So much more token budgeting friendly and far easier to use and set up. And you can pretty much do this with any MCP server. Just say, turn it into a CLI and it will.

So that is the basics of it. In this video, you've now learned what an MCP is. You've learned how to use it with paper to actually design designs that you can go and edit yourself that are gonna be converted to images or HTML. And you have learned how to turn an MCP into a CLI tool in order to save on your token budget. So I hope this was a useful one, and I'll see you guys in the next one. Peace.
