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
  source: "https://fast.wistia.com/embed/medias/598bxhfulx.json#media.captions[0].text"
  language: eng
  duration_seconds: 1309
  timestamps: false
source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843062/posts/2192469327"
synthesis: "[[README|Synthesis]]"
tags: [ai-assisted-agency, client-ascension, transcript, host-captions, model-ai-automation]
---

# 317 - 19 - Scoping Process Breakdown — Transcript

> Fetched from the host's own captions — **not** machine-transcribed.
> Source: `https://fast.wistia.com/embed/medias/598bxhfulx.json#media.captions[0].text` (raw payload kept in `_sources/317 - 19 - Scoping Process Breakdown/`).
> The source carried no timings, so this file has **no timestamps**. None have been inferred.
> For the curated synthesis of this lesson, see [[README]].

---

## Part 1

Okay, so you've seen the theory, now I'm gonna show you what it looks like in practice. So this is Lucidchart, this is what I'll always have built out. I will normally have multiple, multiple rows. So when I work with a lot of clients, I'll have like a ton of these little like rows full of things I'm going to use.

But the whole point of this is me basically describing the process of working through a problem so that you can generate a solution that you can build yourself if you're just having problems with understanding exactly what to build. So this is the process and the process starts with understanding the problem. If you do not understand the problem, you're screwed straight up. You don't know what you're doing.

You don't know what the goal is. You don't know what the problem is. You kind of in that, I don't know what I don't know kind of area or situation, you're screwed. Just go and find out what the problem is.

And you can find out what the problem is by looking at your fathom notes, looking at your recordings, just sitting and thinking. When you understand what the problem is, you will come to a conclusion where you'll be able to write out something that looks like this. So here I've written out. And if you remember this from the first part of this video, the goal.

The goal is this. Definition of done is just a couple of things that I would like to add, just to make sure that I've ticked off a couple of boxes, because each one of these is essentially just waypoints. And then the tech stack that's required. So the goal here is when a payment has been made, we put everything in place to begin work to where an account manager can take over and do what's needed.

Very, very, not even the greatest written goal, but it kind of solidifies exactly what the goal is. This is an onboarding flow, essentially. When a payment has been made, we put everything in place to begin the work. Okay, well, what's the definition of done here?

A new client record needs to be added to Airtable, new Google Drive folder hierarchy needs to get made, onboarding forms needs to be sent over, and Slack channels need to get built out. Okay, and this is the current tech stack that we have, Stripe, Airtable, MailChimp, and Gmail. So we know what the goal is. We know what this is meant to look like at the end.

All right, so how do we start? We already have the inputs being the tech stack, Stripe, Airtable, MailChimp, Gmail. We already know what's meant to happen at the start, which is a payment has been made. Therefore, we know that the first step here is payment via Stripe has been made.

Okay, now, what do we do next? This is the black box now. We're now in black box territory. We need to get from payment via Stripe has been made all the way over to client record added, Google Drive folder hierarchy, onboarding forms sent over, and Slack channels built out.

Okay, so what's the next logical thing that you need to do? Well, just as an understanding, and this is me going at this from an automation perspective, but there's going to be elements where every single element of, or every single thing that you could build will require you to understand this. This goes for any sales system where you need to build, like booked call automations, or analytics boards and things like that. Any of the ops stuff, which is kind of what this is, where there'll be maybe five, six, or seven scenarios, which are of a similar nature.

GTM systems, depending on where you start, if you start off with a list of contacts, you may need to enrich them with further information based on their emails, sorry, based on their website, based on the LinkedIn profiles, based on whatever you're finding online about them, about the news, based on other directories, whatever it may be. If you're starting off with companies, you may not even have websites. You may need to find a website so that you can enrich them with people and push them through a scrape that will get the contacts out, and they need to verify the contacts and blah, blah, blah, blah.

## Part 2

