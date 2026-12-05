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
  source: "https://fast.wistia.com/embed/medias/valg70i7t2.json#media.captions[0].text"
  language: eng
  duration_seconds: 795
  timestamps: false
source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843062/posts/2192469325"
synthesis: "[[README|Synthesis]]"
tags: [ai-assisted-agency, client-ascension, transcript, host-captions, model-ai-automation]
---

# 316 - 18 - Project Scoping — Transcript

> Fetched from the host's own captions — **not** machine-transcribed.
> Source: `https://fast.wistia.com/embed/medias/valg70i7t2.json#media.captions[0].text` (raw payload kept in `_sources/316 - 18 - Project Scoping/`).
> The source carried no timings, so this file has **no timestamps**. None have been inferred.
> For the curated synthesis of this lesson, see [[README]].

---

## Part 1

Scoping, all right, this is about product design. It's the process of mapping out exactly what you're building, how it works, and what happens when things go wrong before you touch a single automation node. And the truth that most people miss, and this is the reason why I like this concept a lot, scoping cannot be replaced by AI, not for a long time. This is gonna be one of the skills that if you know, you will be in a position where you can do whatever you want with AI, because you simply understand at a general level, everything that the intricacies are going to be overtaken by.

And what I mean by that is this, AI can write code, AI can build automations and AI can debug errors, but it can't sit with the client, understand their business processes, identify what's broken and design an elegant solution that solves the real problem. Being the bridge between the actual problems themselves, business logic and automation logic is something that AI is just not able to do. And I don't think it's gonna be able to do for a very, very, very long time. That is your moat.

That is 90% of the reason why your services are actually bought and your ability to do this will be the defining factor between if you have a successful service or not. So I'm gonna show you the process that I use for basically every single client build. I'm gonna do this in two parts. So the first part is gonna be about the process and the second part is gonna be about some principles.

The principles are gonna be very, very heady. And I recommend that if you're just doing this and you just wanna know how to sort of like work your way through a problem, don't even watch that for now. Just watch what I'm gonna show you in this first video. If you are interested in some of the more like woo, not woo woo, but more multidisciplinary elements of what scoping is from a product design standpoint, you can stick around for that video.

But I'm just gonna show you what I do when it comes to scoping in general. So scoping process, step-by-step. Before we get into the principles, let me show you the actual process and I'm gonna show you what to do in order every single time. And it all starts with the concept of the black box.

Every single automation, every single system, every single build can be visualized like an input, a black box, and then an output. Where the black box is a series of unknown activities or a series of unknown steps. What goes into the system is the input. What comes out of the system, which is usually what the client wants.

And then the black box is what happens inside of the system. So these are the automations, this is the logic, these are the workflows. And the black box is the gap between where the client is and where they want to be. Your job is to design what goes inside the box.

Your job is to unveil the black box. So step one is where everything begins. Define the goal. You can't build anything until you know what success looks like.

And the way that I like to do this is the following. And this is the framework that I use, which has been really helpful for when I am outsourcing this and it's...

I'm using the discretion and the knowledge of my builders who already know how to use NAN and Make so that they know exactly what needs to be built. And it's just a goal. It's we're building system for client so that they can get immediate outcome, allowing them to do things better. For example, building a master sales tracker for the client sales management team so that they can monitor ad spend, ROAS, CPAs and cost per call in real time, allowing them to make better decisions about campaigns and team performance without manually pulling data from five different platforms.

This works really well because so that they can forces you to think about their immediate benefit. Allowing them to forces you to think about the downstream effects and without forces you to identify what you're eliminating. Because once you have this, you actually have clarity. And that will enable you to...

## Part 2

That will anchor the same way it does with angles. When we're talking about cold email with the... that the GTM people are going to be using and the cold emailers are going to be using themselves. Where you have an angle that is, you know, selling X to ICP so that they can get... so that they can solve problem... to solve problems so that they can achieve XYZ goal. That statement in and of itself anchors the lead list.

It anchors the copy. It anchors the campaign strategy. It anchors the sub sequences. It anchors the lead maintenance that gets sold.

This anchors the logic behind what gets built. The logic behind the outputs. The logic behind the... some of the inputs and what you're also going to need to bring into the automations from other places and other software. That's step one.

Step two is finding your inputs. What you have to work with. Now that you know where you're going, you need to know what you have to work with. And this is what's called effectual reasoning.

So there's two types of reason. There's causal reasoning and there's effectual reasoning. And the way that I like to describe it is let's say you wanted to make dinner. Causal reasoning is going to the shops to buy your ingredients.

Effectual reasoning is using what's in your cupboards already to make the dinner. It's using the available means to reach your goal. So they're trying to find perfect means. So you will always have the client's current tech stack, data storage, endpoints for any APIs that they're currently using, AI prompts and formulae and functions.

So this is where we're getting into a little bit more of the nitty gritty as far as some of the automations that are going to get used. But you will always have those things. It's always going to be an element of what's in their tech stack. Airtable because you get access to Airtable with every single client product that you use.

Every tool has documentation. So they will always have API endpoints. AI prompting is always going to be there because you have open router and you can take any bit of information that you receive and turn it into a prompt. Which can be used to transform the information into something that you want.

