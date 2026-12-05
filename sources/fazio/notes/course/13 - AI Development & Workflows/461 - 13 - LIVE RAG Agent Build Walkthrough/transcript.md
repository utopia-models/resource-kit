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
  source: "https://fast.wistia.com/embed/medias/05oagokdag.json#media.captions[0].text"
  language: eng
  duration_seconds: 1105
  timestamps: false
source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843104/posts/2192566671"
synthesis: "[[README|Synthesis]]"
tags: [ai-assisted-agency, client-ascension, transcript, host-captions, ai-development-workflows]
---

# 461 - 13 - LIVE RAG Agent Build Walkthrough — Transcript

> Fetched from the host's own captions — **not** machine-transcribed.
> Source: `https://fast.wistia.com/embed/medias/05oagokdag.json#media.captions[0].text` (raw payload kept in `_sources/461 - 13 - LIVE RAG Agent Build Walkthrough/`).
> The source carried no timings, so this file has **no timestamps**. None have been inferred.
> For the curated synthesis of this lesson, see [[README]].

---

## Part 1

So we're gonna create a Rag Agent workflow completely from scratch. This is going to be just right from the very beginning. I've got nothing else set up. We've got nothing ready to go. So I want you guys to see what it looks like when you are making this right from the very beginning. So let's take a look here.

So we need to load our information into our vector store.

So our trigger we're gonna use is gonna be a form submission.

And this form is gonna be file upload.

And the form element is gonna be upload here.

And it's just going to be file, and we're just gonna accept JSON files for now. It's a required field too.

So then we're going to send that directly to Subbase Vector Store.

Add documents to Vector Store.

And we haven't even set up our Subabase yet. So let's go to subabase dot com.

I'm gonna go to the dashboard.

Gonna go to my organization, and we're gonna create a new project.

I'm gonna name it vector store test, and I'll just use the suggested password. Just to test, save that just in case I need it, and create new project.

Okay. Great. So let's add this to our n a n. So what is our URL? Got it here.

And the service role secret is here.

Save. Oh, couldn't connect these settings. Okay.

Okay. So it's probably just because we're still starting up. It's still setting up the project.

So I'm gonna give it a minute, and then we are going to try again.

K. Our project does appears to be set up. Let's try connect again.

There we go.

Connection test successfully. It's gonna say test Supabase Vector store.

Now we have also not set up any of our tables in here yet. Right? We need to do that little Claude generated SQL to get that set up.

So, again, I'm just gonna use tweet examples for this as the name, and then we're gonna go actually scrape some tweets, and then we're going to load them in.

Okay. So that's done. Now if we go to our table editor, we will see tweet examples. Perfect.

Now let's go to apefy dot com. Let's go to our console, and let's go to our Apify store.

We're just gonna look for the most popular tweet scraper.

Perfect. Okay. So we're gonna use Fazio, our good boy, Daniel Fazio, we're going to save and start that.

K. We're done.

Let's click export, and we're just gonna take all the fields as JSON download.

K.

So we got a single JSON there with all of the data.

K. So let's go back to our workflow. First of all, we're going to refresh the list. We're gonna choose tweet examples. Embedding batch size, two hundred.

Now we need to add our embeddings. So we're gonna use OpenAI and add my account here.

Yep. Let's create a credential. So I'm just gonna do that. Put that in a sec.

K. I got my credentials in. Text embedding three small is what we're gonna use.

And then we're gonna use the default data loader, and everything there is perfect. Don't need to add anything else.

Alright. So let's just save that. And now we're going to add our JSON, and it should upload it to our vector store.

So it's tweets.

Submit. Submitted. Right. So we've uploaded it to the Vector Store.

Okay. So we ran into a little hiccup there. What was the problem? We were trying to import all of the data from all those fields. Now that meant it was a very large file.

