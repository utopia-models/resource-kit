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
  source: "https://fast.wistia.com/embed/medias/x2r9mqu4mj.json#media.captions[0].text"
  language: eng
  duration_seconds: 786
  timestamps: false
source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2159641070/posts/2195835305"
synthesis: "[[README|Synthesis]]"
tags: [ai-assisted-agency, client-ascension, transcript, host-captions, ai-development-workflows]
---

# 437 - 7 - Cheap Alternative AI Models — Transcript

> Fetched from the host's own captions — **not** machine-transcribed.
> Source: `https://fast.wistia.com/embed/medias/x2r9mqu4mj.json#media.captions[0].text` (raw payload kept in `_sources/437 - 7 - Cheap Alternative AI Models/`).
> The source carried no timings, so this file has **no timestamps**. None have been inferred.
> For the curated synthesis of this lesson, see [[README]].

---

## Part 1

Okay. So in some previous videos, I mentioned that there are other coding models out there that are just as good or similarly as good as Claude that can be significantly cheaper. So as you know, if you're running, say, the Claude Max plan, the Claude Pro plan starts up at twenty dollars per month, which is totally fine. But then we go up to the hundred dollars a month for more usage and then two hundred dollars per month for the Max plan.

And of course, when you're running a lot of workflows and doing things regularly, this can all add up very quickly. You can easily burn through your tokens. I regularly have hit my weekly limits. I also believe that Ontopic may actually be lowering some of these limits as it gets more popular.

So sometimes good at backups, and a lot of the workflows we run are not gonna require the upper tier level of Claude Opus or even Claude Sonnet. Might be able to get away with using a another tool like Kimi, Minimax, or GLN. So I'm gonna go through the pricing for some of these, and I'm gonna show you how you can add these to your open code to run workflows.

So this is Code. This is their pricing plan. Let me just close this here briefly. This is Kimi Code.

This is what this looks like. You can see down here the different plans. Their thirty nine dollars a month is extremely, extremely generous. This is similar to what you would get for the one hundred dollars a month or two hundred dollars a month Claude Max Plan, but for thirty nine bucks a month.

Right? And Kimi is essentially Chinese Claude because essentially what they did was they ran what's called a distillation attack across Claude's models in an attempt to gather the weights and information from these models, and then they imported it into their own model. So while, you know, this is not great for Anthropic, very good for us because we got Chinese Claude for, you know, significantly cheaper. So to use this is super simple.

You sign up for any one of the plans. I'm on their thirty nine dollar a month Alagredo plan, and you'll have a console button up here. When I click console, you'll see it goes through a console like this. So in order to connect this to OpenCode, all I have to do is click create new API key, and I'll name this OpenCode v two and click create.

I'll get the API key, and then I'll go to OpenCode. Now here, just for ease of use, I'll create a new session. I'll go down to our model selector here. I'll click the post button post button.

Then I'll type Kimi Kimi for coding.

And I'll paste in the API key and now it is connected. So when I go here, we've got Kimi for coding down here. Kimi k two point five.

Just say tests.

And there you go. It's working. So now we are running Kimi. We are not running Claude anymore.

So if we actually go back and if we just grab one of our prompts that we ran previously, let's grab the mock data Facebook ads dashboard, Open OpenCode, and we're gonna type in what we got here? We got this is stop auto accept permissions. We're gonna auto accept permissions on. We're gonna hit enter.

We're gonna paste this in, and we're gonna let this run. And we're gonna see how Kimi does at creating our Facebook Ads dashboard compared to Claude Code. So Kimi's already come up with the to do list, create HTML files, generate mock data, gonna build each section. Kimi is very good at visual design, and Kimi also has a web mode.

Well, this is running. Let's just open that. So if we just go to Kimi dot com I'm in the code section again. So let me just close the code thing.

Go to the regular Kimi dot com.

They have their own typical in the the browser Claude style setup. Now they actually have a few different features that Claude doesn't have. They have agent. And the agent gives you a number of other features.

