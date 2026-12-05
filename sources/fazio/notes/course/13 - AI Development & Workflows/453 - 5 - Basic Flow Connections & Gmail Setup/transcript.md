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
  source: "https://fast.wistia.com/embed/medias/rjj9xur4wm.json#media.captions[0].text"
  language: eng
  duration_seconds: 656
  timestamps: false
source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843104/posts/2192469520"
synthesis: "[[README|Synthesis]]"
tags: [ai-assisted-agency, client-ascension, transcript, host-captions, ai-development-workflows]
---

# 453 - 5 - Basic Flow Connections & Gmail Setup — Transcript

> Fetched from the host's own captions — **not** machine-transcribed.
> Source: `https://fast.wistia.com/embed/medias/rjj9xur4wm.json#media.captions[0].text` (raw payload kept in `_sources/453 - 5 - Basic Flow Connections & Gmail Setup/`).
> The source carried no timings, so this file has **no timestamps**. None have been inferred.
> For the curated synthesis of this lesson, see [[README]].

---

## Part 1

What's up, guys? In this week, we're gonna go over some basic stuff about setting up Gmail in n a the authentication and things like that, the difference between n cloud and self hosted, and how to send nicely formatted emails in n a n. So let's go take a quick look at our tutorial workflow. So here we have some basic breakdown of how the Gmail connection is set up, the type of flow we're gonna be sending, and some of the professional touches we're gonna be adding.

So the first thing to note is that if you are on n eight n self hosted, you will have to refer back to my video in the n eight n enough to be dangerous section where I break down how to connect Gmail, Google Docs, any Google service to any then. It requires using a Google the console API and setting up your OAuth connections. If you are on any then cloud, but I double click on this node and I edit this, I simply have a sign in with Google button. And that means that, I don't have to do it's using the OAuth two API, but I don't have to get the client secret, the client ID.

Again, this is covered in detail in the Any Then Enough to Be Dangerous course, so definitely go back and check that out.

So, as I mentioned there is to to connect this off. If I was collecting new account, I literally was to create new credential, OAuth two, sign in with Google, and then I would choose my Google account and select all and continue. And now the account's connected. Right? So that's the basics of how you do it on AnyDan cloud, the one that is provided by AnyDan dot I o.

If you are using self hosted, please refer to the other video in nadan enough to be dangerous. So let's see what else we have here. So we break down here. If you are following the cloud console, one how to do it here, and, again, watch the full video where I break that down.

And then what does this little flow here do? So we have a manual trigger, which we went over the trigger section, and we are sending an email. And we've got two types of Gmail emails. The first one is the plain text email. That is exactly what it sounds like. It is literally just an a text email being sent to an account. And we're sending this to my burner account with a subject hello from NA Dan with the type text.

Now I'm gonna send this, and then I'm gonna go open my account.

I'm gonna show you what we get.

So you can see this is sent now.

Let's just open that account.

And you can see here, I've got an email, and this is made for sending in workflow. Blah blah blah. Now this is the part I wanna show you. See here, this email was sent automatically with NADAN. This is called appended attribution.

So if you were obviously trying to automate your email sending and make it look natural, you do not want that. You do not want the appended attribution on there. So how do we get rid of that? We go down to add option.

You'll see the first thing is append any attribution. So if we click this, it adds it, and then we can turn it off. And it sounds a bit, you know, counterintuitive, like why would we have to add it first in order to turn it off, but that's the way any den works. So you always wanna make sure that is turned off.

Now if I execute that step again, I should get either another email or reply to that email. Here you go, another email. And you can see it's not there. So it looks like a natural email.

Now what are the other types of emails that we can send in n eight n? The other one we have is the send HTML email. This one is very simply gonna make a nicely formatted email to be sent to us. So you can see here we've got some HTML code.

## Part 2

Hi. Hello. My name Anne. This is a HTML email with rich formatting capabilities, some of the benefits.

We got some style colors, etcetera in there.

I'm actually gonna remove I'm just gonna say, I am Lucas.

So so we'll come back into this. And the way we changed that was just change the email type from text to HTML.

