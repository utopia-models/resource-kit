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
  source: "https://fast.wistia.com/embed/medias/cmvttfr0cc.json#media.captions[0].text"
  language: eng
  duration_seconds: 1254
  timestamps: false
source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158843062/posts/2192469328"
synthesis: "[[README|Synthesis]]"
tags: [ai-assisted-agency, client-ascension, transcript, host-captions, model-ai-automation]
---

# 318 - 20 - Product Design Underlying Principles — Transcript

> Fetched from the host's own captions — **not** machine-transcribed.
> Source: `https://fast.wistia.com/embed/medias/cmvttfr0cc.json#media.captions[0].text` (raw payload kept in `_sources/318 - 20 - Product Design Underlying Principles/`).
> The source carried no timings, so this file has **no timestamps**. None have been inferred.
> For the curated synthesis of this lesson, see [[README]].

---

## Part 1

Okay so we've spoken about how to

scope you've seen me scope in real

time you see me show you

what the scopes for a chatbot and

for a custom automation look like

i'm going to now go over

the principles and i promise you

this can get very very heady but

if you understand this and

you understand the simple fact

that principles come first and

then the methods come next and

then the little tactics and little

itty bitty things that i would

have told you throughout this

entire process come last then

you'll realize that the tactics

that you've heard will be rapidly

aging

facts but the principles that

these tactics sit on top of will

always stay the same and you'll

always

be able to teach yourself these

things irrespective of what

happens what the updates are

across the

board and how different tools

change so i'm just going to go

into what some of those are and

i'm

also going to do this in a way

that makes it as not palatable

that's the wrong word but

less least in the least confusing

way as humanly possible so now

that you know the process let's

talk about the principles that

separate good scopes from great

scopes these are the deep concepts

that

will make everything you build

more reliable more elegant and

more valuable so principle number

one

is product first mindset versus

feature first mindset this is

really the foundation and this is

what you

need to be thinking about every

single time that you do a client

build product first means building

with

the end user in mind it means

capturing all of the detail and

making it simple enough to work

all of

the time everything you make

should be self-evident obvious and

self-explanatory whereas feature

first

means building what you see as you

see it thinking about cool nodes

and automation instead of how it

works and how often it works so

i'll kind of juggle i'll kind of

use these this is a metaphor to

help you understand what the

difference is product first

prioritizes perceived value

feature first

prioritizes technical ability

product first is simple feature

first is unnecessarily complex

product first is reliable feature

first breaks 30 percent of the

time product first developers can

explain what they've built feature

first developers deliver

automations where they don't know

why

certain nodes exist product first

systems require zero thoughts as

far as usage from the user

feature first systems require the

user to remember things and

interpret instructions in the

ways that don't make any sense

product first ai agents have small

structured prompts that work 99

of the time feature first ai

agents have massive prompts that

only work under strict conditions

product first automation never

breaks and when it does you get a

tailored alert

feature first automation breaks

often and you don't realize until

you check manually

so for example a feature first

developer will build a lead

assignment automation with 20

nodes

because they want to show off

their technical skill it uses

complex rejects multiple api calls

and custom

functions and it breaks when the

data format changes just ever so

slightly a product first developer

builds the same automation with

six nodes it's simple uses

built-in functions and has error

handles that alert the team if

something goes wrong it works 99

of the time so the real mindset

shift

here is you're not building

automations you're engineering

products that solve real problems

your technical ability means

nothing if the end result doesn't

work reliably reliably and

intuitively

for the user if the thing doesn't

work you didn't make anything

worth its salt worth its weight

insult

principle number two begin with

elimination product first people

will always begin with elimination

they question stupid requirements

challenge the existence of

unnecessary steps and simplify

systems

that look too bulky feature first

people begin by thinking of the

hardest thing that they can build

in comparison to the product first

people so the rule here is if you

look at a scope and you feel like

changing things the changes you

make that are subtractive are

## Part 2

always more powerful than the

ones that are additive you always

want to turn a 10 node automation

into six as opposed to a 10 node

automation into 20 because in

reality the most beautiful things

in the world are those for which

all

excess weight has been eliminated

so for example if a client says we

need an automation that sends a

slack message an email and a text

message every time a lead books a

call a feature first developer

just

going to build all three and

they're probably going to do it in

18 steps when they know that they

can do this in four or five

a product first developer first

will say do you actually need all

three who's checking slack email

and text can we just do slack with

a mention to the right person and

the client will say yeah you know

what slack's fine we don't really

