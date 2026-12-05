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
  source: "https://fast.wistia.com/embed/medias/vkdob4gok7.json#media.captions[0].text"
  language: eng
  duration_seconds: 1168
  timestamps: false
source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843104/posts/2192469540"
synthesis: "[[README|Synthesis]]"
tags: [ai-assisted-agency, client-ascension, transcript, host-captions, ai-development-workflows]
---

# 455 - 7 - API Masterclass — Transcript

> Fetched from the host's own captions — **not** machine-transcribed.
> Source: `https://fast.wistia.com/embed/medias/vkdob4gok7.json#media.captions[0].text` (raw payload kept in `_sources/455 - 7 - API Masterclass/`).
> The source carried no timings, so this file has **no timestamps**. None have been inferred.
> For the curated synthesis of this lesson, see [[README]].

---

## Part 1

What's up, guys? In this one, we're gonna be going over APIs. What an API is, how to use an API, when to use an API versus built in nodes, pretty much everything that there is to know about it. And I've put together a workflow that in itself is like a mini course.

It's got notes that explain every single thing that I'm talking about, and we also have direct examples. And then on this video, I'm also going to set up an API using a curl request and show you how you can easily integrate APIs into your workflows. So let's take a switch over now and just take a look at the workflow, and we're gonna take a look at an explanation of what an API is. As you can see here, there we have these notes here of which there is a ton of explanation.

So anytime you've gotta set up an API, you can go back to this workflow, which is linked down below, and you can just run through this and it'll help you understand. But let's start with what is an API. So this is my favorite analogy for it. It's the restaurant analogy.

If you're at a restaurant, which is your NAIM workflow, you want food, which is data. The kitchen has the food, and that's the server database. But you can't just walk into the kitchen at a restaurant. You need a waiter, and the waiter is the API.

So essentially, the API pulls information or serves you information from a database or a service. Now there are multiple situations in which you would not need to use an API, and that one is primarily when there's a built in node. For instance, if there is a actually, can show you an exact example. We previously, in one of our other workflows the other day, this is dealing with a student here inside AIAA, we had a workflow set up to have Google Gemini analyze a video.

Now to do that, we were using multiple API notes, HTTP request notes, send information to Google Gemini API. Since I made that workflow, the Google has actually launched an n eight n node for Gemini, which has us an analyze video button built directly in. So, of course, it makes a lot more sense to just use the built in Google Gemini node inside n eight n rather than doing multiple API calls in order to complete the workflow. So that's what this product talks about.

API versus built in nodes. So use both nodes when a n has node for the service. For example, Gmail, Slack, AirTip, Google Sheets. These are easier to configure because no API keys needed, and you can just see it directly in any of the different parameters needed to set up.

And it usually has built in error handling. But you would use the HTTP request when no built in node exists or you need to use custom endpoints, but the built in node doesn't support what you need. Or say you're building custom integrations or you work with internal company APIs. An example would be custom CRM API, niche SaaS tools, webhook receivers, things like that.

So built in nodes are the training wheels. History requests are full control. You will probably use both throughout your time building any of workflows.

So let's take a look then at there's there's so many things here. You can just look at yourself. So these are like the status code cheat sheets or what does the status codes mean, kind of the practical kind of workflow patterns, the different methods, which I'm gonna show you by actually going through this workflow now, but you can refer back to this when you need to, explaining headers and how they work, how to read API documentation, and kind of this this treasure map here, which I like a lot, that breaks down kind of the different ways when you're looking through API documentation, how to find the stuff that you need in order to get the API set up.

This is also a big one. It's the curl import feature. So you put an h a h b request node with the API credentials needed can be, you know, pretty annoying. It take a while to set up, but luckily, there's an easy way to set up APIs inside NADAN, thus was copying and pasting.

## Part 2

So let's get started. We are gonna look at our first note here. I don't want to do these individually rather than from the start here trigger. You could run this, but, like, it's easier for me to just go through and explain.

So there are multiple different ways that you are going to interact with an API, and that is defined by the method.

Now the method, as you click down here, you'll see these multiple options. Delete, get, head, options, patch, post, put. The ones you are gonna use ninety nine percent of the time are gonna be get and post. And the easiest way to explain them is GET is getting information from an API or from a database.

POST is sending information to an API or a database. So for this one, we're using GET, and this is a service that just lets me test out these these sort of things. So it's just JSON placeholder dot type dot com. It's gonna give you some just, you know, fake information.

We've got a generic credential type set up with just basic auth, and there's actually, I don't think anything even in this. This is just to show you that that's how you would set up your authentication.

There's a number of different types of auto authentication users. Bearer and header are the most common ones you're gonna use as part of an API. If I use a BearerAuth, then I would create a new credential and you would paste your bearer token in here.

This just depends on what the API uses. You'll find this in their API documentation for the service you're using. It'll say something like HTTP access and bearer and it'll have the word bearer and then your API key. So you will just paste your API key in there.

