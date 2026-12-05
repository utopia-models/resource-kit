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
  source: "https://fast.wistia.com/embed/medias/la0hpduqd0.json#media.captions[0].text"
  language: eng
  duration_seconds: 2456
  timestamps: false
source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843062/posts/2192469323"
synthesis: "[[README|Synthesis]]"
tags: [ai-assisted-agency, client-ascension, transcript, host-captions, model-ai-automation]
---

# 314 - 16 - Onboarding Process — Transcript

> Fetched from the host's own captions — **not** machine-transcribed.
> Source: `https://fast.wistia.com/embed/medias/la0hpduqd0.json#media.captions[0].text` (raw payload kept in `_sources/314 - 16 - Onboarding Process/`).
> The source carried no timings, so this file has **no timestamps**. None have been inferred.
> For the curated synthesis of this lesson, see [[README]].

---

## Part 1

All right, home stretch, you've signed the client. It's now time to actually start working on them. Starting on the work starts with onboarding and onboarding is what we're gonna talk about today. So this is how to start every single engagement.

I'm gonna blitz through this because a lot of this is actually gonna be show and tell as opposed to me reading down what's here. And in this video, I'm basically gonna show you the exact process that I use for every single client. And this is the process that is synonymous with every single way or every single system that you would actually be fulfilling on, whether it be a GTM system, a chatbot, a cell system or an op system. One, onboarding workflow, automated, because skin in the game, you need to be able to do the thing that you're actually showing people that you're going to be making.

Two, onboarding form, three, onboarding call. So part one is the automated onboarding workflow. And instead of me actually going through this entire document, what I'm going to do is I'm actually going to show you my own automation for onboarding. And that means we're heading over to make.

So this is basically what I do every single time a client signs a contract. So what I'm gonna do is I'm gonna walk you through every single step on a macro scale. And then I'm going to walk you through why they exist and how they would change for the different types of service that you're running. So we have here under the contract sign flow, first step is picking up when the contract has been signed.

After you pick up a contract signature, you send a message saying, "Hey, so-and-so just signed." you then create a new person inside of your project management system. And then you send an onboarding email. Now, the most important thing here is really this onboarding email.

So I'll show you what it looks like. And then I'll show you exactly where the onboarding email is inside of what we've got written down so that you can understand exactly the purpose of it and what it's meant to accomplish. So email one is the email comes from yours and it's to the specific email recipient. And it's always welcome aboard.

Hey, name. Welcome onboard with the Icarus Grove team. Frodo to have you in here. I'll be your main point of contact during this project so that we can get started in the right foot.

Could you click the following action items for us? Number one, click here to fill out the onboarding dock where we can get access to all tools we need in one fell swoop so that there's no annoying back and forth. I will say this, this form is not short. In fact, it's incredibly long, but each aspect of every question has been fine-tuned to ensure that our team is everything they need to overhaul your systems and turn your processes into a hands-off automatic process.

So please answer them to the best of your ability, even the questions you may not know. That's super, super important. Because one, you're getting around the fact that people are terrible at filling out onboarding forms. Two, you're pre-warning them and telling them, this is not a short form.

So I need you to fill in the form to the best of your ability. If you think you can do this in 15 minutes, you are sadly mistaken. Take your time. You need at least 45 minutes.

And I'll show you how I actually double down on that when it comes time to looking at the actual onboarding form, which we'll get into afterwards. But that's always step one. I need an onboarding form to be filled out. Step two, book your onboarding call.

Click here to book your onboarding call with us if you haven't already booked it. I'll be speaking predominantly about your answers to this form so make sure the above has been filled out. And then usually number three will be the Slack channel that they need to join. Now they get a separate message and sometimes they just get immediately added and they'll start to see that inside of their own Slack because they'll get invitations saying, hey, so-and-so wants to work with you in Icarus Growth workspace.

## Part 2

