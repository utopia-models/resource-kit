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
  method: stt
  engine: mlx-whisper
  model: mlx-community/whisper-large-v3-mlx
  language: en
  duration_seconds: 1128
  timestamps: true
source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2160266579/posts/2198206536"
synthesis: "[[README|Synthesis]]"
tags: [ai-assisted-agency, client-ascension, transcript, machine-transcribed, client-acquisition]
---

# 100 - Leads List Building 101 Custom Scraping — Transcript

> Machine-transcribed by mlx-whisper `mlx-community/whisper-large-v3-mlx` from `_sources/100 - Leads List Building 101 Custom Scraping/audio.m4a`.
> Proper nouns and the course's coined terms are the likeliest errors; check the source before quoting.
> For the curated synthesis of this lesson, see [[README]].

---

## [0:00]

**[0:00]** Okay, so this video is about the second type of list and this is like using custom scraping tools. So the previous videos were about how to use the big databases, how to do the keywords. It spits out a big list and then you just verify it and you start your list. This requires a few more steps, which is a good thing in that most people are not going to want to do that. Most people are lazy. So there are a ton of different custom scraping tools out there.

**[0:37]** The biggest thing that you're going to want to scrape is Google Maps. So Google Maps has millions of listings and the primary kind of Google Maps scraper is Outscraper. And Outscraper is good because it's easy. It's easy to use. It's easy to understand. The UI is fairly easy and it spits out like a nice output, but it's also more expensive.

**[1:07]** So it's more convenient, but it's more expensive. So I'm going to go over Outscraper, just kind of go through it real quick. And then we're going to go through Appify, which is a library of custom scrapers. Pretty much any scraper that you can think of is on there. And then we're going to talk a little bit about Cloud Code and other sources, because a lot of times you don't even need a custom scraper. You already have one with Cloud Code as long as the website is public and it's not behind a paywall.

**[1:40]** And then down here, there's a little bonus that you can get 12 million business scrapes from Google Maps for free. I'm going to show you how to do that. So let's go to Outscraper. So Outscraper charges per... So go to Outscraper, you got to sign in, you have to put your credit card down. I usually go to Google Maps Scraper.

**[2:11]** In here, you simply search what the category is. You search what the brand is. I think the last one that I did was like hair for a client. I was doing like hair restoration clinic. Hang on. Hair restoration clinic. Yeah, I think I was doing that. And then you can just choose.

**[2:41]** So it'll show you, you know, for the different... There's a different type of output that you can get and the pricing is different. But a couple of things to consider. So Google Maps has kind of its own... Its own ways to describe things. And so you can look on here. Where was it? In here, there is... Somewhere there's a tutorial in here where you can see what the common keywords are for Google Maps.

**[3:16]** So it could be that you come up and you like you type in a keyword that like no one actually uses. So you want to make sure that you're using a keyword that people actually use. So I could have put hair like hair like hair surgeon or hair surgery clinic. And maybe that wasn't the right keyword. And so like you won't get any results. So I can't remember where it was, but on this website or I think it's on this website. They'll have information on what are like the most logical keywords that Google Maps uses.

**[3:53]** And so to start I would probably do. I would I would probably do like a location in a city. There's other tools where you can actually draw like your area that you want to do. Like you can do that in clay. For me, I would rather start with a small small list. See what comes up. If it's the right thing, then I would go the entire United States. But you should know that scraping Google Maps is going to give you.

**[4:23]** A fuck ton of noise. So how much is noise? I've had Google Maps scrapes where 50% of it was just wrong information. So you need to factor that in. So whatever your output is, just know that a decent percent of it will just be incorrectly categorized. So this is this is the most used one that I know of. And it's like it's the it's the most user friendly. It's pretty easy.

**[4:53]** It's pretty easy to use, but it's it's more expensive than the other ones. So the other ones is Appify. So Appify is amazing. Appify is just people just post different scrapers that they've come up with. And there's a ton of different ones in there. Like you can scrape like like Instagram handles. You can scrape like almost anything that you can think of. You can scrape on here.

## [5:24]

**[5:24]** You can scrape job boards. You can scrape like Google Maps. You can scrape. I mean, let's go through it. The generation you can scrape Craigslist. You can scrape, you know, you can scrape reviews. You can scrape pretty much anything. But the thing that you should you need to pay attention to is they need to have lots of reviews. And they need to have, you know, lots of people using it.

