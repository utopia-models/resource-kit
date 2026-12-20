# agencyclients.com (John Danes), ingested 2026-12-20

Read live 2026-12-20 ~03:00 Cairo with headless Chromium (the site is a Vite/React SPA; text is the rendered DOM,
plus the copy strings shipped in the home bundle). Map entry: `agencyclients` in `map.yaml`.

## Pages reached (all public URLs the site exposes: sitemap, routes in the bundle, redirects)

| URL | What it is | Text | Screenshot |
|---|---|---|---|
| `/` (also `/vsl`, `/call`, `/schedule`) | 1:1 funnel: headline, VSL (Vidalytics), 8 video testimonials, apply form | pages/home.txt | screenshots/home.jpg |
| `/apply` (also `/book`) | same page, scrolled to the application | pages/apply.txt | screenshots/apply.jpg |
| application (my.roasform.com, Typeform-style) | multi-step form, step 1 "Full Name"; later steps open only on real input | - | screenshots/apply-form-step1.png |
| `/thank-you` (noindex) | 5-step pre-call page after booking | pages/thank-you.txt | screenshots/thank-you.jpg |
| `/watch` | "Build & Release" done-for-you VSL page + chat-style FAQ | pages/watch.txt | screenshots/watch.jpg |
| `/resources/agency-ads-profit-playbook` | free lead magnet (10-chapter playbook, email opt-in) | pages/resources-agency-ads-profit-playbook.txt | screenshots/playbook.jpg |
| `/privacy` | privacy policy | pages/privacy.txt | screenshots/privacy.jpg |
| home bundle copy | longer "why me" story + FAQ strings shipped with the home page | pages/home-bundle-copy.txt | - |

No pricing page, checkout or public price: price is given on the call only ("there is an upfront investment
involved with Build & Release ... Andres will walk you through exactly what that looks like on the call").
No VSL transcript is public (the video is a Vidalytics player); the /watch and /thank-you copy is the VSL's
written spine. `/pricing`, `/faq`, `/case-studies`, `/terms` return 404.

## What they sell and how

- **Offer (two framings of one done-for-you service):**
  - `/` "I'll Work With You 1:1 to Build a $100k/Month Agency" (for agency owners, new or existing).
  - `/watch` "Build & Release": "My Team & I Will Build You An AI Lead Gen Agency Where Clients Pay You $2-5k
    Per Month ... while doing NONE of the client work." For busy corporate professionals with "more money than
    time". The team builds brand, offer, lead gen, sales and fulfillment, places a pay-as-you-go contractor,
    gets it producing clients, then hands it off and coaches ("hire us, so later you can fire us").
- **Proof:** founder story (771 clients, $5M collected, $2M/yr in year one; ex Chief Product Officer of Iman
  Gadzhi's Educate.io, 30,000 students; runs AgencyLeads.com and RoofSpark.com on AI autopilot), 8 named video
  testimonials with before/after monthly revenue (Vishal $0->$50k ... Steve $50k->$200k).
- **Guarantee:** none stated publicly. Risk reversal is "no percentage of your business", "no equity up front",
  "whether we work together or not" on the call.
- **Price:** not public; high-ticket upfront fee, closed on a 45-minute call.
- **Funnel:** ad / content -> VSL page (`/` or `/watch`) -> one CTA "Apply Now" -> 2-minute ROASForm application
  (Hyros-tracked) -> calendar booking -> `/thank-you` pre-call page (5 steps: why now, confirm your call + "I
  Know Sender" calendar tip + text/WhatsApp/IG confirmation, 9-question FAQ due diligence, testimonials, bonus
  videos: $2M case study, podcast interview, a real $10k call recording) -> 45-min "Agency Scaling Session" on
  Google Meet with Andres Diaz (CRO, the closer) -> close. Lead magnet side door: free 10-chapter Agency Ads
  Profit Playbook for email.
- **Page sections (home):** hero headline with one highlighted phrase, sub, VSL, Apply Now; testimonials
  ("Partners · unscripted", video grid with growth badges); apply block (closer's face + name + role beside the
  inline form); footer. Dark theme, red accent, Poppins.
- **CTA words:** "Apply Now", "Schedule an Intro Call with Andres", "Confirm Your Call", "Come with your questions."