So that's usually how it would work. And I'll show you what the Slack automations do so that you can see those too. Hoping this will be a fruitful venture for the two of us. Looking forward to working closely together.

Talk soon. So all of that goes through and then we also send over the service agreement which we've downloaded in this step here, which is a download contract HTTP request using the ID from the very, very first step. Once we've done all of this, the next thing that we do is we do three different things. We generate the Slack channels.

We generate a folder hierarchy for Google Drive, which is where all of our documentation is going to go. And we create our CRM updates. And these CRM updates are just making sure that we move the lead over from whatever stage they were to said person is now a customer and they signed for this amount. So step one is this.

So if you look at it from at a glance, it looks really complicated. All we're doing is some extensive. And then once we've completed the error handling, what will end up happening is we always end up with three folders. One folder called client, another folder called documentation, and a third folder called rag.

Rag is optional. I put that there because I was doing some stuff with AI agents to understand if I basically wanted to take every single transcription that occurred for every single client call, feed them into a pine cone vector store, and then do some crazy stuff with it. So that's the reason why that rag folder is there because it ends up being just a bunch of like loose text files. Would that happen whenever you do this?

So I just put that there so that there was they were just like sequestered over to the side. And I also use this to sort of like keep a record of it so that if I wanted to like train it, retrain it or just do other stuff. That's the reason why I have it there again, a bit beyond the not pay grade, but just the requirements of what you need. So the only thing you need to make sure you do is once you have from this flow a new person inside of your project management system, you're going to need to create or take that and take that person and then basically create some client folders.

So you have the folder one, which is client, the client's name, and then inside of that folder, you have the documentation folder. And then you want to have the IDs of those folders basically be fed back into your project management system so that they can be accessed via different automations. So that's step one. Then you can see here that we have Slack channel creation.

This is step two. With this, we are grabbing the same project record inside of our client's table, inside of Airtable, because the only thing that we're sending over is a record ID. And then we're creating a channel, we're inviting all of the automation bots, we're sending a first message, and then we're pinning it. So I'll show you what this looks like.

So this is what happens whenever a channel is created by that automation. You have a private channel with this particular name. I like to use a naming system, Icarus Growth X company name. And then it's, hey, first name, thrilled to have you in here.

This is where all of our conversations will be held. The team will be here to ask any questions you may have. If you haven't already, please book your onboarding call so you can see the calendar link there. Here's what your documentation will be held.

Google Drive, fill out the onboarding questionnaire. And that's the Airtable questionnaire. So all of that comes together through these steps. And then we just update the Airtable with the Slack Connect ID so that we can reference them whenever we want to send messages inside of that channel using our automations.

And then the third step is CRM updates. So we'll always take the same record or we'll basically use the email from said record or from said person and search our CRM for it. And if it doesn't exist already, we're going to create it and then say that this is a closed lead. If they already exist, we're going to say that this is a existing lead that we update opportunities for.

## Part 3

So that right there is the full onboarding form and flow to a T. So I'm going to basically use that to run through the logic behind all of the steps. So the moment a client signs your contract and sends a payment and automation trigger should do four things. And this is at the very least four things.

Create a Slack channel, update project management systems, send emails to clients and update CRMs. Number five is generating workspaces or project folders for different apps that you need for your service. So if you're doing a GTM system, you're going to need, if you're using, for example, Smart Lead, you're going to need to create either a new Smart Lead user or you're going to need to create a new workspace inside of Email Bison, whichever one that you're using. On top of that, if you're doing op systems and you build out onboarding flows for people, you will have all four of these for the, let's say you're working with agencies, you will have all four of these four people.

But if you are, if that, if said person needs another system to be started up, whenever somebody signs on, then you also need to add those as a fifth, sixth, seventh step as well. So for example, the content guys use a tool called frame.io, which is used for moving, managing the review process for videos and managing video uploads between different people, between the clients and the vendors and so on and so forth. You would need to create frame folders if you were doing ops systems for content people.

