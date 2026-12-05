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
  source: "https://fast.wistia.com/embed/medias/pc61n3mp6o.json#media.captions[0].text"
  language: eng
  duration_seconds: 953
  timestamps: false
source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843104/posts/2192469561"
synthesis: "[[README|Synthesis]]"
tags: [ai-assisted-agency, client-ascension, transcript, host-captions, ai-development-workflows]
---

# 460 - 12 - Vector Stores For Agent Personalization & Data Retrieval — Transcript

> Fetched from the host's own captions — **not** machine-transcribed.
> Source: `https://fast.wistia.com/embed/medias/pc61n3mp6o.json#media.captions[0].text` (raw payload kept in `_sources/460 - 12 - Vector Stores For Agent Personalization & Data Retrieval/`).
> The source carried no timings, so this file has **no timestamps**. None have been inferred.
> For the curated synthesis of this lesson, see [[README]].

---

## Part 1

What's up, guys? Lucas here. So in this one, I'm gonna be showing you one of my own personal workflows. This is one of the most requested ones. It is how to make a RAG agent. Now what is a RAG agent? RAG stands for retrieval augmented generation.

And very simply, that means that you are giving your AI agent access to a database of examples of text or information, and you are letting it use that information to modify its response.

So this can be used if, say, you are wanna make a chatbot for a company, and you want to upload all of that company's data and information directly to the to a database, and then you want to be able to ask an AI agent, hey. What were the company's financial records for q four q four? How much profit was made? And it will tell you. The other thing you can use it for is for making your AI agent significantly better at writing.

And the way you do that is you load it with examples of writing of whatever style you're doing. Could be LinkedIn posts. Could be tweets. It could be newsletters.

Could be whatever. So that or it could be BSL scripts. It could be sales pages. Whatever you're writing, you can load it up with examples of those, and it will get way better because it will be able to actually read those and then based on that data, give you better outputs.

So I'm showing you my very own TweetWriter automation, and let's take a look at it here.

So the way this works, there's two parts to a RAG workflow. The first is adding your information to the database or a vector store as it's called, and the next is your actual agent that can access that vector store to give you that information. So let's start by looking at the upload. We are just using a basic NA N form for this. Now you could use a Google Drive trigger where every time information is uploaded to a particular Google Drive folder, it is sent to the vector store, but we're actually just gonna use an NA to N form.

And in this form, we've got a field name just named upload. The element type is file. We're gonna have multiple files, and currently, are accepting just JSON files. Now you can accept PDFs, you can accept tests, accept whatever. If you do wanna add a PDF, all you simply gotta do is click plus and type I don't convert, but it's actually extract from file. And we're gonna say extract from PDF, and then this will extract the information for the PDF and send it along to the Vectra store. But we're using JSON files because that's what I uploaded to this vector store.

So when you run this and you upload some files, it will automatically add them to the vector store. And if you double click here on this node, you'll see that we are using Supabase for our vector store, and we have a table named tweet examples, and the embeddings batch size is two hundred. The other thing we have is the embeddings OpenAI, and we are using text embedding three smalls. The three ones we got options for, we're gonna use three small. Generally, that's what I use for all embeddings.

And we have a default data loader, and this basically just loads data. So type of data is binary, load all input data, data format is in JSON, and text splitting is all set to simple. This helps you split up the text for being added to the vector store.

So I mentioned Supabase there. What is Supabase, and how does it work? We're gonna go to Supabase, and I'm going to show you how this works. So I've got a newsletter writer vector store here.

And essentially, Supabase allows you to use SQL to create different vector stores and information. So if I go over here to table editor and go to newsletter examples, you can see here I've got a bunch of examples of newsletters in here. There's actually nine hundred and nineteen pages of all of this. This goes back pretty, pretty far.

## Part 2

So how do we create this? It's actually very simple. There's going to be an SQL command that is gonna be in the description of this video that you will run-in Superbase. And what do I mean by running in Superbase?

When you go to Superbase, will create a new project. Once you create a new project, it'll be spun up, and then you're gonna click SQL editor, and you'll see this here.

This is what the command looks like. And what this does is it creates it enables the vector store extension and then creates a table named whatever. Now this one is named tweet examples.

So you might not want to make a a database of tweet examples. You might want it to be a database of VSLs or sales scripts. Right? So how do you do that?

And very simply, here's what you do. I want you to take that entire command and say modify this SQL command to create a vector store called sales page examples and paste it. Send this to ChatGPT, send it to Claude, send it to whatever, it will output the correct one. So it's gonna say here is the updated SQL command for sales page examples.

