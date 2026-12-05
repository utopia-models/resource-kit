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
  source: "https://fast.wistia.com/embed/medias/rvyqp95wsc.json#media.captions[0].text"
  language: eng
  duration_seconds: 632
  timestamps: false
source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2159641070/posts/2195708745"
synthesis: "[[README|Synthesis]]"
tags: [ai-assisted-agency, client-ascension, transcript, host-captions, ai-development-workflows]
---

# 433 - 3 - Connecting API Keys + Ad Creation Workflow — Transcript

> Fetched from the host's own captions — **not** machine-transcribed.
> Source: `https://fast.wistia.com/embed/medias/rvyqp95wsc.json#media.captions[0].text` (raw payload kept in `_sources/433 - 3 - Connecting API Keys + Ad Creation Workflow/`).
> The source carried no timings, so this file has **no timestamps**. None have been inferred.
> For the curated synthesis of this lesson, see [[README]].

---

## Part 1

Okay. So now you've logged in with GitHub. You've got your Cloud workspace set up. You've got an open code open and ready to go. We are going to create our first workflow by connecting to an external service using an API key. And we're going to be using one of the prompts that's in the documents from earlier videos to get an example set up for this and show you what we're gonna be doing. But first, you can sign up for an account on one website, and we're gonna go to that website now.

This is FAL dot AI. That's FAL dot AI. And this is a platform to use different image and video generators, AI video generators to create content. So we're just gonna go click log in or get started. I've already used this. You can use your GitHub account, your Google account to continue. So I'll just continue with GitHub and it should log me in.

And it's actually a pretty cool site to explore. You can look around and see the different things they have. They've got an explore section up here. You can go look and see all the different things that they have.

They've got text video, different types of models you can try out. But for our use case right now, the first thing we care about, let's go back to the homepage, is going to settings and API keys. We're gonna click this and then we're gonna click add key. Here, you can just type a description of it. So you can just say Claude code tests or whatever you wanna call it. The scope is just API and we're gonna click create key. So we've got our API key here.

This should be blurred, hopefully. And, then we are going to go take a look at the prompt in the Clog Code prompt section. We're gonna use prompt number three, the static ads generator. Now what this does is it scrapes a client's website.

In this case, it's RiseSubs dot com as an example, and creates five static ad creatives for the, the brand. Now here you can see we've got file API key and I've got get this at file dot ai. So I'm just gonna paste this in here and then I'm gonna copy the whole prompt. Now you will need to add credits.

So you will need to go to file dot ai and go to billing and you will need to add a payment method and get even five dollars worth of credits is all you need. You see the credit section over here. You can just add credits here and choose how much you wanna add. But, I suggest adding about five bucks just to test this out and get started.

So we've got our prompt now copied with our API key added. We're gonna open OpenCode and you can see this is where I just set up the power folder structure. We can just continue. We can just do slash new, and then I'll create a new session.

And we're going to paste in our prompt. I'm just gonna delete the section how to by getting the API key here. So there we go. And we're gonna hit enter.

Now, as I said, what this is gonna do is it is going to scrape the website that we were looking at. It's gonna get some images from their, website, and then it is going to send the images to File dot ai and use Nano Banana two to, generate some ads for this brand.

At the end, it's gonna make a very nice little HTML gallery for us.

Let's allow this. I'll turn on the permissions. And it's going to go and set this all up for us.

So it saved our API key. It's actually added to our EMV file. So now that you've given it this API key, you don't need to do that again. You can later on, we're gonna show you how we're gonna make this as a workflow. It won't ask you for the API key again. It has it saved to your dot EMV file that only you can see and Cloud Code can see.

## Part 2

So now it's going to, go through on the screen of the website for photos. It's gonna save them, and then it is going to create our, system for us. So let's let's run for a little bit and, check back in a moment.

So now Claude has scraped all the product data that it needs and the photos, and it is going to create it's gonna set up the client folder and design the five eye concepts and then generate the images.

And it's generating these images, as you can see here, by sending the prompt to file dot ai with the correct request format. And it's gonna send all three, and then it will wait for file to generate the images and then download them and then build our HTML little gallery.

So all five are completed. It's now gonna get the images and save them.

So now it's building the HTML gallery in full and we'll be able to see what these images look like in a nice little generated, gallery. And then I'm gonna show you how to save this workflow so you can use it again in the future.

