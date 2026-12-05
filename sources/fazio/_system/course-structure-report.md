---
artifact_type: report
role: course_structure_report
status: active
version: 1.0
tenant: personal
created: 2026-09-09
updated: 2026-09-09
phase: "0 — Genesis"
produced_by: "Claude Browser, logged-in session"
tags: [phase-0, recon, course-structure, kajabi, client-ascension]
---

# AI Assisted Agency — Course Structure Report (Phase 0)

**Probed:** 2026-09-09 · **Platform:** Kajabi (confirmed) · **Product slug:** `ai-assisted-agency`
**Course home:** https://learn.clientascension.com/products/ai-assisted-agency
**Access:** authenticated throughout (session cookie present, content rendered, no login form encountered). No credentials entered, nothing downloaded to disk, nothing clicked that changes state.

---

## Verdict

- **Captions: PARTIAL — ~79% present, and they are excellent.** 56 of 71 sampled videos return full caption text from Wistia's public endpoint (median tens of thousands of characters, punctuated, near-verbatim, clearly human-quality or high-grade ASR). Consequence: **you skip local speech-to-text for roughly four out of five lessons.** Budget STT for ~100 lessons (~20 hours of audio), not 470.
- **Video is Wistia, unprotected, and straightforwardly archivable.** Legacy embed (`wistia_async_<id>`), `protected: false` on every one of 101 media records checked, `hls_enabled: true`, and a full MP4 rendition ladder with exact byte sizes exposed publicly with no auth.
- **The outline is fully enumerable, but NOT the way the research predicted.** There is no persistent sidebar TOC. The outline is a paginated card grid plus **nested sub-categories that truncate at 10 items behind a "Show More" link**. Recursive category walk required — but it is deterministic and I validated it exactly.
- **Attachment URLs ARE storable** — a significant correction. The Kajabi route `/courses/downloads/<download_id>/<slug>` is durable and stable. It 302s to a presigned S3 URL with **`X-Amz-Expires=604800` (7 days)**, not the ~1 minute Kajabi's docs claim. Store the route, re-resolve at download time.
- **Local scripted download: UNTESTED, must be verified with an exported cookie jar.** My sandbox's own egress proxy blocked both hosts with a 403 before any request reached Cloudflare, so I have no clean observation. What I can say: the browser sees `server: cloudflare`, `cf-cache-status: DYNAMIC`, and **no `cf-mitigated` header** on authenticated requests — the logged-in browser is not being challenged.
- **470 lessons across 14 modules · ~95.2 hours of video · ~24.8 GB at the 720-tier, ~38 GB at best-available.** The 470 figure is not an estimate: my recursive walk found exactly 470 unique post ids, matching the UI's "77 of 470 Lessons Completed" counter precisely.
- **External links: ~400 course-wide, overwhelmingly Google Drive / Google Docs / Gamma.** They live in the lesson rich-text body as ordinary `<a href>` anchors — trivial to extract. Attachments (~24 course-wide) live in the **sidebar**, not the body.
- **Will break the build if unhandled:** (1) the "Show More" truncation silently hides 84 lessons — an 18% loss; (2) `HEAD` requests return **404** on this site, so any HEAD-based size probe fails; (3) `document.title` is `"Client Ascension"` on every single page — titles must come from `h1.panel__title`; (4) rendition heights are non-standard (600/618/620/622/650/670/690/702/704/714), so quality selection must be by pixel height, never by a `"720p"` label.

---

## Step 1 — Access and product identity

| Field | Value |
|---|---|
| Authenticated | Yes — course content rendered, no login form, progress state visible |
| `<title>` | `Client Ascension` — **identical on every page**, useless for lesson naming |
| Displayed course name | `AI Assisted Agency` (from breadcrumb `.breadcrumbs`) |
| Product slug | `ai-assisted-agency` |
| Instructor shown in UI | **None.** No `[class*="author"]`, `[class*="instructor"]`, or `[class*="presenter"]` element exists anywhere |
| Instructor (derived) | **Daniel Fazio** — self-identified in the Wistia caption text of lesson 1: *"my name is Daniel Fazio"*. Treat as derived, not scraped. |
| Other presenters observed | Mario Lanzarotti, Andre Haykal Jr, Evan Seech, Dylan Rich, Chris Shupe, Nick Verge, Orrett Davis, Max Alexander, Helmi Hasan, Jake Mamrak, Ryne Bandolik, Camilo, Sheni |
| Other products in library | None — `/library` lists only `ai-assisted-agency` |

Cookies observed in-browser: a Kajabi session cookie, `_kjb_ua_components`, `AWSALBTG`, `AWSALBTGCORS`, plus RudderStack analytics cookies. **The `AWSALBTG*` load-balancer cookies matter** — a cookie-jar export carrying only the Kajabi session may not be sufficient.