This means that I was hitting the maximum stack limit I could use in n eight n to process the files because it's a four point nine eight megabyte JSON file of about a thousand of Dan's tweets. So how did I fix that? I either could have gone back to Abify, and I could have downloaded just the field called full text as JSON, which contains the actual tweet texts, or in default data loader, I added a JSON pointer by clicking add options using JSON pointers and put in slash full text, which is where the actual content of Dan's tweets are stored. So you can see now we've got seven hundred and sixty six items added. If we go to our vector store over here, you can see here they all are.

## Part 2

There's all the text of Don's tweet. So, actually, I can delete these because we don't need these. These are just the names and dataset and blah blah blah.

So let's just remove these. Delete sixteen rows. Delete.

Okay. So we got a vector store, and it's filled with Don's tweets. Some of them will be replies, some of will be whatever. You know?

But, anyway, it's they're all in there. So now let's make an AI agent that uses these. So we're gonna do a new trigger, and we're just gonna do a chat input to make this simple. So on chat message.

Do we have these off of no. So we are just gonna do from when a chat message is received, and we're gonna send it to an AI agent.

I will be adding our own system message and our own user message.

But for now, let's get this set up with we're gonna use OpenWriter, and we're gonna use Claude because it's my favorite for writing. Claude's on a four point five.

Gonna add a tool. We're gonna add the SumoBase vector store. Now retrieve documents as tool for an AI agent. From the list, three examples.

And the limit, we're gonna say because there's a lot in there. It's gonna say it's a hundred. It's a lot. Right?

But we're gonna let it do it.

Don't need to add any queries. We're good. And this is a collection of tweets for you to draw inspiration from and affect your writing style.

K. And then we're gonna have to add our embeddings, the same ones we used above. And we can actually link the same ones above, but there's no real issue. Zebra, just make sure we got the same embeddings. We got text embeddings three small, and we got the same here.

Just tidy this up. There you go. Okay. Now we need to add our actual prompts. So let's say, you are a professional tweet writer.

You write tweets inspired by you you write tweets in the writing style displayed in the examples in your vector store.

You always call your vector store at least fifty times to oh, vector on.

Influence your writing.

You examine it for style, structure, language, and tone of voice.

You apply this to the prompts given to you by the user.

Write a tweet about or actually, leave that. I'm just gonna put it in there.

And then for now, let's just leave that like that for a second. Just click save here. We need to get our test information. So we're just gonna type tests here so that we can get stop it straight away. I just wanna get the chat input reference.

Here we go.

Okay.

I'm using one I always use.

WWE is the best marketing education you could ever receive.

It's free on TV. Study WWE to learn how to market effectively on it.

Just remember, we have to tell it actually to write sweets.

Oh, yeah. Yeah. Sure. Yeah. That's fine. Alright. Let's try that. Send.

So we should see it call its vector store here as it runs. So we can check what are the prompts that it sent through.

Okay. So we got an error. See what this said. Error searching for documents. Could not find the function public match documents, filter match count, gray embedding in the schema, cache search for function of match times parameters, filter match count, schema count.

Okay. No problem.

So what are we gonna do? We're gonna send this error to Claude. We are missing something within our and in our Superbase instance for the match documents.

So all we have to do is, according to Claude, open our vector store node, find the query name field, and change this to I think should be match tweet examples.

Okay. Let's try running it with the same input.

And let's see now if this works correctly. So the issue there was it was looking for match underscore documents. Our tweet record was not labeled documents. It was labeled matched it was able to tweet examples. So we're telling it now match underscore tweet underscore examples is where it should be looking for for the examples of tweets.

## Part 3

This appears to actually be working. There you go.

You can see the different tweets that it's pulling. You can see around a bunch of times, get a bunch of different tweets, and now it's going to hopefully output our better written tweet in the solid.

See what we got.

Is the best free marketing education you ever receive, and it's on TV every single week. Character development, storytelling, creating demand, building anticipation, emotional casual audience, influencer virus.

