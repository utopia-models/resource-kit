---
artifact_type: note
type: source
role: video_synthesis
status: active
version: 1.0
tenant: personal
created: 2026-09-10
updated: 2026-09-10
source:
  lesson_number: 188
  module: "Sales"
  position_in_module: 22
  title: "Buying a Domain & Business Email"
  duration: "10:42"
  duration_seconds: 642
  video_host: "wistia"
  media_id: "ehp8un5q86"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158348394/posts/2190458113"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[187 - flow of the discovery call]]"
  - "[[189 - How to Sign Up To GoHighLevel]]"
display_name: Buying a Domain & Business Email
summary: A screen-recorded walkthrough of buying a domain through Squarespace and standing up a branded `name@yourdomain.com` email through Google Workspace, with a plain-English detour into what DNS records actually do.
module_dir: 05 - Sales
prev: "[[187 - flow of the discovery call]]"
next: "[[189 - How to Sign Up To GoHighLevel]]"
concepts: ["[[GoHighLevel]]"]
tags: [ai-assisted-agency, client-ascension, domain-registration, business-email, dns, google-workspace]
---

# 188 - Buying a Domain & Business Email

## TL;DR

A screen-recorded walkthrough of buying a domain through Squarespace and standing up a branded `name@yourdomain.com` email through Google Workspace, with a plain-English detour into what DNS records actually do. Squarespace is used only as the registrar here — the instructor is explicit that the real website gets built elsewhere, later in this module.

## What This Lesson Teaches

After this lesson the viewer can register a domain without over-committing to a niche-specific name, connect it to a Google Workspace mailbox, and recognize what a TXT, MX, or CNAME record is doing when a later tool (GoHighLevel, ClickFunnels) asks them to add one manually.

## The Play

1. Buy a domain through Squarespace. Pick a broad, brand-agnostic name — not one tied to a specific niche or business model, since the instructor warns you may pivot later and be stuck with a mismatched name (his example of what not to do: naming it after ecom specifically, then moving off ecom).
2. During checkout, decline the website builder — you're only buying the domain, registered for one year.
3. Go to workspace.google.com and start a Business Starter plan (14-day free trial).
4. Fill in business name, country, personal name, and a backup email; choose "set up an existing domain" and enter the domain just purchased.
5. Set the primary mailbox username (`name@yourdomain.com`) and password; add a payment method to activate the trial.
6. Verify domain ownership either automatically (Squarespace can auto-add the required Google DNS records) or manually — add a TXT record for verification, then an MX record (priority 1, default host) pointing mail to Google.
7. Once confirmed, manage the account going forward at admin.google.com, signed in with the new business address.
8. To add a teammate's mailbox: admin.google.com → add user.
9. Day-to-day mail is checked at gmail.com using the new business login.
10. Build the actual site/VSL in GoHighLevel, not Squarespace — covered in a separate video in this section.

## Tools & Stack

- **Squarespace** — used here strictly as a domain registrar, not a site builder.
- **Google Workspace** (workspace.google.com / admin.google.com) — hosts the business email; Business Starter plan.
- **GoHighLevel** — the platform the instructor recommends for actually building the site, referenced as covered next.
- **ClickFunnels** — mentioned as an alternative site platform that also requires a manual CNAME record when publishing to a custom subdomain (e.g. `go.yourdomain.com`).

## Numbers & Benchmarks

- **$14/year** — domain registration price in the instructor's live example purchase on Squarespace.
- **14-day free trial** — Google Workspace Business Starter plan, before billing starts.
- **$8/month** — cost to add one additional teammate mailbox in Google Workspace.
- **MX record: priority 1, TTL 4 hours 30 minutes** — the example verification value shown during the manual DNS walkthrough.

## Pitfalls

- **Naming the domain after a specific niche or business model** — the instructor's own example is a name like "ecomscaler.com"; if you later pivot away from that niche, the domain no longer fits.
- **Trying to build the real website in Squarespace** — it's only meant for the domain purchase and the Google Workspace connection in this workflow; the actual site build happens in GoHighLevel.
- **Skipping a dedicated browser profile for the business** — the instructor recommends creating a separate Chrome profile for business logins, even though he doesn't do it himself in the demo.

## Related Lessons

- [[187 - flow of the discovery call]] — the lesson just before this one in sequence
- [[189 - How to Sign Up To GoHighLevel]] — the lesson just after this one in sequence

## Resources / Links

**Links**
- [Squarespace.com](https://Squarespace.com)
- [https://workspace.google.com/](https://workspace.google.com/)
- [https://admin.google.com](https://admin.google.com)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158348394/posts/2190458113._