## Part 2

You can create websites, documents, slides, sheets, so so like that. And they have this, the agent swarm. The agent swarm is very cool. It essentially sends out multiple Kimi agents to complete a task so we can do it quicker or do more deep research or things like that.

So let's take a look at some of their use cases here for instance.

They have you can do documents, you can do websites, slides, sheets, deep research, whatever you want. They run really, really well. I ran a website test on it before to see how it did with a nice prompt for creating a cool website. This is what I found on Twitter.

I wanted to try it out. And, it designed this whole site, pretty handily. Really nice interactions and designs, grab those images and everything. It did all of this in the browser and did a really, really solid job on it.

And you can see you can actually edit the web page in here as well. I can, point at things and tell it things to change and do and stuff like that. I can use arrows to point at stuff. I can select things, and give it a whole what's called, a suggestion on what to change.

And, yeah, it's really solid. They also have their own version of Open Claw called Kimi Claw where you can sub an Open Claw inside here, but we don't need to do that.

For now, let's not bother too much with that. You can see there's different templates here for websites. We can actually preview them and see what they look like. And we can use those templates for documents.

It can work with documents as well. You can see here, like, here's a booklet style thing that's created. It'll do full slideshows. You can choose your theme and you can then have it create a full detailed slideshow for you.

It works really well with Google Sheets and stuff as well.

And it has its own deep research mode too. So overall, this is a really solid alternative to Claude. If you are worried about running out of your limits on Claude or if you have, say, currently running out your limits and now you don't know what to do, I would highly suggest switching to Kimi for more use case more usage for a much cheaper price.

But let's see how we're doing over at the open code. So Kimi's actually fully created the dashboard. We're gonna click the little button up here to open up the finder where we've got the dashboard here. When we open this, it has done a very, very solid job. This is pretty much very similar to what we had already with the Cloud one, but it's done a really solid job.

Corresponding little information and and kind of, you know, design preferences given to it than that, but it's done a brilliant job on actually creating this. So you can see it is just as powerful as CloudCode. So you can see it's just powerful for CloudCode for situations like this. Now there is something else that OpenCode offers as well, which is OpenCode Xen. So it actually gives you access to a ton of models under one subscription.

You can see here that it actually gives access to the cloud models and everything as well. You can manage the ones you want in here. Now, of course, its usage is limited. You can see Kimi's in here as well and along with Minimax and things. But it's a it does have a certain limit on the amount of usage you get. But the overall, it is a very good and cheap option for using some of these.

The Go subscription starts at five dollars per month as well and is ten dollars per month, and it includes access to the three that I'm talking about. So this is a really solid option if you were just using this as backups as well instead of getting separate subscriptions to each of these. If you do wanna use these heavily and maybe you wanna make these your main driver, Kimi, as I mentioned, is thirty nine dollars a month. Then Minimax, which is also very good, has a range of different ones.

## Part 3

And they actually do their stuff by the number of prompts per hours that you've used. So for a mini max m two point five, which is really solid as well, it's twenty dollars per month billed monthly for three hundred prompts every five hours. Now the chances of you going over that three hundred prompts if your prompts are optimized is quite low. So it's a very, very good starting you want to use.

It's three times the starter plan usage and it it works really, really well. As you can see, there's multiple other ones here you can choose from. They also have their high speed models that are a bit more, but even the fifty dollars per month for a thousand prompts and ten times starter plan usage is really, really good.

The other one then is GLM.

Monthly, you can get their Lite plan for ten dollars. As you can see, it's actually three x usage of the Cloud Code plan. And then for Pro, which is thirty dollars per month, is five times the Lite plan usage. So it's a huge amount of usage.

Let's try out some of these. So I have subscriptions to each of these individually. So let me just open OpenCode. We're gonna go down to KimiCode.

We're gonna choose Minimax.

We're gonna go with the Minimax coding plan.

Oh, API key here for the coding plan. Go back. Paste this in. Submit.