**[5:55]** Otherwise, you're kind of like you're rolling the dice on whether or not it works really well. So for me, there's a bunch of different Google Maps scrapers. The one that I use is just I would use the one with the most reviews. And that has that is, you know, using the has the most users. So. For me, I usually use either Google Maps scrapers or Google Maps scrapers. Or Google Maps extractor. And so for this.

**[6:25]** You can see 450, 457,000 people use this. And so generally, these scrapers will either charge you like a monthly fee or they'll charge you an amount per thousand scraped. So this is this is cheap. Three dollars per thousand scraped. I think if you go larger, maybe you get a little bit better price. And here it's very similar to you can see how I was searching LASIK.

**[6:55]** It's very similar to outscraper. So I would come up with search terms. And I would use the location again. I would probably start with a small location and see how how many come up to use. Appify. It's like twenty nine dollars a month as of the recording of this video. But that that amount applies. So if you're running a scraper. Like what you spend on that scraper is taken out of that twenty nine.

**[7:27]** And then like once you get to the twenty nine, then you have to like top up. But well worth the twenty nine bucks. And. Yeah, so. For this Google Maps scraper, you know, it's going to run it and then let's see. Let's look at the runs. So here's some runs that I've done recently. So I did this run. I can't remember what it was, but I got nine thousand seven hundred forty nine results.

**[8:00]** So theoretically, that should be nine hundred and nine thousand seven hundred businesses. In reality, I probably got like five thousand like businesses off that. And your output is going to be it's going to be messy. It's going to be it's going to show you like. Let me show you. What an output looks like for Google Maps. Great. One second. OK, so here's an output that is not nearly as messy as as it normally is. This is for commercial roofing companies.

**[8:30]** I don't remember when I did this, but it'll pull like it'll like this will be the name and it will have a total score and I'll have a reviews count like this matters if you're going to be scraping from Google Maps. So total score is just, you know, would be. It's the average stars. So generally, if you're doing local businesses or home services or, you know, the guys on Google Maps are the businesses that usually didn't make it or have not made it to the big databases, they're like lower key.

**[9:06]** They're kind of like off grid. You know, they don't have LinkedIn accounts. So for these guys, if you're going to do outreach, you're going to have to make sure that you're going to have a lot of people. You're going to have a lot of people. So if you're going to do outreach, I would highly recommend filtering by the number of reviews and also the total score. So like for the really rough, like blue collar stuff like commercial roofing and like HVAC and all that, like I would recommend them having at least a couple hundred reviews.

**[9:39]** If you reaching out to people with no reviews and a low score, it's going to be a bad time. It's not going to be a good time. It's not going to be fun. I've gotten some like pretty crazy responses from, you know, from HVAC guys, commercial roofers. So, yeah, just a caveat there. So and this is something that you can either build in clay or you can build it out when you're pulling lists and then you're uploading them to cloud code. You can say, hey, go through this and only give me, you know, ones with at least 100 reviews and a total score of 100.

**[10:13]** Yeah. Yeah. Yeah. Yeah. Yeah. Yeah. Yeah. Yeah. Yeah. Yeah. Yeah. Yeah. Yeah. Yeah. Yeah. Yeah. Okay. Great question there because today just dropped off both angles were shorter leads saying wow wait better predictions came next half seasonfinnal beep山 Jeremiah Bear Originally onions realised Lincoln Springs Jazz LAN linha Hank Jacobs Î

## [10:43]

**[10:43]** So for this, I'm trying to back into like who the actual decision maker is. But most of these will be just like info, support. You know, some of these actually have names, but a lot of them are just going to be info. And so when you're actually building up these lists and you're reaching out to people at just general, you know, emails, you just don't include a name. You just say like, hey, and then you just put the rest of your copy. You know, those these guys are used to that.

**[11:15]** And I've had plenty of lists where you you don't put a person's name and you can still get a good reply rate if you have a good offer and you can still book calls. Just accept that you're not going to have people's names or you can build it out where something like this. There's actually a guy's name and you can build it out where you just assume that that is the person's first name. And then. Yeah, you put that in, you know, you run that through a verifier because not all you would think that all general, you know, emails would be verified because it's these people putting their own emails.

**[11:52]** But they're not all up to date. You know, they could be there's a lot that could just no longer be active and that would end up getting, you know, you're going to have a lot of bounces. So definitely, definitely run them through a verifier. So this is this is kind of like. The basics around scraping Google Maps. This is kind of a high level. There's probably some some minutia in here that maybe I missed, but this is kind of high level.