Okay. So it appears we're pretty much done. We should have this in the in projects.

We have riseups. You can see it here.

And then we have the ad creatives dot h t m l. So let's open this in our actual, finder. Priceups. ICreatives. And we will open this.

And here we go. Here are some perfectly created ads for, that jeez, that was nice. For, for the brand, and they are good to go. We can save any of these images. Just click save image, and it downloads as you can see up here.

And then we actually even included instructions on how to set these up in Meta OZ Manager and the audience targeting suggestions on the UTM parameter templates and everything. So that was super quick, works really, really well. And that is how you connect something to an API. You just give an API key, tell it what you wanted to do, and then Cloud pretty much figures it out from there.

But say we wanna do this again over and over. So we don't wanna actually create, you know, the full HTML gallery, but we do want to repeatedly generate images. So we're gonna say that to Claude. We're gonna say down here, I want to repeatedly generate images using this same workflow, but without creating the HTML gallery, just saving the images locally.

I want to do this for multiple other brands and clients. Can you turn the image creation process using file dot a I into a repeatable skill that I can call by typing slash add creation and then insert prompts slash client details.

And now this is gonna turn this into a skill that we can call repeatedly to do this.

So let's go look at how Cloud Code skills work, then it's gonna build it.

It's obviously calling some bad URLs, but sure, let it keep going.

So it's got the official docs on creating Cloud Code skills.

It's gonna look at an existing skill for reference.

It's got everything it needs. It's gonna build the skill.

It's gonna create the directory structure for us. Then it's gonna write the skill to MD with full workflow instructions, create a reference doc with file API details and prompt templates, and then test the skill shows up in ad creation when we type slash ad creation.

So what we'll do is when this is done, we're gonna, choose a different brand. We're gonna give it the URL and run the ad creation script and want you to create the ads for that.

So it's finished. It's giving some examples how to use it and explains what it does. It reads your file API key. It scrapes the website, selects some products, builds scene prompts, submits all requests in parallel, pulls for completion, downloads images locally, and then prints a summary table with file paths.

So the key difference from the current Rise one is it'll make the HTML gallery. It works for any brand. It's configurable. It's a personal skill.

## Part 3

It can be used across all your projects, and it's manual invocation only. It won't fire by accident. But we do need to start a new session for the skill to show up in auto complete. So let's do that.

Let's mouse over here and click new session. And if we type slash ad creation, now it shows up. So as you add creation, and let's just use Gymshark as an example here, and we're gonna paste this in.

And I'm just gonna say three ads for their three top featured products and hit enter.

So you can see now it actually loads the full skill file in here and tells it what to do along with our prompt. So it's gonna load the ad creation skill and get started. It's gonna load the file API key. It's gonna scrape the Gymshark web website, select the top three featured products, build image registration prompts with three ads, submit request to file AI, pull over results, and download.

And then it's gonna continue. So as you can see, ClawSense runs into errors or issues, but it finds a way around them. So, like, it found some issues with the get initial thing, the Shopify JSON endpoint is blocked, and we try to turn our product pages. And now it's gonna continue to, do that.

It got a web fetch there, and it's gonna keep going.

It's also deployed a sub agent to actually extract the Gymshark brand info.

So some of the information on the brand is gonna find the images available. There's all the product data, all the general product images are on model shots. Just still working with these source images, select top three featured products across different categories and build the prompts.

So it's queued the request successfully. It's got their request IDs, and now it's gonna poll wait twenty seconds for polling for status to then download the completed images.

Okay. So it's done. It has got the images. It saved the images locally, and now it's gonna create a, report.

So ad one, ad two, ad three, what's in each of them. All three images are the thing ready for Facebook, Instagram, feed, ads. So let's take a look at these. There's one.

There's two.

There is three. All done. Ready to go. So these are, this is you can run this workflow repeatedly. So now anytime you have any brand you wanna create, product shots for or ads for, very, very simple to, just type in a the slash command slash ad creation, and it will run.

So, this is essentially how you create skills in Claude, how you systemize, long sort of processes into just one command that you run with some details and it goes and does it. As you saw, this is just a very simple one of just, you know, connecting to the API of file dot ai and creating the ad images. But, this is an intro to how to connect to different APIs and how to set this up. So next, we're gonna be going over connecting to some other services. I will be looking at making a Facebook ads dashboard and getting your Facebook, API key for your ads account, and, we'll go from there. Peace, everyone.
