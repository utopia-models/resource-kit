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
  source: "https://fast.wistia.com/embed/medias/88f5yr9hl2.json#media.captions[0].text"
  language: eng
  duration_seconds: 1659
  timestamps: false
source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843062/posts/2192469309"
synthesis: "[[README|Synthesis]]"
tags: [ai-assisted-agency, client-ascension, transcript, host-captions, model-ai-automation]
---

# 302 - 4 - Tools Of The Trade — Transcript

> Fetched from the host's own captions — **not** machine-transcribed.
> Source: `https://fast.wistia.com/embed/medias/88f5yr9hl2.json#media.captions[0].text` (raw payload kept in `_sources/302 - 4 - Tools Of The Trade/`).
> The source carried no timings, so this file has **no timestamps**. None have been inferred.
> For the curated synthesis of this lesson, see [[README]].

---

## Part 1

- Okay, quick one, tools of the trade. So in this video, we're gonna cover the tech. You're about to see a list of tools right now and your brain's gonna immediately spiral. I need to learn all of these.

I can't start until I learn all of these. You only need two to three tools to close your first client, that's it. What I'm gonna do is just tell you what exists, what each tool does, and most importantly, which ones you're actually going to need to get going. So I'm gonna cover with all of these tabs that are open right now, I'm going to cover a lot of the main ones that are used across all of the different types of things that you would build, whether they be the PM, Ops, GTM, or chatbot systems.

And I'm then going to create the two or three that you're going to need to use for whichever one that you have picked. Because now you have a niche and you also have a model that you're going to run. The model depends on a number of systems and the niche is going to be who you reach out to. After this video, you're gonna know exactly what you need to quote unquote look at.

And then from there, don't worry about anything else. Don't dive into MCPs. Don't dive into product requirement documentation creation, which can help you one shot an app here and there. Just expand your data from your brain.

This is about making money. It's not about being some super vibrant technician. Remember that first video, remember the conversation between Joe and James. Joe was a technician.

James was the actual business owner, be the business owner. Don't be the technician. All right, let's go. So full stack, here's what exists.

So I'm going to show you the landscape and I'm going to tell you what needs to be used. So we'll start off with databases. And databases is a very weird way to start, but it will make a lot of sense when I tell you exactly why they need to be used. This and what's going to come next are ubiquitous across every single one of these.

Databases will help you make your automations context aware. This is the part that confuses people. So you need to pay attention here. When you build an automation, it needs to know who it's automating for in these contexts.

Let's say you're building onboarding automations for a business coach as part of a project management build. When a new student signs up, you want to send them a welcome email with their name and an onboarding email. You want to create a personalized onboarding checklist. You want to add them to Slack and you want to schedule them on their first call.

To do this, your automation needs to know the client's name, the coach's company name, the offer that they signed up on, the coach's branding colors, the coach's calendar link, and a bunch of other information about the coach themselves. So where does all this information live? It lives in an Airtable or a Google Sheet or a Superbase or whatever it is that you're using as a database. You can create a table in Airtable for clients with all of their details.

Then when your automation runs via say Zapier Make or NAN, which we'll cover in a second, it pulls the relevant information from Airtable, uses it to personalize the email, creates a checklist, books the call, and does blah, blah, blah, blah, blah, blah, blah. Without what this is, which is called a mid-layer, without this Airtable mid-layer, you can't build context-aware automations, and you'd be building one-off hard-coded solutions that only work for one specific scenario. Airtable's your mid-layer and it sits between your automation platform and your client system, storing all the information your automations need to start.

So that is a nice way for us to segue into what Airtable is. So this is an example. I made this for like a YouTube video, I believe, but it's tables and rows and columns. That's it.

Think of Airtable as Google Sheets on steroids or a multimedia version of Google Sheets. You have columns and the specific column types are these. So you can, we'll ignore the field agents for a second because you can use AI inside of this now, but you can create single line text, long text, attachments, check boxes, single selects, multi selects, blah, blah, blah, blah, blah. And you also have formulae.

## Part 2

And the formulae here are really, really good because you can create a formula with AI, and you can just say if there is an existing interview record, mark this lead as a potential. If not, mark as pending. So I could just, for example, create that kind of formula for example, and I can do certain things like this. And what it would do is it will give me, for example, in this case, I could just turn this into, so this one here is potential, and I believe the other one's gonna say pending or whatever it may be.

So it's just created a formula step for us. So the lead status, okay, it's actually picked single select. So I'm actually gonna remove that so I can show you exactly what's actually meant to do. So this one here says potential, this one here says pending.

