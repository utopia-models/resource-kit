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
  source: "https://fast.wistia.com/embed/medias/si1bdkl7r0.json#media.captions[0].text"
  language: eng
  duration_seconds: 914
  timestamps: false
source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2160717978/posts/2200116115"
synthesis: "[[README|Synthesis]]"
tags: [ai-assisted-agency, client-ascension, transcript, host-captions, model-cold-email-leadgen]
---

# 284 - Module 3 -Billing Ops — Transcript

> Fetched from the host's own captions — **not** machine-transcribed.
> Source: `https://fast.wistia.com/embed/medias/si1bdkl7r0.json#media.captions[0].text` (raw payload kept in `_sources/284 - Module 3 -Billing Ops/`).
> The source carried no timings, so this file has **no timestamps**. None have been inferred.
> For the curated synthesis of this lesson, see [[README]].

---

## Part 1

Alrighty, guys. Let's get into module three, which is billing ops. And so just think of this as the processes you follow to charge your clients for the results you generate. This requires its own module because this is the difference between an agency that earns money and one that actually collects it.

Obviously, if you book calls that are supposed to earn you money, but the client never pays you, it doesn't mean anything. And so the difference is actually collecting it by having super dialed in and well thought out billing ops. And so you really have three revenue lines and most likely two if you're just starting out because the setup fee, you might not be in a place where you can start charging that yet. But, ideally, you get to a point where you charge a setup fee, which is charged before anything starts, like a pawn sign up.

You then charge a monthly tech fee, which is a Stripe subscription that covers your list kit subscription cost for five ninety seven a month. You can just charge six hundred dollars a month or whatever. And then that's per bundle. So if you charge, or if you sign someone on for two thousand email sends per day like we talked about, the tech fee would cover two bundles for ListKit, not just one.

And then the performance fee, which is charged per result, charged per call booked. And on the performance fee, you have, two modes, essentially. The mode that we teach you is easy mode, which is charge per call booked. The hard mode, I don't recommend you do this because it's just way more difficult ops, and then also it creates a mess in itself is charging per positive reply that your client handles on their own.

That's not what we teach here. We teach pay per call, because that's the agency we ran back in the day, and it's the most ideal in terms of a pay per performance pricing model. So setup fee eventually once you generate enough case studies and have enough of a reputation in the market for the services you provide. The tech fee, absolutely, depending on how many bundles you're purchasing on behalf of the client, and then the performance fee, which is charged per call booked.

Okay? So this is the weekly invoice loop. You wanna charge your clients for the performance based part of this agreement every single week. Obviously, the tech fee charges monthly.

The setup fee is just once in the beginning once you start doing that. And then the weekly invoice loop is for performance based results. So this also is what your contract should say. Right?

It runs exactly this way every single week. So the trigger, is an automation fires when a call is booked that then adds the prospect who you booked the call with to the invoicing sheet that's shared with the client. You send the client the full call list so that they can see it, and then they have twenty four hours to review and to challenge anyone on that call list. So say you have ten calls booked, they can go through and then say, This leads specifically, I don't wanna pay for, or I don't think it's qualified for me to pay for.

This leads specifically never showed up to the call. Like, whatever they say, in terms of why they wanna challenge the people on the call list, or this person didn't even book in a call or never made it through my calendar or whatever, and then the charge. So you charge them specifically on the credit card that you have stored in Stripe or on sorry, on WAP. What we use for payments is WAP, and you charge your card automatically for whatever the invoice is, and you attach all of the, all of the perf to it.

So why weekly invoicing and not monthly? Well, one, there's faster failure detection. So if a card declines or they stall from paying you, you find out in seven days instead of thirty days, and then you have immediate leverage. So if they don't pay you for this week of calls booked, then you can pause your cold email campaigns until they pay.

## Part 2

And they feel that pain much faster if it's on a weekly cadence rather than on a monthly cadence. So don't do monthly billing specifically for the performance based, cost, which is charge per call book. So when you charge per call book, you do it on a weekly invoice loop. Every time a call books, it adds to a sheet.

At the end of the week, you send that sheet to the client to review it to say, okay. All these customers or all these prospects actually did book a call, I understand that I am required to pay for them, and then you charge their card on file. And if for whatever reason the card declines, you chase them, and if they try to dispute it, you go back and forth until you guys come to an agreement. So again, monthly is the longest time frame in which I would do this.

Weekly is the recommendation. I would do this weekly invoice loop to ensure that you actually get paid. In some weeks, you might not have calls that were booked that you charge the client for. And so obviously, you skip that week for the clients that don't have calls booked.

