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
  source: "https://fast.wistia.com/embed/medias/nbgkjxils2.json#media.captions[0].text"
  language: eng
  duration_seconds: 686
  timestamps: false
source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843104/posts/2192469550"
synthesis: "[[README|Synthesis]]"
tags: [ai-assisted-agency, client-ascension, transcript, host-captions, ai-development-workflows]
---

# 457 - 9 - Booking Automation Example — Transcript

> Fetched from the host's own captions — **not** machine-transcribed.
> Source: `https://fast.wistia.com/embed/medias/nbgkjxils2.json#media.captions[0].text` (raw payload kept in `_sources/457 - 9 - Booking Automation Example/`).
> The source carried no timings, so this file has **no timestamps**. None have been inferred.
> For the curated synthesis of this lesson, see [[README]].

---

## Part 1

What's up, guys? In this one, I'm gonna walk you through a booking automation. And what this automation essentially does is when someone books a call with you on Calendly or Cal dot com, then it will create a welcome email sent to that prospect, a nicely formatted one with kind of some information and a link to the call. It will then add them to a CRM you've built in ClickUp, and it will just let you know that it's all done and ready to go. So let's take a look at this, and we're gonna be adding some stuff to this as we go because I wanna show you guys what this looks like as you build it out. So let's switch over to the screen.

Now your trigger for this will either be cal dot com or calendly depending on maybe it's go high level too if you're using go high level calendar. It's all dependent on what is your main calendar. So I've just added the triggers here as examples, but I have actually created a I had AI just make me a little mock cal dot com data node so that because I obviously can't trigger an event being created so easily. So instead, I'm just gonna show you very simply how you would set this up.

You could do with Webhooks, but because we've got the inbuilt nodes here in NADM, you just search for triggers. And in app events, you would go to cal dot com. Instead of your cal dot com credentials under the event to be booking created. If you're using Calendly, it will be a Calendly trigger of event created and, obviously, set up your Calendly events there.

And so that'll be the first node that would replace this. That'll be the first one there. Right? And same for the Calendly.

Replace that and be there. But for now, we're just gonna execute my mock data. So I've just created a fake client, added some basic information source if you're gonna get from Calendly or Calendly dot com. So if we execute this, you'll see we get trigger ends of the booking created, created this time, the ID, the title, all this sort of stuff, the name of the the prospect, all that, everything we got there.

So then we're just going to use a set node to extract this data. So you can see we've got, the booking ID, the event type, customer name, customer email. It's just all this stuff. We're just using it, and we've not included all the input fields because we wanna kinda filter out some of this extra shit here we don't need.

So now we've got all of our information that we need here.

Now we're just gonna format the dates included for the email. So we execute this. And you can see now we've got our formatted date. It's November fifteenth, formatted time, formatted daytime, the time zone converted, and the day of the week, Friday.

So you can see here we're actually using the daytime here to set the customer time zone and format it properly, and that is ready to go.

Now we're gonna build a nice little HTML email. Again, I actually had this was done with Claude is helping me to create a nice and formatted email. So we're gonna execute this, and you can see all the green sections here what we're referencing.

So you can see get the customer name from here, your and then we just got a thirty minute conversation calls which has to be scheduled, blah blah blah. And I'll show you what that email looks like in a moment. So that's all scheduled and good to go. It's all set up now.

Then we're gonna send the email to the prospect. Now you would actually get the to address here from extract booking data, but I obviously don't wanna send it to a test email, so I put my own email in there. But I'll just replace this now. So the to address would be the customer email there.

And then when we execute that, which I'm gonna I I'm yes. I'm gonna start to test emails to your admins. We test that, send that there, that's sent, and this is the sort of email that the client will get. So it's very nicely formatted.

## Part 2

You turn the conversation on the schedule, look for a meeting. Can I connect with you? Meeting details, notes, you know, and then join meeting or whatever through the link to the Zoom room. You would put your Zoom room in there.

Okay. So we will go back here.

Get custom fields from a list. So now we wanna update our ClickUp CRM. Now I'm using ClickUp because that's what I use. I like ClickUp.

I've made a test list inside of my ClickUp just literally called test list. And the first thing we gotta do is we gotta get the custom fields from the list because we have a number of custom fields, such as phone number, revenue range, all these sort of things. Right? So we execute that step, and you can see here we've got seven items.

We can only actually see one at a time in the schema view. In the table view, we can see all the ones we have. So we've got the client email, the phone number, revenue range, source, meeting day, company name, urgency, etcetera.