So there are small things that you can do with formulae that you can do inside of databases, which will allow you to churn and transform and manipulate the data that you receive from one automation. And then before you spit it back out into Zapier Make or NAN, you can do some stuff with it inside of a database, or you can store information there, so that when it's time for you to do what you need to do with the automations, everything just works the way that it's meant to. So like I said, Airtable is Google Sheets on steroids. You can store data that your automations need to reference.

It makes automations context aware by holding client information, company details, templates, et cetera. It's a better interface than Sheets of project management builds, but it does cost money. It's like 20 bucks a month per user. Then you have Superbase.

So Superbase is heavy duty SQL for apps and advanced builds, handles millions of rows. You're not gonna need this. Don't worry about, don't worry about this until there is a requirement for a vector database or something really heavy. And you already know that this is something that you're going to need.

Don't worry about it. So Superbase in and of itself is, is it awake now? Okay, it's awake. So the way that it works is you have again, tables and you have views.

So if you have a table here, we'll just call this one like a test table, for example, and then you can add different columns to it here. So for example, I could add a name column here. And the difference between Airtable and Superbase is that this is just straight SQL. This is based on an actual coding thing.

It's not as easy to use and easy to think about as the others are, which is why this is something that I would 100% just avoid unless you specifically needed it. Or you have something that will spit out 50 to 100,000 different rows, or you're using vector databases in and of themselves. So if you're using something that, if you need like an encyclopedia of information on the background for one of your automations and your voice flow or whatever it may be, won't be able to use it, you're going to need this. But again, don't worry about Superbase.

This exists, and you know that it exists, and that's fine. However, this is just so that you understand this as a database. This is one of the options that you may need to run into. And then finally is Google Sheets.

So the hidden gem is free. You already know how to use it, and it's shockingly powerful because you can do a lot of the same things that you'd use Superbase for and Airtable just for just using formulae and functionality. And if you get stuck on something complex, there are multiple extensions that you can get from from the Google Sheets marketplace. And you can even use GPT and Claude to write what's called Google Apps Script.

So Google Apps Script is...

I don't know what type of code base it is, but you can basically create a Google Sheet. So for example, if I just went into Sheets.new, you would see on the back end, inside of the extensions, Apps Script. This opens up basically like a little coding page for you where you can do certain things that you may or may not be aware of needing to do.

## Part 3

So you can see here, function, my function, you can put some stuff in here and then once you put some stuff in there, you can deploy it and then you can run it and then you can do what you need to do with it as well. So, again, super advanced, you're probably never going to need to touch that anyways, I had to touch it when it came to some of the solar stuff that I was doing. It's very much a, you know that it exists, this is one of the opportunities or one of the possibilities, bench it. Then we have the integration platforms, integration platforms as a service, I believe, which is what iPaaS is a means.

There's three, or at least three that matter. Zapier make an NAN and they kind of fit on a spectrum. So Zapier is where it has the most integrations, it's the most expensive and it's the most user friendly. And you want to use it when you need niche tools that only Zapier supports.

Make.com is the best balance of cost, power and integrations. Visual interface is really, really good. It handles AI well, crap AI agents, but really, really good at getting started immediately.

NAN is the cheapest option, can be self-hosted, but I actually wouldn't worry about self-hosting because you'll just be downloading Docker and doing stuff with code that you don't need to do because it's completely irrelevant to making money. Fewer integrations, but it's really, really powerful once you know it and the code and AI agents involved inside of NAN are second to none. So a rundown of what would these all look like. So Zapier, I'm pretty sure everybody in the world has seen Zapier, at least in some way, shape or form.

I'll show you one example of an automation that I've made inside of Zapier and show you how the UI works. When you go in, you can edit this app here. I just have a custom Fathom webhook. So whenever I have a call, the information, I'm running JavaScript here because I'm techie and I can just do this stuff.

But basically, I send all this information over to make so that I can process it and make because Fathom didn't have at the time I made this a direct connection with anything. So I was always just whenever there isn't a direct connection, I would just use a webhook or JavaScript to just send the information off to make or any end so that I could process it better. So that's an example of a Zap, then we have Zapier, I'm sorry, no Zapier, then we have make. Let me let me pick one that already exists that's actually active.

So, for example, an onboarding flow. So whenever a new client signs on or a new contract is created, we would have a webhook run a basically grab the information from someone on Airtable. And then we're basically just creating channels and inviting bots, creating the first messages and pinning messages as well. And then we're inviting Slack Connect users and all this good stuff.

So you can see it's a little bit, it looks a little bit more complicated than Zapier does. It's not just linear and like nice, easy, like to look at boxes. But this is the best between, this is the best of both worlds between Zapier and NAN. And with NAN, I'll show you another example of an automation side of NAN.