check the other two and now you

just eliminated 66 in the build

there's small things like that

that if you're not actually aware

that you can ask those questions

you will always just be doing more

than you need to and just eroding

your effective hourly rate

principle three gap building state

one to state two so we've spoken

about gap selling especially

when it comes to the sales process

where we try to understand

someone's problems and then we

also

try to understand someone's goals

and what they want and what they

want to feel like when they get

across the bridge so for example

someone may be dealing with really

bad lead nurture which means that

their business has just stagnated

and they've been at the same

revenue for ages they're getting

infuriated

you know their living has been the

way that they live has been

inflated more than

just the amount of money that it

requires for them to live which is

not as much as they would like to

be earning so there's just a

little bit of annoyance or

grievance there whereas state two

is where they

are going to be once their

problems and their goals have been

solved and their goals have been

achieved

gap building takes on the same

premise state one is where the

client is right now state two is

where the client

wants to be and your job is to

build the bridge between state one

and state two and if we talk

from a metaphorical perspective

about a bridge what makes a great

bridge sturdiness redundancy

guardrails comforting feelings

made to a high standard goes in

one line from where they are to

where

where they want to be so in a

automation perspective

a great bridge a great build

doesn't break there are backup

plans when things fail it limits

user

options to prevent mistakes it's

easy to use and intuitive it's

clean documented and tested and

there

are no detours so physically

speaking this is what a good

bridge must have it's also the

perfect metaphor

for the builds that you're going

to make principle number four

emergence this comes from physics

and

explains why good scoping creates

value that you didn't even plan

for so emergence is basically

what happens when multiple small

interactions create unprecedented

larger reactions so for example

a brick wall is strong not just

because it's made with bricks and

cement but because people are

afraid

of what would happen to their

hands if they tried to break it

down so words like afraid and

brute force and tried

are secondary and tertiary

consequences of very small

interactions happening between

little bits of

brick and little slabs of cement

those small interactions occurring

are unpredictable when you're just

stacking

stuff on top of itself but in a

context it carries extra meaning

which gives it extra presence the

extra

presence is what i mean when i say

emergence so when we're talking

about building systems out when

you make

automations with all the right

parts you create effects that you

don't even realize a sales

automation

doesn't just add leads to a crm it

makes the closer feel more

confident because they have all

the info in

## Part 3

front of them that they need that

confidence leads to better close

rates that leads to more revenue

that leads

to the founder being less stressed

and leads to better strategic

decisions downstream effects

that you've just seen are

emergence but the flip side of

that is also if you make

automations with the wrong

parts or if automations keep

breaking you create negative

emergent effects and those things

will be like

the sales team not trusting the

information in front of them not

using the crm going back to

spreadsheets

getting frustrated and drops in

morale this will happen if you

make something that continues to

break

if you hear should we just get rid

of this then you failed you've

just failed like that's literally

the definition of failure when it

comes to building these systems

out if you hear i don't know if

this

is even a good idea for us maybe

we should try something different

then it means whatever you've

tried to

build does not work as effectively

as it should and you therefore are

going to be in a problem position

for the rest of your time whilst

working with this client because

you've now tried to make something

that thing that you tried to make

didn't work wasn't up to standard

and now the client is thinking

i can't really use this so you

need so this is this is standard

of performance and this is also

standard

of of production if your standard

of production is really high you

will take account of all the

things that we mentioned when we

talked about a bridge we talked

about sturdiness we talked about

redundancy we talked about

guardrails if you don't have those

things you're going to create

negative

emergent effects which are going

to mean that you do not get your

testimonials in your case studies

and you do not turn your intro

offers into main offers so the

takeaway here really is that

scoping

is 95 of the work that you do when

it comes to building and

automation because the better you

are at

mapping out components the better

your solutions will be because

they'll invoke better results

principle number five so we've

already spoken about the black box

but i'm going to go into

a little bit more detail by it as

well so all ideas are simply new

combinations of old elements that

comes from a book that i've had on

my desk for absolutely ages called

a technique for producing ideas

by james webb young it's about how

an advertiser who just makes hit

after hit after hit when it comes

to

building new ad campaigns someone

asked him how the hell do you come

up with these ideas and he sits

down

and he systematically answers

those ideas and the first

principle that he mentions is that

all ideas

are simply new combinations of old

elements nothing you build is

truly new just as uh not newton

what's his name sherlock holmes

would say there's nothing new

under the sun it's just combining

existing

tools apis and logic in a new way