And now we're gonna use the aggregate node. And what the aggregate node does is takes all the items that we had, so the seven items we have here, and it turns them into a single list.

And this is so that our next node will be able to properly see all the different what's called a a field custom fields that we have there. Otherwise, if we're sending seven items to our prepared task data, we're trying to run those seven items seven times. We aggregate it all down into one list, and then we've got our custom fields all ready to go. So the next thing we're doing here is we're just going to format the data that is going to be going into our ClickUp CRM. So new lead and then the name.

Then we've got a task description, client details. We've just covered in the message here about all the different information. We've got task status is to do, task priority, the meeting time stamp. So we execute that step, and there we go.

Now we're going to build the ClickUp payload. Now full transparency, I did this using Cloud Code. I use Cloud Code to write all my JavaScript. So what does this one do?

This essentially takes all the information that we have and puts it together into one field, including all of our custom fields for to put the information into and outputs it to go directly to our ClickUp node. So this is preparing the ClickUp payload. Right? So you can see that we've got the name, we've got the description, we've got the status, priority, due date, assignees, tags, and we also have custom fields. Our custom fields in n eight n for ClickUp have to be input as a JSON.

So I had this code convert the custom fields to a JSON string, and then this is the final output that we get. We get the name, description, status, all this stuff, and everything there. Good to go.

So now we are going to create a task, and the task is going to be created in our Client Central AI team. Space CA dashboard. The list is the test list. The name is the new lead name coming from here.

Then we've got the custom fields JSON. We've got the content. The content is just the description. That is it's gonna be the one that you click the task, you see the breakdown information, the due date, and the status name or ID.

So when we execute this step now, you'll see we get and this has been created. And if I go over to my ClickUp, we can click in here now, and you can see we've got the description in here, and we've also got our custom fields filled out properly with the information that we're looking for.

So that is how we set this up inside of NADN.

After that, the final thing we wanna do is we're gonna send a message. I haven't actually added this note yet, so we're gonna set this up. We're gonna send a message to a user, and we're gonna choose me. So type in Lucas, and it's zero three five. It is not from experience. It's my Slack ID.

## Part 3

And in the message text, we're going to say new lead added or new prospect added to CRM in ClickUp.

Name, and we can get that from here.

And we can say we probably won't include the full description. Instead, we will say dates. Let me put the date created.

We will do see what else have we added.

We can add some stuff from the custom field. So we can say, company name.

That comes from the company name custom field.

We can say meeting date with the value here, and we can say see, we didn't get a phone number, so we don't include phone number.

Revenue range revenue range is what's the value for this one? Okay. To five hundred k.

In the value range, we can see that the value for this, for the revenue range down here is two. And if we look at our options, we have option zero, one, and two. So that's where we're getting we're using that one there.

And then we can look down and see what is the next one we want.

Urgency urgency, and we can say the value of that is two as well, which is high.

And that should be pretty much everything. So that is good to go, and now we can send that, and I will get a message in Slack.

And it just says new prospect, added CRM, and click up on all the details by just it's over here so briefly. You can see we've got all this information here.

So we are good to go. So that's the full automation. Again, when you get this, you're going to swap out the initial mock dot cal cal dot com data. You're gonna delete that, and you're gonna set up your cal dot com or Calendly trigger as your initial first one giving you the data. And then all these notes explain exactly what is going on and the different information that happens throughout the the whole the whole process.

So that's just one example of a, you know, a a very easy to set up booking notification system. This will mean that all my customers have to track your CRM or add this information yourself anymore. When a prospect books in through Calendly or Cal dot com, they automatically get sent in welcome email, and then they get sent a or they get added to your CRM in ClickUp, and you get a notification telling you that it's there and good to go. So you can just go and check and see what's going on and see who's been added and get the information about the client. So super easy way to set this up is not take a toll on this should be pretty easy for you to guys to to run through. And the link to this will be in the description below. But I hope from this video, you just got an idea of how we set up all these different nodes and what we did to get this running.

We've this is kinda using a lot of the other stuff that we've already kind of covered in some of the previous videos. So this is a good example automation for you guys to try out yourself. So love to see you guys customize this. Try it out yourself.

Set it up for your own, you know, particular use case. Maybe use Close dot com instead of ClickUp. Maybe use GHL, all those sort of things. So try that out and see how it goes for you.

See you in the next one. Peace.