The way that it looks is we have whatever the triggers are. And then the build is almost identical to how Airtable looks as far as it being horizontal instead of vertical. But there are way more options for nodes as far as what you would actually use. So you can see here, I just typed in A just to basically grab everything.

But you can see that there are a ton of different things in a ton of different sections. This, for example, is, let me just open it up again. So we have, for example, if we go here, the list of things that you can do. You can do data transformations.

## Part 4

You can do actions in different apps. You can use AI in a bunch of different ways or you can run code. So this is the reason, all of these down here are the reason why NAN is best when it comes to AI. Because AI agents are really easy to build here, as well as simple GPT nodes and LLM nodes and stuff like that.

And you can have these inbuilt text classifiers, summarization chains, and sentiment analyses, which give you some stuff that you would actually need when it comes to making certain agents and automations for the builds that you're making for clients. Now, why multiple? You need multiple because different integrations are available on different platforms. And some niche tools only work with Zapier.

Some expensive AI automations are cheaper on NAN. You'll mostly use make or NAN, and then you'd add the others when you need. So that's that. Then you have CRMs.

Go High Level, Close, HubSpot, Atio. Those are the four that I see the most. Go High Level probably being top, HubSpot being number two, and then Close and Atio kind of being a joint third. I don't hear about them a lot, but a lot of people, especially in the coaching world, know about Close as well.

Because Close is pure sales. It's the one that I use specifically for myself. It's got calling, texting, pipelines, and workflows. And that's basically it.

Go High Level is an all-in-one platform with funnels, landing pages, built-in AI agents, and a lot of stuff for automation. And it's best for local businesses, as well as also really, really good for coaches. And there's a whole feature in it with snapshots and being able to sell it as a SaaS or as its own build by itself. So it's a great addition if you have built, for example, a templatized system for a chatbot inside of Go High Level.

You would then go in and copy and paste that snapshot into the other businesses that you would use. So it comes with productization baked in, which is really, really good. HubSpot, again, is an enterprise and mid-market level CRM, best for a lot of SaaS companies and businesses doing multiple millions a year. And then Atio is a modern, flexible CRM for startups.

Now, you've seen Close already. I haven't shown you Go High Level because my account isn't active. But this is Atio. Atio feels more like Airtable than it does a CRM.

But you can add a lot of different things to it. For example, new attributes, which are...

And so this basically works in a very, very similar way to Airtable, as well as Clay. So if you remember Clay, Clay is used, and we'll dive into Clay as well. Clay is used to enrich different rows of Airtable. So that's kind of how that works.

And Atio kind of does a lot of the same things as well. The CRM that you learn determines which niches you can serve effectively. Close is a really easy one to learn. But I would highly, highly recommend learning Go High Level, 100%.

And their free trial was like 28 days as well. So you can do a lot with it. Then you have the Vibe Coding Platforms. Or sorry, I missed one.

The Agent Builders. I've shown you some of these already. OpenAI, GBT Assistants, VAPI. Retail is an alternative to VAPI.

But there's also VoiceFlow. And VoiceFlow is, again, another type of builder that is used for voice agents. And for normal agents as well. If I open up this one, you'll see what the inside of it looks like.

You basically have a starting point. Then you can set, like, in this case, bot personas. So this is just a massive system prompt to determine who the person is. Then you would create an introductory post.

You'd save that to a custom field. You would then create an agent which would classify the message that gets received and then just do a bunch of other stuff with regards to like capturing and engaging and blah, blah, blah, blah, blah, blah, blah. So this is a more visual flow build that the GPT assistants don't naturally have baked into it. So that's just another example when it comes to building out agents.

## Part 5

Then you have the vibe coding platforms. The main four being Vasell, Replit, Lovable, and Cursor. These are all for building custom maps and advanced content pipelines and a bunch of other things along those lines as well. Very, very high learning curve.

I would naturally just skip this. This is just good to know, but it's not really necessary for you until you get to a stage where it's actually relevant. Then you have the cold emo tech. So this is where the GTM agency guys are going to really, really flourish here.

So you have Apollo slash ListKit, which is the main lead source. It's specifically with Apollo as well. I believe there's like 200 million different contacts. So this is what Apollo looks like.

If you go to people, you will see that there are, I think it's going to open up a search that I just did. But if I delete the search, then what you'll see is, you'll see 232.9 million different people here. Now, the reason why there are so many people here is because Apollo basically just has bots scouring the internet and capturing all the different people and all the changes that happen on LinkedIn Sales Navigator on a regular basis and just feeding it into this.