If you're working with an info products company or coaching program that uses school to add people to the community, step five is going to be a webhook into school. So you're going to add the person directly into the school communities that you own. So those are the steps that would need to be done. And you need to automate this because you don't want to be manually doing admin work the second that someone pays you.

If someone pays you in the middle of the night and they have to wait until the next night to get any information about how to proceed, they're often, oftentimes you're reducing time to value and you're also introducing buyer's remorse. And if you introduce buyer's remorse, people are going to look at you like an unprofessional outfit and you do not want that. So I've covered how the Slack channel stuff works. I've covered how the project management system works.

I've covered the email. The points of the email is to make sure that you get them to fill out the onboarding form and book an onboarding call and join your dedicated Slack channel. And you want to tell them as to the reasoning as to why they need to do all of those. And you can add an expected delivery date there as well.

And you need to update your CRMs as well. Now, if you have a team that you have assigned to different people, then step two, where you're updating your project management system here, what you may also want to do when you're adding people to Slack is add specific ops managers, account managers, or whoever it is that's going to be doing the work for said person through this onboarding automation. And if you are, if it's just one sort of small team, like three, four, five people, you can just fling absolutely everybody into those channels. It actually is beneficial if you do that because you kind of need what's called information saturation.

I believe that's a term, but it's basically the term that states that if you are the filter for information, everything passes through you and then things just become worse for your life, which also means that you end up spending more time for every single client that comes through. And it reduces the ability of your team to go in and sort of like jump ahead of you and answer questions or solve problems whilst you're not there. That's why I just throw my team into every single client channel so that they can see all of the stuff that's going on. If you have a, like a way larger team and you have a number of pods of people who are helping out with different things, then it's about determining which pod is going to be working with which client.

## Part 4

That can be a manual process. That can also be an automated process. And I've automated that in the past. So it's very much up to you what, to what level or to what degree you want to go there.

But project management system updates for the team, very important to have there. So that's part one done. That's everything done on that front. Now we are going to talk about the onboarding form.

And what I'm going to do with this whole process is show you an example onboarding form that I use with all of my clients. So this here is an example air table onboarding form. And you'll see that I have done it in different ways. But the whole point of this is I have a part one, a part two, a part three, and one last thing.

So I've made this a, enjoyable is the wrong word, but I've made, I've engineered the user interface for this so that the process of filling this out has the things that, that has things in it that mean that as they're progressing through things, they, one, know exactly what they need to do beforehand. And two, they know where they need to fill in certain fields. So it starts off with a little message. Usually it's like, please feel this at the best of your ability.

It will take you this much time to do it. I've already told them it's going to take ages. I don't even want to tell them how long they need to set aside. Usually if I tell them you need to set aside 45 minutes, it can help.

Sometimes it also just means, oh, I need 45 minutes for this. I'm just going to put whatever I need to put down here. So it is what it is. But I'll always start off with a message.

Heads up, we'll be asking for a lot of access to different software. So scan the form before filling it out. Because if you have, if you leave and go elsewhere, it won't also save. So I wanted to make that sure as well.

Please fill this into the best of your ability. We'll be on hand to help inside the Slack channel. Once you join, check your emails for the invitation. Because they would have come straight here from the onboarding flow.

If they haven't received the separate Slack message, then they haven't looked. They needed to check. So part one, basic details, name, email, company, name, website. And then please enter the emails of all people that will be communicating with us inside of the Slack Connect channel with our team.

Separated by comma. So Joe at your company, James at your company, Amy at your company. And the reason why I do that is because when going into Slack, you can add people to channel. Add to channel.

And then you would just type in all of their names. So it would be A, B, C, D, E. And then as you click add, you can then just basically make sure that everybody exists inside of the channel from there. That's all you need for part one.

Part two is specific to the offer. Part three is access. And a lot of the times it will stay the same. And it will also be the most intricate part of this process.