---

## Step 2 — The outline: where the research was wrong

### Hypothesis vs. reality

| Research hypothesis | Reality on this site |
|---|---|
| Full outline server-rendered into a persistent sidebar on every page | **Refuted.** No TOC sidebar exists. `.section__sidebar` holds marketing panels on product/category pages and only a Downloads block on lesson pages. |
| One page load gives the entire TOC | **Refuted.** Course home shows a **paginated 10-per-page card grid** — modules 1–10 on `?page=1`, 11–14 on `?page=2`. Zero lesson links on the home page. |
| A module page lists all its lessons | **Partly refuted.** Each module page lists its lessons — but **each sub-section truncates at 10 items** with a "Show More" link to a nested sub-category that has its own pagination. |
| Locked/dripped modules render as plain text with no anchor | **Not applicable.** Nothing is locked or dripped. All 14 modules anchored, zero lock/drip markers, zero release-date strings. |
| URL shapes `/products/<slug>/categories/<id>/posts/<id>` | **Confirmed exactly.** Ids are plain integers, non-contiguous, must be harvested. |
| Every lesson page has prev/next | **Confirmed** — `a.btn-prev`, `a.btn-next`, `.smart-next__link`. Usable fallback, not needed. |

### Actual container selectors

```
.panel.syllabus                       ← the outline container (home, module, and sub-category pages)
  h5.syllabus__heading                ← sub-section title
  .syllabus__item                     ← one card (module card on home, lesson row on a category page)
    .syllabus__title                  ← title text
    .syllabus__text                   ← description snippet (plain text, URLs NOT anchored here)
    .progress__fill                   ← per-item completion
  .syllabus__item--sub                ← nested wrapper; querySelectorAll double-counts its inner .syllabus__item — DEDUPE BY POST ID
  .pag__link[href*="page="]           ← pagination
```

A progress indicator exists (`.progress__bar` / `.progress__fill` per module, plus a course-level "77 of 470 Lessons Completed" panel). This implies a completion API. **I did not touch it.**

### The JS I actually used

Discovery pass (adapted from the starter, after the starter returned `lessonLinkCount: 0` on the home page):

```js
(() => [...document.querySelectorAll('.syllabus__item')].map((it,i) => ({
  i, sub: it.className.includes('--sub'),
  post: (it.querySelector('a[href*="/posts/"]')?.getAttribute('href')||'').split('/posts/')[1] || null,
  title: it.querySelector('.syllabus__title')?.textContent.trim().replace(/\s+/g,' ') || null,
  descLen: it.querySelector('.syllabus__text')?.textContent.trim().length || 0,
  descLinks: it.querySelector('.syllabus__text')?.querySelectorAll('a[href]').length || 0
})))()
```

That is what surfaced the double-count (`--sub` wrapper) and the fact that `.syllabus__text` has `descLen > 0` but `descLinks === 0` — **URLs in the outline snippets are plain text, not anchors.** They ARE anchors in the lesson body itself.

The recursive harvester that produced the exact count:

```js
const fetchDoc = async p => new DOMParser().parseFromString(
  await (await fetch(p, {credentials:'same-origin'})).text(), 'text/html');

const crawl = async rootId => {
  const seenCat = new Set(), lessons = new Map(), queue = [rootId];
  while (queue.length) {
    const cid = queue.shift();
    if (seenCat.has(cid)) continue;
    seenCat.add(cid);
    let p = 1, mx = 1;
    while (p <= mx && p <= 15) {
      const doc = await fetchDoc(`/products/ai-assisted-agency/categories/${cid}${p>1?'?page='+p:''}`);
      const syl = doc.querySelector('.panel.syllabus');
      if (!syl) break;
      syl.querySelectorAll('a[href]').forEach(a => {
        const h = a.getAttribute('href') || '';
        const pm = h.match(/\/posts\/(\d+)/);
        if (pm) { lessons.set(pm[1], a.textContent.trim()); return; }
        const cm = h.match(/\/categories\/(\d+)\s*$/) || h.match(/\/categories\/(\d+)(?:[?#])/);
        if (cm && cm[1] !== cid && !seenCat.has(cm[1])) queue.push(cm[1]);   // "Show More"
      });
      if (p === 1) mx = Math.max(1, ...[...doc.querySelectorAll('.pag__link')]
        .map(a => parseInt((a.getAttribute('href')||'').split('page=')[1]) || 1));
      p++;
      await new Promise(r => setTimeout(r, 900));   // pacing
    }
    await new Promise(r => setTimeout(r, 900));
  }
  return { lessonCount: lessons.size, lessonIds: [...lessons.keys()] };
};
```

**Validation:** union of all 14 module crawls = **470 unique post ids**, sum of per-module counts = **470**, UI counter = **470**. Three independent figures agree, and there is zero cross-module overlap.