Same thing for header auth. You would just create a new credential, and you'd usually it would have a custom name. It's usually authorization or something like that. So it'll be authorization, and then the value is the API key.

So for now, we're just gonna go back to doing basic auth with our basic credential. So we are sending headers. And headers are basically when you're accessing an API, sending it direct information before your request. So it's the information it kinda gives it a framework for what you're trying to do.

So this one, for instance, is we're telling you that it's a user agent. So the user agent determines how you what type of device you're using to access the the API. Now for this, it doesn't really matter a ton. We just said NAN tutorial.

So we execute this step now. You'll see we get back some fake information. User ID is one, ID one, the title, and it's of some Latin, and the body is some Latin because we're doing a as if it's a post. So you see it's a we're telling you these are blog posts or something.

Right?

So that's how you run a GET request and the the sort of information that you will get back.

The next we're gonna do is a GET request, but this time we're gonna have parameters. Right? So we're doing it to the exact same URL. We're going to the or the post URL, same credentials.

This time we are asking a question. So we are asking it for the user ID value one and limit three. So when I run this, you'll see we get back the same information, user ID, ID one thing. So this is essentially the number of posts we wanna retrieve back, but there's and you see we got three items outputted there.

If I go to the table mode, you'll see here we've got one one, two, and three. So we're saying basically saying pull the three most recent items from this user ID, and that's essentially how you would query an API.

Now we're gonna send something to an API. So this time we're doing post, and it's going to, again, the instead of get, we're using a post method, and it's going to the same URLs before, same credentials.

This time we're telling it what content type it can expect to receive. So we're gonna be telling it it's gonna receive JSON, application slash JSON. Then we're gonna send it a body as well. And the body content type is JSON, and we're using the fields below. So we're gonna send it a body or a a post title with my first API post and a body. This is the content I'm sending to the API, and the user ID is one. So we are sending a new post that is titled my first API post, and the body of it says this is the content I'm sending, and we wanna make sure that we're going to the user ID one.

## Part 3

Execute step, and you'll see we've sent those three items, over because we had previously had three items coming from the previous node.

So we get back. Yeah. This is my first API post. This is the condoms in the API, ID one, and that is what we get out of that.

So the post with JSON body. You saw in the last one that we used under the same body. We use specify body using the field below. Now in most cases, that may not be how you are going to be sending a request to a an API.

Instead, it'll probably look something closer to this. And I'll explain what this is now. But for now, we're starting up here. We're gonna go yeah.

Post. We're using the JSON placeholder, Jack credential type.

Now this is why we're talking about the authorization. So the authorization can either be handled up here refers to an API you're gonna use regularly where you'll set it here with your particular authorization type error or or whatever it is. And the other way you can do it is by simply adding it into your headers.

We're kinda typing this application, but we're setting our API key or authorization here, and it's a bearer token, so bearer fake token for demo. And then you could have a custom header of some sort. Again, this will be seen in the API documentation of the API that you're accessing. But now we go down to the body.

Instead of specifying the body using the fields below, we're gonna use a JSON string. And you can see here, we're doing the same thing. It's an advanced post where body using JSON body format, user ID is one, and this time we're adding metadata, giving it tags and things like that.

So this will usually be determined again by the API that you were accessing. It'll be in their documentation showing you what sort of send in the body for the JSON string. So let's execute this step, and and you'll see we got title, advanced post, JSON body. And this time, we've got metadata because we added that in here. We had the metadata created by and tags. So we got created by, and then tags for API automation.

So you will get a number of different response codes from an API. And I found this nice little service called http dot cat, and you'll see now what it does in a second. But basically, this is gonna show us examples of different response codes. This basically means that depending on the number you receive back will determine the how the API responded to your request.

We have these status codes down here, this little cheat sheet here that explains what the most common ones, what they do, and how you should probably fix it. But this one is gonna be a success response. So when we execute this step now this service is cool because it gives you these little files back. And if we view, it's a cat.

And two hundred means okay. It means that it was a successful response.

A status four hundred is a bad request. It means it did not work. So we're gonna execute it. Four hundred. Bad request. Can't give him the finger.

A four zero one is unauthorized. It means you don't have the proper credentials to access that API. So we access that. Four zero one unauthorized. Can't allow it in.

A four zero four means that it was not found. Usually, the API was not found. So view four zero four not found.

And five hundred is a server error. It means that your your message or your request was sent, but there was an error with the server that meant that it wasn't working.

Broken PC five hundred internal server error.

So that is the the those ones there here here are the response codes you are most likely to receive, and we have the cheat sheet down here that will explain a bit more in detail about how this works.

So let's look at what a real response API pattern looks like. Let's read the code a bit. So a real world API example will be fetching GitHub user data. So the username is n a d n I o, and the API URL is API dot git git dot com slash user slash and then the username. So if I change that, it will change the username that's input in here. This is what HTTP request node does behind the scenes.

## Part 4

