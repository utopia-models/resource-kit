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
  source: "https://fast.wistia.com/embed/medias/902a4qv09o.json#media.captions[0].text"
  language: eng
  duration_seconds: 1264
  timestamps: false
source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2159184306/posts/2189330614"
synthesis: "[[README|Synthesis]]"
tags: [ai-assisted-agency, client-ascension, transcript, host-captions, ai-development-workflows]
---

# 447 - First Win Working Automation in 10 Minutes — Transcript

> Fetched from the host's own captions — **not** machine-transcribed.
> Source: `https://fast.wistia.com/embed/medias/902a4qv09o.json#media.captions[0].text` (raw payload kept in `_sources/447 - First Win Working Automation in 10 Minutes/`).
> The source carried no timings, so this file has **no timestamps**. None have been inferred.
> For the curated synthesis of this lesson, see [[README]].

---

## Part 1

So guys, Lucas here. So you probably saw me in one of the last modules. Now we're going to be going into a little bit about N8N. Now, as you know, as part of this course, we give you a number of templates and later on, we're going to show you how to customize those and teach you more about N8N overall.

But I want to get you guys following along with the tutorial straight away to show you a cool, simple little automation that we're going to build to kind of give you a quick win. Now, we're not going to give you the template for this one. This one, I'm going to give you some written instructions below along with this diagram. And then you're going to follow along with me here as we create this.

So if you haven't signed up for anything yet, go watch the first one of the first modules where I explain how to do that, sign up and then create a new workflow. And I'm going to explain what we're going to do. So in this scenario, we're creating an automation for a productized design agency. That's a random example I chose.

So with a productized design agency, clients will pay a retainer and then they will submit requests of things they want you to complete via a form. So our automation here is going to use a form submission as the trigger. So when someone submits a form, the automation will begin. The next step will summarize and format the requests sent from the client, then it will create a Trello card, and then it will send you a Slack message to tell you that this request has been submitted.

So we're going to build this right from scratch. So we go back to NAN here. You can see we've got add first step. So our first step is going to be on form submission.

Now, NAN's got its own built in form builder. So we're going to create a form, we're going to title it request form. And we don't have a description, let's just say, you know, submit your design request here. Now we're going to add some elements.

So our form element, the first thing we're going to get is name. So let's be the client's name, or your acquired field. Next field is going to be, let's see, probably email, what's the client's email, then it's going to be priority. Now here, you can actually change the element type, you can choose from a drop down list.

So let's say, you know, high, medium, and low. Then, say it's multiple choice. And then we're going to do add form or some multiple. So we're going to add, what else?

Due date. So when is it due? I think we can actually do a calendar element here. Date.

Yep. There we go. So we will have the client's name, their email, the priority, the due date. Oh, we also actually, we need the request details.

So here, they're going to add their request, even moves a bit further up. So I'm just going to drag this up a little bit. If I can select little dots here and just drag there. And then bring this right under email.

So it's perfect. So they will see a form that has their name, their email, the request details, the priority, and the due date. So it's set to respond on the form of submitted. Now I can set all these required fields, but we're using this as a test form, so we don't really need to do that.

So on form submission, that's set up, our form is set up. Now we're going to see what that looks like in a moment. But the next thing we're going to do is we're going to go back to our diagram. The next thing is the AI summarize and format.

So let's do plus, we're going to choose AI, and then we're going to do AI agent. And you're going to see that it's going to be trying to get the prompt from the previous trigger. No, we don't want that. We want to define it below.

## Part 2

And we're going to also add a system message. This is one of the benefits of AI agents. You can give it two roles. So I'm going to just expand this a little bit.

And we're going to change this to expression. Yeah, actually, we'll start with the system message. We're going to say, I think this here, like a bigger, you are an expert task categorizer. Your job is to analyze inputs and categorize requests from clients to create a detailed Trello card that will include the client's name, client email address, request, request, request details, task priority, and due date.

And then in the user message, we're going to say, categorize and create the Trello card for the following request. Then we'll do yeah, we'll just do that. So basically, after that, then we'll get the form input details in there. We might have to do client name and things and stuff like that.

We'll we'll see now. So okay, next step, we need to add a chat model. Now, and later on, I talked a bit about this. But instead of choosing from Claude or chat GPT or whatever, we can just choose open router.

An open router is the kind of that gives access to basically every AI model that's out there for this one. I've automatically selected GPT 4.1 mini. That's all we're really going to need for this.

It doesn't need to be a super powerful model. And the next thing we want, we want to get the output from this in separate details. We don't want just one AI string response, we want to get, you know, the name, the everything in the form, the requests, the date, also as separate items. And to do that, we can use something called an output parser.

Now, if we click require specific output format, you'll see we just got this output parser down here. So if I go here now, and I select plus, we can choose a structured output parser. And there's two examples for the schema type, you can generate from a JSON example, or define using a JSON schema. Now, what I did was I took this here, gave it to Claude as an example of an output parser schema.

