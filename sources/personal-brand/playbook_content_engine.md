# Playbook: content engine (content-led outbound), 12-01

Tyler, 12-01: "focus on as much content and videos as possible, and have the fleet run outbound with content and funnelling back to content." Rebrand later. The fleet's live plan: ~chief-of-staff/clients/tyler-profile/brand/content-engine.md on Ra.

## Copied exactly from
| Piece | Creator | What we copy (source) |
|---|---|---|
| Volume: one take → many pieces | **GaryVee content model** (garyvaynerchuk.com, "The GaryVee Content Strategy") | the reverse pyramid: one pillar video a day (his daily vlog / keynote) → micro content cut from it on every platform → each micro piece drives back to the pillar. His team: one keynote → 30+ pieces. |
| Outbound that carries content | **Nick Saraev** (Upwork Loom; kit `saraev-upwork-loom`) + **Fazio** (owned `copy-fazio`) | a short personal video in every proposal and cold message; the video opens on their ask in their words. |
| Content as one of the core lead sources, with a CTA on every piece | **Alex Hormozi, $100M Leads** (acquisition.com/books) | the Core Four: warm outreach, cold outreach, content, paid ads; every piece of content carries one call to action; outreach and content feed each other. |
| Hub and spoke, templated | **Justin Welsh, Content OS** (learn.justinwelsh.me/the-content-os) | one hub piece a week → 6-12 spokes; a winner becomes a template; scheduled in advance. |

## The machine (daily)
1. **Take (Tyler, the only human step).** One take a day, on Eagle Live's teleprompter, one of: a Hussein deep dive
   (tyler-youk/videos-hussein.md) or a 100 Seconds / Pharaoh Report (pharaoh/videos-1-5.md), plus the one-shot VSLs he is
   already recording. Uploaded to the take inbox.
2. **Cut (fleet).** The clipper (`net/brand/youtube/clipper/clip.py`) cuts every take into 3-5 vertical Shorts and 1
   horizontal edit; captions burned in; each clip starts on the end state (brand-plan §7). GaryVee target: 10+ pieces per take.
3. **Publish (fleet).** Long edit → PharaohLive (Pharaoh videos) or tyleryouk.com/writing page (Tyler deep dives); Shorts →
   YouTube Shorts; the same clip as a native LinkedIn video on Tyler's profile with a Welsh hook post. Every description:
   the one CTA and the next video ("watch next").
4. **Outbound (fleet).** Every founder one-shot and Upwork proposal carries a video: its own VSL first; else the nearest
   matching deep dive or 100 Seconds clip (picked by the job's stack: monitoring → exporter video, agents → dispatch or
   Eagle Eye, voice/calls → Eagle Live). The message links the video in line 1 (kit `vsl-mohamed-first-sentence`).
5. **Funnel back.** Every video ends on one CTA (Book a call, tyleryouk.com/call, for Tyler; the module repo + "watch
   next" for Pharaoh); every reply is carried to a paid invoice by the reply-to-paid jobs (UTO-4076).
6. **Score (fleet, nightly).** Takes recorded, pieces published, outbound sent with a video, replies, calls booked, cash
   (december-cash). The template of any clip over the median gets reused (Welsh).

## Volume floor
1 take a day → 1 long + 3-5 Shorts + 1 LinkedIn post = 5-7 pieces a day, 35-50 a week; every outbound message carries one.

## Handle-first identity (the later rebrand): poteto
- **GitHub github.com/poteto** (account since 2012-01-30; 21,078 followers; 85 public repos). Display name is lowercase
  "lauren", no surname; bio "▼・ᴥ・▼ Software Engineer @xai-org & @react compiler core team". A mascot glyph, the handle,
  the work. (Her May 2026 post says she joined Cursor at the end of March 2026; the GitHub bio names @xai-org. The two
  conflict; recorded as found.)
- **X @poteto.** Long posts under the handle only: "How I use Cursor" introduces pstack, her open skills plugin
  (`/poteto-mode`, `/how`, `/why`, `/architect`, `/unslop` ...) in the cursor/plugins repo and the Cursor Marketplace. The
  post gives no real name; background is told as roles ("At Meta ...", "As a former engineering manager ...").
- **The artifacts carry the handle:** hiring-without-whiteboards (53,775 stars), conference summary repos (ElixirConf
  2016, RustConf 2020, EmberConf 2016), skills repos `how` (1,036) and `noodle` (786). The handle is the namespace:
  `poteto/noodle`, `/poteto-mode`.
- **Talks and teams under the handle:** React Compiler core team; her own skill is literally named after the handle.
- **How it was kept:** one handle everywhere for 14 years, the name used sparingly and never as the brand, every useful
  thing published under the handle, and the work (not a bio) as the proof.

