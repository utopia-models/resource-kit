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
  source: "https://fast.wistia.com/embed/medias/hr59tntapx.json#media.captions[0].text"
  language: eng
  duration_seconds: 835
  timestamps: false
source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843104/posts/2192469551"
synthesis: "[[README|Synthesis]]"
tags: [ai-assisted-agency, client-ascension, transcript, host-captions, ai-development-workflows]
---

# 458 - 10 - Data Processing & Google Sheet Setup — Transcript

> Fetched from the host's own captions — **not** machine-transcribed.
> Source: `https://fast.wistia.com/embed/medias/hr59tntapx.json#media.captions[0].text` (raw payload kept in `_sources/458 - 10 - Data Processing & Google Sheet Setup/`).
> The source carried no timings, so this file has **no timestamps**. None have been inferred.
> For the curated synthesis of this lesson, see [[README]].

---

## Part 1

What's up, guys? So in this one, we're gonna be going over the Google Sheets nodes and how we do automated data reporting inside n eight n. Google Sheets is gonna be a common node that you use because it's one of the easiest ways, obviously, to store data and connect your records of things or use as a library for your automation to pull information from. So let's take a look at this tutorial workflow I've created. As you see over here, we've got a basic description of what it is on the setup required. You obviously need to set up your Google Sheets credentials.

And then we go over Google Sheets read operations, append operations, update operations, and data aggregation and reporting. So let's take a look. This runs on a schedule. We've talked to the schedule node before.

Every day at eight AM, this automation will run. The first thing we have here is the workflow configuration set node. And in here, we've put some sheet IDs. And I've created some basic Google Sheets here with some test data.

I use Google Gemini to do it. And we've got a sales data, customer data, and product inventory data sheet. Now to get these IDs, it's pretty simple. Just from your URL here, it's the one after slash d and before slash edit.

You just copy and paste that in there. And the reason we do this is so that we don't have to keep updating every single Google Sheets node later on in the workflow with the correct ID. It's all just here ready to go.

So the next thing we have then is the report recipient. Who is the person gonna be receiving the report? I just put my burner email, but you put your own email there or whatever. And then report date, and we just got the the date formatted there.

So I'm gonna run this one by one. I'm gonna explain what's happening. So we get this output here at the at the end, and then we are going directly to read sales data. And this is a Google Sheets node.

So we've connected our our Google Sheets account. We're using the resource sheet within document. So, you know, in Google Sheets, you've got the whole thing is a document, but then you've got sheets down here. Right?

So we've got sheet one here, and that's the sheet that we're using.

So the operation we're doing, this is where you'll choose how you interact with Google Sheets. We are gonna be using get rows cause we want to retrieve information from these rows.

The document then is taken again from our workflow configuration node, and the sheet name is the sheet one because that's the default name. That's just what I named all them. So we are going to just execute this step, and you see here we've got seven items. Now that's because as you see here, I've got seven total, you know, fake sales data inputs in here. So we've got the row number, the client name, the automation, the sale date, all this stuff here. Right?

So that's the information we got out of that. Now the next thing go to is format dot sales data. And the way this works is that it's gonna take all the information from here, and it's gonna add in the data source, the which is sales, the amount, which we're getting from over here, and the date and the category. And we're just gonna click execute step, and you'll see we get seven items again, and we've got that information added in there.

So now we are going to take a look at reading the customer data. Same sort of setup. We are doing the ship within a document, get rows. ID this time is for the customer data, and we will get seven items as well with some fake info.

I'm gonna format that data, routing data source, customer count, counting the number of customers that are in the sheet currently, and the category is customers. And the way we actually counted the number of customers is this get sheet is gonna return all of the active lists of customers in here. So to do that, we use an expression called input all and length, and that's basically counting the number of inputs. We got seven items being input, so the answer is seven and that's seven customers.

## Part 2

Then we have one for product inventory. And, again, these are all set up like this. This always fake data for, you know, like, product information, blah blah blah.

And we're doing the same thing again. It's a get row by document by ID sheet one, and we've got ten items coming from this one.

We're gonna format this inventory data, dollars versus inventory. The quantity is fifteen, and the value in total is adding up all the the value of everything there, categories, inventory, and so we get this out then with ten items. Now as you see, as I run that, we ended up losing the data from here because I didn't pin this data. That's because it's all going to a merge node.

An emerge node essentially means that it will wait for all of these to run before finally combining all the information together. So you can see the mode we're using here is append. We're gonna output items of each input one after the other. There are other ones that combine merge matching items together, SQL query, choose branch, but we're just gonna use append.

Depending on the most common ones you're gonna use. We've got three inputs because we have three of those Google Sheets nodes. So we're gonna execute this. And if I go back here, you'll see it's actually gonna run through.

I'm just gonna run all of these and we get all the information in one. You can see there's seven items, one of two sorry, seventeen items and seven items, twenty four total. So if we were to run this directly to another node like the our code node here, which is gonna calculate our statistics, it would try and run that twenty four times because it thinks there's twenty four items. But we use an aggregate node, and this combines all the data into a single list.