And then I told it the details that I was going to need. And it created a nice little schema here for me that includes the client name, email, company title. So there's some extra ones here that we might not have, but that's fine. We don't really need that.

We can have extra ones. That's all good. So that means that we're gonna get our proper response out of this. Going back to the flowchart, then we want to create a Trello card.

Now, this is the only one that's a bit, I would say janky a little bit. But let me show you how this works. So we're going to include Trello. And we're going to look for create a card.

Here it is. Create a card. Card, option create. Now, I'm going to show you how to study a Trello account, because this was already set up.

But I'm going to delete this. So I can show you how to do this again. So we're going to create a new credential. And the first thing you're going to do is open the docs.

Always just read the docs. These are fantastic docs from what's called an NADN that explain in detail how to set all these up. So we need an API key and an API token. Token is the important part here.

I'll explain why in a moment. So it's going to ask us to open the Trello powerup admin portal. You'll obviously have to have a Trello account signed up. We're going to click this link.

It'll take me to my Trello account. You can see I've set a few of these up, but I'm going to do another one. NADN CA test integration, the workspace. I'm going to choose client ascension email, just my burner email, author, Lucas.

For the iPhone connector, I'm just going to say Google.com. This doesn't really matter. Just have something in there. So let's create that.

## Part 3

Now, if we go down to API key, we can generate a new API key. And here's our API key. We can copy that to the clipboard. And that's the first thing we're going to put in.

Now in your head, you might automatically be thinking, oh yeah, I'll copy the secret next. That's usually what we do. You're right. But that's not what we're doing this time.

Instead, we're going to generate a token, this link here, token. So let's click this and it'll do this here. Just give it access to boards, blah, blah, blah. Just allow that.

And now we've got our access token. So go back here and we paste this in save. We're good to go. Now we have access to our Trello account.

So we want to create a card. Now I've created a board here. It's called N8N test. As you can see.

Now, if we go back here, you'll see that it's going to ask for the list ID. Now, this is the one that's a bit awkward to get, but here's the really simple way to do it. We're going to go back to N8N tests. We're going to create a test card.

That's created. Now, if we go to our URL up here and we add dot J S O N to the end. So we're looking for this ID. I typed in request because that's the name of our list.

And if you see here, we've got list ID, just here, list ID, name, request, board things. All right. So that's all we're looking for. So list ID is here.

I'm going to copy that. We're going to go back here, paste that in. So that means it will create a card in that list. And now we're going to submit a form and then we'll add the Slack message afterwards.

Actually, it's not the Slack message. So the Slack message. So we're going to do Slack. We're going to do send, send a message.

Mine's already connected. Again, this is a simple OAuth. It's literally just you click connect my account and log in with Slack. We're going to close this.

We're going to send a message to a user. It's going to send it to me in Slack. Let's see if we can refresh this list. Nope.

Okay. I might need to actually log in again. Let's try this. There you go. Different Slack account.

All right. We're good. So let's type in Lucas. There's a lot of users in our client ascension Slack.

So it's like a second, but let's just see Lucas. Lucas. Okay. Simple text message. Now we're not going to write this yet.

Well, we can't. We can say new Trello card created. And let's make this bold. To make it bold, we're just going to add stars either side.

And then we will say client name, client email, request details, link. Link to board. Might change the card. We'll see how it goes.

That's actually priority too. Priority and due date. Right. So you can see I've left these blank beside this.

Then I'll explain why now in a moment. Okay. So now we're going to execute this workflow and it's going to open our form. So here we've got the name.

Lucas email, Lucas at client ascension.com request details. So we want to give this one because we want the AI to analyze the request. So we're going to say, I need you to create a detailed SaaS dashboard design for our SaaS that scrapes, YouTube comments and uses AI to create content plans and suggestions based on user sentiments and feedback.

Priority. We're going to say is high on the due date. Let's just give it like do like sometime in August 5th. There we go.

Submit. Right. Now we'll make a few edits here when we go back because we've now got, okay, Ron is great, but we want to edit some of this. So in the AI agent, as you know, we didn't get any information in here.

So let's add this now. The reason we didn't have it in here yet is we wanted to get the information from the form. So now the form submitted, we'll do name, email, request details. Priority.

## Part 4

due date. And we'll do a request submission day two. Right. So now let's make sure our system prompt tells it what to do correctly.

You're an expert task categorizers. The job is to analyze inputs and categorize requests from clients. Great. Expand on the user's request to give, to give, to give a detailed description of the, of the task, including requirements, inspiration.

Uh, what else need for design? Um, timelines, suggestions, uh, and, uh, no detailed task instructions. Okay. There we go.

So, right. So now this color is great. The trial card for the following request, uh, we have our output parser connected. So, uh, I'm going to actually start by disconnecting this and showing you what this looks like without the output parser.