But part two here, because this is for sales systems, this is about the sales process. So I wanted to confirm a few things based on what's in front of me. So in this case, what are the exact package names, prices, and descriptions for your offers? So please provide the contract names, deliverables, and details, and any other payment plan options.

How many setters and closers do you plan to have in the first 90 days? And what are their names and emails? This is because if we're going to be doing things inside of Slack channels, I want to know who inside of Slack is part of the sales team. Who's going to be part of different new channels that I'm going to make?

And who are the users for the CRMs themselves? What are your working hours and time zones for sales operations? So this is needed for calendar booking, links, and automated follow-ups. And do you have a contract?

## Part 5

Now this one here is a conditional flow. So if I click no, then we know that there's nothing for us to do. If I click yes, are these contracts uploaded into PandaDoc as templates for every offer and pricing model? Oftentimes it's a no.

So what I ask for are the PDFs themselves or the Word documents for the contracts. And we can go in and we can duplicate those, put those inside of PandaDoc, and then do our contract signing and automations for, and contract creation flows as well. If I put a yes, then I say, please provide you URLs for each type of contract template you currently have uploaded to PandaDoc with a brief description of what's inside. So for example, tier one paid in full, tier one to pay, tier one monthly, tier two paid in full, tier two to pay, tier two monthly.

So on and so on and so on and so on. That just means that we have that as a store. Anybody who then goes in to try and make certain contracts, we know because if we work backwards from this point, we can make those contracts. And as we've made those contracts, it's great.

We know exactly what people were sold on. That also means that a lot of our report forms and our like some of the stuff that we also build out for the closers and the setters, they also get to be personalized based on the tiers that they've written down and all the information that they've written down here. So that's part two in a nutshell. Then we have part three, which is access.

We literally can't start without this. So please provide access to everything we're looking for here. Now, this is, I would copy these verbatim for your own form, especially with some of the ones that I'm, and I'll let you know which ones you should just copy verbatim. So, and copy the wording as well verbatim.

So please pay for a team plan for Airtable and add my, add email to your main workspace. This email is a, so I have two emails for Airtable. And my main email for my own sort of like internal operations is a different one. And this one is my main email now, but it's used for all of my client ones.

I don't think it matters too much. You can just use your own one. But if you wanted to, it would be very, it would be highly recommended that you create something like support or success at company.com And then just have all of these accesses funneled to that email so that you and your team can use two-factor or email logins just to get into that particular piece of software.

So pay for a team plan on Airtable. Then please add my email to your Slack workspace as a workspace admin. It needs to be a workspace admin so that we can create Slack bots. Now, sometimes they don't add you as a workspace admin.

And if you wanted to make a bot from scratch, you won't be able to do that unless you add a collaborator and you basically send them the link to go and install it for you. It's not too big of a deal, but as long as they add you to Slack, you can now see where all of their automations are going and you can see where all of their new channels are being created. Please obtain a make.com account and pay for the call plan or hire.

Paste the username and password you signed up with below once complete. Click here for a direct link. So where you see click here for a direct link, look at the bottom there. Look right there at the bottom.

Or, oh wait, you won't even be able to see it actually because I actually cut off a part of the bottom. But basically this right here, if I copy this link and show you, this is a referral link, which means more money. Don't be dumb. Make sure you get your referral money up.

And this is the same thing for this make.com account as well. So you can see here, register, PC equals Icarus Growth. So these are just links for them to just go in and make the accounts if they haven't already made them.

## Part 6

This one here would also be NAN if you use predominantly NAN here. And if I need both make and NAN, then I'll just get NAN on a call. But I've used make and my team used make since 2021, 2022, in fact, before we were even doing this as a service. So we predominantly use make for a lot of the builds.

It's also a little bit cleaner, a little bit quicker, but it's going to be NAN for you. So you want to get them to obtain an NAN account and start the free trial for the business plan or the first plan, wherever it's called. Then, in this case, please pay for a closed CRM account. Choose the essentials plan.

