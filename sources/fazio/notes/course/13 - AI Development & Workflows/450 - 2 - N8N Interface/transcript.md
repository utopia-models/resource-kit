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
  source: "https://fast.wistia.com/embed/medias/n55j00g3e7.json#media.captions[0].text"
  language: eng
  duration_seconds: 926
  timestamps: false
source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843104/posts/2192469509"
synthesis: "[[README|Synthesis]]"
tags: [ai-assisted-agency, client-ascension, transcript, host-captions, ai-development-workflows]
---

# 450 - 2 - N8N Interface — Transcript

> Fetched from the host's own captions — **not** machine-transcribed.
> Source: `https://fast.wistia.com/embed/medias/n55j00g3e7.json#media.captions[0].text` (raw payload kept in `_sources/450 - 2 - N8N Interface/`).
> The source carried no timings, so this file has **no timestamps**. None have been inferred.
> For the curated synthesis of this lesson, see [[README]].

---

## Part 1

What's up, guys? Lucas here. In this one, we're just going to be going over the very basics of the N8N interface. I want you guys to get an idea of what the canvas looks like, how to set up your workflows, and using project folders and things like that.

So I'm just going to get straight into it. So let's switch over to the main N8N page. If you sign up for N8N Cloud, this is the first page that you're going to see. It's going to be showing you an overview.

When you start, there'll be no workflows in here, but afterwards, all your workflows will be listed here. Next will be credentials, and this is where you can manage the different accounts that you've got connected to N8N. Over here, you can see when I click credentials, we've now got create credential up here, and we can click create credential and choose our app and then add a new credential. Then execution shows you the recent runs that have happened from the workflows in your N8N library.

And then a recent thing they've added is data tables. This is where you can actually store information, execution results. You can share data between workflows, all sorts of stuff. This is a brand new feature.

We'll go over that a little bit later in the course. So on the left side here, you will also see there's overview and there's personal. So overview is your entire N8N instance, personal or the ones just assigned to you. Most of you probably don't have team members or people added yet already.

That's totally fine. So don't worry about that for now. Then here you'll see projects. When you want to create, this is where you can organize your workflows into different projects based on what you are working on.

So, you know, this is creating your project and you see here, just give it a name, a title one. And you can add members if you have other members that are part of your N8N instance, and then we will save it. And here we will have our own set of credentials, executions, variables, and workflows. So if you haven't shared this project with people from the project settings, they won't be able to see the stuff that's in here.

So for now, we're just going to leave that one alone. We're going to go back to overview and we're going to set up our first workflow. And again, I'm just going to be showing you the interface. We're going to be building a workflow directly on this.

When you want to create a workflow, we're just going to click create workflow in the top right here. Now, again, I am on the N8N beta. They've recently added a new feature called build with AI, and it's pretty sick. Basically, the way this works is you just describe, you know, what you want to happen in the workflow, and it builds it for you.

I'll show you that a bit later on. We're not going to look at that for now because we're going to get started on showing you guys how to build N8N flows from scratch. Now, if you have an existing template, you can click the three little buttons here and click import from file and upload your JSON file. Or you can open the JSON file in a text editor, do command A or control A, then command C or control C, copy it, and paste the text directly into the workflow page.

Then it will show up with your workflow. Also, you can rename the workflow up here. We're going to call this C-A-N-A-N-Test. If I can type properly, that'd be great.

And, of course, we can add tags to tag it by, you know, different, you know, whatever we kind of categorize throughout our N8N instance. So, this is the main workspace area. This is where you're actually going to be building your automation. As you can see, this is called the editor.

We're going to go back to that in a second. We're going to be starting adding some different nodes to show you how that looks like. But for now, we're going to show you the next one, which is executions. When an N8N flow is active up here, after you have built the flow and set it to active, that's how, you know, in Zapier, when you've got a zap turned on or off, exact same thing.

## Part 2

So, if your trigger is, say, a Calendly event being created, and you want that to happen for every time a Calendly event is created, then you would set the workflow to active. When it is active, you won't actually see the workflow running when you go to the editor. Instead, you'll see all those runs here under executions. And then, evaluations is basically where you can add different triggers to do a breakdown of your workflow and test it over multiple inputs.

So, let's go back here, and we're going to have a look at the bottom section here, which is called logs. This is where, when you run or test a workflow, you will see the information along here for each node and its output. So, we're going to go over to the right side here. We're going to click the little plus button.