Of course, the email we're gonna put in here, put in your burner email.

We've got append any attribution turned off. And if I send this email, it's sent.

And if I go back to my inbox here, see how we got a nice bold formatted. We got the bolding on this here. We got the bullet point list, and we got the little, italic text there. So that is essentially how the Gmail nodes inside NA Den work. Now another thing you can do with this as well is you can set up error notifications.

So on error, we can continue using an error output. So that basically means that you can add retries or other methods to continue the workflow or to alert you if the node does not work properly.

This is just a simple way to handle your errors, although most case and it's not really gonna error out in any of that unless it does not have access to your Gmail account.

But that is something you can do in pretty much every node is you can add in the settings section a on error, continue using error output, and pass a message from the node to another node.

So some of the common errors will be rate limits, an invalid email, or an expired authentication. Again, these are easy things to avoid. You should probably not have an issue with that.

But that is essentially how that works. Now if I was to run both of these at once, so I click execute workflow, it'll send both of these at the same time. That's how the trigger works.

So say I wanted to add a follow-up response to the email I just sent. How would I do that? So we've sent the plain text email. So if we add in the plus button and type in Gmail, and let's look through here with reply to a message. Right?

In here, we have an ID from where we sent our plain text email.

So let's pull that ID over here, and the operation is reply. Let's set a text reply and say, this is an email update replying to the original plain text email.

Options, let's remove any then attribution. And if we execute this step, now when I go back here, you can see we have a reply. This is an email up there applying to the original plain text email.

There are multiple other types of Gmail notes that you can include.

If I do a plus here and type Gmail, you can see we can get messages, we can delete a message, we can add a label, we can remove a label, we can create a label, get a draft, get many drafts, add label to a thread, delete a thread. There's a tone that we can do. And, also, Gmail can act as a trigger. So on a message received, you can have the workflow actually begin. So for instance, if I was to give an example of how I would do a an a reply agent. I go to Gmail on message received.

Now we can add some filters here, so we can choose a specific label name or IDs to to reply to, or we can choose a specific sender. So let's say I put the sender as my burner email.

And every minute, it is going to, check for new emails.

Now from here, let's add an AI agent, and this agent is going to be a response agent. It's gonna respond to my emails.

So let's just add our OpenRider here.

And we're just gonna use I'm gonna use GB five minutei for this because it's gonna be a super quick one.

We're just gonna say we're gonna add a system message.

You are my AI assistant.

## Part 3

Respond to emails from Lucas Senate telling him to finish recording all of the modules for the n eight n course.

You craft just the email body and ready for sending.

You are only ever responding to messages from Lucas.

K. So now let's, change actually the connected node.

So I'll have to execute this node to get the data, But afterwards, now what we're gonna do, we're gonna as a set node, we're gonna name it email, and it'll be the agent output I'll put in there.

Then we are going to send a reply to a message. So let's start by having this fetch a test event. Alright.

From here, I'll do is I will send an email to Lucas at client ascension dot com.

Subject, help. Hey. What should I be working on right Sent.

So we've sent that, and let's fetch a test event.

And here's what we got. Right? So let's pin that so we have it. And here, respond to this message from Lucas.

And the message is here in the snippet.

And let's just execute this, and it will craft a response. There we go. We got our email back out.

So we're just gonna add the output here.

Set it. So we got email now.

And then here from our Gmail trigger, message ID, we can pull plug that in there.

Response to it can be text. And we can say, hey, Lucas.

Please finish recording all remaining modules in your course.

And if I execute this step now, that will send me a response here.

There we go. So that is an example of like an inbox monitoring. It was a very basic one that obviously I set up, but that is an example of how it essentially would work. So those are just some of things you can do with Gmail inside NADAN. Obviously, you can also do things like, you know, labeling messages or, you know, adding them to certain folder or tag, things like that. But that is the basic idea behind using Gmail inside of NA Den.

For the authentication again, for the cloud console, please go check the earlier video in NA Den, Enough to Be Dangerous.

In the if you're using sorry. It's in the self hosted version. If you're on the cloud version, you can just sign in with Google, and you'll be good to go. So I will see you guys in the next one.