Provide your username and password below. We'll need to gain access via two-factor authentication on the onboarding call. More on that later. If you use GoHighLevel, this question will say, please create a GoHighLevel account and add email as a user on the agency side.

And then it would just be a tick box at that point. Then you have, please obtain an API key from OpenRouter and paste it below. Add $10 to the account and turn on AutoTopUp. So OpenRouter gives us access to all of the LLMs.

So if you are using any kind of AI step in any automation that you're using, you're going to want to use an API key from OpenRouter. If you're creating chatbots, not voice agents, actual chatbots, you actually need a ChatGPT API key here as well because you're using GPT assistance. You're not using the LLMs themselves. But if you're doing AI automations or you're using AI agents through NAN, a lot of the time you can use an OpenRouter key and that will just give you access to all of the LLMs and you won't need to do anything else on top of that.

You'll only need access to, for example, Gemini if you're analyzing videos or analyzing pictures as part of your offer. But that's not one of the four offers. So it's fine either way. And then I have this question here.

What is your current sales tech stack? Provide a list of all tools you actively use for sales. And I've created a non-exhaustive list of things to include and I've done them by bucket. So we have payment processes, contract software, call booking software, AI transcription for closing calls, iMessaging software, application form software, email marketing flow tools, newsletter software, funnel building tools.

So these are, this is nine sections of tools and it usually will trigger everybody to get, put down the entire list of stuff that they need. And then we just turn them to provide usernames and passwords for the current sales tech stack. And if they need to share direct access, share with my email, you 100% will need Pandadoc, but payment processes, email marketing, news that are only necessary if explicitly mentioned prior. So if we're not automating payment processing or doing anything on the accounts receivable side, then we don't need to worry about the payment processor side.

What tools do you not have above from the above list and from the above list, meaning this right here. If you do not have them, then we can, I can use that question to say I need A, B and C when I'm on the onboarding call, which we'll get into afterwards. Then we have pre, please provide the names and Slack IDs of the team members in your Slack workspace, include their roles in the business, their Slack user IDs, their emails and what the job titles are. For example, this person, this person, this person, we keep that in Airtable and same thing with the sales channels in Slack that the team currently use.

We keep that in Airtable too. So we can just, so, and the reason why I've got this stored here is literally because we can put this into a spreadsheet and we can import it and go and put it straight into Airtable. And what we have done here is we've created little diagrams. So we've just taken a screenshot and inside of our Google drive folder, we've gone to an app that helps out with creating annotations called a Notely.

## Part 7

And then we just give them instructions and we give them instructions through an image. So one, two, three, four, just copy this for everybody. It works like a charm. Every single person does it.

Same things with the Slack sales channels. I've done the same thing here. So click on the channel that you want. Number two, click at the top.

Number three, this is the channel ID right there. So just like that, we've now gotten all of the IDs for all of the people that we need. Final one, we now need to link Slack and Google to your Make account. Follow the instructions in the link in the video below to complete this.

Now, this one here is a gem when it works because the whole point of this is I want to get them to download a blueprint with the steps that I know are going to be troublesome for us when it comes time to using Slack or Google Drive inside of, Google Workspace, sorry, inside of their systems. So the way that it works is this. So if I open up the Loom video, I'm going to sort of like turn my, turn the voice off because you don't need to hear it. But basically I've shown them here.

This is the, I'm basically opening the form in front of them. And then from here, what I'm doing is I'm showing them what they need to do. They need to click the first link and that link is going to take them to a Google Drive link, which is a JSON file, a blueprint JSON. They'll download that.

Once they've downloaded it, you'll see that they need to go into Make. They log in. As they've logged in, they create a scenario. As they create a scenario, they need to click down here, import the blueprint, pick the file, and then click open.

And then it shows up with all of this. So you can see here that there are a number of different actions. Watch email, send an email, create a file slash folder shortcut. I'm basically asking for permissions where I cannot get their username and password.