There we go. All it did is it switches out just all the naming conventions. It's really a find and replace sort of thing. But for now, let's just copy this one named tweet examples, and we're gonna go back here to Supabase, and we're just gonna paste in our command.

And we're gonna click run.

This will run, and there we go. It's done. It's now created it. And if we go to our table editor, you will see tweet examples has been created.

And that is our new vector store. That is the database that will hold examples of tweets.

So if we go back here, when we double click here, you will see we've got you'll connect your super base. Now I'm using a local super super base instance for this, but you can just ease easily connect a public one. No problem. It's very simple and very easy to do In especially this version of n eight n, you will just double click here, create new credential, and you will get this information from the main page of your Supabase project.

But I've already got this set up, so we're gonna use my own personal example.

So when that is done, when you upload a file to here, and you'll do that by just clicking execute step, deactivate the workflow. We're not gonna do that right now. Idea it'll open the form. It'll upload the file, and it will get added to the Supabase Vector Store.

Then after that, we wanna now use the information in there in order to help us write our tweets, write our sales page, write whatever. Right?

So I have Telegram trigger because I use Telegram for this, but we can also use the chat here in n eight n. Now let's see how we set up our agent.

We have told the agent your goal is to write tweets as Luca said based on the input below, extract the insights from the transcript, use vector store for angle ideas if it's just a topic. Query twenty to thirty times at varied search terms, study the results for, which structural pattern fits, line break, rhythm, balance of casual professional tone, how substantial insights are delivered, character target, hundred fifty to two eighty, structure, hook insight payoff, Output format. So it's just like a header format this. Right? But you can see here vector store requirement is the key thing here. It needs to know what has access to the vector store, so we've told to query the vector store twenty to thirty times in varied search terms. So that means it will search the vector store twenty to thirty times in order to help modify its response.

Then we've got our input here, and the input's coming from multiple places. So we've got some breaks there because it could be chat input. It could be the telegram. It could be a transcript. So that's just all that's doing. Our system message.

## Part 3

So this goes a bit into detail on how the Vector Store works as well as how to write tweets. So let's break this up a bit. Your Facebook Twitter, content strategist writing as Lucas Synod. Vector Store is primary source.

The Vector Store contains Lucas Synod's actual tweets because my tweets are in there. Your primary reference for both content ideas and writing style. And then we've got some other detailed stuff here. And then we've got that reference document that we've had in the previous video you would have seen, and we have just some information.

Again, this is all made with Claude, giving it just examples of good tweets. I'm giving it some training I had on writing tweets well. So then I've created that system prompt. So the key thing there is again just mentioning the vector store.

So now let's just say to it, write a tweet about why an AI assisted agency is the best business model of twenty twenty five. Hit enter, and that is gonna go. And then we're gonna see now in a moment is you're gonna see that this is gonna start querying the vector store. We also have our embeddings here.

Again, it's exact same embeddings we had before. It's the text embedding three small is connected to the embeddings. The super base vector store is using, again, the same super base instance we have stored our data in. Operation mode retrieve documents.

The description is extra contains tweet examples used in inspiration, and the table name is tweet examples.

And then this will return as you see, it's actually thirty times, and it returned some examples of tweets. And then didn't get this because oh, I just I didn't have the because I didn't send a telegram chat message, I didn't get the response back to the telegram chat message. We can see the output of our AI agent here.

And it says, I'm convinced every agency still hiring humans to deliver twenty five is leaving five hundred k plus on the table. I'm running entire automation infrastructure solely to just take five plus people. Bills is the ones delivered infinitely. That's the model.

So it used the examples of the tweets to write a a better tweet than it would write if you just went to Claude and said, write me some tweets. You know? We're giving it access to examples that it can query. And if you actually look, we can see here some of the questions it asks.

So it sends that. And then AI agency business models wanna search for, and it got a bunch of results. And then it asked AI automation scale delivery, products as service AI, AI workflow systems, AI. So it's it's looking for all of these keywords and mentions within our vector store database, and it is setting those up. So again, if we run this through step by step, the first thing you need to do is load your data. And to do that, you will use either a form upload if this is like a one time thing, or you can have a Google Drive trigger set up that it will send any information uploaded to the Google Drive folder directly to your super base vector store. If you're you're not using JSON files, you will add in a I know it's not confirmed, but it shows an extract from file node, and you will extract whatever the format the data is in.

