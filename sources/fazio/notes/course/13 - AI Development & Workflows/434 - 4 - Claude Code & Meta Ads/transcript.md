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
  source: "https://fast.wistia.com/embed/medias/i9xs2lhuu4.json#media.captions[0].text"
  language: eng
  duration_seconds: 875
  timestamps: false
source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2159641070/posts/2195727779"
synthesis: "[[README|Synthesis]]"
tags: [ai-assisted-agency, client-ascension, transcript, host-captions, ai-development-workflows]
---

# 434 - 4 - Claude Code & Meta Ads — Transcript

> Fetched from the host's own captions — **not** machine-transcribed.
> Source: `https://fast.wistia.com/embed/medias/i9xs2lhuu4.json#media.captions[0].text` (raw payload kept in `_sources/434 - 4 - Claude Code & Meta Ads/`).
> The source carried no timings, so this file has **no timestamps**. None have been inferred.
> For the curated synthesis of this lesson, see [[README]].

---

## Part 1

What is up, guys? So, in this one, I'm gonna go over how to connect ClotCode to your Facebook Ads account. Now this is a bit of a complicated one. So for this, I've actually written a full detailed guide, and we're gonna follow along with this guide as we do this because the Facebook platform is a bit of a mess.

Anyone with user regularly will tell you this themselves. But let's take a look at the guide. It is in the same document that is gonna be linked underneath every single video under called clog code prompts. So let's check it out.

Number nine. On the tab section here, we have connecting Meta Meta Ads API to Clog Code. So to make this work, you need four things, a Meta app, a system user, an access token, and an ad account.

So make sure you got a personal Facebook account, a Facebook page, any page you admin needs to run ads, a Meta Business Manager account, free, create one at business on Facebook dot com if don't have one, an ad account inside that business manager, a credit card or payment method on that ad account. Now these are all things you already have set up if you were already running Meta but this is what you need. So the first thing we're gonna do, we're gonna go to developers dot facebook dot com.

So if I open this, I'm just gonna open this in a new tab. I'm just right from the start, so we'll close all this. You will go here. You will log in with your Facebook account. Now I'm already logged in. So once you log in, it'll take you to the my apps page. I'm gonna click the my apps button now.

So here you can see I've actually already created this, but I'm gonna make a new app. We're just gonna click create app in the top right.

Now let's keep going back to our instruction. Right? So my app store, click create app. You'll see a screen asking what do you want your app to do?

And we're gonna look for the one that gives it access to our meta ads. So give it any name. I'm just gonna say client ascension Claude code app or just call it code. It's got my email in there.

Now here, what do we want it to do? We want it to create manage ads, the marketing API, and then I think I also just choose the ads manager too. We wanna do both of these things. Anything connect to ads, we want it to have access to.

Right?

So then we're gonna click next, and then we're gonna choose our page. So for me, that is going to be the one named Lucas. So we're gonna click that and then go next. No requirements identified.

They changed. All good. So everything here is all good. We're just gonna click create app.

And then just put in your password. So do that, and then it will let you create the app. So while that's loading, let's go back to Cloud Code prompts. So that's all done.

App name. Yep. Cool. So now we'll be at the app dashboard and we'll see our app ID displayed at the top of the page.

So let's go back to the dashboard. So they've updated this since so this is the app dashboard here. We're gonna find this. We're gonna go into app settings.

We're gonna go to basic.

And here's our app ID and our app secret. You're gonna write wanna write down both of these. So I'm gonna open, text edit. I've got it on another screen here.

Okay. So we've got our thing here. Alright. Text edit. Gonna copy this. I'm just gonna say app ID and app secret.

And we're gonna click show.

I'm gonna be deleting this app when I'm done so no one try and jack my ****. But, logged in there. Okay.

So, yeah, save them somewhere safe. Save them Amadeem Akrit Amadeem Akriti somewhere safe. We'll need them later. Then we'd add a privacy policy URL. So back on the basic settings page, you just need to put a URL in here. I don't think it actually matters what you put in. So I'm just gonna do client ascension dot com.

