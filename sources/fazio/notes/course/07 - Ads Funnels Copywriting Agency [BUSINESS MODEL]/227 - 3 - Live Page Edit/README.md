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
  lesson_number: 227
  module: "Ads/Funnels/Copywriting Agency [BUSINESS MODEL]"
  position_in_module: 17
  title: "3 - Live Page Edit"
  duration: "31:05"
  duration_seconds: 1865
  video_host: wistia
  media_id: v6x0wpqzh7
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158354623/posts/2190570591"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[226 - 2 - Basic Landing Page Elements & Settings]]"
  - "[[228 - 4 - Quick Page from Scratch]]"
display_name: 3 - Live Page Edit
summary: "A live, button-by-button walkthrough of the ClickFunnels 2.0 page editor on a real client page: sections/rows/elements hierarchy, text and button styling, video embeds, input fields, and the desktop-first, duplicate-for-mobile workflow."
module_dir: "07 - Ads Funnels Copywriting Agency [BUSINESS MODEL]"
prev: "[[226 - 2 - Basic Landing Page Elements & Settings]]"
next: "[[228 - 4 - Quick Page from Scratch]]"
tags: [ai-assisted-agency, client-ascension, clickfunnels, page-builder, mobile-optimization]
---

# 227 - 3 - Live Page Edit

## TL;DR

A live, button-by-button walkthrough of the ClickFunnels 2.0 page editor on a real client page: sections/rows/elements hierarchy, text and button styling, video embeds, input fields, and the desktop-first, duplicate-for-mobile workflow. Watch it for the click paths; this note covers the settings and reasoning.

## What This Lesson Teaches

After this lesson you can navigate ClickFunnels' editor confidently: add and style sections/rows/elements, distinguish overriding one element from editing the shared style sheet, wire up buttons and forms correctly (including the redirect-override trap), and build a page that looks clean on both desktop and mobile without one layout compromising the other.

## The Play

1. Internalize the hierarchy: **Sections** contain **Rows**, Rows contain **Elements** (headline, sub-headline, paragraph, bullet list, image, video, audio, etc.).
2. Add a section: choose Blank, a pre-built template, or Universal/Flex (a more flexible, movable section type, used rarely).
3. Pick the row layout: 1–6 columns, or Flex. Most pages use 1–3 columns; 6-column rows suit icon lists or bullet grids.
4. Add elements into the row, then open each element's **Settings** panel to configure it.
5. Style text: margin/padding, bold/italic/underline/strikethrough, hyperlink (with a separate hyperlink color), font, weight, letter spacing, line height, text casing, decoration, text shadow, and an optional icon before/after the text.
6. Decide override scope: hitting **Override** changes only that one element; editing via **Edit Style** changes the client's shared style sheet everywhere it's applied — know which one you mean to touch.
7. Set device visibility per element/section: Desktop only, All, Mobile only, Hide, or Remove.
8. Build the entire page on **desktop first**, complete it, then switch to the mobile view and optimize there — don't design both at once.
9. Where mobile can't be fixed without breaking desktop, **duplicate the section**, mark one copy Desktop only and the other Mobile only, and edit them independently.
10. Embed video (Wistia by default, YouTube as an alternative): autoplay off, lazy-load on if load time is slow, then style with border, corner radius, and shadow.
11. Set button actions: **Go To** a URL, or **Submit Order/Form**; check **Enable Redirect Override** if the button should send the user somewhere other than the funnel's default next step after form submission.
12. Configure input fields (full name, first/last name, email, phone, address, or Custom Type) — set label style, required toggle, and for dropdowns, custom option strings.
13. To actually preview form behavior you must make the page live — there's no live preview for it in editor mode.

## Tools & Stack

- **ClickFunnels 2.0** — the page-building/funnel platform this entire lesson is a tour of.
- **Wistia** — default video embed host used on client pages; YouTube is the fallback.

## Scripts / Templates / Prompts

Custom dropdown field example shown live (a business-owner qualifier field):

```text
Question: Are you a business owner
Options: Yes / No, I am not
```

The instructor's warning: the option string itself is the value automations receive downstream, so it cannot contain spaces — use a compact string, not natural sentence formatting, if you plan to branch automations on it.

## Numbers & Benchmarks

- **Line height default ~125–135%** on multi-line headlines — the instructor calls this "kind of weird" and manually resets it to **~105–110%** on most headline elements.
- **Background image overlay ~93% black alpha** — used over a client's background photo so it fades enough to keep text readable while the image is still faintly visible.
- **1–6 column row options** — six is reserved for icon lists/bullet grids; most content sections use one to three columns.

## Pitfalls

- **Autoplay on video** — the instructor never enables it, calling it "annoying" when sound starts immediately on page load.
- **Trying to make one layout serve both breakpoints** — designing on desktop then just squeezing it for mobile "looks terrible most of the time"; independent, duplicated desktop-only/mobile-only sections are the fix, not a global compromise.
- **Editing the shared style sheet by mistake** — hitting "Edit Style" instead of "Override" changes every element on the page (and other pages) using that style, not just the one you meant to adjust.
- **Forgetting Enable Redirect Override** — with a Submit Form button, the page silently advances to the funnel's built-in next step instead of the client's actual desired destination unless this is checked and a URL is set.
- **Spaces in custom dropdown option values** — breaks downstream automation logic that reads the raw string.

## Related Lessons

- [[226 - 2 - Basic Landing Page Elements & Settings]] — the lesson just before this one; covers foundational element settings this lesson builds on.
- [[228 - 4 - Quick Page from Scratch]] — the lesson just after this one; applies these editor mechanics to building a page from nothing.

## Resources / Links

**Links**
- [https://www.clickfunnels.com/signup-flow?aff=2bc65466-a90d-4de5-a42b-fdfba4445d77](https://www.clickfunnels.com/signup-flow?aff=2bc65466-a90d-4de5-a42b-fdfba4445d77)

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158354623/posts/2190570591._
