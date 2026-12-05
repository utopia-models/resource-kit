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
  source: "https://fast.wistia.com/embed/medias/vojigw3wxs.json#media.captions[0].text"
  language: eng
  duration_seconds: 1373
  timestamps: false
source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2159641070/posts/2195707265"
synthesis: "[[README|Synthesis]]"
tags: [ai-assisted-agency, client-ascension, transcript, host-captions, ai-development-workflows]
---

# 431 - 1 - Intro + Claude Code Setup — Transcript

> Fetched from the host's own captions — **not** machine-transcribed.
> Source: `https://fast.wistia.com/embed/medias/vojigw3wxs.json#media.captions[0].text` (raw payload kept in `_sources/431 - 1 - Intro + Claude Code Setup/`).
> The source carried no timings, so this file has **no timestamps**. None have been inferred.
> For the curated synthesis of this lesson, see [[README]].

---

## Part 1

What is up, guys? I am Lucas. I am the cofounder of the AI assistant agency and the head of AI over at Client Ascension, as you well know. You should all have many at this stage if you were in the program. If you're just getting started hi. How's it going?

So today, we're gonna be going over something very important, and that is the use of Claude code in your agency. Now I do wanna make something very, very clear. If you were just starting out and you have not run an agency before and you don't know how to do your service, then I would highly suggest that you go back and watch one of the agency path modules and learn the ins and outs of your business and what you're doing top to bottom. Because as much as I love AI and AI is cool as hell as what I do all day every day, you do need to know what a good output looks like for your agency, and you need to understand the processes within your agency in order to properly explain it to AI in order to turn that into workflows and automations and things like that.

So if you are just starting out, maybe take a pause on this section of the course, go back, go through the other videos that are about running your actual business model, and get a good understanding of what those should look like. You, of course, should also be attending all the calls with the expert coaches related to your business model, And then you can come back here later once you have actually set up your agency, have your landing page live, your VSL done, you have started your cold emails, and you are now starting to learn fulfillment. And you have probably done some of these actions yourself, like, manually.

I would like this for instance, if you're writing a VSL, you should probably try and write that by scratch at first, get a good idea what a VSL should be like and what it should do. All of these things should be something you understand on a deep level. Then once you understand that and you know how your agency works, you know what the process of fulfillment is like, you can watch this, get an idea of how to automate that, and scale without, you know, hiring new people or take on more clients as a solo founder. So let's take a look at how we are going to get started.

The first thing I'm gonna show you guys is I'm gonna go over some prerequisites you'd set up in order to use Claude code correctly. One thing I'm gonna make clear here is that there are many different ways to use Claude code. There's many different applications or methods of running Cloud Code. You've got the Cloud Desktop app.

You've got the terminal. You've got the Versus Code. You've got Cursor. But I'm gonna be going over what I think is currently one of the best and easiest ways to use Cloud Code along with some other tools that I'll be showing you later.

We are starting with Cloud Code, but there are other AI coding tools out there that are either cheaper or have different strengths that I'll be going over with you at a later stage in this whole module.

Now, we're gonna be getting you started with Cloud Code and going over how you should be setting up your projects and how you should be, generally interfacing with Cloud Code in the easiest manner possible.

So let's start with the first thing, and that is GitHub.

This is GitHub dot com. Now one of the main questions I always get is very simply, what is GitHub? And the easiest way to explain it is that it is somewhere to store and manage all of your coding files. On GitHub, people share open source apps that you can download for free.

People use it as a backup for their existing projects and folders, and that is what we're gonna be using it for. We are gonna be creating something called a repository. We'll be creating private repositories. These are gonna be used to store all the files you make as you are developing your automations and you are developing your deliverables for your clients.

## Part 2

This will be private. No one else will see it. So you can, of course, make a public repository, but you don't wanna do that with your client files and things. So the first thing you're gonna do is you're gonna go to github dot com.

That's g I t h u b dot com as seen here, and you are going to click sign up. Now I have a GitHub account, so I'm simply going to sign in.