so there's a five-step process and

this is the process that

you kind of want to follow or you

want to have in the back of your

mind whilst you're thinking about

ways to solve problems for clients

collect information step one you

can't have an idea if

you don't have information to work

with you want to collect specific

information like api docs

tutorials google new software go

down rabbit holes you want to

collect general information

about business marketing

operations psychology anything

that's disconnected from the field

but

still in still in relation to the

field these are all exact again

this is extra stuff this is to

make

sure that you are as best as you

can be when it comes to delivering

the thing you need to deliver

but as long as you understand

especially with business and with

marketing operations and you also

understand the general information

about the niche or the industry

that your clients are working in

for example if you brought on a a

fitness coach and the fitness

## Part 4

coach is talking about bmi and

calorie deficits and things whilst

they're explaining some of the

stuff that they want to build

you need to be able to understand

that calories are usually going to

be like a number or something

along

those lines that we can map let's

say you're building like a

dashboard or whatever it may be

and you

want to see from person to person

how much weight they're losing

weight is obviously a number the

amount of calories that they're on

is also a number and you can also

check height weight and

all these other things you know

these are all metrics that you can

pair together you can average

them out and once you average them

out you can give yourself stuff to

look at on a table or on a

dashboard or on a board and you

can come up with different ideas

just based on your understanding

of

what those elements of fitness are

so you want to collect specific

information you want to collect

general

information this is going to make

you better at business in general

anyways and then you want to

combine elements you want to force

your brain to make relationships

so for us it's usually just

creating maps i.e these flowcharts

these scopes you have a goal you

have a set of data you need to use

automation's functions and ai to

cross the bridge you basically

want to do this over and over and

over

again or like really work this

work through this in your brain so

that you have a number of ideas

that

you can try and then you let

yourself just go away and have

your brain and your subconscious

do

the work for you you remove

yourself from the stimuli you go

for a walk you take a shower write

the

problem down before bed and then

look at it first thing in the

morning and you'll get at a eureka

moment the idea will hit you

whilst you're cooking whilst

you're walking whilst you're

showering

don't ignore it stop what you're

doing write it down or start

building and then you want to test

the

idea put it on paper build the

scope run proof of concepts run it

by someone else this is how you

build

things that if you were having

problems with you know how to

solve for so that's principle five

principle six second order

thinking this is just a thought

process that is synonymous with

chess like

thinking it's accounting for

likely activity and for likely

consequences you need to account

for how

people are going to use your

products you need to account for

what happens when things break you

need

to account for guard railing and

you need to account for plan b's

so for example if a social media

post

scheduling automation fails you

don't want to wait until the day

it's supposed to post to alert the

team you want to alert the team 24

hours before so that they have

time to post manually this is

actually

this is a real life thing this is

actually this is actually an

automation that we with one of my

clients

we were debating if we were going

to build in the first place

because they use metrical and

frame and

air table in order to manage their

entire social media management

platforms and whilst we were

building

some of the things that we built

for them they have a couple of

clients that they post stuff for

as well

and posting was starting to get

annoying because it was always a

manual process of downloading

files

from google drive or from frame

once those files have been

downloaded you then have to upload

them

into this app and then you would

have to for each one of them click

this this this this and this

can we build out an automation

that would just do schedules the

answer is yes because metrical has

an api which allows you to

schedule posts but the risk

rewards is very very uh wasn't

worth it because

when a post doesn't go out even

though that post is meant to be on

## Part 5

a client calendar which it had

been at

the time or is a post that was

mentioned there were there were

mentions of this is going to go

out

today and we think this one's

going to be great and then you

send it the wrong time or you send

it and

it's wrong in general clients can

get really really irritated about

that and he said that he had a

couple situations where that

happened and he was like i'm just

not having that problem like i

don't

want to run into that problem so

risk reward wasn't worth it so

understanding all of that was

as an important aspect to that one

of the things that i did say was

okay so we can actually schedule

as opposed to post now through the

api so i just want to schedule

this now 24 hours before the day

that was meant to go out and we

can put an error message out

saying hey this didn't get

scheduled

do this manually that would have

been an option but we decided to

leave it because there's also like

days where things will change on

the last day you may not post this

one you'll post the one that was

meant to be posted two weeks later

so they just didn't want to manage

that as well as manage this

posting element as well so that

was a real life example and it's

also about second order effects

thinking ahead building in buffers

for critical automations and then

we have error handling so error

handling is something that is

really foundational for all

product first business systems

that you make

and to understand error handling