So, again, if you're uploading PDFs, it'll be a PDF. Then we will add that into our vector store. You will connect your Suibase instance. You will you'll be using operation mode insert documents.

You will choose the table that works best for whatever you've named it, and you've set that up by running this SQL command, which is down below, in the SQL editor inside of SumoBase.

If you wanna rename it from another name, copy and paste this into Chatuchibi, Dearclaud, tell what name you want the table to be.

Then you will connect all that up, embeddings batch size two hundred. You'll connect your embeddings, and you will choose the OpenAI text embeddings three small, and you will add the default data loader, type of data binary, mode, load all input data, data format JSON, text splitting, simple.

## Part 4

Then you will create a new agent, and you will give it a user and system prompt that specifically mentioned the vector store and the fact that it has access to a vector store. That is the key part here. Regardless what you're getting it to do, you need to tell it that it has a vector store.

You will connect your AI, so Claude Sana four point five. You will connect your vector store. To do that, either you will just type in Supabase, and you'll choose Supabase vector vector store. You will choose the same information as or same table that you've got your examples in.

You'll give it a description, a very simple one. This vector contains tweet examples, uses inspiration. This vector store contains sales pages, uses inspiration. Whatever you wanna give it.

And then it will exceed and set a limit on how many it can return.

And then you will connect your embeddings OpenAI, same one, text embedding three small. And now when you send a message here, if I send it from Telegram, it would have outputted the message back to Telegram for me, but I didn't. I used the chat input.

So it will write the tweet based on your input, and you will get a response to wherever you send the data back to.

So that is how you create a vector or a rag agent inside of n eight n. It seems complicated. It is not. I will be giving you this workflow as an example. It will include everything you see here, and you will be able to test it out yourself.

Now when I give it to you, you it will have not have my Suba base connected. You will need to go and create your own Suba base. Again, to do that, you're gonna go to suba base dot com. You're gonna sign up.

You're gonna create a new project. When the new project's created, you're just gonna run that command, which is also down below. And when that is run, you will log in to subabase using n eight n. It's a very simple process.

You are just gonna need to get your service key, your service role secret, and your host, which, again, these will be on the main project page in Suba base. They are right there for you. Again, if you got caught up on this, just open the documents. It'll tell you exactly where to go.

So it'll actually give you a link. So you can go to the project settings, API to say API settings, copy the URL for the project URL, and enter as your host, and reveal and copy the project API key for the service role. And then you'll copy and paste that in. Very, very simple.

And you'll have your service connected, then you will just choose the table where you've got your examples. Tell the in the AI agent, you'll tell it what this example examples are of, and you can set a limit how many it can return. You can also tell it exactly what to do inside here, how to manage your vector store, vector requirement, create twenty to thirty times, varied search terms, and so the results for whatever.

You will also tell it in the system prompt, the same thing about having a vector store. It might give us some examples then in here as well.

And that is the basis of how you set up a vector store. So that is overall all you need to do to make retrieval augmented generated agents.

So the use case for this, as I said, is either querying direct information. You can upload company documents and files and data so that you can chat to it and ask questions about it. This is something that companies will pay you to do as well on a regular basis. They are very, very happy to pay good money for someone that will set up an internal chatbot that knows all their information that that their employees can use.

Or you can use it for well, I use it primarily for improving the content that you write and that is output by your agent. The more examples you give it, the better it's gonna be. The more frameworks you give it, the better it's gonna be. Overall, it is really just as if you are getting a bunch of examples to ChatGPT.

## Part 5

Know, maybe when you're talking to ChatGPT and you say, hey. Here's, like, five or six different, you know, I know LinkedIn posts, write one similar for me. This just works a little bit better because that information is split up, and it's got better at searching through that information and parsing it. So that is why we use retrieval augmented generation agents.

So this is gonna be a really good one for you guys, for anyone that wants to, say, really personalize the either their Dream one hundred deliverables. Say, if you are consistently writing VSL scripts or sales pages as part your Dream one hundred deliverables, you can make them better by making a vector store filled with information about your about sales pages or, you know, about VSL scripts or whatever. And so the outputs that actually creates will be better.

That is the best use case I can see for this for most of you guys that are here and are currently in the middle of your Dream one hundred process. The other one is just for writing your own personal content. You can give a bunch of examples of your own writings and your own voices, say for YouTube scripts or LinkedIn posts or social media posts in general, and you will get some really, really good outputs then as a result.

So, yeah, I think this is a really useful one. Make sure to download this workflow, and I'll see you guys in the next one. Peace.