Once you're signed in, you should see a page similar to this. What we're gonna do is we're gonna go over to the top left to new, and this is where we're gonna create our new repository. We're gonna click new. We're just gonna name it Claude code workspace.

Name it whatever you want. Name it after your name. Name it whatever. Of course, this will walk you through an onboarding flow of getting your username set up and things like that, but this is just the part where we're gonna actually create a new repository.

Just follow the steps on the screen when you first log in, and then we will create the repository. So just gonna give a description of just host my local cloud code workspace files. Visibility. This is the important one.

Here, we're gonna choose private. So we choose who can see and commit to this repository. Some terms you're gonna learn throughout this, like commit, and commit just means sending files to repository, sync, backup, all these sort of things. We'll be going over those a bit later on.

Pull is another one to pull information from repository. So everything else here is good. It's set to private. We've got nothing else here.

We're just gonna create repository.

Okay. We're done. Right? So it'll tell you this stuff. This is all, you know, coding related stuff.

We don't really need to do this right now. We're okay for now. So now we're gonna actually go and download the tool we're going to use to interface with Claude Code. So for that, we're going to go to open code dot a I.

Now I've used all of the other tools out there. I've used Versus Code. I've used Cursor. I love the terminals where I usually drop a Claude Code.

But in terms of actual project building, managing your files, and having access to not just Cloud Code, but multiple other coding tools, which we'll go over later, as I said, OpenCode's new desktop app is phenomenal.

So we're just gonna go up to the free button here and click the download button. And you'll see download for macOS. It's available for macOS, Windows, and Linux. It doesn't matter what system you're on. But just click that button and download it. Now I'm on a Mac, obviously, so I'll be walking through the Mac install process for the install Windows install. It's the same as any other app you've ever installed.

So right click double click on our download here.

We'll have it pop up like this, and we'll just drag OpenCode over to the applications.

Now if I go over here to my applications, we will find OpenCode. There it is.

And we're gonna open it. Yes. It's an opt down from the Internet. Should we open it? Yes. Open.

So it's getting set up.

And you'll see here we are now already. We've got a very simple interface that is just asking us to open a project. Right? So what we're gonna do now is in Windows or Mac, I'm gonna open my finder and I'm gonna go to my documents.

And you can see I've created a folder just called coding projects. And we're gonna open this folder in OpenCode. So we're gonna click open project, choose that folder, and open. This is an empty folder.

There's nothing in here yet. Later on in another course, I'll be going over some of the more detailed stuff of how we set CloudCode up with custom rules, hooks, and skills. But for now, I want to get you guys started with just getting used to using Cloud Code and understanding what it is, how what how it works, and how it's kind of powerful.

## Part 3

So here we are. You can see here we've got different sessions along here, and it's asking us to connect a provider. Right? And that means we need to connect it to Cloud Code. So we can actually just go over here and click connect provider.

And you'll see there's a number of ones here. For Cloud Code, we're gonna wanna choose Anthropic.

There's multiple ways you can connect to Claude code. The way we are definitely going to connect is going to be through our Claude subscription. That's obviously the Claude Pro, which is like your twenty dollars a month plan or Max, which is the hundred, two hundred dollar plan depending on your max level. So the reason we don't use an API key is that when you sign up for one of the Claude plans, they give you significantly more tokens, which are what the AI uses to generate code and to answer questions and things, than if you were to use the API.

So the Claude Max account, for instance, that's two hundred dollars, might cost two hundred dollars per month, but they are giving you the equivalent of five thousand dollars worth of tokens. So it works out significantly cheaper. Now if you were to use the API key, you'll be charged for every token that that AI generates, and those bills rack up very, very quickly. Do not assume that you are saving money by using the API because you're thinking I don't use it that much.

Even the twenty dollar plan, you will get far more usage out of for the twenty dollars you've paid than if you were to pay twenty dollars via the API.