And formulae and functions can also be used for manipulation of further data as well. For example, this is for a client I worked with who wanted to create a client, a client management portal for revisions, for ad creatives. Airtable was the back end. Softer was the front end.

Softer.io, S-O-F-T-R. It's the portal where you manage user signups. It's where you manage the, what you can see.

It's where you go to log in to check if the thing that you are about to, it's basically just the interface that was used for revisions and approval flows. That's what it was when we made it. The problem that we had was when users signed up, a blank company gets created inside of Airtable, which means that they can't see any of the ad creative tickets that were made. So here's what we had available to work with us.

We had the Airtable tables, one of them being the portal users, which is just the list of users that have signed up or have usernames and passwords associated with the software portal that was for approval. A client's table with full name, company name, website link. The ability to search, update and delete records in Airtable, just in general, because that's what Airtable comes with. And API keys for Airtools like ChatGPT, OpenRouter, et cetera, that we can use to manipulate inputs.

That's it. And that was all we needed. Step three is to traverse the gap. So we now know that the end goal that we want is to have a client management portal where new ad creatives that have been made by the team can be shown to the client when they're ready to be viewed, so that the client has one space where they can look at everything that's in progress, which allows them to plan for their own campaigns.

## Part 3

That is the goal. The input is the current Airtable system, software, and the integration platforms that were being used, which were make.com and Zapier or make.com and NAN at the time.

So you know what the inputs are because you've seen them and you've also gone in, you've read the API documentation or you've at least scanned what some of the integrations are across the board with some of these automation platforms. You have the output, which is the goal. Step three is traversing the gap. It's designing the black box.

This is where you map out the logic from input to output. And the way you do that, flowcharts, lucid chart. I love lucid chart. Lucid chart is designed for this.

Whimsical looks ugly. Excalibur is also, I believe things disappear whenever your cookies disappear as well. It's just, it's a web app version of the lucid charts and whimsical and stuff. Miro is more expensive than lucid chart.

And I don't use Miro for anything other than what I would use lucid chart for in the first place. So I just stick to lucid chart. It's like five, nine bucks a month. Just, just buy it.

Just soak it. You, you're going to use it every single day. But the whole point is to draw out every single step from trigger to final function or final action. The way that you want to line this up when you do this is to start with the trigger.

IE what kicks things off, add decision points. So your if then logic, your yes, no branches. Add particular actions as they would be found inside of the automation platforms. Add error handling, IE things that you would pay attention to if things were to break.

And then your final steps, your terminator steps, the thing that you know you need to have in order to achieve the goal that you are looking for. So the way that this looked was we had, for example, the trigger was new record created important users table. So at this point, someone has signed up to the platform. That person needs to be, and based on the goal that we have where someone logs in and they can see all of the ad creatives that the company, the ad creative agency are working on so that they can log in and then just view everything in front of them.

So when they initially log in, the problem is things are blank the moment that they come through. So items do not exist the moment that someone joins because a new record is created inside of the portal users table, which also creates a new record inside of the client's table. That record inside of the client's table just doesn't listen link to any of the ad creatives. So you want to basically remove that link and then replace it with one of the actual clients that we that we have.

So decision one, how's the company been linked the moment that this new record has been created? If somehow they have been linked, we just grab the client record and we attach it to the we just we make the connection. If no, we alert the team and we send a welcome email instead because something has gone awfully wrong. Now, we have a company, it's a company that has been linked in some way, shape or form is the full name of the user here in portal users, the new person that just signed into the platform.

the same as the full name that we have for one of our clients inside of our client's table. If it is, then it means we've we've we've connected the correct company effectively. If it isn't, then we check if the name of the portal user, i.e. the person who just logged in, is the same as a company name inside the client. So if somebody's just logged in as Acme.co

and we have an Acme.co as well already, then it will link. If someone's logged in as Joe James and we have a Joe James as one of our clients, it will connect the two together. So we're just we're checking for the former in this case.

## Part 4

So is the portal user's name equal to the company name and clients? Yes. If it is, then we unlink the record. We delete the blank company.

We search for the correct client. If it isn't, then we rip the email domain off the back end of the email that they use. And then we compare with the website linking clients. This is all now me speaking in technical terms without showing you exactly what this looks like, which is the reason why there may be a little bit of dissonance between what I'm saying versus how this is going to look.

But if you pay attention, I'll show you how this looks when I get into it when I use lucid chart. And I'll show you an example of what I look for and the steps that I'm going to take. And I use a different example for that. And then decision number four, does the email ending match the website link?

If it's a yes, we update the portal user with the correct client. If it's a no, we alert the team to link it manually. And then the final point is that the system confirms that the correct company has been linked and users can now see their tickets. And what this basically does is it creates a visual map showing every single possible path that an automation can take before we make the automation in and of itself.

This is useful, not just for automations, but also for chatbot flows as well, because there'll be certain conversational flows where someone will say something crazy in the middle of the flow and you need to know how to handle that craziness. Someone will say something off script, you need to be able to handle that. Elements of your prompts are going to need to manage different parts of the process. It all goes into that.

So here is an example of me doing this live.