And for all of the chatbots, there's going to be a conversation flow. So it's going to be this first step for a chatbot will be hello, for example, and then right through, going through the process of finishing the conversation to where the goal being, you know, a call has been booked, or a bug has been solved, or it's been, or a person has been routed to the necessary agent. Those being the goals, those being the endpoints, you start somewhere, you have a black box, you end there. Every single one of these systems are going to require you to be able to do this.

So I'm going to work through this. I'm going to basically just like talk out loud whilst I work through this. So payment via Stripe has been made. I know that we are sending a bunch of stuff.

We are sending over onboarding forms. We're building out Slack channels. We're building out Google Drive hierarchies, and we're adding new clients to Airtable. For us to do that, we need the client's information.

Where are we going to get the client's information? Well, if a payment via Stripe has been made, then it means that the likelihood is Stripe has given some information about the person who made the payment. So what information is there? This is now where looking at the documentation of the app is important.

So I'll show you, and I've already done this process, so I'll show you my actual working logic. And this was actually a great process to go through because it wasn't even easy. So what I'll always do is I'll go Stripe, and then I'll go either Make or N-A-N. In this case, I actually went Make Integration.

So Item Make Integration or Tool Make Integration. You can see the Stripe has its own version, and then you have this right here. So this is what I clicked on. I clicked on this, and it said, build your Stripe integrations.

Create custom Stripe workflows by choosing triggers, actions, and searches. The reason why I come here is because if there is a connection from one app to another, I will find it out here. And these are the specific webhooks, actions, triggers, and search modules that are inside of Make that I can use for my own particular purposes. So in this particular situation, the action is a payment has been made via Stripe.

If I looked here, this is a trigger. The only trigger is watch events. Okay, so what does watch events mean? Knowing how APIs and things like that work, knowing that this Instant Acid is a webhook, I know that this is a webhook.

If I was to do this through N-A-N, for example, I could say Stripe N-A-N integration. And it would take me down here to the N-A-N integrations in Stripe. There's a bit more information here, and it's a bit harder to read for the most part. But from here, I get documentation and popular ways to use the Stripe integration.

So I could click on those to see what's going on. Or I could click on the documentation. So Stripe Node Docs and Examples being one of them. Okay, so use the Stripe Node to automate work in Stripe and integrate Stripe with other applications.

Any hands built in support for a wide range of Stripe features, including getting balances, creating charges, and deleting customers. You'll find all of them on this page. All right, well, I want to know what goes on when there is a webhook. So I'm looking at this.

A lot of these are like add a customer, update a customer, create a customer, create a charge. These are all operations. These are all actions. So what I'll do instead is I'll just go into N-A-N in the first place.

So this is exactly what I did. I went in and it started off like this. I just typed in Stripe. And then I could see here that there were 149 different triggers.

All right. Well, which trigger do we need? The trigger that we need is a payment via Stripe has been made. So a payment has been made by a user.

## Part 3

So if I type in payment. Okay, so we have payment intent. And then we have payment method. And then we have, okay, so let's just say succeeded.

On payment intent succeeded. On order payment succeeded. On charge succeeded. Okay, so it's going to be a charge.

Okay, charge succeeded. Okay, so what happens here? So what I could do here is I could create a credential. I could add my Stripe secret key here if I wanted to.

Or, and this is where things get a little bit more technical. And this is where if you need to go here, there are shortcuts. And I'll show you what those shortcuts are. But I'm just explaining my own thought process here.

I'm just going to go straight to the API documentation. So if I go to Stripe API documentation, it will take me here. This may scare you. Do not let it scare you.

Because one thing that you can do if you're ever having problems is just press Control P on whatever page that you're looking at and print off everything on the page and then feed it into Claude or Manus or Gemini and it will just feed you back what you're looking for. You can just query it from there. If I click find anything, I've already done this. I just wanted to see what would happen if I typed in charge succeeded.

Because that was what I'm looking for. Now that I've done that, it's taking me here. Okay, what is this? Well, it's telling me that data.object