## Part 2

And then we're gonna go down and click save changes.

So back here, we've added the URL. Set the app to live mode. So this might be publishing the app, I believe, is what we're doing here. So we're gonna go to, that should be saved. We're gonna go to, publish.

Now this is where we'll find out if there's any other information we need to provide in order to get this app live. There may be. It'll tell us what they are and where to add it, but we should be okay.

Review these cases. And then right down here, we have the publish button. So we're just gonna click move this out the way. Publish.

Done. Great. Successfully published. Good to go. Right. So what now?

Create a system user. A system user is a bot account that belongs to your business manager. It is separate from your personal Facebook account, and this is what Cloud Code will use to authenticate. So we're gonna go to business dot facebook dot com slash settings.

And from here, I believe we're gonna choose one of our pages. Yes. So I'm gonna choose the Lucas page or the or the business profile.

K. Ignore this. And we're gonna go to system users. And I've already created a system user.

Now be noted that you cannot delete a system user after creating one. But, you will create one by clicking add, giving it a name, and for the user role, select admin. Now that's everything you need to do. And then I already have this made here.

Right? So what do we wanna do next? We are going to go to, yeah. I'm just gonna go to admin.

Cool. Create system user. Now add assets. So under the system user, click on system user's page, click on the system user's created, click the assign assets button.

So we're gonna go here. And this button's hidden here under assign assets.

So we're gonna give it access to whatever you want, like your ad accounts or probably move this.

Manage ad accounts and apps. We also need to select as well. We need to choose the app that we just created.

And then let's also just give it all the page access too to make sure that has access to everything.

You can skip the Instagram accounts. And we're going to assign assets.

Done. So if we refresh the page now, we'll see that we now have all of these under here. Let's also edit the info. And we're gonna give it the finance editor role and click save.

Now.

So you've given it the assigned assets. We've it, obviously, access to everything. Right? So you got your your both your page and your ad assets done.

Right? So now we need to generate a system user token. So if we go back here, you can see a generate token button. So we're gonna click that.

And if we're gonna select our app, client essential cloud code, token expiration, choose whichever you want, sixty days or never. Never, obviously, you never want to have to re authenticate.

And then select the permissions and pretty much just select everything aside from threads. Well, you don't select threads if you want, but let's give it threads too. And click continue.

And now we have our token. I'm gonna save this as well in TextEdit system user token.

So go back.

It's got all of them now.

Give everything to Claude Code. So here's what we're gonna do. We're gonna start a new session in open code and we are going to give all of the information we need here. The last thing we need actually is your ad account ID.

So to get that, you can just go to add accounts and there's your ID. Right? So let's copy that too actually.

I'm just gonna say, add account ID.

And now let's get our prompt.

Facebook ad account and pull recent ad details. So we're gonna open open code. Make sure you start new session by going over here and clicking new session. Then we're gonna paste this in here, and then we're gonna get our details here from our, op secret ID and all that stuff, and we're gonna hit enter. So connect to Facebook ad account to pull recent ad details. We've got all our information in there, and then it is going to run.

## Part 3

So it's gonna connect. It's gonna save the details to our dot e n v, and it's gonna write a script to fetch our odd data.

K. So it did it. So it found the previous test odd set that I made. You can see it's displaying all the details here, and it's there in our credentials. So now let's say, you remember, if we go to projects, Gymshark ad creatives, we have some ads we made over here. So we're gonna say go to our projects folder and find the ad creatives we made for Gymshark and create a new ad set with these creatives and publish it to my ad and create a new campaign.

I'm gonna say set it to paused so I can review before it is live.

So this should now go to the projects folder, find those, ad creatives, create an ad set, create a new campaign, and, then give me a the, the finished ad set created on my account.

So you can see now that Claude is actually figuring out how to get this working, correctly, and it is running through all the different, parameters it needs to set in our ads manager in order to run these ads ads live. And now it's uploading all of the images to the ad set for me.