### Per-module table

| # | Title | Category id | Lessons | Root pages | Sub-category ids ("Show More") | State |
|---|---|---|---|---|---|---|
| 1 | Introduction | `2158042006` | 18 | 1 | — | unlocked |
| 2 | Offers | `2158060088` | 15 | 1 | — | unlocked |
| 3 | Website & VSL | `2158060089` | 29 | 1 | `2159184545`, `2158348403` | unlocked |
| 4 | Client Acquisition | `2159184245` | **104** | 1 | `2158957593`, `2160266579`, `2160600796`, `2159184247` | unlocked |
| 5 | Sales | `2158060091` | 36 | 1 | `2158782711` | unlocked |
| 6 | AI Dashboard | `2158405929` | 8 | 1 | — | unlocked |
| 7 | Ads/Funnels/Copywriting Agency [BUSINESS MODEL] | `2158060115` | 55 | 1 | `2158354618`, `2158958256` | unlocked |
| 8 | Cold Email Lead Gen Agency [BUSINESS MODEL] | `2158060124` | 33 | 1 | `2158376159`, `2160717978` | unlocked |
| 9 | AI Automation Agency [BUSINESS MODEL] | `2158843038` | 21 | 1 | `2158843062` | unlocked |
| 10 | Content Marketing Agency [BUSINESS MODEL] | `2158060106` | 30 | 1 | — | unlocked |
| 11 | E-Com Email Marketing Agency [BUSINESS MODEL] | `2158060125` | 51 | 1 | `2158294144`, `2158300801` | unlocked |
| 12 | Onboarding, Operations & Systems | `2158060095` | 26 | **2** | — | unlocked |
| 13 | AI Development & Workflows | `2159184305` | 41 | 1 | `2159184306`, `2158843104` | unlocked |
| 14 | Guest Coaching Calls | `2160244832` | 3 | 1 | — | unlocked |
| | **TOTAL** | | **470** | | 16 sub-categories | all unlocked |

**Module 12 is the one module whose root category itself paginates** (26 lessons over 2 pages). Every other module fits on one root page but may hide lessons behind "Show More". Both mechanisms must be handled.

### Counts that do not match what you can see

Yes — and this is the single biggest trap. A naive scrape of the 14 module pages yields **386 lessons**. The true count is **470**. The missing **84 lessons (17.9%)** are hidden behind "Show More". Worst offender: **Client Acquisition shows 60, actually has 104.**

### Sub-section titles per module

- **1 Introduction:** Introduction · Mindset Training With Mario Lanzarotti (IMPORTANT)
- **2 Offers:** Offers · Picking a Niche · Before you proceed... · Offer Packagings
- **3 Website & VSL:** Website & VSL · Landing Pages · VSL's · VSL's (Advanced)
- **4 Client Acquisition:** Client Acquisition · Dream 100 · Cold Email · UpWork Mastery · Cold Call · LinkedIn · Content · YouTube
- **5 Sales:** Sales · Dan's Sales Training · David's Sales Training · GoHighLevel Setup · ROI Calculators
- **6 AI Dashboard:** AI Dashboard
- **7 Ads/Funnels:** Foundations · Clickfunnels Tutorial + Funnel Templates · AI Workflows · AI Copywriting · BONUS: Evan's Dream 100 Course
- **8 Cold Email:** Cold Email 101 · The Cold Email Agency Delivery Playbook [NEW] · AI Workflows
- **9 AI Automation:** Automation Agency Course (NEW) · AI Workflows
- **10 Content Marketing:** Content Training (NEW) · BONUS: Ad Creative Masterclass · AI Workflows · Content Training (OLD)
- **11 E-Com Email:** Email Marketing Agency Basics · Foundations & Setup · List Growth · Core Revenue Flows · Campaigns, Copy, & Design · Segmentation & Deliverability · AI Workflows & Automations
- **12 Onboarding/Ops:** Onboarding, Operations & Systems · Hiring
- **13 AI Development:** Claude Code 101 · N8N - Starter Modules · N8N - Advanced (Beginner to Expert) · Poppy AI
- **14 Guest Coaching Calls:** Guest Coaching Calls

---

## Step 3 — Video lesson anatomy

First video lesson: *Welcome: Start Here* (`categories/2158042006/posts/2190019473`).

```js
(() => ({
  wistiaPlayerEls: [...document.querySelectorAll('wistia-player')].map(e=>e.getAttribute('media-id')),
  wistiaAsyncIds: [...document.querySelectorAll('[class*="wistia_async_"]')]
    .map(e => (e.className.match(/wistia_async_([a-zA-Z0-9]+)/)||[])[1]),
  iframes: [...document.querySelectorAll('iframe')].length,
  videoTags: document.querySelectorAll('video').length,
  wistiaGlobal: typeof window.Wistia
}))()
```