This is a breakdown of what it is doing with an HTTP request node in n eight n. So for this, we're gonna construct what the response will look like. So we're making a mock response of what it's gonna look like, and then we're gonna extract just the information that we need from it, and then we're gonna return the extracted JSON. So if I execute this step now, you will see what this looks like. We get back username, full name, company name, website, total repos, follower account, account age in days. So that is usually what a response from HTTP request node will look like.

So and, actually, if I view this as JSON, you'll see here it's just like this.

So now I'm gonna show you how to easily import an API node into n eight n. So we're gonna do a a new tab. We're gonna we'll Manus API docs.

Because Manus is a tool I know a lot of people use, and they want access to the API.

So we're gonna use get tasks. Right? And remember I mentioned the curl thing before? You're gonna see this over here.

What these usually show you usually on most API documentation, you'll have a little sidebar here, and it will show you a curl request, and then it will show you a well, let's say two hundred, which as we saw before is our success response. So this is the sort of response you can expect to get back inside n eight n. So if we copy this curl, we're gonna go back to n eight n. I'm gonna add a node in here, and you're gonna type in HTTP request.

And if you look here, you'll see at the top right import curl. And I can paste in that code we just got from Manus and click import. And here we will set I've set up the API for us. As you see, we need get our API key here.

So I'm gonna go grab my Manus API key, and I'm gonna paste it in here, and then I will get back to you in a second. Okay. So I have pasted my API key in here, and this is going to get the most recent tasks in mind. So you can see here it's gonna retrieve a list of tasks with optional filtering and pagination.

So these are the query parameters that you can use to filter and paginate through tasks, so you can add these under your query parameters in order to figure out the the the the filter that's already asked you wanna get. And Manus actually got a busy little ask AI. So you ask to explain the code snippet, or you could say, I want to add the query parameters for this. You also could copy the curl request, go to ChatGPT or Claude, paste it in, and say, here's the different query parameters.

Help me find filter by posts that are completed after this date or something like that, and it will make you the correct curl request.

So let's go back here, but we're just gonna get all the tasks. We're gonna click execute step.

And you'll see back out here, we got an object with a list and data, and then we've got the ID. That was the task that was created this time. It was completed. Model that was used.

The file URL, the output text. You can see the full kind of conversation history here in the files, and these are for all the tasks that are in my Mana. So there's a ton going down here.

Now let's see how I would filter these. So let's do exactly what I said a moment ago.

We are going to copy this curl. We're gonna go to chat GPT. We're gonna say this is a curl request for the Manus API. I want to add some query parameters.

Here is the curl request.

Here are the query the available query parameters.

I'm just gonna copy these.

I want to only get tasks that were created that are completed and were created before, let's say, November thirteenth twenty twenty five.

## Part 5

Update the curl request for me.

As you see, I've trained my it's actually pretty kind of sassy.

So it's actually suggesting that we just add the params on the URL and stop overthinking it.

Give me the parameters as query additions. So the query problems are status, completed, created before, and then this time. It was converted our time to to Unix. So we're gonna add some query parameters as header parameters.

We're gonna send some query parameters. And the first one is gonna be status, and it's gonna be completed. And the other parameter is gonna be created before and this time. So you can see here, when you're doing these query parameters in general with, like, anything in a JSON string, you usually start with a lowercase for the first word and capital with no space for the second word, and status is completed.

So that's what we've put in for our query parameters. So this time we're gonna run this again, and you can see we have it's actually a similar list because it's the same thing. So let's do when's I got dates on here.

Let's go with created before.

See if can find the date that this was created at.

Details. April seventh twenty twenty five.

Okay.

So let's say I want to get tasks completed for April seventh twenty twenty five.

King of over automating anything.

Everything. So here we go. So let's paste our new Unix time date in there. Execute step.

Things we've got a much shorter list of just the task completed before then. So as you can see, it was pretty simple. It's just importing the curl and pasting it in and then using Chatchip here or or Claude or something like that. Probably modify your curl.

Although these ones are kind of pretty, you know, straightforward. Like status completed is a pretty easy one to figure out. Created for the hard part is the Unix conversion. So that's why you use Chatchip here or something like that.

But if I wanted to, say, not have to input this API key every single time, I could create a what's called an authentication for this use using it's a header parameter, so it's a header auth Authentication would be predefined credential type or sorry. Generic credential type.

And I'd say header auth, and then I create a new credential.

And it would be API key and save.

And then we can undo those headers, execute step, and we see we got the result back again.

So that just means that our header auth is now saved, and, you know, I can rename that header auth to minus API.

Save. There we go.

So now anytime I create I wanna interact with the minus what's called?

API, I don't have to input that API key every single time. It's saved for me there now. I just have to get the URL that I wanna use from the Manus docs and the query parameters if I want to filter by query and things like that.

So that is the basics of setting up APIs in n eight n. That's going to be pretty much everything you're gonna need to know. As you can see along here, we have a really solid kind of tutorial made inside this workflow, which is gonna be in the link down below. So anytime you're struggling with HTTP requests, you can just go back here, and you can just refer to this workflow and get yourself set up. So I will see you in the next one, and peace.