And the first thing it's going to ask you to add is a trigger. There needs to be something that will set off a chain of events in your workflow. And if we already set it to trigger manually, which just means that it will only run when we click a big execute button that will show up here. If I add this, so you've got this big orange execute button, that is what will start the workflow.

But, that's unlikely to be what we're going to use. Instead, it is more likely that we will set something on a schedule, where we can set the trigger interval, like days, seconds, minutes, hours, etc. And that then will execute the workflow. The other one that's most likely is potentially a webhook, which is when information is received from another app, which if you use something like GoHighLevel or you set up webhooks before, you kind of know what that's like.

A form submission, this is what a lot of the templates you'll see are using, because we need to get that information quickly about, like I was going to say, for the funnel copywriter, we need that brand information input just directly from the funnel builder, the person making the funnel. So, we use a form, and it works very much like Typeform or any of those, give it a title, you can add different types of fields. It's pretty basic, but it does work. Now, I have noticed that if you go over something like 250 characters on a text box, it does have an issue actually executing, in which case you would probably want to use something like Typeform to get your data in.

Then, when executed by another workflow, this runs the flow when it's called by the execute workflow node from a different workflow. Say you've got one big workflow, and you are afraid that having this one massive workflow being the number one thing for everything in this process might mess things up. You can split that out into different workflows, and then just add an execute workflow node to the section where you want that workflow to run. This just means you can break up your flows into significantly kind of, you know, easier to manage sort of setups.

So, you might have one actual system, but you could have, say, five workflows that run as part of that system, and you might put them all in one folder. So, you can always access those workflows, and it's also easier for debugging, because you can find where the direct issue is in the exact kind of workflow, or the section of the process that workflow handles. Then, there is on chat message. Now, if I showed you the log section below, you'll see chat has popped up now.

This basically means when I type in here, that triggers the workflow to begin. And, as I said, remember over here, we get our output. So, we can see that we got a session ID, we got the action, and then what I typed was test. So, we see the chat input was test.

This is a little different now. And then, finally, we have a few other ways, but let's look at probably the most common one you're going to use, which is on app event. This works very much like Zapier. N8N's got connections to a number of existing apps out there, and depending on an action that takes place in those apps, N8N can trigger the workflow and run.

## Part 3

So, for instance, say it was Airtable. There's a on a new Airtable event trigger. So, on a new trigger, it checks for the trigger every minute, hour, day, etc. And then, you'll put in your base URL, your table URL, and then the trigger field.

So, when a change happens in that field, in that base, in that table that's in that base, then the workflow will trigger. Other apps, there's a ton of them here, as you can see, but a common one as well might be Google Sheets. When you update a row in Google Sheets. So, yeah, on row added, maybe you've added a new row to a document that we check every minute.

When we choose the document from our list of documents from our connected Google account, and then this is what it triggers on, row added, updated, or added, or updated. But a few other options, like day location on Sheet, daytime render, things like that. So, that is what is going to start the flow. So, again, just to run over that very quickly, this is your main editor.

Executions shows you all the runs. See, that's actually the test run around with the chat there. We can see it there. And then evaluations is for testing your workflow.

In the editor, there's a number of other quick kind of tricks to know. For instance, these over here, these will zoom to fit. So, they'll zoom out so you can see the whole workflow in one space. You can obviously zoom in and zoom out.

Now, I tend to, I use a trackpad, so I just kind of move around and I zoom in and out with pinch and zoom. You can reset the zoom, and then you can tidy up. When you've got a lot of nodes all in one place, they often get very, you know, disorganized. So, this will tidy up and organize things in a clean way.

You rename it up here. You can add tags here. And when you've got your workflow ready and you've got your trigger set up, everything's good to go. You can set it to live, and then it will run automatically when the trigger fires.

Make sure you're always saving. This is a big issue. It's very, very easy to forget to save and make major changes. And then you go back the next time.

I did it the other day. I had a vector store setup I was doing. I just copied over a vector store ingest workflow I already had. And then I changed it to a different Superbase instance.

Then at some point, I refreshed the page, completely forgot that I'd done that. And it reverted back to the original Superbase instance I was using when I copied the workflow over. And it ended up putting a bunch of files into a vector store I didn't want it in there. So, I had to go through and find a way to delete all of those.

So, that's a common sort of issue to run into as well. The other thing we have here is workflow history. So, you can restore previous versions of the workflow. Say, make some changes and you don't like it.

You can go back here and restore it. You can clone to a new workflow, open the version in a new tab. You can download it. And then we've got the plus button here to add new triggers or new nodes.