So we're gonna click Claude pro slash max. It's gonna say authorization in progress, and this is now opening this page for me. You can see I'm already signed in to my account on Claude. So I can just click authorize.

Now after authorize, it's gonna give me this authentication code. So we're gonna click copy code. We're gonna go back to open code. We're gonna paste that in and click submit. Now we are connected to Claude code. If you go down here on the bottom left, you'll see there's different models available.

OpenCode offers some for free. And these are actually very good, some of these. These are definitely something you should definitely try out. MiniMax two point five is very good.

These can be used for smaller, simpler tasks. Absolutely for sure. But we're gonna wanna use the best one around. So we're gonna use Claude Opus four point six. Now, Sonnet four point six is more than good enough for a lot of tasks and you will get more usage out of Sonnet four point six. But for our use case, we're gonna choose Claude Opus four point six.

There's other buttons over here, for instance, build or plan. We're largely gonna be in build mode. Even in build mode, you can say to AI, create a plan to do x, y, z, and it will do it. But we're just gonna stick to build for now.

And then over here is the thinking level. For now, we're gonna keep this at default. But if there is a, you know, larger task you're working on, this is usually more related to coding. You might wanna change that to higher max.

And then the other thing we need to see here is this little arrow is kinda hidden. It says auto accept permissions.

For most of us, we want to turn this on. What this means is that without this being turned on, every time Claude goes to do something, you say to Claude, I want you to go to this website and get the, you know, main image from the the header. Right?

It'll go, no problem. And then you'll get a pop up saying, is Claude allowed to use this tool web fetch to go and fetch the website? And that could just be very annoying. So if we click this button, it'll turn green, and you'll see that auto accept permissions is now turned on. And that just means that when Claude goes to use the tool or make a change or do something, it won't ask me for approval. Now this can be dangerous because if you say to Claude, you know, I want you to go and reorganize my downloads folder, and it decides that a bunch of files are useless and it should delete them, it might do that if you don't tell it not to delete anything.

## Part 4

I tend to run everything in auto accept permissions mode or in the terminal dangerously skip permissions, and then I give very specific rules on what I want it to do. So, like, that organize my downloads folder. Do not delete anything. Sort everything into folders by their category.

You know? And that way, has a solid rule to follow. But if I just said there's a lot of junk in my downloads folder, get rid of it, it might go in and just delete the whole thing. So the permissions allows you to set how much autonomy you want Cloud Code to have.

So this here is our chat, and this is like ChatGPT or Cloud or anything's used in the web. This is where we're gonna talk to Cloud Code. We're gonna type our message in here and click send.

In the middle here, when we have a file, it will be displayed here. And see over here, we've got all files. We've got no files in here. So we've a file explorer, a file viewer, and our AI chat. So when we actually start creating automations or asking Cloud to do things, you will see files start to be created over here. And when you click them here, you can view them here.

So we're gonna start with a very basic sort of prompt to get to get going. You will find the link to this document in the description, and you can copy and paste all of these prompts.

First thing we're gonna go with here is just a mock dashboard, and this is to show you an example of how OpenCode works. What this does is it creates a client reporting dashboard for a fake gym chain for their Facebook ads for January to the current date. And we've included some, you know, metrics to include here and some, you know, demonstration of how they should do the charts and things like that and the style and design. So we're just gonna copy all of this.

We're gonna go back to OpenCode. We're gonna paste this over here and simply hit enter.

Now this will you'll see me this named Fresh Fitness Facebook Ads dashboard. It said I'll build this client reporting dashboard as as a single HTML file with everything self contained. And then it said zero of one to do is completed. So it's created a to do list for things that it needs to do, which is create this dashboard.

So it's gonna work away on this. And I might cut a bit out of this, depending how long it takes. It shouldn't be too long, but it'll start working on this now. And in a moment, what we will see is our new HTML file over here and the text of that HTML file here.

And then I will show you how to find that HTML file so you can open it in your browser and see what it actually looks like.