you need to know a little bit

about http status codes now

in essence you do but you only

really need to know these anything

400 is it's your fault anything

500

is it's the it's their fault it's

the app's fault anything 200 means

success so 200 equals you know all

good to go 201 means whatever item

or resource that you wanted to

make has been successfully created

404 means not found 429 means hey

stop spamming us wait five minutes

and then try again

and 400 or 401 errors are also

like hey like this just you're

unauthorized this just doesn't

work or

you just don't have access or

whatever it may be and then 500

usually means there's an error

with the

servers now you would want to add

an error handler every single time

that you are doing ai steps

because

people can run out credits

irrespective of if auto top up is

that is on custom api requests

hdpcb requests and

any search step where the thing

you're looking for may not exist

now the way to handle errors is

instead

of using some of the built-in

error handlers you can use

communication steps so i can show

in a second

an example of an automation i've

done that with where if if a

particular step goes wrong i will

just send

a slack message to the right

people which explains the error

that happened and what someone

needs to do

instead and what this does is it

basically creates a feedback

system where the same way that

sasses will

have where if you're using a

software and the software is just

not working the way it's intended

you can go in and see from every

step that broke this failed

because of this reason this failed

because

of this reason and then when you

go and speak to the people who are

on the other end of customer

service

you show them the actual

notifications and they will say ah

it's because of this it's because

of that

because of that principle eight

chunking sometimes an automation

can get really bulky so splitting

it

up into http requests is really

really powerful for a number of

reasons most of which being when

one

thing breaks the entire system can

stay alive from a glance you can

see what each automation does and

you

can turn a series of reusable

components and this is something

that i do a lot when it comes to

## Part 6

onboarding

steps as well which you saw from

one of the very first videos

automation one will send

information

to automation two automation two

will receive the data process it

and either finish it or just send

data back to automation one to

continue and automation one will

will basically carry out the rest

of

the work this is how apis actually

are working you feed it

information in a specified format

it does

some stuff and then it spits back

out of response and that's what

you saw when looking at the stripe

objects in the previous video as

well documentation make your ui

clear by explaining what each node

does

this is really important for when

you're working with the team with

teams as well use make node

notes or any and sticky notes to

describe some of the steps in the

automations that you're doing

this is also really really

important for when you want to

download the blueprints so that

you can use them

again and you want to use naming

conventions that make it easy for

non-technical people to understand

what's happening because when you

come back to an automation two

months after you've built it you

would have forgotten what it does

just straight up you've forgotten

everything that's inside of it

you've forgotten what each step

does so if you're looking at the

thing from afar you can't

logically

ascertain exactly what the every

step of the 15 steps do but if you

have a naming convention

for every single one of those

steps you can clear naming means

you can make changes and fix

fixes very very quickly so scoping

uh the this is kind of like the

final final thing here

and it's basically mindsets that

will kill you the first one and

this kind of just goes for

everything that you will ever do

in business just just plain and

plain and simple low agency

believing that things are not

possible getting bogged down by

stress letting unhelpful thoughts

plague your mind the biggest thing

that is going to be the difference

between if this works or not

is literally your own thoughts and

the own mental prisons that you

would have carved out for

yourself so if you can if you let

these mindsets reign free you

train yourself to run when things

get

tough or to not get started

because things are going to be

tough there's always a move sit

with the pain

work through it this goes for if

you're having problems with any of

the automations this works

for if you're having problems with

a particular client this works for

if you're struggling to find leads

this works for when scoping can

sometimes fail you as well maybe

you just do not know what the hell

you need to do sit with it you'll

find an answer there's always a

move and mindset number two which

is when you're lacking intrinsic

motivation this happens when you

don't care enough and not caring

enough is when this whole system

fails this is kind of an identity

thing you need to identify as a

problem solver as someone who

loves dealing with logic as a

logical wizard someone who's

curious and

enjoys solving hard problems and

you're kind of here because you're

that person already if you don't

care you don't bring enough energy

to overcome problems you forget

what you learn and your ability

to bridge the gap and actually

complete things along the lines of

scoping or any other element of

this entire process falls apart so

this was this video was less about

in general this the entire scoping

process and more general

information and general principles

that almost all completely apply

to scoping

but also apply to the rest of

everything that we've spoken about

so far so this hopefully is a

bunch of information that i know

that you're going to be able to

use and be able to cherish and

have

a greater understanding of what

you're building and what you're

getting yourself into

now all you need to do now is just

get leads get sales and just make

money