is a charge. There's also another link here. Let me just click it and see where it takes us. This has taken us to an object.

Okay, nice. So now it's basically saying that whenever a charge succeeded action has been picked up, we get this back. An object is basically what we get back. So we get an ID, we get an amount.

Okay, is there any information about the customer? There is here, customer. ID of the customer this charge is for if one exists. And it looks like you could expand it.

So if I click on this, maybe it will show me some more stuff. ID, object, customer, blah, blah, blah, blah, blah. I'm basically in the right spot anyways. And this is just me knowing how Stripe works.

But the long and short of this is because we have information from a customer inside of this part here, we can basically say that we want to grab the customer's details. And grabbing the customer's details is basically get customer. Because all we need is an email. It's the only thing we need.

And we're always going to have an email here. So if we put grab the customer's details to get the email, that is the entirety of that point. Once we've grabbed the email, the next thing that we need to do, well, what is the next thing we need to do? Let's look at a goal.

The goal is when a payment has been made, we put everything in place to begin work to where an account manager can take over and do what's needed. First thing we need is to create a new client record in Airtable. Now, we can, once a payment in Stripe has been made, we can grab the customer's details to get their email. We may need to confirm if this is a payment, if this is payment two of six, if this is like a normal retainer payment, if this is the first payment, whatever this may be, right?

So we may want to search inside of Airtable to see if this person already exists. So if we search our Airtable to see if the person exists, maybe the person will exist. And at this point, we bring out our triangle because this is a decision. And if we say exists, question mark, then if they do exist, we kind of don't want to run this process again because this is an onboarding process.

It just means that they've paid us like the second or third or fourth time. So let's just not do it then. So we'll just drag the yes down there. And then if they do not exist, then we will create them.

## Part 4

So now we create a new person under clients in Airtable. And that has solved for this first step here. New client record added to Airtable. All good there.

Now we need to create a Google Drive folder hierarchy, send over onboarding forms and build out the Slack channels. So we can confirm that we have a new client just based off of this information. I don't know why I changed the font. Sorry, this is messing up my OCD.

But we can basically, after we've created a new person under the clients table, we can go in and we can do a couple of things. First thing being, because now that we have an email, we are going to create a Google Drive folder inside of our clients, inside of our main clients folder. Okay, that's all good. Now, once we create that Google Drive folder, we then want to create a bunch of other folders inside of it.

So we want to create the other necessary folders. Now we need to obviously make sure that for we put everything in place to begin work to where the account manager can take over and do what's needed. Well, right now we've created a random folder. We don't know if the account manager has access to it.

So we can just create share links or share folders. Create a share link for the folders. Create a share link for the folders. Just like that.

So now we've knocked out number two. Then we need to send over the onboarding forms and build out the Slack channels. Okay, so for this, we are going to create an email. Use Gmail to send over an email with the onboarding links or with onboarding form and call links.

And that's everything there. And what we can do, if we really wanted to, is we could drag this over. And let's say we had the email written out. It could be, hey, name.

So happy to hear from you again. Welcome to the team. Blah, blah, blah. And you can write this out in HTML and stick it in here and it will read it as HTML.

And you can just use that for what you're looking for. It picks up a bunch of different languages here. So you can see this just like that. You can have that there.

You can have your links there. This is great for if you're sending this over to any other developers who need access to things that you may not have already given them. So, for example, if you're creating this whole process out for somebody else to build, whether it be a developer or somebody else on like Upwork or online jobs who's going to come in and help do some of this building out for you. If you give them this, they have everything that they need.

They know exactly what the email is meant to be. They know what the links are because the links are already inside of there. Yada, yada, yada. So you want to use Gmail to send over an email with the onboarding form and call links.

That knocks out item number three. And then item number four is building out the Slack channels. So here, we want to build out the Slack channels. Now, building out the Slack channels in and of themselves is not actually as straightforward as it would lend you to believe because we need to create a Slack channel.

