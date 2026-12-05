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
  source: "https://fast.wistia.com/embed/medias/mjea5iqc44.json#media.captions[0].text"
  language: eng
  duration_seconds: 496
  timestamps: false
source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843104/posts/2192469548"
synthesis: "[[README|Synthesis]]"
tags: [ai-assisted-agency, client-ascension, transcript, host-captions, ai-development-workflows]
---

# 456 - 8 - Webhooks & Flow Control — Transcript

> Fetched from the host's own captions — **not** machine-transcribed.
> Source: `https://fast.wistia.com/embed/medias/mjea5iqc44.json#media.captions[0].text` (raw payload kept in `_sources/456 - 8 - Webhooks & Flow Control/`).
> The source carried no timings, so this file has **no timestamps**. None have been inferred.
> For the curated synthesis of this lesson, see [[README]].

---

## Part 1

What's up, guys? In this video, we're gonna go over some basic nodes you're gonna use a lot throughout your time using n eight n. Those are the webhook nodes and some of the flow control nodes. So we're gonna switch over to the workflow. I've created this tutorial workflow, and I'm gonna go through it and explain what is going on.

So as you can see here, this is a pretty basic workflow. We've got a webhook to begin. We've got a set node. We've got an if node.

We've some more set nodes, and then we've got a merge node, a filter node, a pause node, a JavaScript node, and a respond to webhook node. I'm gonna explain each one of these to you, what they do, and what is involved in each of these. So, basically, to start off, a webhook is usually used when we receive data from a service that uses webhooks to send information. This is common with things like Go HighLevel.

It can be done with Calendly. There's a ton of different softwares and apps out there that use webhooks that basically send information when triggered by a specific event. So on Calendly, it might be when someone books a call, it will send an a trigger to a webhook, and you can set the webhook to be your NA then webhook, and that is your trigger that begins the flow.

So if we double click in this, let's talk through some of the settings we have here. We've got a test URL and then a production URL. We've got a HTTP method, which in this case, we're using post. The path, which is just the exact whatever server webhook is totally fine.

No authentication, and then using the responsive webhook node for the response. Now you can respond to the original webhook either immediately when the lasso finishes or using the respond to webhook node. This gives us a bit more control over the information that is returned to the original source. So let's just start by testing this.

So I run a a test earlier. We're gonna start it again. And I'm using a tool called Postman to send information to that webhook. So I've copied this webhook URL here, paste it in here, and I said, chattybt, write me a little JSON body to send to the webhook.

So we're gonna click send, and we actually can go back to NADN and so we got the results here.

Now the headers are just ones that are automatically sent by post. I'm gonna kinda close those for now. We're looking for is the body, and that's what is in the JSON that I had TashiBT make me. So the next thing we do here is we're gonna use a set node.

And what the set node is gonna do is it's going to basically combine our information here with some of these different numbers and triggers that we have have here. So or numbers and strings we have here. So we can see we've a priority threshold. The number is five.

We've maxed away seconds. The number is ten. We've got an API endpoint. And you can see here that priority threshold is here as well as a number five and then ten.

So we are going to execute this, and now that will be added to our body here. You see at the bottom here, we've added these along here. It's priority threshold, actually, base seconds, and API endpoint.

So the next thing we're gonna do is we're gonna say if the priority threshold we got from our JSON body, which was here, is greater than or equal to the one we set in our set node, then it will continue.

So we execute this. Now you'll see that we got the true branch. Right? So, basically, what that's saying is that the priority threshold we got from the body, which is this one, is greater than or equal to the one coming from the workflow configuration node, which is the one we had down here, then it is true to continue. So that brings us to our process true branch node. And all this does is say branch and as high priority and process at.

## Part 2

So we're just gonna merge this.

And the reason you have a merge node here is a merge node combines information from multiple sources. So because it might happen that it's if or then that it would be it might get a true or false result. We wanna make sure that when this workflow runs, that it combines the information either way. So then we've got our information outputted there.

And then we've a filter node. And the filter node looks for the JSON body status.

The status is not equal to archived, then it will continue. And our status, which we can find over here is active. So we can execute that step, and that filter node will continue and keep our information.

Then we've got a wait node. And wait nodes are very handy for if you're waiting for something to process. So if you send something to an API and you think it's gonna take approximately, you know, I don't know, two minutes to for the API to return a response, then you can add a wait node just to wait that set amount of time. But we're actually telling our wait node to wait the amount of time that is dictated in our workflow configuration set node, which was max wait ten seconds. So we execute, and then we will literally wait for ten seconds until this is done. If you go to this, you'll see it's gonna run like this for approximately ten seconds.

And there we go. So then we finally have a JavaScript node, and all this is doing is processing the data. So it's telling us that giving us an output saying that things have have happened correctly.

Again, you can use ChatGPT, Clawd, or Ask AI in here to create this these sort of JavaScript codes. Usually, what I do is I will take the JSON response we got from NA Dan, give it to Claude or ChatGPT and say, hey. I want you to write me a JavaScript code note that does x with this data, and it'll write the code note. And we click execute step.

There we go. So we've got our final success True message were processed successfully. The data included. We see we've included all the data input all there. Timestamp and the items processed.

And then we can respond to our webhook with the output there.

Now if the postman was accepting the webhook, then we would see that, yeah, return that response that we just made here in returned is a postman, but we don't have that set up right now. But that is the basics of how webhooks work, how if then conditions work. For an example, also, can set a number of things when it comes to if then, if you're you're in different conditions. You can do it based on a string.

So exist is not exist empty. It's not empty is equal to A number is greater than or equal to, date and time, a Boolean, an array, an object. But most of these are probably gonna do string and is equal to. So, you know, like, if say for an approval flow where you're approving information, you get a Slack message, do you approve this, you know, document?

Yes. Then you'll say, if the approval status is equal to true, then continue.

And that's generally how these work. The convert types are required also is a handy tool to have because sometimes the information coming in might come in either as a you're not sure if it's a it could be as a text string or as a number or as a Boolean, so it'll just convert that automatically for you.

Then set nodes just basically come set our information or combine our information.

Merge nodes combine all that stuff together. And then filter nodes obviously remove items depending on the parameters that you give it. So it'll just take out information that is not there not needed if depending on the parameters you set. Wait nodes, obviously, wait and JavaScript executes JavaScript code for and processes data within your NA Den workflow.

So those are all the best things to know about webhook and flow control nodes. When I show you a bit later on some of the kind of more complicated setups we're gonna do, you'll understand especially how if then statements come into play and the kind of use cases for them. And webhooks are used by a lot of different services and are just a very simple way for you to get information or trigger workflows based on different setups. For instance, I'm gonna be showing you how we would connect a web app on a front end like Livable to the our our NADN workflow using Webhooks.

## Part 3

So that is pretty much everything there, and I will see you guys in the next one. Peace.
