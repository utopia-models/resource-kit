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
  lesson_number: 100
  module: "Client Acquisition"
  position_in_module: 38
  title: "Leads List Building 101: Custom Scraping"
  duration: "18:49"
  duration_seconds: 1129
  video_host: wistia
  media_id: oeo1iakfef
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2160266579/posts/2198206536"
transcript: "[[transcript|Full transcript]]"
transcript_provenance: "machine-transcribed (mlx-whisper large-v3) — no host captions for this lesson"
references:
  - "[[099 - Leads List Building 101 Google Maps Scraping]]"
  - "[[101 - Leads List Building 101 Cleaning Your Lists]]"
display_name: "Leads List Building 101: Custom Scraping"
summary: Where earlier lessons pulled leads from big databases, this covers building your own lists via scraping — Google Maps through Outscraper or Apify, plus Claude Code for niche sources (associations, government listings, trade shows) big databases never index.
module_dir: 04 - Client Acquisition
prev: "[[099 - Leads List Building 101 Google Maps Scraping]]"
next: "[[101 - Leads List Building 101 Cleaning Your Lists]]"
concepts: ["[[Apify]]", "[[Claude Code]]", "[[Clay]]", "[[Gamma]]", "[[GoHighLevel]]", "[[Leads List Building]]"]
tags: [ai-assisted-agency, client-ascension, client-acquisition, web-scraping, google-maps, claude-code]
---

# 100 - Leads List Building 101 Custom Scraping

## TL;DR

Where earlier lessons pulled leads from big databases, this covers building your own lists via scraping — Google Maps through Outscraper or Apify, plus Claude Code for niche sources (associations, government listings, trade shows) big databases never index. Payoff: a less-contacted list that replies better.

## What This Lesson Teaches

The viewer can run a Google Maps scrape via Outscraper or Apify, filter by review count and rating, and use Claude Code as a scraper for niche lists (associations, trade shows) that never surface in Apollo, ListKit, or AI Ark.

## The Play

1. Treat custom scraping as list type two: more setup than a database pull, which is why most competitors skip it.
2. In Outscraper, sign in, add a card, open the Google Maps Scraper, search by category plus brand, and use Google Maps' own category wording (check its built-in keyword reference) rather than a term nobody searches.
3. Test on one small city before scaling to the whole country.
4. Expect heavy noise — budget for a meaningful share of miscategorized records.
5. For a cheaper, broader option, use Apify's scraper library and pick the specific Google Maps scraper with the highest user/review count.
6. Filter results by "total score" (star average) and review count before outreach — local/home-service listings are often low-quality or off the grid (no LinkedIn).
7. Where no decision-maker is named, use the generic info/support email — a good offer still gets replies without a first name.
8. Run every list through an email verifier before sending; unmanaged business inboxes go stale.
9. For a free alternative, pull the 12M-record US business dataset (Google-Maps-sourced, by zip code) from the GitHub of a creator heard as "Eric Nowoslawski," then filter it with Claude Code.
10. For niches outside e-commerce/local business, have Claude Code scrape directly: find the relevant trade association or public directory (state energy-broker groups, municipal listings, trade-show pages) and pull contacts from pages with real people listed.
11. Repeat across states/regions and combine into one list.

## Tools & Stack

- **Outscraper** — Google Maps scraper; easiest UI, priced higher per scrape.
- **Apify** — marketplace of community scrapers (Maps, Instagram, job boards, Craigslist, reviews); pick by user/review count since quality varies by creator.
- **Claude Code** — a free scraper for public, non-paywalled sites, and used to filter/clean large pulled datasets.
- **Clay** — alternative for drawing a custom geographic scrape area instead of searching by city.
- **Eric Nowoslawski's GitHub** (name uncertain, see note) — free 12M-record US business dataset, sorted by zip code.
- **Store Leads** — e-commerce-specific database; worth splitting the subscription with other agency owners who also have e-comm clients.

## Numbers & Benchmarks

- **Up to ~50%** — share of a Google Maps scrape the instructor has seen return wrong/miscategorized info; called typical, not a bad run.
- **~$3 per 1,000 records** — price point cited for one Apify Google Maps scraper.
- **$29/month** — Apify's base plan at recording time; scraper usage draws down that balance, then you top up.
- **9,749 → ~5,000** — one run's raw result count versus his estimate of usable records.
- **"A couple hundred reviews" minimum** — his filter before outreach to blue-collar/home-service niches like roofing or HVAC.
- **431 contacts** — size of one New York energy-broker association directory found this way.
- **~5.1% reply / ~60% positive** — a security-company list sourced outside big databases, credited to the niche being under-contacted.

## Pitfalls

- **Outreach to listings with few/no reviews and a low score** — produces bad, sometimes hostile responses.
- **Skipping the verifier step** — stale inboxes on scraped lists cause bounces.
- **Treating raw scrape output as clean** — roughly half a Google Maps pull can be noise.
- **Sticking only to Apollo/ListKit/AI Ark** — those contacts get emailed constantly, which he ties to weaker reply rates than niche-sourced lists.

## Related Lessons

- [[099 - Leads List Building 101 Google Maps Scraping]] — the lesson just before this one in the list-building sequence.
- [[101 - Leads List Building 101 Cleaning Your Lists]] — the lesson just after, on processing the lists built here.
- [[096 - Leads List Building 101 Two Types Of Lists]] — introduces the big-database-vs-custom-sourcing split this lesson operationalizes on the custom side.

## Resources / Links

**Links**
- [https://gamma.app/docs/Custom-Scraping-nlate5m6a78mei3?mode=doc](https://gamma.app/docs/Custom-Scraping-nlate5m6a78mei3?mode=doc)

---

_Transcript corrections: "Appify" → Apify; "Liske" → ListKit and "I arc" → AI Ark, both confirmed against the tool list in [[096 - Leads List Building 101 Two Types Of Lists]]; "Cloud Code" → Claude Code; "store leads" → Store Leads. The GitHub host's name (heard as "Eric Nowoslawski," later "was Lowski") could not be confidently resolved and is left as transcribed. A short passage near 10:13 is unintelligible noise, omitted rather than guessed at._

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2160266579/posts/2198206536._