Result: `wistiaAsyncIds: ["j4qxp0a702"]`, `wistiaPlayerEls: []`, `iframes: 0`, `videoTags: 1`, `wistiaGlobal: "object"`.

- **Player: Wistia legacy embed** — `div.wistia_embed.wistia_async_<hashedId>`, hydrated into a `<video>` element by `E-v1.js`. Not the modern `<wistia-player>` custom element, not an iframe.
- **Media id source:** the `wistia_async_<id>` class token in the server-rendered HTML. Present without JS execution — a plain HTML fetch is enough. This is the reliable extraction point.
- **No third-party embeds found.** Across 112 lesson pages sampled, zero YouTube/Vimeo/Loom iframes as the primary lesson video. `video_host` is cleanly `wistia`, not `mixed`.
- **Duration in UI:** yes, in the player chrome (`39:10`), matching Wistia's `duration: 2350.03`. But it is painted by JS, so a static-HTML pass will not see it — **take duration from the Wistia JSON, not the DOM.**
- **CC button:** present on the player.
- **Transcript panel:** none. No `<wistia-transcript>` element.
- **Member "Download" option under the video:** none. Attachments appear in the sidebar only, and only on lessons that have them.
- **Comments:** every lesson page has a comment form and existing comments (15 on lesson 1). **Phase 1 must not post.**

Also present on every lesson page: an in-lesson playlist (`.playlist__body`, `.player__nav`) — but it lists only the current **sub-section** (10 items), never the whole course. Not usable as a global outline.

---

## Step 4 — The captions question ← the important one

```js
await (async id => {
  const m = (await fetch(`https://fast.wistia.com/embed/medias/${id}.json`).then(r=>r.json())).media || {};
  return { duration:m.duration, protected:m.protected, hls_enabled:m.hls_enabled,
    captions: m.captions ? m.captions.map(c=>({language:c.language, chars:(c.text||'').length,
      preview:(c.text||'').slice(0,320)})) : null,
    availableTranscripts: m.availableTranscripts,
    assets: (m.assets||[]).map(a=>({type:a.type,width:a.width,height:a.height,bitrate:a.bitrate,size:a.size,ext:a.ext})) };
})('j4qxp0a702')
```

### Do captions exist? YES — for most lessons.

For `j4qxp0a702`: `captions[0].language: "eng"`, **44,906 characters**, `availableTranscripts: [{ language: "eng", hasCaptions: true, ... }]`, `protected: false`, `hls_enabled: true`, `status: 2`.

First ~320 characters, verbatim:

> "All right, welcome to Client Ascension's AIAA. That is the acronym that this is going to be described as AI Assisted Agency. So my name is Daniel Fazio and quick table of contents of what we're going to go in on this quick welcome video. It's just basic welcome info, what this is, how the business works, and what you'r"

**Quality assessment:** properly punctuated, correctly capitalised, sentence-cased, brand acronyms ("AIAA") and proper nouns ("Client Ascension", "Daniel Fazio") spelled correctly. Filler words ("All right", "So") are retained, so it is near-verbatim rather than cleaned prose. This is either human-corrected or a high-grade ASR pass. **It is good enough to use directly as your transcript** — materially better than what you would get from a local Whisper run on compressed audio, and free.

### Coverage across the course

| Sample | Videos | With captions | Without |
|---|---|---|---|
| Structured (first/middle/last of each of 14 modules) | 41 | 32 | 9 |
| Randomised across all modules | 30 | 24 | 6 |
| **Combined** | **71** | **56 (78.9%)** | **15 (21.1%)** |

Caption sizes on the ones that have them ranged **3,332 to 89,784 characters**. So: **`captions_available: "some"`**. Plan for roughly **100 of 470 lessons** needing local STT — about **20 hours of audio**, not 95.

I could not identify a clean pattern in the 21% without captions (they are not confined to one module and not obviously all recent). Example media ids with `captions: null`: `5ma7k3f3pi`, `fh8vwonhb3`, `nr31l11oxy`, `48tgdotkmn`, `uo6rlhztug`, `c9c846kmv0`, `8lehr5vhog`, `um49wwfsbh`, `1sz0wzdfw1`. Note that several of those are Guest Coaching Calls and other late additions, which is consistent with "captions were ordered per-video and newer uploads have not had them ordered yet" — but I am not confident enough in that to state it as fact.

### Rendition ladder (example: `j4qxp0a702`, 2350 s)

| type | dims | bitrate | bytes | note |
|---|---|---|---|---|
| `original` | 1920×1080 | 11901 | **3,579,910,016** | **never fetch this — 3.58 GB for one lesson** |
| `mp4_video` | 400×224 | 211 | 63,499,256 | |
| `iphone_video` | 640×360 | 323 | 97,324,288 | |
| `md_mp4_video` | 960×540 | 480 | 144,638,423 | |
| `hd_mp4_video` | 1280×720 | 655 | 197,309,769 | 720-tier |
| `hd_mp4_video` | 1920×1080 | 1136 | 341,931,185 | 1080-tier |
| `still_image` | 1920×1080 | — | 863,241 | poster |
| `storyboard` | 2000×2464 | — | 793,433 | |

**`protected` was `false` on all 101 media records I queried. `hls_enabled` was `true` on all of them.**

### Does the endpoint work from a plain terminal with no cookies?

**Untested — blocked before it could be tested.** `curl https://fast.wistia.com/embed/medias/j4qxp0a702.json` from my sandbox failed with `curl: (56) CONNECT tunnel failed, response 403` — **my own execution environment's egress proxy denied the connection**, so nothing ever reached Wistia. That is a fact about my sandbox, not about Wistia. The endpoint is documented as unauthenticated, it returned identical data from the browser with no `Authorization` header, and Wistia serves it with permissive CORS — but **you should confirm it with one `curl` from your own machine** before relying on it.