So, and there's a ton of other ways that Apollo gets this data, but this is kind of the, one of the original places where you would get your initial list of either companies or people. And then you would use some of the other tools for the rest of the tech stack. So for example, Appify, this is used to scrape websites, social media platforms, and other places. So Appify is a place where there are scrapers and these scrapers go around and help you get information based on the input that you're asking for.

So for example, this is an Instagram scraper. If I typed in instagram.com forward slash Hormozy, this is going to take Alex Hormozy's account and it's going to scrape all of the reels. It's going to give me five reels and it will take those five reels from the past 90 days.

So if I click start right now, what it would do is it would run the actor on Alex Hormozy's information and then it will present to me the amount of likes that each of these reels got, the amount of views that they got, the URLs, video URLs that I can use and I can download using things like NAN and a bunch of other things as well. So I'm just going to let that run. That can do what it needs to do. It shouldn't take too long at all anyways, but this is just another tool that can be used a lot and it's also used in to scrape people from Apollo as well because Apollo is unnecessarily expensive for what you get to a degree.

You can scrape it to get way more people than you need. Then you have Kalei, which I've already shown, which is basically Airtable if every row was a Zapier step. It's a spreadsheet playground where you can upload a list of contacts and leads and enrich them with information so that you can create cold email campaigns. Then you have the cold email senders themselves.

The five that I'm currently aware of are Smartlead, Lemlist, Instantly, Email Bison, and Plusvibe. These five are the core email senders that most agencies, including yours, would use to send cold emails from. I've used every single one of these apart from Email Bison. I've been inside of Email Bison, but I've not used it.

Picking one of these is very much based on what the cold email guys would say needs to be picked. I've used Smartlead the most from this, so I would advocate for this. Lemlist is probably the worst out of this entire list of five, just based on its pricing. Instantly, I think, is a...

Instantly and Smartlead, as far as performance, are almost equal. They're kind of the most relevant right now. Email Bison is...

You have to request pricing for it, but it's specifically designed for agencies, and there's a lot more that you can do with it when it comes to combining Kalei with Email Bison. A lot of people are using that when it comes to the GTM stack. However, I do believe it's...

## Part 6

Don't quote me on this, but I think it might be around $500 a month or $400 a month to...

Or it's based on a certain amount of people that you're working with or a certain amount of agency accounts that you're currently needing. Again, don't quote me on that. I can't remember. Then Plus Vibe is probably the cheapest, which gets you the most out of all of these as well.

Then you have infrastructure, which is Zapmail, Scaledmail, Premium Inboxes, as an example. This is all email infrastructure done for your email account creation, and you can use these to get your domains and emails. And then you have Calendly, which is calendar technology. So it's used for booking calls onto people's calendars, and you get your client to either give you their login for their own Calendly account and create a new calendar from there, or you create one for them and get them to sync their own calendar to it.

So Calendly looks a bit like this. So this is my own one. I have all of these over here. But if you look under the hood, you can see that there are calendars that you can create.

You can create one-on-one events, group events, round robins, collectives, one-off meetings, and a bunch of other things as well. And over time, if you were to click into one of these, you could see the settings that are inside of it. You can see the date ranges. You can see the locations, the durations, and you can also see the questions that you want to ask people down here.

And I believe I used this one. I didn't use this one for ATP. No, that was all good. But you can also connect this to like notifications and workflows and things as well.

So that's what the GTM guys are going to use. These are also going to be things that you're going to need for yourself anyways, just because you're going to be running cold emails for yourself to get leads. And you're also going to be doing a lot of stuff to book calls. And those calls will need to be booked through a tool like Calendly, especially if you're using this to do cold email, not just for yourself, but for other clients.

Then there's industry-specific tech, which is the last thing. And these are things that you most likely won't be touching until you've had conversations with clients. So for example, TaxDome for CPAs, QuickBooks for accountants, Klaviyo for email marketing, Frame.io for content agencies, and things like Circle, Kajabi, and School for coaches.

You don't learn these until you close a client in that industry. They're already using them. You just integrate with them. So this is one, and this is kind of where I need to bring in this question.

And this is where this conversation will slowly finish off. You may think you need to master everything before you start. You may also be very, very worried about these industry-specific techs when you find them. You're like, I don't know what the hell this is.

When we go through and we talk about some of the sales systems and some of the sales calls that I've jumped on, I'll be able to point to you times where someone is telling me about a tool that I have absolutely no flipping clue about. That's fine. It's absolutely fine. You do not need to master everything before you start.