So we execute this now that the output parser is going to send this to the AI model. It's going to generate response. And you can see here, it's all in one thing. It's output, right.

It's our only item, one item. But if we connect our output parser, and then we run this again, now it's all separated, right? This is perfect. So we've even got tags generated.

We've got our priority or cross type, the card description. Uh, perfect. Right. So now we want to create the card.

And the reason we did that, so we can create our card in detail. So if we add the description and make it an expression we can do here is we can pop this open and say, uh, this is for the description of the card. Now I should change the names, the name, I set the test just to, uh, fix the errors we had, but let's give it the card title. So name is the card title.

And then here, we're going to add in the rest of our description. So we're going to say, uh, description, let's start with client name, client email. I'm just dragging and dropping these, uh, yeah, task description. And then we'll have our nice detailed description from the card here.

You can see here as I'm with this, we're actually going to preview what it's going to look like here. Then we're going to say, uh, request type priority and we're good. So now the other things we're going to add here, so we add a field, we can add our due dates and to get that, we're just going to grab and drag the due date over here. Yeah, there we go.

So we actually add labels and stuff too, but for now we're not going to do that. Uh, we're good at the tags. So now what we're going to do is we're going to execute this and it's going to create our card. So we execute the step created.

And if we go back to our Trello here, here is our card created. Luke's from an ascension request, a high-party tasks on a detailed SaaS dashboard for their software scripts, even comments and employees, AI to create content plans, suggestives and users send them to feedback. After we visualize sentiment and analysis results, including user-friendly interface for content planning and integrated AI generating suggestions seamlessly. Especially from my analytics dashboards, a clear data visualization, intuitive, uh, UX.

That's what we completed August 5th, 2025. If you use a more powerful model to get a more detailed description, but we're just on a basic one for this one. Uh, and finally, want to send a message to me telling me that this is done. So we can just close the, uh, the card here.

I mean, get this information from the AI agent to my name. I should open this larger. close the credit card and we'll get from the AI agent client email quest details under the description. So enter there priority the due date.

I mean, the link to the board. We should be able to get that from here. You can just get the board ID. There we go.

There's a link to the card even better. So now when I execute, this is going to send me a message in Slack, uh, execute step that sent. I've received a message in Slack alerting me to all of this and, uh, we are now good to go. So that is to get this now live.

## Part 5

All we have to do is choose active workflow activated. So when we want someone to submit a request, we just give them the production URL here and they send that to them and we will be getting, uh, these automatically. So, uh, that's a super easy, uh, kind of super quick, uh, creation of a workflow. Uh, I want all you guys to do this now.

Again, I'm going to go over this one more time. We created a form and put in the details of the form by adding all of our different fields here in our form elements. We created an AI agent when we told the AI agent in the, in the, we actually set it up to source. The problem was defined below.

And we added using the add option, a system message. Um, for the prompt, we told it categorize and create the trial card for the following requests, name, email, request details, priority due date, request submission data. This is the date. And we got that information from the form submission, but it's dragging and dropping these over here.

For the system message, we told it, you are an expert task categorizer. Your job is to analyze the inputs and categorize requests from clients to create a detailed trial card that will include the client's name, an email address, request details, task priority, and due date. Expand on the user requests to give detailed description of the task, including requirements, inspiration, timeline, suggestions, and detailed task instructions. Then we made sure to select that require specific output format was created.

And we added an output parser down here that looks like this. We defined it using a JSON schema that I got from Claude. And we, uh, set up an open router chat model using a GPT 4.1 mini as our chat model.

Then we set it to Trello to create a card, Trello account, create card or resource card, operation, create list ID. We got from, uh, going to Trello.com, creating a test card, and then typing dot J S O N at the end and searching for requests, which found our request card and gave us our ID just here. Uh, pasted that in.

And then we simply dragged over, we created the description, just dragged over all the same information again that we got from the AI agent. And then we just sent a message in Slack doing the same thing again, just, uh, kind of the Slack account resource message, send to user from list Lucas. And then we selected all of our different information in here. And, uh, we sent that and that is how we got that set up.

So now this is live. We can copy that URL. Anytime anything is submitted, it will automatically run through this process, create the card and, uh, send the message in Slack. So hopefully that was a good breakdown of how to do this again.

I want all you guys to try and do this now, uh, refer back to our example, uh, here, or I'm submitted to AI summarizing format, create Trello card, send Slack message. And, uh, yeah, this is, if you really want to learn how to use it properly. And if you want an example of like a, uh, simple automation to follow that is actually useful. Um, you could do this for client or, you know, support requests for anything.

I just chose a design as an example. Uh, and, uh, yeah, yeah, you know, I think this is going to be a very good learning tool for you guys. Um, I, again, we're not going to be giving away this, this, uh, workflows. I want you guys to create this one yourself.

Uh, but if you have any problems, feel free to shoot me a message and I'll get back to you ASAP. So hopefully this is helpful and I will see you guys in the next one. Peace.