And done. Now if I go down here, I've got the mini max coding plan. I got m two point five high speed. Let's do a new session, and we're just gonna use the same prompt again.

We're gonna test this one prompt across all the models, see how they do. We're gonna do a new session. We're gonna choose Minimax, and we're just gonna use m two point five. We're gonna hit enter.

We're gonna use the same prompt across all these, test how each of them does, and now Minimax should start working on this as well. So it's gonna think for a little bit. It'll do the usual creative to do and a plan, and then it will get on it. So let's see how it does.

So as you can see, MiniMax is actually a pretty smart model. It's realized that the dashboard already exists. So what I'm gonna do is I'm actually going to wait for this to finish. I'm gonna go and delete that.

So we open this here, and let's just delete this. It's been.

And then we'll do a new session. We'll get it to go again. That's actually a good example of the model. It's pretty smart.

It actually read its workspace and detected that the dashboard is already created. So now it's going create it again. It's actually following the rules really well. It's making a project folder for Fresh Fitness, making the Facebook Ads report folder, and it's going to generate the whole thing.

Okay. So it's created for us. So, again, let's open this in our cloud workspace. It's under projects, fresh fitness, and it's under Facebook ads report.

And we can open this. You can see here it's created that it actually did mess up and that it didn't add the mock data. Right? But you can see it designed a whole different type of setup for us.

So as an easy fix, we'll just go say add mock data to this dashboard for testing purposes.

Okay. So it's done it. So we're just gonna refresh the page.

There we go. See, still little things. Of course, can tweak all this. And again, this is a much cheaper model. It's much easier to use.

Again, this is a much cheaper model with much more usage. So you might get a few little issues like this, but overall, this is really solid. And we can always just send a screenshot of that too and get it to fix that.

OpenCode actually includes a number of different models completely free. Can see MIDIMAX and Duo and Vivo is actually in there for free. But NVIDIA just released something called Nemotron. We're gonna try Nemotron after this task now because this is also completely free and is included when you set up OpenCode. So let's give it the prompt again to make the Facebook dashboard, And we'll hit enter and we'll see how a completely free model on an open source model created by NVIDIA performs.

## Part 4

Okay. So it did it, but it messed up the chart here. As you can see, it's making the page super long and unusable. So we're gonna tell it that and give it a screenshot and click enter.

We're gonna see if we can fix this. Again, this is a completely free model and it's completely open source, so it's not gonna be as high quality as the likes of, you know, Claude or Kimmy or those. So we're gonna see if they're able to fix its little mistake here.

Okay. It says resolve the issue.

Still didn't fix it. The chart is still expanding down the page making it incredibly long and both scrollable. Add a fixed height.

Oh, actually it created a fixed HTML. So hold, maybe it actually did fix it. Let's go here.

Open the fixed one. There we go. Okay. Cool. So it did it. So as you see, not as nice as the others, but it did a pretty solid job.

We're still missing spend versus revenue by week over here. But again, it's a free model. You know, this is basically what you get when you don't have to pay for anything.

So my SIL suggestions are Kimi is by far my favorite. I think Kimi is great. And it is a copy of Clawd Code and it's got a very high usage. Then Minimax is really, really good.

And then Z dot ai is solid as well. So I would suggest any of those and all work within open code. And if you just wanna try these out, you can just get the open code Zen plan where you get all three of these major ones in here for five dollars for your first month and then ten dollars a month afterwards. And you can give it a try.

Maybe you wanna upgrade to getting a full license or a full subscription. But, yeah, really, really good. Highly suggest checking that out. So this is how you run some of your own workflows off of cheaper models.

Pretty much any of the workflows that you usually do can be done with this with varying degrees of success. Kimi, as I said, is the best when it comes to writing and being generally as close to Cloud Code as possible. So if you're writing, you know, presentations or outreach, anything like that, I'd use Kimi. And this could a way to spread your, you know, cost across different, platforms and different models, especially using something like OpenCode Go, which gives you access to all of them for one subscription. So hope this is useful, and I'll see you guys in the next one. Peace.
