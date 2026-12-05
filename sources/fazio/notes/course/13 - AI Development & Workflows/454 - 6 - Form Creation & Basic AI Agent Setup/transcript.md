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
  source: "https://fast.wistia.com/embed/medias/u9dcjlsb3f.json#media.captions[0].text"
  language: eng
  duration_seconds: 663
  timestamps: false
source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843104/posts/2192469535"
synthesis: "[[README|Synthesis]]"
tags: [ai-assisted-agency, client-ascension, transcript, host-captions, ai-development-workflows]
---

# 454 - 6 - Form Creation & Basic AI Agent Setup — Transcript

> Fetched from the host's own captions — **not** machine-transcribed.
> Source: `https://fast.wistia.com/embed/medias/u9dcjlsb3f.json#media.captions[0].text` (raw payload kept in `_sources/454 - 6 - Form Creation & Basic AI Agent Setup/`).
> The source carried no timings, so this file has **no timestamps**. None have been inferred.
> For the curated synthesis of this lesson, see [[README]].

---

## Part 1

What's up, Lucas here. In this one, we're gonna be going over some of the common nodes that we're gonna be using as part of most of our automations, especially ones you're gonna find in the course, any of the templates. So let's just switch over to my screen here, and we're going to see what we are working with. This is a very basic automation. You submit a form to register for a course. I'm using this course as an example. An AI agent generates an email, then it waits a little bit, and then it sends the email.

So let's start by talking about NAIDN forms and how these work. These are pretty simple. As I mentioned in one of the previous videos, they work just kinda like a Typeform or any other form submission.

You can give the form a title, a description. You can have authentication for it if you want, but I would usually generally suggest if you're gonna be using a public facing form to form to use Typeform or something instead. So these are more gonna be used for pulling in your own data, either for your own automations or for a test or something like that.

So we've got a number of form elements. We've got a field called full name. The element type is a text element, and we've got a placeholder here.

You can type in wherever you want the placeholder. You know, put your full name here.

And then we've got email address. The element type's an email. As you can see, we've got a number of different element types along here. So, obviously, it's the email form, so we're gonna set it as the as email.

And here, we've set it as required field. This just means it'll pull a little side of You won't be able to submit the form unless this is filled out. Company name, it's a text type, and it's not required. And the experience level is a drop down.

And when you do a drop down, you can add options for use mode. For different options people can select from the drop down menu. Some of the other types of elements are check boxes. You can do custom HTML.

You can do a date. You can do a drop down, and as I email. You can do file uploads.

You can have a hidden field. You can have a number, a password, radio buttons, which are kinda the same as checkboxes really, text. And then the difference between text and text area is the length of the number of characters that are allowed to be input in that box. So text is for short text, so just just like a name. Text area is for a longer description or something along those lines. To get rid of these, you click the little trash icon here, and it's set to respond when the form is submitted.

You can also set it to respond when the workflow is finished. So if you wanna exit the form and then you'll see a loading icon until the workflow finishes, then it responds to something. But we're just doing when the form is submitted because we always wanna get the information into our agent.

So what is an AI agent? An AI agent is there's there's many descriptions of an agent, and I think the term is actually thrown around quite loosely. But largely what it is is AI that is given specific instructions and usually has access to tools, and those tools can be used to perform different actions. For instance, you can give your AI access to a Gmail tool, to a Perplexity tool. If you have access to the Gmail tool, it can it can it can determine when it should be sending an email or reading an email or pulling an email.

If you use the Perplexity tool, it can determine when to do a search with Perplexity to get information from the web, things like that. So this agent is actually more so of a just basic workflow agent, but the reason that we're using this instead of just using a ChatGPT node or something is for ease of use around selecting the model that we want to use, so the actual AI model we want to use. And two, we can give it a user prompt and a system prompt. I'll go into what those mean in a moment.

## Part 2

We're gonna start off by just looking at the most important part really here. When you add an AI agent, it will look like this. You have AI agents, you'll see chat model, memory, and tool. The as you see, there's a little star icon here beside chat model.

That means it has to be connected.

So we use OpenRouter for all of our chat models, and there's a reason for that. We connect this up by just dragging and dropping, and I double click into in here. OpenRouter gives you access to hundreds of different AIs, and you only need one API key set up. So for instance, I could not use OpenWriter and I could use, Claude with the Anthropic chat models. I could use Google with Google Gemini chat models, and I could use, OpenAI. I use use any of these. Right?

But the thing is then I'm limited to using the models that those companies develop. If I use OpenRider, I've got access to tons of models that aren't even listed on there as an option.

There's Perplexity. There's Quinn. There is Grok. There is Microsoft ones. There's Gemini. There's every single one. DeepSeek there's a bunch of actually free great ones from DeepSeek on here.

There's a ton of different options there for for for me to use. So it just makes it easier to only have to use one API key on just use OpenRider for all of your agents, and then you can select which actual model you wanna use from within here. As you can see with this one, we're using GBT four point one mini. This is a very minor task we're running, so it doesn't need to be that complicated, and it will also save us on tokens and credits by using a smaller model.