K. So Cloud Code is finished. As you can see, it made a HTML file, and we can actually click this to see what it looks like. Now for most of us, this is useless.

We have no idea what this, like, dozer is. You know, this is a bunch of code, HTML code. So instead, if we go to the top right here, you can see this open button. When I click this, it's gonna open our coding projects folder where we've now got this dashboard created, the HTML file.

If we double click this, it should open in your web browser. Now you can see that Cloud Code has made this full dashboard here for us based on the instructions that we gave it. Now, of course, this information is not live information, but there is a secondary prompt in here that instructs you how to do this with a Facebook API key, and Claude will walk you through actually setting up that API key. Later on, on another module, I'm gonna go over API keys.

So I'm just gonna skip this for now, but I'll go back to this later on. So let's look at something else that Claude code can do.

## Part 5

So this is a funnel page generator. And the way this works is it creates a funnel page for clients based on their onboarding information on a sales call. Now I've added some, you know, mock information from an old client of mine from their, you know, imaginary onboarding form responses and then a sales call transcript. And then we have a bunch of information on how Claude should perform these actions.

So we're gonna copy this entire prompt. We're gonna go back to OpenCode. Now what we're gonna do here is we're gonna mouse over our project here and click new session. When we do this, we can go back and forth to our old sessions in just like in ChatGPT or any of those, you can see all your previous conversations here.

But this starts a new session and we're gonna paste in our prompt here And we're gonna hit enter. Now what this is gonna do is it is going to build the this landing page for this client by scraping the existing size of the client for their brand identity and their, you know, kind of a voice and tone how they talk. It's gonna extract the image URLs from that website and download the images. And then it's gonna write persuasive copy based on the information that it collects from the website, build a full single file HTML ready to publish landing page, and it'll ensure that it is mobile responsive and that the visuals are consistent throughout.

So this is something that can be done at scale with Cloud Code.

So while this is working, I'll explain what that looks like. If you were to create a CSV file of prospects you want to reach out to to maybe offer them specific service or a funnel setup or, you know, anything that would kind of require creating them a nice looking landing page or a funnel or anything like that. What we can do is we can create a CSV file, like an Excel file or Google Sheets file, that has all of your desired prospects, full names, maybe some details information about them, and their website, all in separate columns. Right?

We then take the CSV file and give it to Claude Code. We can literally drag and drop it in or upload a file and say, I want you to take this CSV file and follow this prompt in order to create detailed landing pages for each of these. Then you would paste in similar to the prompt that I had there. I've got an even more optimized one that I'll include later on.

And it would then go through with the CSV file, creating funnel pages for every single one of those clients. In my optimized in my optimized prompt, we actually have a section that tells it to upload this to GitHub, and we will be going over how GitHub works and how they can host your website or on most other websites for free on GitHub Pages.

As you can see now, we're at the stage where Claude has gone through the landing pages, gotten kind of the brand identity and colors and things, and it has seemingly extracted all the images. So now it's gonna write persuasive copy, and then we'll start building the complete single file HTML landing page.

Okay. So the landing page is just done now.

Appears to be fully finished. Again, you can look at the file if you want to, but it is a large detailed file of HTML. So instead, let us go to the Jay Campbell landing file and click open.

And over here, we've got it here. Double click.

And here we go. Here's a fully featured, fully designed landing page done on autopilot. As you can see, there was absolutely no intervention by me. This was all handled completely by the AI on a single prompt. That prompt one shotted this entire landing page. Even had some nice animation with the see the the scrolling little bar there as you scroll down?

It got the some animations there when you mouse over. Animations on CTAs. It's got them here on the social proof. It's got the correct images included here on the different testimonials.

## Part 6

Real reviews pulled from the site. It's got a lead magnet sign up. It's got an apply now, an about Jay. It's got everything fully done, ready to go. You could easily send this to a prospect that you were trying to sign as an example of a funnel page that you could make for them.