---

## Step 5 — Non-video lessons

They exist but are **rare**: 1 of 112 sampled lesson pages had no video (`[IMPORTANT] TROUBLE LOGGING INTO DASHBOARD?`, `categories/2158405929/posts/2194425532`). Extrapolating, expect roughly **4–10 text-only lessons** in the whole course.

Body composition of that lesson: `H1 ×1, H5 ×1, H2 ×5, P ×1, HR ×2, A ×3 (external), IMG ×1, STYLE ×2`. **The full prose is in the server-rendered HTML** — no JS hydration needed, cleanly convertible to markdown, inline links preserved as real anchors.

### The lesson body container — exact structure

```
.section__body.col-lg-8
└─ .panel.panel--.panel--                 ← lesson panel (the FIRST .panel in .section__body)
   └─ .panel__body
      ├─ <style> ×2                       ← STRIP
      ├─ .mark-as-complete                ← STRIP. DO NOT CLICK — this is the completion control.
      └─ .panel__block                    ← THE LESSON CONTENT
         ├─ h1.panel__title               ← lesson title (authoritative — <title> is useless)
         ├─ h5.panel__sub-title           ← the SUB-SECTION name, e.g. "Introduction"
         └─ <h2>/<p>/<a>/<img>/<hr>...    ← rich-text body
└─ .panel                                 ← comments panel — EXCLUDE ENTIRELY
```

Also strip `.smart-next` / `.smart-next__link` (next-lesson navigation) and `a` elements whose text is `Mark As Complete` or `Next Lesson`, which otherwise pollute the extracted link set — I saw exactly that contamination on my first pass.

---

## Step 6 — Where the links and resources live ← the other important one

### Every place a link can hide

| Location | Selector | Anchored? | Notes |
|---|---|---|---|
| Lesson rich-text body | `.section__body .panel .panel__block a[href^="http"]` | **Yes, real `<a href>`** | The primary and by far richest source |
| Lesson sidebar downloads | `.section__sidebar .downloads a.downloads__download` | Yes | File attachments, ~24 course-wide |
| Outline description snippets | `.syllabus__item .syllabus__text` | **No — plain text URLs** | A *truncated preview* of the lesson body. Redundant; use the lesson body instead. |
| Course-level sidebar panels | `.section__sidebar .panel` on home + category pages | Yes | 4 panels, same on every page — see below |
| Module description | — | — | **Does not exist on this theme.** Category pages contain only `.panel.syllabus`. |

**Module descriptions do not exist.** This refutes the assumption baked into the starter schema. There is no module caption area, so there are no module-level links, so `found_in: "module_description"` can never occur and the duplication concern it was designed to handle does not arise here.

### Course-level links (identical on home and all category pages, absent on lesson pages)

1. Progress panel — "77 of 470 Lessons Completed" (no link)
2. **Submit Questions/Product Feedback** → a Google Forms URL
3. **Access the AI Dashboard** → `https://ai.clientascension.com`
4. **AI Dashboard Bug Report** → a Typeform URL

### What kinds of links appear

From 40 randomly sampled lessons, 34 external anchors, classified:

| Kind | Count | Share |
|---|---|---|
| `drive.google.com` (folders + files) | 11 | 32% |
| `docs.google.com` (Docs / Sheets) | 9 | 26% |
| `gamma.app` (presentation decks) | 3 | 9% |
| AI tools (`claude.ai`, ChatGPT, Manus) | 2 | 6% |
| `loom.com` | 1 | 3% |
| Tool signups / vendor sites (`smartlead.ai`, `webflow.com`, `getpoppy.ai`, `opencode.ai`, `gohighlevel.com`, `remotelyx.com`, `demanddynasty.com`, `catest.site`) | 8 | 24% |
| Social (`x.com`) | 1 | 3% |

