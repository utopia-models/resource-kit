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
  source: "https://fast.wistia.com/embed/medias/4wzra3kfz2.json#media.captions[0].text"
  language: eng
  duration_seconds: 819
  timestamps: false
source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843104/posts/2192469512"
synthesis: "[[README|Synthesis]]"
tags: [ai-assisted-agency, client-ascension, transcript, host-captions, ai-development-workflows]
---

# 451 - 3 - Basic Data & Logic — Transcript

> Fetched from the host's own captions — **not** machine-transcribed.
> Source: `https://fast.wistia.com/embed/medias/4wzra3kfz2.json#media.captions[0].text` (raw payload kept in `_sources/451 - 3 - Basic Data & Logic/`).
> The source carried no timings, so this file has **no timestamps**. None have been inferred.
> For the curated synthesis of this lesson, see [[README]].

---

## Part 1

What's up, guys? Lucas here. In this video, I'm gonna be going through some of the basics of n eight n. As we've already seen in the other videos, we've gone through the general canvas setup, some of the triggers you're gonna be using.

And now I'm gonna be showing you how data works inside n eight n. This is the data structure and variables tutorial. And what I've actually done for this is I've created a number of n eight n tutorial workflows. So these are workflows that are actually just designed to show you how n eight n works.

These don't actually do a real automation. They are just gonna show you examples of how to use data. I'm gonna walk through each node and explain how it all works. So let's get into it.

So this is what the workflow looks like. As you can see, we've got a start tutorial here. You can kind of ignore that. We're just using an on execute workflow trigger because this is really a matter of what trigger we use right now.

We're gonna go through these one by one. Each of these is a very specific node. This is explaining one specific thing. And as you can see, you've got some notes here explaining what how data works inside n eight n.

So let's work with create sample data. This is a pretty simple one. Obviously, this is gonna create data for us. So this is using a set node, and set nodes basically just consolidate data or set data.

So you can see here, we've set it to manual mapping mode, and we've can we've named a number of different kind of objects here. So we've got name, and the name is John Doe. And as you can see, this is a string. That means it's a text string.

Then we've got age, and this is a number. And the number we've selected is thirty. Then we've got email. This is also a string because it's written letters.

It's John Example dot com. And then is active is a Boolean, which is basically an if then, is it true? And the answer is yes. It is true.

So when we click execute step, you'll see over here the output. Now you've got three different output view types. You've got schema, which is probably the most common one you're going to use.

You've got table, which is what it sounds like. Looks like a table like Excel, and JSON. This is the actual data that's being output. These two just help us visualize it a little easier.

So I would say for most cases, you're gonna stick with schema. If you're dealing with a large output with multiple categories to it, you might choose table to visualize it better. So as you can see, we've got name, age, email, and is active is set to true. So the other stuff here you don't really need to know right now include all the input fields.

It just means that if there is another node connected to this set node, it will also include the data from that node in the output. Right now, we don't have any other data connected.

So let's go on to demonstrating data types.

So as you can see here, we've got a number of other types of information put in here. And I'm gonna explain what each each of these are. This is a string number, so that's a number that's written as a string. That just means that this is written as if it was text, not as if it was an actual data number.

This is an actual number. As you can see, this thing is here is just a number, and so this would be seen as an actual number.

Then we've got a string Boolean. This is a string that also says true. Now we can still use that in an if then statement to determine if something is true or false, but this is just in general, you wanna do a Boolean like this one, an actual Boolean where it's set to true because this is a dropdown as you can see. Here we typed it, and we can type anything in there.

## Part 2

And here it's a dropdown because it's a Boolean, true or false. Then we've got a calculation. This is a number. So as you can see, I'm gonna delete this for one sec.

The green text here shows us what the result is. So we are referencing here the age from the first sample data number. Now to get that little string there, if I delete that, all you have to do is click whatever you wanna reference. So age, drag it over, and paste it in.