So you see an aggregate, you can either combine things by individual fields or all the item data into a single list. And the output field is data because that's what's coming from the merge node. And it usually, in general, if you haven't specifically named the data, then the output is gonna be named data.

So if we execute that step then, you can see we now have one item output with all of our information in it, and we're gonna send this to a code node. Now as usual, I had I described what I needed to Claude, and I told towards some JavaScript any of the encode node that will do x. And in this case, I wanted it to take the input data. So I copied and pasted as a JSON, the input data from the aggregate node, and said this is the input data.

I want to format this as a a or calculate the summary statistics from all of this this data. And it then wrote the code for me, and I pasted it in here. So we execute the step. You'll see we get things like the report date, the total sales, the sales count, the average sale amount, the total customers, inventory value, the total inventory items, and the time it was generated at.

So it combines all together, and we end up then with the report date, the total sales, the sales count, the average sale amount, the total customers, the total inventory value, total inventory items, and the time it was generated at. And the final part we're gonna do, and again, also done with Claude, I told it I wanted to take this data and turn it into a nicely formatted HTML report to be sent as an email, And we end up with a very nice little email. You can see here what this does is it's like daily business reports, summary metrics. We got this information in here. And if we execute this step, we get something like this. And this is the daily business report that gets sent to your email.

Finally, we have a Gmail node. And the Gmail node is gonna be obviously using our Gmail account. The resources message we're sending it to, and then this comes from our workflow configuration node where we set the what's gonna person that we're sending it to, the daily business report, and then the date. And then the email type is HTML, and we're just taking this and dragging it across there. And when I send that, you're gonna see it sent, and then it'll look something like this in your email.

## Part 3

So super, super easy way to make daily business reports just using Google Sheets, a bit of code, and HTML. So the next thing we have is appending data to a an existing sheet. So if we take this information here, which is coming again from our workflow configuration node. Right?

This is just the information here. And we have a new data to input. We have a new client. We have an new automation and product service, new contract value, sale date, status, and a renewal potential is true.

Right? So if we execute this, then we end up with this output here, client name, sample product, all this stuff. And these here, the the titles are gonna here directly match what is in our Google Sheet here on the top rows. Those are the exact things that we have in there.

So now when I append a new sales record, we're gonna say this time it's a sheet within a document, but the operation is append or update row. And we have given it the document from the workflow configuration node. The sheet is sheet number one. They were mapping the columns automatically, and we're matching the column to client name.

So that is the first row that it will look for is client name. So now when I execute this, done, and you can see we've added John Doe, sample products, the date, the contract value. Now we didn't have the sales representative note in there. You can add that just in your set field, in your prepare append data.

We can put sales representative literally, but it's doing sales representative Sarah.

And we executed this time to see now we've got sales representative Sarah here.

And this time, if I go and I'm just gonna gonna delete this one.

Delete.

And if I run this again, you'll see this time we've added the sales representative field as well.

So that's how you add a new row. Now what if you want to update a row? So we're gonna update the inventory levels. So let's imagine this is an existing product that we already have.

Right? So we're gonna go to our product inventory here, and we're gonna choose let's see. What's one we'll see? Inventory, the quantity.

So we got let's go with this one. The Scada software. Actually, this is the bottom one. This one, the vision system camera.

Right? So we're going to copy this information over.

Product ID is this one. The quantity currently is ten. So let's say the quantity now is fifty. Last updated is gonna be now. The product name, we're gonna get from here.

The category, once you get from here as well.

The manufacturer will be here.

The quantity we already have that done. So we're gonna unit price.

That the value is that.

Actually, we can set these to a number, and we actually should make sure that our quantity yes. Quantity is number two. The location is here, warehouse b bin five, and the reorder level is two. So let's update that reorder level as well to five, just a number.

So when we execute this now, we get all that information out here. So we are updating an existing product in our Google Sheet.

So now we will do append or update row. So it's gonna update the row.

You can see here the all the different ones you have, get rows, update row. We can update an existing row in the sheet, so we can do that as well. We're gonna comment match on product ID. Append or update is the same, but if you wanna make sure that it is updating and not adding a new row, we can do this to be sure. And we click execute step.

And there we go. It's been updated. The quantity is now fifty.

The reorder level is now five. So we've updated that row and it matched it to the information that we put in.

So that's how updating a row in Google sheets works.

So that's overall a breakdown of how you can use Google sheets inside of N8N. As I said, there are many ways that you will use this. It can be used for keeping track of, say, generating content. You wanna create a Google Sheet that has, you know, all the content you create, the scripts or the links to the content or all saved in.

## Part 4

You can use it as a bank of information to pull data from. You can get different rows to send send to a an AI agent or something like that. And there's just tons of different ways it can be used. But this workflow gives you a full breakdown of basically how each of those functions work.

And then later on, it's one of things we do. You're gonna see us use it as a other as an element of other workflows that we can set up and how useful it can be. So I will see you guys in the next one.
