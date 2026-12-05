---
artifact_type: note
role: auth_recipes
status: active
version: 1.0
tenant: personal
created: "2026-09-10"
updated: "2026-09-10"
tags: [auth, reference]
---

<!--
EXEMPT from `_framework/guards/check-no-course-identity.sh`. Every other file under
_system/scripts/ and _system/skills/ is forbidden from naming a specific course, publisher,
platform, or vendor in a structural position — identity is a config VALUE there, never structure.
This file is different in kind: it is a lookup table of platform conventions, and naming
real-world platforms is its entire purpose (see framework README §5, "a lookup table of platform
conventions is a different thing and is legitimate"). Nothing below should be read as this
framework depending on any specific platform; it is reference material for whichever platform
THIS course happens to use.
-->

# Auth Recipes

How to get the session credential the pipeline needs, for the operator's own paid account, on
whatever platform this course lives on.

## What this is (and isn't)

This is ordinary authenticated self-service access: you already pay for this course, you are
logged into it in your own browser right now, and this is about capturing that same session so a
script on your own machine can fetch pages, assets, and video you're already entitled to see — for
personal offline study. It is not account sharing, not credential theft, and not circumventing a
paywall you haven't paid. If you can't currently see the content logged in through a normal
browser, nothing here changes that, and it shouldn't.

## Standing constraints

These apply regardless of platform. They are not suggestions.

- **Never hand a password to a script.** No pipeline script accepts a username or password, and
  none should ever be added. The only credential that ever touches disk or an environment variable
  is a **session cookie** exported from a browser where you already completed a normal login.
- **Prefer a Netscape-format `cookies.txt` jar over pasting a raw `Cookie:` header.** A jar records
  each cookie's own domain, path, and expiry; a single pasted header string collapses all of that
  into one opaque blob that a tool can't reason about. `auth.cookie_jar_path` in
  `course.config.json` is where a jar goes; `auth.cookie_env_var` is for the (secondary, lower-
  fidelity) raw-header form some direct-HTTP requests need — see the recipe below.
- **Cookies expire. Refresh and re-run; don't fight to extend a session.** Every pipeline phase is
  skip-if-exists, so re-exporting a fresh cookie and re-running with `--force` on the handful of
  lessons that failed costs minutes. Trying to keep one session alive indefinitely (long-lived
  tokens, keep-alive pings, etc.) is effort spent fighting the platform instead of just asking your
  browser for a new cookie.
- **If a platform challenges the script, go back to the real browser — don't try to pass the
  challenge programmatically.** A CAPTCHA, a Cloudflare interstitial, or any other bot check that
  fires for the script but not for you in a normal tab means the platform noticed the request
  wasn't a browser. The fix is to fetch that specific thing (a page, a file, a video) through the
  real, already-authenticated browser instead, not to defeat the check in code.
- **Never commit a cookie jar.** It is a live credential, not a fixture. The skeleton's
  `.gitignore` excludes cookie jars and any `.env`-style file holding one — keep it that way, and
  don't force-add one to get around it.

## Generic recipe

This works on any platform, including ones not named below — it's the fallback when nothing
platform-specific applies.

1. **Log into the course normally**, in your everyday browser, on the account you pay for.
2. **Export a cookie jar** (preferred, used by the media downloader):
   - Install a "cookies.txt" / "Get cookies.txt LOCALLY"–style browser extension, and while on a
     page of the course, export cookies for that domain to a Netscape-format file.
   - Or, by hand: DevTools → **Application** tab (Chrome/Edge) or **Storage** tab (Firefox) →
     **Cookies** → the course's origin. Copy each cookie's name, value, domain, path, and expiry
     into a Netscape `cookies.txt` (seven tab-separated fields per line; one line per cookie).
   - Save the file somewhere under this corpus that is already gitignored (e.g.
     `_system/cookies.txt`) and set `auth.cookie_jar_path` in `course.config.json` to that path.
3. **Set the raw-header env var** (used by any script doing a plain HTTP fetch rather than going
   through the media downloader):
   - DevTools → **Network** tab → reload the page → click any request to the course's domain →
     **Headers** → **Request Headers** → copy the full `Cookie:` value.
   - `export <name-from-auth.cookie_env_var>="<paste>"` in the shell you'll run the pipeline from.
     The default name is `COURSE_COOKIE`, but always check `auth.cookie_env_var` in
     `course.config.json` — a script reads whatever name is configured there, never a hardcoded
     one (§5 of the framework README).
4. **Copy the Referer and User-Agent too.** Some platforms and video hosts check these alongside
   the cookie. From the same Network-tab request, copy the `Referer` into `auth.referer` and the
   `User-Agent` into `auth.user_agent` in `course.config.json`.

## Platforms worth knowing

A starting point, not a promise — session-cookie names in particular change across platform
versions and are frequently not documented at all. When in doubt, the generic recipe above (read
whatever cookie DevTools actually shows you) is always correct; treat this table as a shortcut,
not an authority.

| Platform / host | Kind | Session cookie(s), if documented | Bot protection | Notes |
|---|---|---|---|---|
| Kajabi | course platform | App session cookie, Rails-style; exact name not consistently documented across tenants — confirm in DevTools | Commonly fronted by Cloudflare (varies by site) | Runs on the creator's own domain or a `*.mykajabi.com` subdomain |
| Teachable | course platform | App session cookie, Rails-style; not consistently documented — confirm in DevTools | Often Cloudflare | School lives on its own subdomain |
| Thinkific | course platform | App session cookie, Rails-style; not consistently documented — confirm in DevTools | Often Cloudflare | Similar shape to Teachable |
| Podia | course platform | Not consistently documented — confirm in DevTools | Varies | |
| Circle | community/course platform | App session cookie; not consistently documented — confirm in DevTools | Often Cloudflare | Some courses live inside a Circle community rather than a dedicated LMS |
| Skool | community/course platform | Not consistently documented — confirm in DevTools | Has anti-automation measures; be conservative with request rate | |
| Udemy | course platform | `access_token`, `client_id` — referenced by long-running open-source Udemy downloader projects, so reasonably well known | Significant anti-scraping | Some Udemy video is DRM-encrypted; if so, no cookie fixes that — it's a hard wall outside this pipeline's scope, not an auth problem |
| WordPress / LearnDash-style membership sites | course platform | `wordpress_logged_in_<hash>`, `wordpress_sec_<hash>` — core WordPress, publicly documented | Varies widely (often none; sometimes Cloudflare/Sucuri on the host) | Self-hosted, so behavior depends entirely on the individual site's setup |
| Vimeo | video host | `vuid` (Vimeo User ID) is documented in Vimeo's own cookie policy; private/domain-restricted embeds may also need a member session cookie — confirm on the actual embed | Rate limiting more than challenge pages, in most cases | Private/password videos usually also require the embedding page's `Referer` |
| Wistia | video host | Usually none — Wistia typically gates by embed **domain/Referer matching**, not login | Uncommon | This is why `auth.referer` exists as its own config field, separate from the cookie |
| YouTube (unlisted / members-only) | video host | Governed by the operator's Google account session (`SID`, `HSID`, `SSID`, `APISID`, `SAPISID` — Google's own documented cookie set) | Can challenge automated clients | This is a much broader-scoped credential than a course cookie — export only youtube.com/google.com cookies into the jar, and prefer a secondary Google account over your primary one if the course allows it |
| Loom | video host | Not consistently documented — confirm in DevTools | Often Cloudflare | |
| Mux | video infrastructure | Not a login surface — playback normally uses short-lived signed URLs, not a session cookie | N/A | If a course uses Mux, the manifest's `direct_url` must stay null (signed); the real fix is fetching promptly in Phase 4, not holding a cookie longer |

