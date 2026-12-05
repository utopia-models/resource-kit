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
  lesson_number: 99
  module: "Client Acquisition"
  position_in_module: 37
  title: "Leads List Building 101: Google Maps Scraping"
  duration: "7:18"
  duration_seconds: 438
  video_host: "wistia"
  media_id: "kz0drs3ect"
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2160266579/posts/2198922608"
transcript: "[[transcript|Full transcript]]"
transcript_provenance: "machine-transcribed (mlx-whisper large-v3) — no host captions for this lesson"
references:
  - "[[098 - Leads List Building 101 Clay Example]]"
  - "[[100 - Leads List Building 101 Custom Scraping]]"
display_name: "Leads List Building 101: Google Maps Scraping"
summary: Instead of paying for a Google Maps scraper, the instructor hands over a pre-built, free lead list of six million businesses and walks through reading its columns, filtering noise, and getting it verified and sending-ready.
module_dir: 04 - Client Acquisition
prev: "[[098 - Leads List Building 101 Clay Example]]"
next: "[[100 - Leads List Building 101 Custom Scraping]]"
concepts: ["[[Apify]]", "[[Claude Code]]", "[[Google Sheets]]", "[[Leads List Building]]"]
tags: [ai-assisted-agency, client-ascension, lead-generation, google-maps-scraping, email-verification, cold-outreach]
---

# 099 - Leads List Building 101 Google Maps Scraping

## TL;DR

Instead of paying for a Google Maps scraper, the instructor hands over a pre-built, free lead list of six million businesses and walks through reading its columns, filtering noise, and getting it verified and sending-ready. Watch in full for the column-by-column read; this synthesis covers the workflow and every number cited.

## What This Lesson Teaches

After this lesson, the viewer can turn a raw Google Maps export into a clean, verified sending list without paying for scraping software — knowing which columns matter, what quality thresholds to apply per niche, and how to clean up company names before outreach.

## The Play

1. Skip paid scraping tools and start from the instructor's existing list: six million businesses already scraped from Google Maps, organized into sub-lists by niche, shared as a Google Sheet.
2. Make your own copy of the sheet (File → Make a copy) before touching it.
3. Pick a niche and open its list. Expect it to look messy — that's normal for a Maps scrape.
4. Read the columns that matter: company name, description, review count, rating, website, phone number, owner profile, category, and email.
5. Filter for quality using review count and rating, with the bar set higher for blue-collar niches (see Numbers & Benchmarks).
6. For rows missing a description, backfill it by pointing an AI coding tool at the website URL and asking it to summarize the business.
7. Export to CSV, run every address through an email verifier, and keep only the leads that pass.
8. Before sending, normalize company names with an AI prompt that strips legal suffixes (LLC, LTD, PC) so the copy reads like it was written by a person.
9. Upload the cleaned, verified, niche-segmented list to your sending tool and launch — tight segmentation means outreach needs little further personalization.

## Tools & Stack

- **Apify** — one paid option (from the prior lesson) for scraping Google Maps; the free list is an alternative.
- **Outscraper** — named alongside Apify as another paid scraping service.
- **Google Sheets** — hosts the free 6-million-row lead list; viewers copy it into their own Drive first.
- **Million Verifier** — checks scraped addresses before upload to a sending tool.
- **Claude Code** — writes missing business descriptions off a website, and optionally verifies emails via API. (Transcript said "quad code" — corrected; see note below.)

## Scripts / Templates / Prompts

Two AI prompts are described but not read verbatim — write your own version rather than copying a script:

- **Description backfill** — for a blank-description row, have a coding tool visit the listed website and summarize the business.
- **Name normalization** — strips legal suffixes (LLC, LTD, PC) from the company-name column so it reads naturally in an email greeting.

For emails with no personal name attached — the common case, since most are general inboxes — the fallback is a generic opener like "hi" or "hello," or addressing the business directly (his example: something like *"hey Bold Beauty Bar team"*).

## Numbers & Benchmarks

- **6,000,000 businesses** — size of the pre-scraped Google Maps lead list, split into sub-lists by niche; the instructor says he's personally booked calls and closed clients from it.
- **~50% noise** — share of a typical Google Maps scrape the instructor expects to be unusable; a normal cost of the data source, not a defect.
- **200+ reviews, 3.5+ rating** — his floor for blue-collar niches (HVAC, electricians) specifically, since those audiences respond poorly to thin review histories.
- **Zero reviews / no rating** — flagged as a red flag on its own; response behavior gets erratic.
- **List freshness** — scraped "earlier this year" relative to filming, explicitly not fresh — why every batch needs re-verification.
- **Cost structure** — the list is free; the only recurring costs are verification and, optionally, an AI coding subscription. No figures given.

## Pitfalls

- **Sending to unverified emails** — addresses decay since the list isn't fresh; skipping verification risks bounces and deliverability damage.
- **Ignoring niche-specific review thresholds** — skipping the check on blue-collar leads produces bad response rates.
- **Leaving legal suffixes in company names** — unnormalized names ("... LLC") read as robotic and hurt replies.
- **Leaving description fields blank** — hard to confirm niche fit, wasting sends on mismatches.

## Related Lessons

- [[098 - Leads List Building 101 Clay Example]] — immediately before this one in the sequence.
- [[100 - Leads List Building 101 Custom Scraping]] — immediately after, on scraping your own custom lists.

## Resources / Links

**Links**
- [https://docs.google.com/spreadsheets/d/1BkTHzTSabWDhStn5GsjInf_Eefy-TGtYZU4MMZCqjhA/edit?usp=sharing](https://docs.google.com/spreadsheets/d/1BkTHzTSabWDhStn5GsjInf_Eefy-TGtYZU4MMZCqjhA/edit?usp=sharing)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2160266579/posts/2198922608._

_Correction note: "Appify" normalized to Apify; "quad code" to Claude Code. "Scrap IO," "map scraper," "gmap scraper" left as heard — likely other Maps scraping tools, unresolved from context._