I can't get their Slack username and password because usually it's linked to Google OAuth and I can't get their Google Workspace passwords because usually it's linked to Google OAuth and we do not take usernames and passwords for people's like main, like Gmail essentially. So, and as we're going through this, it's basically a video that describes you need to do this, you need to do this, you need to do this, you need to do this, you need to do this. I would recreate this exact video in the way that I'm doing it. Do it for NAN and do it for make.com

if you need make.com as well. And if you need for Zapier on the same one, I would also do it for Zapier. But because we do everything predominantly in make.com,

even as we're going in, you can see some of the stuff that actually gets done. Because we do this in make.com, we just done this in make.com, but I would systemize this and have this be a part of your process so that you can, the moment that this is filled in, you can pretty much go in and in one fell swoop have absolutely everything that you need.

So, that is the onboarding form. And the final thing here is this question here. So, this is called the focusing question. I got it off of, I think his name is Gary Keller from the book, The One Thing.

So, I'll always say, what is the one thing that you want from X or that you need to achieve X such that by doing it, everything else will become easier or everything else will become easier or unnecessary. So, the way that I phrased that question here is what is the one thing that you want to achieve from this engagement such that by getting it, everything else in your business will become easier and more efficient. and this is the narrowing, this is the real focus up because there will be, and this is important for when you start to get salespeople in as well, which is far, far, far down the line but it's very, very important.

## Part 8

There's always a disconnect between what was mentioned on the call to the salesperson versus what the account managers and the ops people will see when they start working with said person. This here is the bridge for that because they care about something and if the client, because it's not a prospect anymore, if the client mentions that they care about something and they do not receive it or that it's not front of mind or it's not taken into consideration, you will weaken the process of, you'll just weaken the entire sales, the entire engagement and yes, you may be able to deliver a really good product or deliver a really good service but there will always be 10, 20, 30% left missing because you didn't prioritise this one thing.

So this question is really, really important and it just helps you narrow down what you need to pay attention to the most. And some final things just about the form, make it look professional. You can use Typeform, you can use Fillout, you can use Tally. I use Airtable because it is my own, it is literally my own system.

You can use conditional logic. If they answer no to do you have a contract, show the file upload field. If they answer yes, show the Panda.question. So you need to design the form so that you get what you need from the form.

Set expectations at the top, which is exactly what I did and required fields. This is something I didn't dive into a lot. There were a lot of asterisks on basically every single question. Literally every single question should be required unless it's explicitly conditional.

You do not want to chase them for missing information later. So that is the onboarding form. Now, the onboarding call itself, after they filled out the form, the onboarding call will be taken. And then this is a 45 to 60 minute call where you go through a checklist to confirm everything.

You gain access to anything required. You do more detailed scoping and then you give them the roadmap and the timeline. All four things need to have been done. So with the onboarding call, you want to basically have on your own side a checklist open or even their form open during the call and you want to go through it line by line.

One thing that was also missing, which you also do at this point when you go through the onboarding form, is if you are doing GTM systems, for example, where I had in part two, where I was talking about the sales process, for GTM systems, you will often ask them questions about target market, chatbots as well. If you need to get a lot of information upfront and the information that you get upfront is going to allow you to, one, if you're doing GTM systems, get the right campaigns out. Two, if you're doing GTM systems, get the right target market and the right email copy and the right angles.

Three, if you're doing chatbots, it will allow you to make the system prompt as effective as humanly possible and it can also help you for, if you're doing chatbots, to get files upfront that the chatbots are going to need. And at this point, where you're going over the onboarding form, you almost want to re-ask some of those questions or dive into the information so that you can use the onboarding called transcript to buff up the thing that you're going to produce at the end. So your GTM systems, yes, you will ask certain questions about the niche and you'll ask certain questions about the offer.