But in a week where you book calls, you need to invoice and charge the client for those calls that same week. So the two things you need to set up to make sure that you can confidently bill your clients for calls booked are a booked caller and a post call feedback request. And you can set these both up in Slack. And you can also send them supplementary through email, but definitely want these set up in Slack.

So the first one is a booked caller, which notifies the client the moment a call is booked. And, again, what do we say in the previous modules? You wanna make your wins more visible anyway. So this will help with billing ops, but it'll also help make your wins more visible.

And then you wanna post call feedback request. So this triggers after the call is scheduled to end and ask them to review it and to provide feedback. So for example, if you book a call for your prospect for Friday at three PM eastern and the call is scheduled to be half an hour, you wanna schedule an automation that sends your client and says, hey. How was your call with John?

And that should trigger, let's just say, an hour after the event is supposed to happen or an hour after the event ends. And you can use tools like Calendly and Zapier to pull in all this information to just automate it. So we had this set up before where if someone booked a call with our client at three PM on Friday and the call was scheduled to end at three thirty PM, we would set up a Zap that would send a call feedback form at four thirty, an hour after the call is scheduled to end, and it references that that prospect specifically. So the client would get a feedback form, and we would be asking for how that call with that prospect was.

So the second one is the most important actually because you can book a ton of calls and still lose the client. The client would churn if those calls weren't qualified and nobody caught it and you didn't get feedback on them. So a meticulous feedback loop is actually your protection to continue to run this weekly invoice loop and also to prevent your clients from churning because you got them a bunch of results that didn't actually give them an ROI, if that makes sense. Nobody wants a bunch of calls booked on their calendar that don't result in deals closed.

And so if you keep a meticulous feedback loop, you protect yourself from invoicing for calls that they actually understand are qualified and qualify to be invoiced for. And your clients don't churn because you book them ten calls that they pay for, but they didn't resolve in anything, and so they move on to the next agency.

So the biggest fight you'll have with your clients is what we call the qualification fight. Right? This is where the arguments happen, and it's important that you get ahead of it both in the contract agreement, but also in how you communicate with your client inside of the weekly invoice loop and also the post call feedback request. Right?

## Part 3

You just gotta get this stuff dialed in so you never are fighting from a position of of weakness. You're you're fighting from a position of strength, and you have things you can point back to. So anyways, the qualification the qualification starts way earlier than the invoice. It starts at the leads list building process because if they say that someone that booked a call from your campaigns is not qualified, meaning they don't wanna pay you for it, even though they agreed to pay per call, you can make the argument that that lead was on the leads list that you sent to them before the campaign even started.

And so if they wanted to say that the person you now booked a call with should never have been booked for a call, you can make the argument that they should have reviewed the leads list and pointed that person out. And so what this means is you need to get the client to sign off on the leads list. That signed off list is your reference point. Calls booked only can come from companies on that list, So the standard was agreed to by the client before the hour shift ever went out.

So you see how you win that qualification fight right then and there. And then you have the CAC conversation. Right? A lot of times you'll have, let's just say, ten calls booked and you're invoicing the client for them, and they're like, okay.

This one was good. It might close. This one was good. It might This one wasn't good.

No chance it closes. This one wasn't good. No chance it closes. And they're like, I only wanna pay for the ones that closed or might close.

I don't wanna pay for the ones that were not good calls and didn't close.

And your response to that would be like, well, do you wanna pay per call booked? Like, we agreed, which let's just say you charge them three hundred dollars per call booked, or do you wanna pay a lot more money for the ones that are well qualified and close? Because it's one or the other. You can't have your cake and eat it too, if you will. So you have to have the cat conversation.

And so make sure you frame it this way clearly and early into the relationship. They're not paying for deals closed or they're not paying for overly qualified calls. They're paying for calls booked period. If they're paying for deals closed, you charge a lot more money and tell them this. Right?

If you have five calls or fewer, target calls booked to sign one deal. That's that's that's the idea. If if you have five calls booked, they should be able to sign one deal from it. If the cost per call for one call is three hundred dollars or two hundred to three hundred dollars per cost per call booked, then the CAC ends up being around fifteen hundred dollars, which is a great number in almost any market. Imagine their client LTV is ten thousand dollars.

You just ask your client, are you willing to pay fifteen hundred dollars to acquire that customer? Yes or no? And they say, yes. Okay.

