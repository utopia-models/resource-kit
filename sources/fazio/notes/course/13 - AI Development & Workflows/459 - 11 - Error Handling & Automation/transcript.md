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
  source: "https://fast.wistia.com/embed/medias/mq8wjn9ls9.json#media.captions[0].text"
  language: eng
  duration_seconds: 241
  timestamps: false
source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843104/posts/2192469555"
synthesis: "[[README|Synthesis]]"
tags: [ai-assisted-agency, client-ascension, transcript, host-captions, ai-development-workflows]
---

# 459 - 11 - Error Handling & Automation — Transcript

> Fetched from the host's own captions — **not** machine-transcribed.
> Source: `https://fast.wistia.com/embed/medias/mq8wjn9ls9.json#media.captions[0].text` (raw payload kept in `_sources/459 - 11 - Error Handling & Automation/`).
> The source carried no timings, so this file has **no timestamps**. None have been inferred.
> For the curated synthesis of this lesson, see [[README]].

---

## Part 1

This is error handling the easy way in n eight n. I'm gonna show you exactly how this works and how to only have to use one, actual error workflow for all of your n eight n, error notification systems. So let's take a look now at this workflow. This is super simple.

This is literally a workflow named error workflow, and we have an error trigger. We have a set node, and then we send a message to Slack. And we're gonna run this as a test event. Right?

So we got a little test event here, and you can see it just says error message, stock, the workflow, the name, stuff like that. Right? So here, we are going to change some of these up. So we're gonna add some error workflow, example workflow, error message.

So let's drag over the error message and error node, last node executed, and the time stamp.

And we can also if we want, actually, let's just also throw in workflow ID, and we can just give it the ID of the workflow.

So we execute that. We get that information out, and now we're gonna write a Slack message. The Slack message is gonna say, hey. There's an error in your workflow.

Workflow name.

And the name is going to be workflow name. Here we go. Put that in there.

Workflow ID.

On the ID.

Error message.

So these patients.

And we're going to add what else?

Error message. Error node. Error node.

Right.

Okay.

Actually, I'm gonna reference the ones from the set notes for you guys there. So let's get the error message from here, And there we go. Okay. So now when there's an error, it will send you a message in Slack. I've chosen obviously my own Slack account as a as a user message to me.

Now how do we get this to work across all of our other workflows? So I'm going to go to one the last workflows we looked at. And if we go to the top right and click settings, then you can see there's an error workflow to notify when this one errors. And from here, we can scroll down until we find oh my god.

I have so many. Error workflow. There we go. Error workflow.

And save. And now when there's an error in this workflow, it will trigger our error workflow and send me that message.

So that is a super, super easy way to set up your error notifications inside NADN. You just have to that now for any new workflow you make. Go to settings, choose your error workflow, and you can obviously customize the error workflow however you want. If you you wanna know for yourself in Telegram instead of Slack, if you wanna send an email instead of a a Slack message, you do all that too.

You can customize that workflow however you want, but it's literally just the error trigger. That is the primary thing. And to use that, again, you just go plus and type in error, and there's your error trigger. And that's that's how that works.

So super easy to handle errors inside NADN. Don't have to do different error note error notifications or error, you know, setups in each single workflow you do where you have to add maybe, you know, like, if there's no errors, then, you know, send this information, blah blah blah. You can just literally anytime there's an error, you can send it directly. So in your settings, just send it to this workflow, and you will get a message in Slack giving you all the information you need to go and fix that workflow.

So that's how to do error handling in any of them. Super easy. And, set it up in seconds. See you guys in the next one.

Peace.