You will dive into their answers in more detail on this part of the call so that you can determine the reasons as to why they want A, B and C. Likewise, for the chatbots, when you get to this part of the call, what you're going to need to do is dive into more of the minutia so that you can handle edge cases immediately. So if you're doing a receptionist chatbot or let's say a customer service chatbot for a SaaS and you're on the phone with the head of customer success, you've gotten files from the onboarding form about when they're opening times, well, not opening times, the FAQs and a number of other things about the app and their current roadmap.

## Part 9

You also have information about the people who are currently working with the team and a number of other questions and answers, just a Q&A list that you already have. From that, you would look at that and then on this call, you would confirm where, you would have confirmed earlier where there are some missing gaps. You use this part of the call to fill those holes in and then you take the transcript which you should be getting because you should have Fathom downloaded on your system. you get Fathom to basically give you the transcript so you just sit on the call, don't worry about taking any notes, you just talk in free flow in free form and then just take those transcripts and you put them into a Claude or a GPT and you combine that with the onboarding information, congratulations, you basically have the prompt almost completely done.

So that's kind of the important part of the onboarding call checklist anyways. So another thing that you're going to need to add to that is anything requiring two-factor. If you need to get two-factor authentication from any of the tools that you've been playing around with that you know that you've just gotten access to, now's the time to do it because if you do it any other point, it's usually going to be two weeks, one or two weeks after this point and you don't want to pull them into conversations and calls all the time. So you need to basically try and log in to everything that you receive and where you know that you need two-factor authentication because they have it set up, you need to get that sorted.

For me, I know the closed CRM will always ask for a six-digit code. Once I get that six-digit code, I'm good to go. One thing I do also like to do because I know that that six-digit code will come to the owner of the app via email. If I know what the subject line of the email is or the email recipient is, I can create an automation inside of Make which will basically look for that email on my behalf and then get those verification numbers.

It's a tricky way of doing it but it also means that if your team, if team members that aren't currently on the call who have their own laptops and their own desktops in different places need to log in to different places, you can get that sorted as well. But you need to have someone be inside of the systems before the end of that call. Do this live on the call, do not wait. It's such a bugbear when you don't have it.

Then detailed scoping. Now, there will be a separate video on scoping in and of itself. You've seen how I've done it on a sales call but for me, if I'm building a large project management build, I'll scope out every single system from onboarding to finished delivery. Like I mentioned in the second, in the part two of the sales call, if I have the department which is operations and I have seven or eight different things that make up operations.

So for example, onboarding, ideation because I used short form as an example before I use it again. Onboarding, ideation, scripting, editing, posting, auditing and reporting. If I have those seven, there's going to be a process for all of those seven. What I will do is I'll go through and I'll sit down with the client usually over a couple of extra calls exactly every single step so that no stone is left unturned and I can use what I see in front of me to design the systems and the scopes of the automations that need to be made so that my team can handle everything.

And you don't, you won't need to do this for intro offers and you oftentimes won't need to do this if you are doing something that isn't custom. For me, for example, the only time that I will ever do this intensive a call is if I am working with somebody in a niche that I have never worked with and I am dealing with softwares that I have never touched before. The moment I've done it once, this call gets considerably shorter. So for the people who do content and the info products companies that I work with, it's a normal onboarding call which takes 45 minutes to an hour.

## Part 10

For the new guys, they're on the phone with me for two to three hours and it is what it is and we go into real depth here and they soak it because they've already paid money in order to make sure that this stuff works. They're also getting a better understanding of their own processes which they sometimes don't even have a good grasp of. So, there's multiple benefits to this. If you bring one of your, if you, for example, you have a team and you have a developer, if you bring that developer on the call with you, they can build a relationship with the client which means that they can start to answer questions on your behalf or they can sort of jump, sort of like go over your head to answer basic questions because they feel more comfortable doing so when it comes down to a client management.