Across the broader sample I also saw `canva.com`, `notion.site`, `whop.com`, `n8n.io`, `youtube.com`, `instagram.com`, and `static.app`. **No Airtable observed.**

**Gamma is much bigger than this table implies.** The outline snippets are dense with `gamma.app/docs/...` presentation links — Gamma decks are this course's primary "slides" artifact, referenced from the majority of teaching lessons. The random-40 sample under-counts it because many Gamma links sit in lessons I did not draw.

### Roughly how many links in total

Mean **0.85** external anchors per lesson × 470 = **≈ 400 external links course-wide.** 21 of 40 sampled lessons (52%) had at least one.

**Densest modules**, by count of URL occurrences in the outline snippets (a good proxy):

| Module | URL occurrences in outline |
|---|---|
| 13 · AI Development & Workflows | 32 |
| 8 · Cold Email Lead Gen Agency | 31 |
| 7 · Ads/Funnels/Copywriting Agency | 28 |
| 4 · Client Acquisition | 19 |
| 3 · Website & VSL | 17 |
| 5 · Sales | 14 |
| 2 · Offers | 13 |

The `WORKFLOW:` lessons (modules 7, 8, 9, 10, 11) are near-uniformly a video plus one `drive.google.com` link to an n8n/Make blueprint — those Drive links *are* the deliverable of those lessons, and losing one loses the entire point of the lesson.

### Anchors vs. JS-driven buttons

**Ordinary `<a href>` anchors.** No data-attribute link carriers, no JS-driven link buttons anywhere. Extraction is trivial. One caveat: across 40 lessons I counted **34 anchors but 37 `http` occurrences in body text** — so roughly **3 in 40 lessons contain a bare unlinked URL in prose.** Phase 1 must regex the body text for bare URLs in addition to reading anchors, or it will drop them.

### Access-gating on linked Drive items

**Not determined, and I did not test it.** Verifying would require opening each Drive link under your Google identity, which risks generating access requests — explicitly out of scope. What I can say: the links are ordinary `drive.google.com/drive/folders/...` and `docs.google.com/...` URLs with no obvious sharing-token distinction, and the course presents them as member resources. **Resolve this in Phase 2 by opening a sample manually.** Do not let an automated phase click them.

---

## Step 7 — Downloadable attachments

Example: *How To Maximize Productivity & Scale Your Agency* (`categories/2158042006/posts/2190823552`).

### Markup

```
.section__sidebar.col-lg-4
└─ .panel
   └─ .panel__body
      └─ div.downloads
         └─ a.downloads__download        ← text = the real filename, e.g. "How_to_be_productive_1_.pdf"
            href = /courses/downloads/2162443687/how_to_be_productive_1_-pdf
```

**A plain anchor, not a scripted button.** One file on this lesson. Rare course-wide: 2 of 40 randomly sampled lessons had any attachment → **≈ 24 attachments in the whole course.** Types seen: PDF, and one with **no extension in the anchor text** (`How-to-Do-Cold-Email-in-2026`) — so `filename_hint` must be derived from the href slug and the response `Content-Type`, not blindly from the anchor text.

### The request chain

I resolved the chain exactly once, via `fetch()` with the response body immediately cancelled — no file was written to disk, and this avoided triggering a browser download dialog. Observed:

```
GET /courses/downloads/2162443687/how_to_be_productive_1_-pdf   (authenticated, same-origin)
  → 302 →
https://kajabi-storefronts-production.s3.amazonaws.com/file-uploads/posts/2190823552/downloads/<63-char-key>
  ?response-content-disposition=...
  &X-Amz-Algorithm=AWS4-HMAC-SHA256
  &X-Amz-Credential=<55 chars>
  &X-Amz-Date=20260909T213059Z
  &X-Amz-Expires=604800
  &X-Amz-SignedHeaders=host
  &X-Amz-Signature=<64 chars>

final: 200 · content-type: application/pdf · content-length: 152488
```

### Is the URL minute-scoped? No — and this is a real correction.

Kajabi's security documentation says download URLs expire after about one minute. **On this site, `X-Amz-Expires=604800` — seven days.** More usefully:

- **The Kajabi route `/courses/downloads/<download_id>/<slug>` is durable and stable.** It is not signed, not randomised, and not time-scoped. It is a stable identifier that resolves for any authenticated member.
- **The presigned S3 URL is the ephemeral part** (7 days, and it embeds a signature tied to the moment of minting).

**So `assets[].url` SHOULD be populated with the Kajabi route** — I am saying this loudly because it inverts the expected schema rule. The download phase re-resolves that route while authenticated and follows the 302. Do not store the S3 URL.

Bonus: the final response carries a real `content-length`, so `size_hint` is obtainable — but see the HEAD warning below.