So the images are uploaded. Now it's gonna create the three ads with the creatives.

All created all three ads successfully. It's gonna verify everything by pulling the full campaign structure, and then we'll go take a look.

Everything is live and paused. So let's go take a look at these. Let's go back to the meta business suite. Now we're gonna actually go to our ads manager and to campaigns.

And here's our Gymshark product showcase created.

And we can actually see here here our ads live here in, in the manager ready to be launched and, good to go. So as you can see, this was super simple to do. It is a bit of a long process getting all the tokens you need. There's only three tokens you need. You simply have to create an app, app ID, app secret, and then you gotta create a system user and give it access to the app and all the other stuff that needs access to and then generate a token for the system user, and you're good to go. So this is a very straightforward way to get this set up.

I'm gonna give you a little bit of alpha here to make this even better. If you wanna make Cloud really good at ads, there is this GitHub repo. And these are skills for Cloud Code to get really good at running ads.

It can do all sorts of stuff. You can give it different, like like, audit accounts, Google Ads analysis, meta ads, etcetera, etcetera, etcetera. And it even has agents built in to audit things for you and create plans for strategic ad planning, a ton of stuff. So how do you actually get this set up?

Right? They can see here they do these one line command installs, but we're not gonna be doing these for, where we don't wanna touch a terminal when using our our cloud code for everything. So we can just copy the GitHub URL and say, install this so you are better at running ads and paste the URL. Now this is gonna install these ad skills, and it'll be able to use these to help us in planning and creating our different ads.

So you can see it's gonna actually go and get the, page con, details. You can see the repo structure is installed script for macOS OS. So it is going to, just make sure it's safe to to run. And then it's gonna run the installer, verify it's installed, and, we're good to go.

We'll have these skills all set up. So you can see it's running the script now. It's installing it, downloading CloudAds, installing skill files, installing subskills. It's gonna verify the installation.

It's installed and ready. So all the things that we have now got set up, bunch of skills, bunch of agents. So now to get these running here, it says you need to make a new session, but also running our dot Claude inside this folder. So we're gonna say copy everything we just installed to the dot Claude folder in this directory.

## Part 4

You can see now it's copying all these over.

It's verified that it has copied the files.

If we actually look over here, we can see these are here now.

We got skills. We got agents.

So now we go to a new session. We can do slash. Oh, hello.

And you can see you've got all the other different odd skills now installed here, and we're good to go. So you can use these for anything you want. You can do it for different platforms, do advertising audit and optimization, you know, make a TikTok ads, competitor research, whatever you wanna do.

So we are fully set up. We are good to go. It is, pretty sick, how Cloud works with ads. Now I will make a a very clear note here that you may have seen a viral thing about a guy getting banned for using Cloud Code with his meta ads. I'm gonna tell you why that happened.

As you just saw, setting up the tokens and things takes a little bit of work. Some people try and bypass this by using a third party MCP server. MCP is called model context protocol. And essentially what that means is that in other tools, they will offer you to connect your Facebook account there, and then they will give you a URL to give Cloud Code to set up an MCP server it can access to then access your Facebook Ads accounts.

Now that's much easier is literally pasting one line of of a URL address they give you into Cloud Code, and you manage the connection through their web app. But this is against Facebook's terms of service, and that is a very quick way to get banned. So do not use a third party MCP server to access the Facebook Ads account. Use the actual Facebook API using your own details, access tokens, and secrets, and all that stuff.

Otherwise, you run the risk of being banned. Doing it through the official API should run no risk. You should be totally fine. They have an API for a reason.

It allows you to access the ads account. It should be no issue whatsoever. The other official way, I believe, to access Facebook ads accounts is through Manus, which many of you have seen Daniel cover, and they have an official integration, a one click integration with Facebook. And you you have to use Manus, obviously pay for Manus in order to do that.

So this is how to access your Facebook ads account, create ad sets, run campaigns, do audits, all that sort of stuff using, Cloud Code. So hope this is helpful, and I will see you in the next one. Peace.
