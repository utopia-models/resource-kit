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
  lesson_number: 190
  module: "Sales"
  position_in_module: 24
  title: "Installing the GoHighLevel Snapshot"
  duration: "7:11"
  duration_seconds: 431
  video_host: "wistia"
  media_id: "qnlrjbachr"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158348394/posts/2189330875"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[189 - How to Sign Up To GoHighLevel]]"
  - "[[191 - Pipeline Set Up & Management]]"
display_name: Installing the GoHighLevel Snapshot
summary: "A walkthrough of the first configuration pass on a new GoHighLevel subaccount: filling out the business profile, hooking up integrations, pointing a domain at it via DNS, and setting up custom values so branding assets update in one place instead of per-page."
module_dir: 05 - Sales
prev: "[[189 - How to Sign Up To GoHighLevel]]"
next: "[[191 - Pipeline Set Up & Management]]"
concepts: ["[[GoHighLevel]]"]
tags: [ai-assisted-agency, client-ascension, sales, gohighlevel, crm-setup, domain-connection, custom-values]
---

# 190 - Installing the GoHighLevel Snapshot

## TL;DR

A walkthrough of the first configuration pass on a new GoHighLevel subaccount: filling out the business profile, hooking up integrations, pointing a domain at it via DNS, and setting up custom values so branding assets update in one place instead of per-page. Skippable if you've already done a GHL onboarding before; otherwise worth watching for the DNS-record and custom-value mechanics.

## What This Lesson Teaches

After this lesson you can take a fresh GoHighLevel subaccount from empty to functional: complete the business profile (a prerequisite for later A2P text-messaging registration), connect the accounts and tools the business actually uses, attach a custom domain through manual DNS records, link that domain to a site or funnel, and build reusable custom values so a logo, booking link, or brand color only has to be set once per subaccount.

## The Play

1. Open the subaccount. The Launchpad screen that appears is just an optional guided tour — skip it.
2. Go to **Settings > Business Profile** and fill it out completely (roughly five minutes). Doing this now avoids friction later, since A2P registration (required to text other businesses) depends on it.
3. Go to **Settings > Integrations** and connect whatever the business already uses — Google Calendar, Facebook, Instagram, Stripe, Slack, and optionally Notion, ClickUp, or Airtable.
4. Buy a domain from an outside registrar (the instructor prefers Squarespace or Porkbun) or purchase one directly inside GoHighLevel.
5. Click **Connect Domain**, choose the domain-entry option, and enter the domain or subdomain.
6. Select **Add Record Manually** — the automatic setup option usually stalls and pushes you into manual entry anyway, so go straight there.
7. Copy the DNS record(s) GHL provides. A root/main domain needs an A record plus a CNAME; a subdomain only needs the CNAME.
8. Add those records at the domain registrar's DNS panel, matching the record type exactly.
9. Return to GHL and click **Verify Records**, then wait for confirmation.
10. Once verified, link a website or funnel to the domain, choose the homepage, and optionally set an error page.
11. Click **Proceed to Finish**. To change the link later, use **Manage** from the domains list.
12. To centralize branding: upload an asset (e.g., logo) in **Media Storage**, copy its link, then paste that link into the matching entry under **Custom Values**.
13. Drop the custom value's key into any website/funnel field that needs it (image field, color field, etc.) — GHL fills it in automatically from the stored value, so updating the one custom value updates every page using it.

## Tools & Stack

- **GoHighLevel** — the CRM/whitelabel platform whose subaccount and snapshot are being configured.
- **Squarespace / Porkbun** — the instructor's preferred outside domain registrars, used instead of buying the domain through GHL.
- **Google Calendar, Facebook, Instagram, Stripe, Slack** — example integrations connected during setup.
- **Notion, ClickUp, Airtable** — optional project-management/database tools GHL can also connect to.

## Numbers & Benchmarks

- **~5 minutes** — time to fully complete the Business Profile fields, per the instructor.
- **2 DNS records (A + CNAME)** — required when connecting a main/root domain.
- **1 DNS record (CNAME only)** — required when connecting a subdomain instead.
- **3 custom values** — pre-built by the instructor for students to start with: account logo, booking page link, and brand color.
- **7:11** — total runtime of this setup walkthrough.

## Pitfalls

- **Skipping the Business Profile for now** — it feeds A2P registration later; filling it in during initial setup avoids a slower repeat trip.
- **Trying the automatic domain-connect flow** — it typically hangs and defaults you into manual entry regardless, so choosing "Add Record Manually" up front saves a step.
- **Picking the wrong DNS record type at the registrar** — an A record where a CNAME is expected (or vice versa) will block verification.

## Related Lessons

- [[189 - How to Sign Up To GoHighLevel]] — the lesson just before this one in sequence
- [[191 - Pipeline Set Up & Management]] — the lesson just after this one in sequence

## Resources / Links

**Links**
- [https://affiliates.gohighlevel.com/?fp_ref=client_ascension&share=YUOq3ugMVgIXAv8Ms77v](https://affiliates.gohighlevel.com/?fp_ref=client_ascension&share=YUOq3ugMVgIXAv8Ms77v)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158348394/posts/2189330875._