---

## Step 8 — Ordinary scripted access

**Verdict: undetermined from here. Must be tested locally with an exported cookie jar.**

I attempted a clean no-cookie `curl` to both `learn.clientascension.com` and `fast.wistia.com`. Both failed identically:

```
curl: (56) CONNECT tunnel failed, response 403
```

That 403 came from **my own sandbox's outbound HTTPS proxy**, which denied the CONNECT before any packet reached Cloudflare. It is not a Cloudflare signal and I will not dress it up as one. Per your instruction, I did not attempt to work around it.

What I *can* report, from response headers on authenticated same-origin requests in the browser:

| Header | Value |
|---|---|
| `server` | `cloudflare` |
| `cf-cache-status` | `DYNAMIC` |
| `cf-ray` | present (e.g. `a389511b8830b3d9-MIA`) |
| `cf-mitigated` | **absent** |
| `cache-control` | `max-age=0, private, must-revalidate, no-cache, no-store` |
| `content-security-policy`, `x-frame-options`, `x-content-type-options` | present |

So: Cloudflare fronts the site, all authenticated pages are `no-store`/`private` (nothing is CDN-cached), and **the logged-in browser is not currently being challenged** — no `cf-mitigated`, no interstitial, no JS challenge on any of the ~160 requests I made.

**What would settle it**, on your machine:

```bash
# 1. Export cookies for learn.clientascension.com from the logged-in browser (Netscape format).
#    Include the Kajabi session cookie AND the AWSALBTG / AWSALBTGCORS cookies.
# 2. Then:
curl -sS -D- -o /dev/null -b cookies.txt \
  -A 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0 Safari/537.36' \
  https://learn.clientascension.com/products/ai-assisted-agency
```

A challenge looks like: **HTTP 403 or 503**, a `cf-mitigated: challenge` response header, `content-type: text/html`, and a page title of *"Just a moment..."* or *"Attention Required! | Cloudflare"*. Anything else — in particular a 200 with the syllabus markup in it — means plain scripted access works and Phase 2 can run outside a browser.

**A separate, confirmed gotcha regardless of Cloudflare:** a `HEAD` request to a lesson page returns **404** on this site (verified: `HEAD /products/.../posts/2190019473` → `404`, while `GET` on the same URL → `200`). Any download script that HEAD-probes for size or existence will get false negatives. **Use `GET` with an early abort, or a ranged `GET`.**

---

## Step 9 — Everything that is not a numbered lesson

- **Module 14 · Guest Coaching Calls** (`2160244832`, 3 lessons) — guest sessions, format identical to normal lessons (Wistia video), but **none of the three had captions**. Titles: *"How To Turn $3k Ecom Clients Into $100k+ Relationships"*, *The "D100 Machine" with Jake Mamrak*, *"Content Automation Mastery" with Ryne Bandolik of MakeItRyne*.
- **Module 6 · AI Dashboard** (`2158405929`, 8 lessons) — a tool module rather than teaching content. Points at `https://ai.clientascension.com` (a separate app, outside this Kajabi product and outside the scope of a lesson archive). Contains the course's one confirmed **text-only lesson**.
- **Dedicated BONUS sub-sections**, folded into normal modules: *BONUS: Evan's Dream 100 Course* (module 7, `2158958256`), *BONUS: Ad Creative Masterclass* (module 10), plus many individually `BONUS:`-prefixed lessons in modules 1, 3, 4, 13.
- **Legacy content kept alongside new:** module 10 has both *Content Training (NEW)* and *Content Training (OLD)*. Both are live lessons; the archive should keep both.
- **Community / external destinations referenced but not part of the product:** a Slack community (module 1, *How To Get The Most Value Out Of The Slack Community*), the AI Dashboard app, a Google Forms feedback form, a Typeform bug report.
- **Nothing locked. Nothing dripped.** Zero lock icons, zero drip markers, zero release-date strings across all 14 module pages and all 16 sub-category pages. Every one of the 470 lessons is reachable right now.
- **Other products in your library:** none. `/library` lists only this product.
- **No course-level "Resources" module** and no pinned resources lesson. Resources are distributed across lesson bodies.

---

## Step 10 — Sizing the job