And now we've got JSON dot age is equal to thirty. But because this is a number, we can actually do a calculation inside of here. So say you always wanted to add a certain number to a an output of number, you can just do space plus one, and now it's thirty one. Two, and it's thirty two.

Three, you know, on and on. Thirty three is sixty three. So on and on like that. Leave it at plus one for now.

So another thing is the ignore type conversion errors. So that basically means that if a number is put in as a string, you can tell any of them to ignore that, and it will still continue to treat it as a number. So we're gonna execute that step, and then we've got our output here.

Next one is referencing previous nodes. And I kinda showed you there what that looks like. So again, I'm just gonna go over this. From the previous node, if we wanna reference the name, we would click the name here and drag it over.

Now you'll notice that this little placeholder is always the same. It's a dollar sign and it's JSON dot and then whatever the name is here. So or or name of the the object is along here. So if I change this, if I just delete the word name, now it's JSON dot, you see it's invalid syntax. But if I type JSON dot email, then we're gonna see john at example dot com here.

So I'm gonna leave that at JSON dot name.

And then the email from the previous, same thing, and age from previous. And this one is a number again, so we've dry we've dragged it over here. Show you again. JSON dot age, dragged over age, put in there, we've set it as a number.

We're gonna execute that step.

Now we're going to reference a specific node. Usually, you are referencing the previous node in the flow, but there may be times when you wanna reference a node from earlier in the flow. And to do that, we can actually just name the node we want to reference reference. So you'll see here on the expression, the result is the name, John Doe, but we're not getting this from the previous node.

We're getting this from create sample data over here. So how do we do that? We delete that. And if we just drag over instead of from the previous node, just close that, drag over the name from here, you'll see it says create sample data in brackets and then dot item dot JSON dot name.

Now dot name is the item. So if we change that to dot age, we'll get the age from the first node. So it's very simply most of NNN is actually just drag and drop. It's drag and dropping referencing things from previous nodes or the node pre right before it.

But this works across the the the board. Again, we wanna get the number. Let's delete that. And again, we're gonna use our create sample data, and we wanna get the age.

There we go. It's in there now.

And then calculation result, if we can get that from where we did our calculation result here, if we delete this and we drag this over, that's the result of our calculation from the second node.

Hope this is all making sense so far. Essentially, what I'm just trying to demonstrate here is that you can pull information from any node before the node you're currently executing. It doesn't have to be just the node directly previous. It can be from any node further behind in the workflow. So let's execute this now. And now we've got all these outputs over here.

## Part 3

So now we're gonna talk about arrays, and we're gonna create some arrays that we're gonna map. So what these arrays simply are, an array is just a list of items. That's all you need to know. So here you can see we've made a new field.

We've called it products. We've set it to an array, and we've added laptop, mouse, keyboard, and monitor. And you can see each of these are within quotes, and there's a comma to separate them. So that way they know that each everything in a quote is an item, and these are separate items separated by the comma.

Same for prices. We just because these are numbers, we haven't got them in quotes, that you only put things in quotes if it is a text string. And then because this is a Boolean, true, false, true, we also don't have this in quotes. So we execute this.

And as you can see here, these haven't just outputted as single items like everything else. We've got little dropdowns here, and you can see products zero is laptop, products one is mouse, products two is keyboard, and products three is monitor. So that's how we're gonna reference those previously. In the next node, if we wanted to reference, for instance, keyboard, we wouldn't just say dot JSON dot ib dot products.

We say dot JSON dot ib dot products square brackets two because the number two denotes the keyboard.

Now this is a code node, and I'm gonna be straight up. We made this with Cloud Code.

This particular code node copier, this is JavaScript. And I'm gonna be showing you guys how to do that later on because in most cases, you do not need to learn JavaScript to do this stuff. You just have to have an AI that can write the JavaScript for you. You explain what you want it to do, explain that it's in n eight n, and then ex ex give it the usually the previous output from the node before so it knows what to to reference, and it will make the the code for you.