## Troubleshooting

Symptoms you'll actually see, mapped to their real cause and the fix — in the order you're likely
to hit them.

**An "asset" or "video" file, once downloaded, is actually an HTML page when you open it.**
*Diagnosis:* the request returned a login page, an error page, or an interstitial instead of the
real file — almost always an expired or missing cookie, or (for assets) a signed URL that was
already stale by the time it was fetched. *Fix:* refresh the cookie per the recipe above and
re-run with `--force` on the affected lessons. Remember asset URLs in the manifest are `null` by
design (§ the framework README on portable contracts) — Phase 5 must re-harvest a fresh URL with a
live cookie, never reuse one saved earlier.

**The response is suspiciously small** — a few hundred bytes or KB where a real video/audio file
should be tens or hundreds of MB. *Diagnosis:* same root cause as above; error and login pages are
small, real media is not. *Fix:* same as above. Worth adding a minimum-size sanity check in the
download step itself so this fails loudly instead of silently saving a login page as `video.mp4`.

**The response has a `cf-mitigated` header (or you otherwise land on a Cloudflare challenge
page).** *Diagnosis:* Cloudflare flagged the script's request pattern as automated and is
challenging it rather than serving content. *Fix:* per the standing constraint above, do not try
to solve the challenge in code. Load the same URL in the real, logged-in browser instead — that
passes the challenge and often refreshes the session enough for the next scripted request to work,
or re-export the cookie/jar afterward. Also slow down (`media.sleep_between_downloads_seconds`);
this is frequently triggered by request bursts, not by the cookie itself.

**The request redirects to a login/sign-in page.** *Diagnosis:* the cookie wasn't sent, is
expired, or the platform is also checking a header (Referer, User-Agent) that doesn't match what
it expects alongside the cookie. *Fix:* re-export a fresh cookie. Then, in DevTools, compare the
real browser request's `Referer` and `User-Agent` against `auth.referer` / `auth.user_agent` in
`course.config.json` and correct any mismatch.

**A 403 that your browser never gets for the exact same URL.** *Diagnosis:* fingerprinting beyond
the cookie — a User-Agent that doesn't look like a browser, missing ordinary browser headers, an
unusual client signature, or a request cadence that reads as automated even with a valid session.
*Fix:* copy the browser's real User-Agent into `auth.user_agent` and slow the request rate down. If
the 403 persists even once headers genuinely match, that's the platform's bot detection operating
on the transport itself, not on your credentials — the reliable answer is to capture that
particular file through the real browser rather than continuing to fight the script against it.
