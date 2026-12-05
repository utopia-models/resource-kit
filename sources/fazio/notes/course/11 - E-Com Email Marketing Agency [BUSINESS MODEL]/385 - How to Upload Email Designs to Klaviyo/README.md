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
  lesson_number: 385
  module: "E-Com Email Marketing Agency [BUSINESS MODEL]"
  position_in_module: 36
  title: "How to Upload Email Designs to Klaviyo"
  duration: "21:53"
  duration_seconds: 1313
  video_host: wistia
  media_id: c7187z4quv
  source_url: "https://learn.clientascension.com/products/ai-assisted-agency/categories/2158294144/posts/2190344263"
transcript: "[[transcript|Full transcript]]"
references:
  - "[[384 - #1 Tip For Email Design]]"
  - "[[386 - Intro to Deliverability]]"
display_name: How to Upload Email Designs to Klaviyo
summary: A hands-on screen-share of moving a finished Figma email design into a live Klaviyo campaign as sliced images rather than coded HTML, plus one specific trick for keeping an image-heavy email out of spam folders.
module_dir: "11 - E-Com Email Marketing Agency [BUSINESS MODEL]"
prev: "[[384 - #1 Tip For Email Design]]"
next: "[[386 - Intro to Deliverability]]"
concepts: ["[[Figma]]", "[[GoHighLevel]]", "[[Klaviyo]]"]
tags: [ai-assisted-agency, client-ascension, model-ecom-email, klaviyo, figma, deliverability]
---

# 385 - How to Upload Email Designs to Klaviyo

## TL;DR

A hands-on screen-share of moving a finished Figma email design into a live Klaviyo campaign as sliced images rather than coded HTML, plus one specific trick for keeping an image-heavy email out of spam folders. Watch the full video for the live Figma slicing and Klaviyo drag-and-drop mechanics; this note captures the reasoning, settings, and numbers.

## What This Lesson Teaches

After this lesson you can turn any Figma email layout into a working Klaviyo campaign built entirely from exported images, each carrying its own click link, while keeping file sizes small and avoiding the deliverability penalty plain image-stack emails usually carry.

## The Play

1. In Figma, use the slice tool to cut the design into separate pieces — one slice per element that needs its own link (logo, each product block), never one giant slice for the whole email, since a single image can only hold one link.
2. Keep each slice's height modest — roughly 600–700px, 800px as an upper limit — so the exported file doesn't balloon.
3. Export every slice at 2x scale so it stays sharp on high-resolution screens, and choose JPEG over PNG for a smaller file.
4. Name each export clearly (e.g., logo, product slices in order) so the upload order in Klaviyo is easy to follow.
5. Run the exported batch through iloveimg.com's image compressor before uploading — this shrinks the files dramatically with no visible quality loss.
6. In Klaviyo, create the campaign, pick the list, then build the email as a blank drag-and-drop template rather than starting from a prebuilt one.
7. Drag in an image block per slice, upload the compressed files in the same order as the design, and add alt text to each (optional, but shown for accessibility/fallback).
8. Attach the correct link to each image block individually — homepage on the logo, each product's page on its own block.
9. Add a text block in the footer, paste in a large chunk of real body copy (the instructor pulls his from his own site), then shrink the font to roughly size 5, tighten line spacing to about 10, and set the font color to match the background so it's invisible to the reader.
10. Send a test email to yourself before sending live — check that every image renders, every link points where it should, and the layout matches the Figma file.

## Tools & Stack

- **Figma** — source design tool; slice tool used to cut the layout into individually exportable, individually linkable image pieces.
- **iloveimg.com** (compress-image tool) — third-party web compressor used after export to cut image file sizes before upload.
- **Klaviyo** — destination ESP; campaign builder's drag-and-drop email editor is used to assemble the sliced images into a live template with per-image links and a text block.

## Numbers & Benchmarks

- **~600–800px max slice height** — the instructor's ceiling for a single Figma slice before export, to keep individual image file sizes manageable; he leans toward 600–700px as the more comfortable range.
- **2x export scale** — his standard export multiplier for every slice, to avoid grainy images on higher-resolution displays.
- **~3MB → ~600KB** — the file-size drop he demonstrates for one batch of slices after running them through iloveimg.com's compressor.
- **~5pt font / ~10 line height** — the settings used to shrink the hidden footer copy small enough to be visually unreadable while still present in the HTML.
- **"I consistently get 60% opens"** — the open rate the instructor attributes to this format; no sample size, list type, or measurement window is given, so treat it as an anecdotal reference point rather than a benchmark.

## Pitfalls

- **One link per image** — a single large slice covering multiple clickable sections can only carry one destination URL; every clickable region needs its own slice and its own image block.
- **Oversized slices/exports** — big image files slow the email's load time in the recipient's inbox and read as heavier, more promotional payloads to inbox providers.
- **Skipping compression** — 2x JPEG exports straight out of Figma are much larger than they need to be; uploading them uncompressed undoes the file-size work the slicing was meant to protect.
- **All-image emails with zero real text** — a design built purely from images with no HTML text can read as purely promotional to inbox filters; the instructor treats this as the format's main deliverability risk and addresses it with the hidden-text footer trick.

## Related Lessons

- [[384 - #1 Tip For Email Design]] — the lesson just before this one in sequence.
- [[386 - Intro to Deliverability]] — the lesson just after this one; picks up directly on the deliverability concern this lesson's hidden-text trick is meant to address.

---

_Synthesized from transcript on 2026-09-10. Source: https://learn.clientascension.com/products/ai-assisted-agency/categories/2158294144/posts/2190344263._