So then in our AI agent, we have got two prompts. We've got our user message and the system message. The way I always describe this is when you go to ChatGPT, before you type anything into the chat box, ChatGPT already has a system message, and that system message tells it how it should respond and how it should act. This is something you can actually modify a little bit.

You can personalize ChatGPT. If you go to the settings icon, you can add some personalization. But the system message in general is created by OpenAI, and that is to do things like stop you typing in, how do I make a bomb? And it responds with, you know, instructions making a bomb.

It's it it sends it to a degree. It determines how it should respond in certain situations.

Overall, kind of the instructions for how it should operate. Then what you type in is your user message. So you type in, you know, I don't know, who is the actor that played, I don't know, Captain America in the Avengers. Right? And then all of a sudden it goes and it goes as Chris Evans. But it's doing those it get that information and it's sourcing that all that that information from its neural network, and it's also looking at its system message for how it should respond to you and how it should act. So when you say ask for information that, let's say, it would have to do a web search for, there will be something in the system message that would say, make sure that you use your web search tool if asked about information not available in your knowledge base, things like that.

So we are gonna write our own user message and system message. So I'm gonna start by showing you the user message.

This is a pretty simple one. It just says, you are a friendly course coordinator. The course is the AI assisted agency that helps people start and grow an AI powered agency where the majority of fulfillment is handled by AI. Generate a warm, professional welcome email that thanks them for registering, acknowledge their experience level, mentions what they can expect from the course, includes a clear subject line at the start, keep the email concise and engaging, and sign off as course cofounder Lucas Sinitt.

## Part 3

Now we need to get the information from our form to the AI. So how do we do that?

We say generate a personalized welcome email for name, and then we've referenced our input from the form over here. I'm gonna in moment, I'm gonna run this actual automation. I'm gonna submit the form. I'm gonna show you how this works.

And then we reference our email. They register with the experience level experience level. Their company is company name. That AI will then output our response.

And then we've got a little wait node here. Now wait nodes are very simple. They do exactly what they sound like. They wait before running to the next step, and you can set how long.

So we decided to wait for about three seconds before sending our email. Now you can adjust that to minutes, hours, days, you know, whatever.

Then finally, we have a Gmail load which we went over in one of the previous videos. In this one, we are sending an email from my email account to the input email on the form with the subject, and I'll explain what this is doing here. We're actually splitting out just a little subject section from our AI generated response.

And then we're gonna send the message, the body text from the AI agent. So let's click save on that, and let's run this. So what does this look like in action? When I click execute workflow, I'm gonna get a pop up of the form.

Here it is. So full name, Lucas Senate.

Email address, my burner email address, company name, client, Ascension. My experience level, I'm gonna say is beast mode.

We're gonna click submit. So now that has been submitted. So now our AI agent is gonna generate the email. It's gonna wait a few seconds, and then it's gonna send the email. So let's go in and see what happened here. So when we submitted the form, we got over here all the information here.

Then our AI agent generated this response. We're gonna do it in table mode to make it a bit easier to view. Subject, welcome to AI assisted agency, Lucas. Let's elevate client ascension.

Hi, Lucas. Thank you for joining the AI assisted agency course. With your beast mode experience, I'll look I'm expect excited to see how you harness AI to say client attention to new heights. Throughout the course, you'll get expert guides of building and scaling an AI powered agency, where most fulfillment is seamlessly handled by cutting edge AI tools.

Expect actionable insights, proven strategies, and hands on AI techniques that match your advanced skills. Looking forward to supporting your journey and watching Client Essential thrive in this AI driven era. Welcome aboard, warmly, Lucas, Chorus cofounder. So that's the email.

Then we waited three seconds, just simply just waited, then output the same response from the AI.

And then here we got our email. So what do these look like? So two dot mulcay at gmail dot com. You can see it down here.

Subject, welcome to AI assisted agency. And as you can see here, we look at our output. We have the subject at the beginning here. Subject, welcome to AI assisted agency leaders.

Let's elevate client ascension. And then have this little slash n, and that's a line break in markdown formatting. So we have told the the the the n a n here. The thing we're referencing is the JSON output, but we've added dot split, and we have in brackets then subject and the first item one dot split and then slash n and then zero trim.

So it's trimming it at the end, and it's just basically this time it like, so we're gonna start from we're gonna split from the subject and the first line there, and then we're gonna split it again where the first line break is and trim it. So therefore, it only gets welcome to this as you that's something client extension. And then our email is, hi, Lucas. Thank you for registering.

Blah blah blah. As we said, we read out there a second ago. It's the full email. And you can see those slash ends that we had here have been turned into line breaks.

## Part 4

So there's there's breaks in the in the in the line. So that is some very common tools that you're gonna use as part of the course. You will be using forms. You will be using AI agents, and you will be using wait nodes, and of course, things like Gmail, Send Tools, and other sort of app connections.

So that's a pretty straightforward breakdown of how those work, and I hope this was pretty thorough. You will have the link for this workflow in the description below, So make sure you download it and go through it yourself. And next, we're gonna move on to some more advanced things we're gonna do with any then on how to build some more sort of, you know, expert workflows. So see you guys in the next one.

Peace.