But in doing so, we need to make sure that the Slack channel has a particular naming system. And if I go into Slack make integration to see how to automate with Slack. You'll see that when I click here, that one of the actions that you can take is to, where has it gone? Select the topic, upload, get a private channel message, create a channel, just like that.

So you can actually create a channel. We know that that exists. I do know already that you need to make sure that the name of the channel doesn't have any spaces or any particular special characters that would break sort of like the naming convention that Slack will allow you to have. So I know that the very first step of this isn't just create this channel, it's to create a string that can be used as a channel name.

## Part 5

And then after that, we create a channel. Now, we don't just want to have an empty Slack channel, we want to invite the users. So, we can put here, invite users to Slack channel. Now, this is all fine and good.

This is it. This is it done, by the way. So, this is the entire flow done. There will be some intricacies and it's up to you to actually get your hands dirty with the tools to try out different elements of this.

So, you already saw that we went in to grab the customer's details from the payment via Stripe. It's a point. We also will need to create a Google Drive folder inside of the clients folder. Are there any intricacies there?

Is there anything weird that happens? So, what you can do is you can create just a naked automation and this naked automation right here, you could just open up Google Drive. And then you can, let's say we wanted to create a folder. We would just go in, we would try and create the folder.

We'll pick the location, we'll create a name. And then once we've done it, we'll see. We'll just do it here, for example. Okay, does anything weird happen if we run this?

Oh, well, nothing weird happens, but this is what we get out of it. We get a created time, we get a modified time, we get a folder ID, we get a web view link, we get an icon link. We get some owners. We get some owners, and we get a number of other things as well.

So, that's basically what you want to do in part when you're building out some of these scopes just to confirm that what you're giving people is something that is also possible. You kind of wanted to split this up into the requisite elements of the goal, and determining that these are actually doable. This is not only great for you, but this is great for if you're handing things, something complex over to somebody that doesn't know how to do this right now. This is not only the fact that you don't know how to do this right now, but this is the difference between you sitting down for eight hours a day actually doing this stuff, versus having somebody do this on your behalf by showing them information, or telling them where to find the information and just having them do it.

So that's scoping, this is a very, very core element to what would need to be done, and I've just shown you for an ops build, what can be done as well is if you have a prompt that you're working on, or you have a particular flow that you're working on for a chatbot, this could look very, very different in the sense that it would be, okay, so first message received by the user. And then at that point, the next step that you're going to want to have would be to send the user details through GHL Automation, and then once that's been picked up, the next thing you want to do is send the info over to, you know, make, to create the assistant message.

messages, messages, and then after that assistant creates message based on its instructions, and passes over a thread ID, and then you basically want to go in and you want to store the thread ID. And then send GPT assistant response VR messages or email or whatever it may be. and then just wait for anyone to wait for a response. This is the basic version of what a chatbot flow would look like.

And you can see here, it's going to loop on itself like that. This is a very, very basic version of this. And most chatbot scopes will have these elements inside of it. And it's just about you making sure that once you build out everything that you want to do, you want to have to do it.

And then you want to wait for a response. So right now, you may wait for a response. You may just be or you may wait a day and then send out send out some templatized follow up responses based on what was spoken about before you want to do it. And it's just about you making sure that once you build out every element of the chatbot that you're creating that you account for the things that could be in this situation.

## Part 6

So right now, you may wait for a response. You may just be or you may wait a day and then send out send out some templatized follow up responses based on what was spoken about beforehand. So these are just some of the things that would that it would look like. So this is what a custom automation side of an op system would look like.

This is what a automation or a system that's powering a chatbot would look like. So being able to do this, being able to understand how this works, super, super important and is also very much necessary if you are going to be building anything using this business model. There's only so much you can get away with just outsourcing and copying and pasting templates. If you don't know the logic and you can't translate that logic into different steps, then you are going to be caught between a rock and a hard place when things get tough.