But you can see here, this accesses arrays from the previous node. So it looks for the pre those arrays over here, products, prices, and in stock. And then it loops through and creates a structured output from these. And if I execute this now, you'll see what this does.

We get out here four items. This is something as well to look for here. There might be multiple items in one output. There's four items here. If we wanna see all four of those items, we can go to our table view, and you can see here we've got product name, price available, first item, last item, array index for each of these.

Laptop, mouse, keyboard, monitor, pricing, all down here. That's why those are the the four items. One, two, three, four. But if we're just in the scheme of view, we'll only see one item at a time. So that's just something to be aware of.

So now going forward, we're gonna look at nested objects.

So this is an object. And as you can see here, this is written as similar to how we did the arrays. We've got name and then the name. We've got a comma separating it, ID, and then we've got contact, we've got email, and we've got phone.

And when I run this now, you'll see we're getting the information from the array items, and we're also getting the the objects from this section here. So it's adding these, adding this information, customer and order, which are here and here, to the table that had all the information we got from the process array items code node. So that's combining two sets of data. It's combining the output of the code node with the output here of this set node.

Remember how I talked about including other input fields? That's why it's doing that. It's including the other input fields that we have. The input fields we have were those four items there. So it's taking those four items and then it is adding these objects to those items.

## Part 4

And then we have an if statement. This is gonna be one of the most important tools they're gonna use in NA to N because we regularly wanna use this logic to determine if we continue with the workflow or if that workflow stops. So this is just very simply saying if certain parameters are met, then continue. If they're not, then don't continue or do something else. So we've decided that we're gonna determine this based on is the order total greater than one thousand.

And if we look over here at order, we will find total is one thousand and forty nine. So that is greater than a thousand. So when I execute this, you see we get true branch, and all the items then are true. Then on the false branch, we're empty.

And what that looks like on the canvas is see here, we've moved stuff from the true output up here. And if it was false, it would go down here. So this is how you determine things like, you know, if someone say this was for a booking workflow and someone has to input their revenue range. You could say if revenue range is less than, you know, ten thousand, then it maybe sends a different type of follow-up email.

If it's if it it's above that, it will continue with the original email you wanted to send. So that's why if statements are important. They determine a lot about how your workflow proceeds and what it does either either way. You also you just do that as an error output.

If output equals error, then send an error notification, things like that.

So finally, we have the correct type handling. So the status is a string of high value order. The discount is a number. It's the JSON order total multiplied by zero point one.

And then the final total is the JSON order total minus the discount at nine four four point one. So if we execute that, we'll see now we get all the information. Again, we're including other output fields, getting all the information before. Their product name, price, available, true, all the terms of the customer, status, high value order, discount, hundred and four point nine, final total, ninety forty four point one, and number type used correctly for math.

This is our type check to make sure we use the correct types here for discount and for final total. So that is essentially how data works inside n eight n.

The big important thing to remember here again is that you are just referencing previous nodes. You don't have to reference just the node directly connected, and you can do mathematical equations within those nodes if there's a number, and you can use if statements to determine where an output goes depending on whatever parameters you gave it to continue with. So and also code nodes, we'll be going over how to use Claude code to make those sort of code nodes. So that is the basics of NA Den data.

This is gonna be workflow is gonna be available. It's gonna be in the description below. A link to it. You can import this into your own NA Den, and you can test these out, and you can drag things around and see.

Again, as I said, NA Den is very much an actual drag and drop sort of setup. So when you wanna reference something previously, all you have to do is just click and drag and you can put it in one of these boxes. And it doesn't have to be a set node that you're using to drag stuff into. It can be any other type of node.

So in an AI agent, you can drag over, you know, write a personalized email to and then drag over the person's name objects and it'll write it to the name of whoever, you know, filled out the form or whatever the trigger was. So that's the basic idea behind it. And in the next video, we're going over some more detailed stuff about NA Den. So check that one out next and hope this is helpful.

## Part 5

Any issues, hit me up in the chat, and I will see you in the next one. Peace.