So if you actually learn how to market.

Good, buddies.

We also got this where it's based by extensive analysis.

Never output anything except for the tweet content.

Do not say anything about your analysis or reference yourself in any way, just output the tweet body text.

And we'll run it again to see what that output is like. You can see we're pulling all the information from Subbase all down here.

So we got a ton of examples.

So we're pulling all this differently. Right through.

Should probably get about fifty, I'd say, out of this.

Fifty one.

We've limited a hundred. We've told it it can get, like, up to, like, fifty or so examples.

So now it'll write the tweet. What was their actual output?

What is the best priority you've seen is free on TV so they're interacting effectively.

Yeah. That's not particularly great. So let's give it some more detailed instruction.

Your tweets should be compelling and sound exactly like Daniel Fazio from your Vector store.

They should be detailed and maintain the original idea of the user's input but influenced by the examples in your vector store. Each tweet should be designed to go viral.

Let's try that.

Again, I'm showing you a live look at, like, how I actually build agents on the kind of the the feedback I give it. I also could take this and plug it into Claude and get it to write a better prompt, which we might try now in a moment depending on the output from this one. I use Claude for all my user agent prompts or Poppy AI using Claude as well, but you can use ChatGPT or whatever you have access to. It should still do a pretty solid job.

Probably the best product education you could ever receive. It's free on TV. You guys need to stop getting signed up by the retargue gurus on YouTube. It'll be as mastered every single marketing fundamental that actually works.

Character development, personal branding, storyline arcs, VSLs and funnels, audience engagement, more traffic conversion, face dynamics, mechanism positioning, consistent content frequency, every single thing they do is mass content selling, how to build this patient, to pivot. That's how to be urged to make people obsessed with Watching Wobbles next.

You're out here paying ten thousand dollars for marketing costs, the best education that you're paying on cable TV for free. So you do. Yep. Great. Perfect. Now I can also keep it over two hundred characters, whatever I wanna do with that, but that's actually a pretty solid tweet.

So that is how you build a tweet writer that sounds like Daniel Fazio. But as you saw here, this is a very simple setup. All we had to do was our form submission. We're taking in JSONs, and then we are sending them directly to our super base vector store.

We got our default data loader, and I had it taken from the JSON the full text. Now you also again, as I said before, we could do a PDF where we use the extract from file node here to extract data from PDF and then send that through. Or we can do the embeddings OpenAI or sorry. Embeddings OpenAI then is what manages the the something out of the store.

So then when we had that done, we created our AI agent from a chat message, and we gave it a write a tweet about this from JSON chat input, and then we gave it some detailed instructions about being a professional tweet writer. And then we connected the super based vector store, and the issue we ran into was our query name. Our we were trying to match to documents, which was not the name of our table. It was match tweet examples because that's the name of our table in Supabase. And then we gave and told him what this was. It's a collection of tweets to draw inspiration from the vector writing style.

## Part 4

And we attach again the text embeddings three small down here using Claude for the agent, and that is how we made our frag agent. Now the other thing we did was we set this up in Zubabase by using our SQL editor. Again, this is gonna be linked down below. The example that we of the SQL code to run, You just paste that in.

You create a new project. You connect this to to NADN. You paste this in, and you click run. And that is how you set up your vector store inside of your Suba base account.

So this could not get any easier. This is a very, very simple way to set these things up. Again, this call should be used as a query data. I'm using it for obviously affecting writing style, but you could just load a bunch of company data in there, and then you can tell it that, you know, its job is to retrieve company data using its vector store and ask it questions about company data, etcetera.

That's a basic Rag Agent. It's one of the best ways to actually make your AI sound human when they're writing, and it's great for storing information and making your own chatbots that actually have access to memory and company information.

So I will see you guys in the next one. This workflow along with the SQL prompt for Suba base is gonna be down below, so check that out. Peace, everyone. Bye.