The client also gets more clarity on their own business and we, as in your team, get to see how the business model operates so for the next person that you sell, not only are the bills productized, we also have processes that we can refer to which give us more authority over what we build for the next person along the line. So, the steps are easy but they're also very, very detailed. Number one, split the departments up two, map out the activities from start to finish and then three, figure out what's being automated versus what's no longer going to exist. So, here's an example.

So, this is what it could look like. Now, this one here was I believe two and a half or three hours of calls but you can see here that there is a lot in front of us. I'm not going to dive straight into this because this is literally somebody's SOP but what I'll let you know, what you will notice is that there are these big orange bars at the bottom and then there's grey bars above it. This big orange bar, so this is called a swim lane and if I was to go in and just grab what that looks like, this is a lucid chart specific thing.

You can see here that it's literally just a horizontal lane. So, things go from left to right and this is how I will always build things. I will always say, alright, we're starting here, what do we need to do? alright, we do this, we do this, we do this, we do this and then somebody else will do something else.

So, it will go down here and then we'll realise that there's something else that needs to be automated so it will go down here. What that orange bar is is automation and what that basically means is whenever we have the conversations that we have with people that we're trying to automate stuff for, they'll be telling us about their systems and we'll be re-engineering their systems in lieu of what can be automated. So, all of these massive bars here, these are all automations. So, this is usually going to be one automation, this is another automation, this is another automation, this is one fat automation right here, this again is another automation and these are three separate automations right here.

So, you can see where the processes can start to develop when you sit down with the client and you do this for long enough. So, that's kind of an understanding of what process document looks like when talking about the proposed process and just as an understanding when I said split things up you can see here fulfillment has service delivery service delivery is onboarding, strategy, campaign management, inbox management, call attendance and campaign ordering and reporting. So, this is very much for a marketing agency as you can see and then finally you want to give them a roadmap and a

timeline so you want to end the call with a clear roadmap and then you'll basically say week one we're going to get this done week two we're going to get this one and done week three we'll do this week four we'll do this so on and so forth you want to split it up same way you would do so with like the three pillars where you start off with we're going to do this and then we're going to do this and then we're going to be on hand for blah blah blah blah blah you basically want to just spell that out but do so with like on a week to week basis and then you want to tell them

## Part 11

about the call cadence which is going to be you know every other week you also want to tell them about when this is expected to be finished and you also want to show them or tell them where if there are any hiccups this is where we will find them this is part of the process and we have this in place to alleviate that for when it comes and that is basically everything there so when you want when you get to this point you'll have an actual process and most people don't have a process they wing it they ask questions randomly they forget to get access to tools and they promise timelines that they

can't hit so the process completely eliminates all of that the automation itself makes you look professional from day one and it gets you all the work that you need in front of you the form gathers everything that you need in one shot and the call confirms everything gets you access to two-factor authentication and sets expectations the biggest mistakes are really just not automating the initial setup as an automations agency you don't really want to be that guy because it's a lack of skin in the game it's like the person who does cold email that can't use cold email to generate calls for

himself it's like the e-com email marketer who has a brand that doesn't use his own email marketing he hires an agency out to do his own stuff instead it's like the fat trainer it's the same metaphor if you want to call it mistake two is using a form with vague questions like tell me about your business it's just you need useful questions there not getting two-factor on the call waste of time if you don't do it not outlining the proposed process is also a waste of time and not giving a clear timeline is also a bad idea for the perception of what the client is going to see so as far as action

steps are concerned number one you want to set up your onboarding automations as outlined number two create your onboarding form number three create an onboarding checklist number four write your roadmap templates out or the little free pillars for your roadmap that you're going to look at if you are here and you do not have a client and you're looking to do these before you've even generated a single lead for yourself turn back right now and start generating leads because you do not need to be dealing with this until you're at this stage so that's just a word of advice word of warning don't

be the person who puts the cart before the horse don't be the person who does things that they don't need to do right now because they're afraid of doing the thing that they need to do to make money don't be that guy do not goodbye