As you can see here, we can go back between our different sessions, the Fresh Fitness Facebook ads dashboard, and the landing page. And all files are located on your in your folder.

So we mentioned GitHub earlier and how we use it to sync your files and keep all of your changes intact. This means that when you make a sync your files initially, they're backed up to GitHub. When you make changes locally, you're able to go and pull, either sync those changes to your GitHub repo, or if you're not happy with them, you can repull the information from GitHub to your local files. It's just like a backup system to make sure everything stays, safe and doesn't mess anything up in the long run.

So how do we actually connect to GitHub? And this is very simply done by asking Claude Code. We're gonna say connect to my GitHub and sync our current folder to the repo named let's see what we named our repository. It was Claude code workspace.

And we'll hit enter. Now this should walk us through syncing GitHub. So it's gonna check if it's remote configured.

So it's not logged in.

So it's now starting the process of authenticating me with GitHub. So you can see here it says the actual instructions. It's gonna say first copy your one time code and then open this URL to create your browsers. We're actually gonna copy this URL first. We're gonna open our browser. Github dot com slash login slash device. Gonna continue.

And then we're gonna copy the code we got here.

We're gonna paste that in, click continue, authorize GitHub, and we are now connected. So this should now continue. See there, it's figured out that we're connected.

I'm logged in.

It's gonna sync the folder to the repo. It'll create initial commit and push.

So you can see it's made some new files.

It's gonna commit our changes.

It's verifying final stage files.

Now it's gonna commit and push them.

What do we also like to use for Git commits? This will be the email it'll be the GitHub account.

Yeah. Let's keep our email privacy and use your GitHub no reply email and click submit.

Done. Our folder is now syncing with GitHub. Here's the summary. Hold on. So if I actually click this now and open this GitHub, you can see actually our files are now in here.

This is a private repository, so no one else can see this. We can go in. We can see that our HTML files are backed up. There's the index dot HTML file, and we are good to go.

Now one of the main questions I get asked is can Cloud Code do x or is it able to find y? And the answer to every single one of these questions is yes. There is basically nothing it can't do. If ever you get to a stage where you're not sure, for instance, you think, well, I just had it for GitHub, but I don't know how to connect, ask Claude code.

If you think that I want to generate, you know, an image using Nano Banana, ask Claude Code. How do I do that? It can help you with pretty much everything. It can connect to anything with an API.

It can access local files on your computer. You can literally tell it, hey. I downloaded this file to my downloads folder. Find it and read it.

It will go and find it and read it. I don't understand whatever is in that file. It is able to do pretty much anything that you can tell it to do. It is an all purpose agent.

It can access all stuff on your computer. It can connect to other repositories. It might need access to certain tools to do that, which is why one of my favorite things to do with it is say a prompt like this.

## Part 7

Do a new session.

I want to do x. I think the way this should work is step one, step two, step three.

What do you think of this method? It should result in deliverable or whatever the final outcome is.

What tools would you need access to in order to create deliverable? Literally, that is all I do ninety percent of the time. This will then explain to you step by step what is it is access to to do the thing you're asking it to do, how to set it up, or if there's a better way to do your process. This is a very simple way, an abrasive prompt to figure out how to get it to do whatever it is that you want to do, whether that's create a dashboard, connect to a service, connect it to your Facebook Ads account, connect it to your GoHighLevel.

Whatever you wanna do, you can ask it here. It has web access, we can search the web and find out how to do this stuff, and it is very, very straightforward to do this. So that is the initial intro to using Cloud Code, getting it set up with OpenCode, and some basic prompting sort of rules. In the next videos, we'll over some more detailed stuff, including how to run some of the other problems we have, how to connect to other services using API keys, how to store your API keys securely so that they don't get shown online or anything like that, And then we'll go over how to get it to connect to other apps using MCP and how to use other coding tools that are cheaper to get a similar sort of result and output.

We'll also be going over in detail how to automate certain parts of your business on autopilot. So I'll see you in those next videos. Peace.