There are many situations where I'm on calls with clients that are telling me about tech that they use, and I have no idea what the hell the tools are. So I just tell them to pull up the tool on their screen and show me how they're currently using it. Because one, it gives me the chance to find out what's happening. And two, it gives me the chance to Google the integrations and get a snapshot of what the thing does and how well it can be connected to things like Zapier Make and NAN.

And they still close. It doesn't matter if I don't know. They still close. So you need to learn two to three tools, close a client, build their system, encounter a new tool that you need, spend a few hours learning it, integrate it, and move on.

## Part 7

If you feel to spend three, people who fail spend three months learning and never close anyone. The people who succeed learn just enough to be dangerous, and they go and find a client immediately. All right. So this is the straight line path.

So if you're building project management systems, the tools that you're going to need are as follows. Google Sheets slash NAN. Sorry, Google Sheets or Airtable, which is you trying to understand exactly what you're going to build for yourself. And Airtable and ClickUp, et cetera, are going to be the things you actually build for clients.

So really the tool that you're going to need to start off with is Airtable. Airtable is going to be for you so that you can build the automations that you know you need to build. It's also going to be for the project management systems that you're going to create as well. Some people are hell-bent on ClickUp, hell-bent on Notion, hell-bent on Motion, hell-bent on whatever else it may be.

But a lot of people do use Airtable and a lot of people do use ClickUp and a lot of people do use Notion. So if you're going to pick one out of the three of those, if you already have existing understanding of ClickUp and of Notion, fine. But I would highly recommend Airtable because it's great not just for project management systems, it's also custom enough that you can use it for your own systems, it's custom enough that other people's systems, depending, irrespective of what type of build that they're looking for, you can build all of those out using Airtable. So that's number one.

And then number two would be the iPaaS, so the integration platforms. Preferably Make and also NAN. Zapier if you need it. That's it.

Two tools, Airtable Make, Airtable NAN, that's it. You store the project data in your database and you automate workflows with Make. Done. That's it.

If you're building sales systems, tools you're going to need, go high level or close, pick one based on the niche, mostly go high level and number two would be Make or NAN, so one of the integration platforms. CRM manages the sales pipeline and your integration platforms automate follow-ups, lead routing and data entry. Done. If you're building GTM systems, the tools you're going to need, Zapmail, Clay, Smartlead and ListKit for the cold email tech.

So Zapmail is your emails, Clay is for your integrations, you can replace Clay with NAN when needs be but sometimes can be a little bit longer to do so, Clay is just easiest. Smartlead for the actual sending and ListKit for leads in and of themselves. So ListKit slash Apollo but ListKit for cold email tech. Then you have Make and NAN and then you have Calendly because Calendly is what you're going to use to book all of the calls.

Cold email tech builds the campaigns and your integration platforms automate notifications for new leads and booked calls and your Calendly actually registers those calls so that they appear on your client's calendar. All done. If you're building voice agents, VAPI, go high level, Make. That's it.

VAPI handles the AI voice calls, go high level and manages the leads and communication and Make connects everything and can also be used as the functions inside of VAPI. Done. If you're building chatbots, you'll need GPT assistance or voice flow. I would recommend GPT assistance.

Go high level, Make. That's it. Same thing. GPT assistance will power the chatbot, go high level, handles the conversations and the follow-ups and the leads and Make connects everything together.

Make's also used to actually power the assistant and have that conversation happen as well. So that's the five and the decision tree that you need to follow right now is step one, remember whatever it is, what are you building? You're building project management system, sales system, voice agent, chatbot, which one is it? Number two, learn the two to three tools for that specific build, go close a client, learn the additional tools and that's it.

As far as everything else is concerned, Superbase, you're going to need it when Google Sheets and Airtable isn't enough but that won't happen almost ever really and truly. Zapier, you'll need it when Make doesn't have the integrations that you need and that will happen eventually but not on your first build most likely. NAN, you want it when you're running an expensive AI automation and you want to cut costs. It's a scaling problem, not a starting problem.

## Part 8

Again, if you started on NAN then just switch out NAN for Make and then the same laws apply. Vibe coding platforms, you'll explore these when you want to build custom apps, that's not even months away, that's years away and then industry specific tech, you'll learn TaxStone when you close a CPA. You'll learn Klavier when you close an email marketing person. You don't need to worry about that now.

Learn everything that you need for your first client and then learn the rest as you need it. Don't even worry about the other stuff based on what you're selling. That in and of itself is enough for you to understand the tools that you need to use and what you can get a free trial of today so that you at least know what the inside of the system feels like because that will give you more than enough confidence to have good conversations when it comes to sales and that's exactly what we're going to talk about now because now we need to talk about marketing.