This is the command bar. You probably don't need this, but it can be useful. The other thing that you might want to add just for your own records and to keep track of things is the sticky note. Sticky note is just exactly what it sounds like.

It's a sticky note. You can resize it. You double click on it to edit it and it uses markdown formatting for editing. So, you can see there's two hashes there and I'm a node.

And so, that's now the heading title. They also have a guide there on using it. You can also right click and you can change the color. So, you can have multiple different ones.

## Part 4

One thing I think I've seen people do is once they got their whole thing set up, their whole workflow set up, these are all going to be behind the nodes. So, they might actually drag this around a whole section and name it like, you know, processing section or whatever. Just so they can easily see at a glance what is happening in that section. Then, we have the focus panel.

So, here is where you can select a node and see information on it over here. And it makes it super easy just to edit and modify. And then, you've got your N8N AI. That's only there if you were on the N8N cloud version of your self-host.

That will not be there. But, it is a super handy tool. They've got to ask where you can ask questions about your workflow and any errors that might show up. And they've got build, which will actually build the workflows for you.

So, that is the primary setup of N8N. This is just to give you an intro to the UI, what it's going to look like. What I'm going to do now is I'm just going to import a workflow just to show you what that looks like and what a full finished workflow looks like here on the screen. And then, in the next video, we'll be going over how to add your own nodes and how to add credentials and things like that.

So, let's take a look at importing a workflow. We're going to go import from file. I'm going to go to my downloads. I'm going to find an existing JSON workflow.

Okay, I go in here. I'm going to click enter. And you can see it's fully imported the workflow. Now, one of the things I'm going to do is remember I mentioned that tidy up nodes.

I move all this stuff here and I make things look all messy and all over the place. I can just right-click here and click tidy up workflow and it will tidy up. I can also say I move this here and this here and this here. I can select just these nodes and right-click tidy up selection and it will just tidy up these ones here.

Then, again, I can just do tidy up workflow. It's all in one line. So, that's what the workflow would look like in here. For an example of what it looks like when you double-click on a node, so you edit nodes by double-clicking, double-click on the AI agent node.

And here you can see we've got a number of parameters that we have filled out. So, for instance, we're looking at source for prompt. And basically, that's where are we sending the, where are we receiving the prompt from for our agent. So, you can either do it from the previous chat trigger node, a connected chat trigger node.

So, that's if you want to just send a message in the chat and it goes directly to your agent. Or you define it below. And then when you select define below, you will see this full user message section. I'll be going over how to write those, now to set those up later on.

You'll also notice there's fixed and expression. Expression means that there are elements from previous nodes that are referenced in this prompt. So, you can see there it says json.industry type.

And that's going to be coming from our form. So, instead of it sending json.industry type to our AI chat model, it's actually going to replace that string with the actual text we input in our form. This is like a placeholder text.

It's telling it what is the information you want in there and where to find it. Then down here, we have a, well, we require specific output format. This is if you want a very specific format of the output over here on the right-hand side or if you want just one large message. If you don't set a specific output format, then you will just end up with one item named output with AI agent's response in it.

But we can split that out. For instance, we wanted, you know, different elements of this report all in different sections. We can give it an output format and it'll follow up that. Enable fallback models means you can enable another AI model in case your current one fails.

## Part 5

System message is like the user prompt. This is giving a rules for it to follow. And then max iteration six means how many times is it going to iterate over its response. This is just to help with speed and make sure that it doesn't take too long to get us the information we need.

So, that's what an AI agent node looks like. We also have something called process form data over here. And all this really is, this was called a set node. And really, it's just giving us a more easy to reference name.

So, you can see over here, like if we wanted to reference the business name from our form in one of the later nodes, we would have to put in this big long string here. Instead, we can just give it a name like business name. And now we just have to do JSON.businessName and it will pull that information from the form.

We'll go over these nodes a bit more in detail later on. I just want to show you quickly what it looks like when you edit a node and what a few of the different kinds of ones look like. But that's the interface. That's how it works.

Again, to move around this, you can zoom in and out with like a trackpad. I believe you can hold space if you don't, if you're using a mouse to drag around like this. And then, of course, you can use the plus and minus to zoom in and out and reset your zoom. Zoom in there, actually.

And fit the whole workflow in the screen and then tidy up the workflow. So, that is the basics of the NAA interface. As I said, next video, we're going over some more in detail stuff on credentials and getting some of these nodes set up for you. So, I will see you in the next one.

Peace.