**[12:25]** Now, what I talked about in the beginning was before you scrape any Google Maps, I would go to Eric Nowoslawski's GitHub. And he has scraped 12 million US. Bills. Businesses. And he's posted it on his GitHub for free. So you can take cloud code. You can download all these things and then you can filter it through cloud code is probably going to take up a shitload of tokens.

**[12:55]** But. But you can get all this stuff for free. This is it's it's broken down by zip code. So it's not as helpful as, you know, Appify or out scraper. But, you know, if you want the data. For free. Just go to GitHub. It's growth engine. Now, was Lowski cold outbound skills. I would highly recommend following him as well just because he posts really good stuff all the time. OK. So going back to this.

**[13:28]** So we went through out scraper. We went through Appify. Now let's go through cloud code and other sources. So if you're an e-comm, if you have any clients that are e-comm. Uh. Like store leads is is the database and there's probably other people in C.A. That have e-comm clients. And so you should try to split the subscription with them or maybe they have a list. So if you do any com goes to leads. Terms are just like scraping the web like with.

**[14:03]** With cloud code. The other day I was just randomly doing like. Energy brokers. I don't know why I was doing that, but doing energy brokers. Energy brokers in. Uh huh. New York. And one of the things I found was so you need to remember that. There's the info that comes in the big databases and then there's like the scraped info. But there's a lot of info that is not in the big databases.

**[14:35]** And so anything that's like. A government run. Program. Anything that's like an association where they have a list of like members. Anything where it's it's public like every municipality has to post like information about like pretty much everything. And that's information that can be scraped and it's not necessarily in Apollo or Liske or you know, I arc. So. Um. I was just going through is like looking at energy brokers and I was like, oh, maybe there's some sort of like.

**[15:09]** Associate. Out of that out there. And I just randomly found this. Energy brokers and consultants listing of energy brokers consultants just within NY. And there's like a lot. Right. So there's four hundred thirty one just in New York. And so and they give emails and they give some of them have. They have what they have phone numbers. Uh, most of them have emails.

**[15:40]** Uh, websites, et cetera. So you can literally just take cloud code. You put in this website and you say, uh, I want you to scrape all this data. And then this is just New York. So pick out the other big states like Texas and California. Any place that uses a lot of energy and you're going to have another list. So if you cobbled all that together, you could probably have a list of like two or three thousand contacts, which maybe. Are not in the big databases.

## [16:11]

**[16:11]** So maybe these guys don't get hit that often. And if they don't get hit that often, then your reply rate is going to go up significantly. And I say that because I did a Google scrape recently where I was, uh, I was scraping like security companies. And I guess these guys just don't get hit a lot because like the reply rate was like five point one percent and the. The. Positive reply rate was like sixty percent or something like that.

**[16:43]** Uh, now granted, a lot of these guys were not qualified. Some of them, like their LTV was just not high enough, but a lot of them were. Um, and this is just, this shows you that there's all these like different sectors and like different niches that are not in these big databases. And these guys don't get slammed with emails every single day. Um, and if you have a good offer, then. Yeah. You know, you can, you know, you can have a small list and get and book a ton of calls.

**[17:14]** So, um, I don't know if this, uh, example was helpful, but you literally, like what I would do is I would literally just pull up quad code and I would just start asking it questions. Uh, uh, can you scrape the net to see if there's any type of like association for energy brokers in California? Okay. So California specific. So California energy associates, California. Energy Alliance, um, all this other stuff. And I would just click on these and I would go through it and I, anything that comes up with there's actual people, uh, you just have to scrape it.

**[17:48]** And so that can be applied to almost any niche that you can think of that has some sort of like association. Also another thing that's, um, interesting is, um, scraping, uh, trade shows. So a lot of times trade shows will have listings of people that exhibited and some, some. Sometimes these guys are like, you know, they're, they're off, they're off grid. They're not, you know, uh, they're not on the big databases. So this is kind of just like a general overview of, uh, kind of custom scraping methods.

**[18:23]** I would highly recommend going into Appify and just like playing around, just see what's out there. Um, because you know, there's probably, uh, a scraper for what, what you're looking for. Um, and then I would just. Yeah. Try. To get creative. Um, sometimes the big databases don't have what you need and sometimes you have to get creative, especially when you're working with clients. Um, so yeah, I hope this was helpful.