Cool. Well, if you do your job on the sales side by closing a decent percentage, like not even a good percentage, a decent percentage of the calls we book at the call booked rate we charge you, which is three hundred dollars per call booked, your CAC should be around fifteen hundred dollars. Even if it takes you ten calls at three hundred dollars per booked call to close a client, your CAC is three grand. And if your LTV of a client's ten grand, you're still three x on your investment, which is pretty good.

And so have that conversation around CAC, which is the cost to acquire a client.

And then this is also gonna be the moment of maximum resistance. So understand this is the moment of maximum resistance. So here's a scenario. You book five calls for them.

They've closed zero from those calls and you invoice them. So imagine your client is paying you the six hundred dollar a month tech fee. Maybe they paid you a setup fee already, and now they get an invoice for five calls booked. Let's just say for three hundred dollars a call.

## Part 4

It's another fifteen hundred dollars. The client's looking at this as I paid a set of fee, six hundred dollars a month. Maybe it took two months of the the tech fee to get five calls booked, and now I'm being charged for these five calls, which is another fifteen hundred dollars. Like, I'm out thousands of dollars, and I've closed zero deals.

So that's why this becomes the moment of maximum resistance. Basically, up until when the first deal is closed. The reality is this is when they push back the hardest because they haven't seen an actual return yet. The return meaning money in their bank account.

If they pay you money and they don't receive money back eventually, this is when they're gonna have the maximum amount of resistance and pushback on you billing them per call book. So the flip is just what if the very next call closes? Then the CAC on the service looks fantastic. Right?

That's what they have to understand and and bake in is as soon as a call does close, the CAC on the service looks fantastic. So they have to pay before the CAC looks fantastic, which is where the maximum amount of resistance comes from. So your work around this is to hold clients to what they already agreed to, setting expectations before the first invoice ever lands, and having billing ops so dialed in that there's nothing to argue about. Right?

You have the weekly invoice loop. You have the two bots that alert them anytime a call is booked, and then you do a diligent job to have a meticulous feedback loop where you're getting feedback every time your customer gets off of a call that you booked for them. Not just so that they can give you feedback and you can say, great. They acknowledge that this call actually happened, but so that you can take that feedback and say, okay.

Maybe we have to qualify better in inbox management, or maybe we have to change the targeting, or maybe we have to change the way we're framing the offer. And again, it goes back to all great marketing campaigns have testing and tweaking and improvement over time based on data, and it's the same thing with how you bill your customers, which is four calls booked. So, obviously, you wanna book as many calls as possible, but you should be concerned if those calls don't eventually result in closed deals. Because if they don't result in closed deals, your customers are gonna get more and more frustrated with you, and they're gonna have a harder and harder time justifying the cost.

And even if you get paid from that client for a specific period of time, they're just gonna end up charting because they didn't get an actual return from their work with you. That's all that matters at the end of the day. So the other thing to understand is them signing your contract to do, like, the service delivery. It doesn't mean they understand how billing works because they're never gonna understand this moment of maximum resistance until they're in it, until they paid you a setup fee maybe, they paid you a tech fee for two months, and now they paid you for, let's just say, seven calls booked, and they haven't closed a single deal.

Like, they're not gonna feel the amount of resistance that's felt in that scenario when they're reviewing a contract where they haven't paid you anything yet. So until they get charged for their first list of calls, they need your guidance on what to expect and when. And so make sure you're giving this to them through onboarding, through the communication you have set up in Slack, and through the two things we taught, in this video, specifically, the weekly invoice loop and the two bots that alert them when a call is booked and ask them for feedback after that call actually happens. And then

equip yourself to fight the qualification conversations and to frame it in terms of CAC and prepare yourself for when you're gonna hit the moment of maximum resistance because you're absolutely gonna run into this just because of the nature of the sales process. Right? One of the questions I always like to ask our clients is, well, after a call is booked and it happens, typically in your normal sales process, because they have a sales process outside of the leads you're driving to them, how long from when the call happens to when you close the deal? How long does that typically take?

## Part 5

And I found my clients say sometimes thirty days. Okay. Great. So if you book them seven calls and you charge them for those seven calls in the same week, you just have to remind them that they told you it sometimes takes up to thirty days before those calls actually close.

And so you just have to remind them to trust their sales process to take the calls that you book for them and eventually convert them to deals closed so that they can justify the ROI on your services. So that's billing off super important to make sure, again, that you don't become an agent so that you're not an agency that, just earns money on paper, but actually collects it from your clients on a set schedule, as often as weekly, especially for the performance based fees. Alright? Thanks for watching.

Hi.