| Metric | Value | How derived |
|---|---|---|
| Modules | 14 | enumerated, both pagination pages |
| Sub-categories | 16 | "Show More" targets |
| **Lessons** | **470** | recursive walk, exact; matches UI counter |
| Video lessons | ~460 (97.9%) | 111 of 112 sampled had video |
| Text-only lessons | ~10 | 1 of 112 sampled |
| **Total runtime** | **≈ 95.2 hours** (342,630 s) | 470 × 729 s mean from an unbiased random sample of 30 |
| Median lesson | 9 min 5 s (545 s) | same sample |
| Range | 92 s – 5,081 s (1 min 32 s – 1 h 24 min) | observed |
| **Disk @ 720-tier** | **≈ 24.8 GB** | sum of best-rendition-≤720px across 30 random lessons, scaled ×15.67 |
| **Disk @ best available** | **≈ 38 GB** | sum of highest rendition, same method |
| Effective bitrate, 720-tier | ~72 KB/s | measured |
| Effective bitrate, best | ~111 KB/s | measured |
| Attachments | ≈ 24 files | 2 of 40 sampled |
| External links | ≈ 400 | 0.85/lesson × 470 |
| Captions to fetch free | ≈ 371 lessons | 78.9% of 470 |
| Lessons needing local STT | ≈ 99 (~20 h audio) | 21.1% of 470 |

**Why I am not quoting a naive "1080p" number.** Only 9 of 30 random lessons even *have* a 1080-height rendition, and the observed max heights are wildly heterogeneous — 600, 690, 714, 720, 800, 826, 830, 974, 1056, 1080, 1342, 2110, 2112, 2160. These are screen recordings at whatever the presenter's window happened to be. "Best available" (≈38 GB) is the honest ceiling; a hypothetical "everything at 1080" is not a thing this course can give you. **Never fetch `type: "original"`** — one such asset was 3.58 GB by itself; pulling originals course-wide would run to well over a terabyte.

**Forecast for a full Phase 1 manifest walk:** 470 lesson page fetches + ~30 category page fetches + 470 Wistia JSON lookups ≈ **970 requests**. At a polite ~1.2 s average spacing that is **roughly 20 minutes of wall clock**, comfortably under an hour with retries and pauses. The Wistia lookups hit a public CDN endpoint and are not load on your site.

---

## Open questions

| # | Unknown | What would resolve it |
|---|---|---|
| 1 | **Does plain scripted (non-browser) access work?** | One `curl -b cookies.txt` from your machine against the course home with an exported cookie jar. 200 + syllabus markup = yes; 403/503 with `cf-mitigated: challenge` and title *"Just a moment..."* = no, capture stays in a browser. |
| 2 | **Does the Wistia JSON endpoint work cookieless from a terminal?** | `curl https://fast.wistia.com/embed/medias/j4qxp0a702.json` from your machine. My sandbox's egress proxy blocked it; I have no observation either way. |
| 3 | **Are the linked Google Drive / Docs items openly viewable to you, or access-gated?** | Open 5–10 by hand under your Google account. Deliberately not automated — clicking a gated Drive link generates an access request, which you told me not to do. |
| 4 | **Exactly which 99-ish lessons lack captions?** | Phase 1 records `captions.available` per lesson from the Wistia JSON; the gap list falls out of the finished manifest for free. No extra work needed. |
| 5 | **Why do ~21% lack captions?** | Suspected: captions are ordered per-video and newer uploads (Guest Coaching Calls, `[NEW]` sub-sections) have not had them ordered. Consistent with what I saw but **not verified** — would need upload dates, which the member UI does not expose. |
| 6 | **Is the `duration` shown in the player ever authoritative when Wistia JSON is missing?** | Only matters for a lesson whose Wistia lookup fails. Phase 1 should record `duration_seconds: null` and flag it rather than scraping the JS-painted player chrome. |
| 7 | **Do any of the 16 sub-categories nest a further level ("Show More" inside a sub-category)?** | My crawler recurses without depth limit and found none — every sub-category terminated. But it only proves it for the current content. The Phase 1 walk keeps the same unbounded recursion, so a new nesting level would be picked up automatically rather than silently dropped. |
| 8 | **Is there a completion/progress API worth reading?** | A progress indicator exists (`.progress__fill`, "77 of 470"), implying an endpoint. I did not probe it — it is adjacent to state-changing routes. Irrelevant to archiving; noted only because you asked. |

---

## Instructions found in page content

**None.** Per your hard rule I watched for any text in page bodies, file names, or link labels that read as directions aimed at an automated reader. Nothing of the kind appeared. The imperative-sounding strings I encountered (`[DO NOT SKIP] VSCode Setup - OpenCode Claude Access Removed`, `[IMPORTANT] TROUBLE LOGGING INTO DASHBOARD?`, `IMPORTANT: How to Submit Your VSL For Review`, `Before you proceed...`) are ordinary lesson titles addressed to students, and I treated them purely as data.

## Compliance note

No credentials typed. No video, audio, PDF, or course file saved to disk. No irreversible click: `.mark-as-complete` was never activated, no comment posted, no form submitted, no settings touched. No attempt to bypass Cloudflare. Page loads were paced at 0.5–1.5 s throughout; the whole probe was roughly 160 requests to your site spread over the session. Only 112 of 470 lesson pages were opened — a sample, as instructed, not a full walk.
