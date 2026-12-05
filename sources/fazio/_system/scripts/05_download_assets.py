#!/usr/bin/env python3
"""Phase 5 — Download assets (worksheets/PDFs/slides/etc.) attached to each lesson.

Most course platforms mint short-lived, signed, or session-scoped download URLs — they
expire long before a multi-hour pipeline run gets around to using them. So the manifest
NEVER carries those URLs; it carries metadata only (`title`, `filename_hint`, `size_hint`,
`url: null`). This script re-visits each lesson's page at download time with a live session
cookie, harvests fresh download links out of the freshly-rendered HTML, and matches them
back to the manifest's asset list by title-word overlap.

If a manifest asset DOES carry a non-null `url`, that platform serves durable asset links —
skip the page re-visit entirely and fetch it directly (see the manifest schema's note on
`assets[].url`).

Auth comes entirely from course.config.json (never hardcode a vendor here):
  - `auth.cookie_env_var`   name of the env var holding a raw `Cookie:` header value
                            (read via Config.cookie_header(); default var name is COURSE_COOKIE)
  - `auth.cookie_jar_path`  alternative: a Mozilla/Netscape cookies.txt file (overridable
                            with --cookie-jar for a one-off run without editing the config)
  - `auth.referer`          sent as the Referer header (usually the course origin)
  - `auth.user_agent`       sent as the User-Agent header (null = urllib's own default)

Link harvesting is vendor-agnostic by design: we don't regex-match one platform's URL shape
(e.g. a specific `?sldownload=` querystring). Instead we harvest every anchor on the page and
keep the ones whose href looks like a file download — see DOWNLOAD_EXTENSIONS and
DOWNLOAD_QUERY_PARAM_HINTS below, the one place this pattern list lives. Extend those
constants for a new platform; do not add a second harvesting regex.

Challenge detection: some platforms sit behind Cloudflare (or similar) and a scripted,
cookie-only request gets served an interstitial instead of the file. We detect that (a
`cf-mitigated` response header, an HTML response where a binary was expected, or a
suspiciously small HTML body) and log a clear diagnosis instead of silently saving a
challenge page as if it were the asset. We do NOT retry, rotate headers, or otherwise try to
defeat the challenge — that's the operator's job, done once, by hand, from a logged-in
browser tab. Challenged assets are counted separately from generic failures.

Resumable: skips any asset whose target filename already exists (use --force to redo).

Usage:
  export COURSE_COOKIE='sessionid=...; other=...'   # or whatever auth.cookie_env_var names
  python 05_download_assets.py
  python 05_download_assets.py --only "07 - Some Lesson Title"
  python 05_download_assets.py --dry-run --verbose
"""
from __future__ import annotations

import argparse
import atexit
import logging
import re
import sys
import urllib.error
import urllib.request
from html import unescape
from pathlib import Path
from urllib.parse import parse_qs, urljoin, urlsplit

from _common import (
    Config,
    NoteLayout,
    PhaseLock,
    add_common_args,
    configure_logging,
    iter_lessons,
    load_manifest,
    note_dir,
    print_todo,
    resolve_paths,
    should_skip,
)


# ---------------------------------------------------------------------------
# Vendor-agnostic "is this href a file download?" heuristic.
#
# Extend these two lists for a new platform's link shape. Do NOT add a per-vendor regex
# elsewhere in this file — every platform we've seen either (a) links straight to a file
# with a recognizable extension, or (b) links to a signed/redirect endpoint whose querystring
# names or values say "download"/"attachment" even when the path extension doesn't (S3
# presigned URLs with `response-content-disposition=attachment...` are the common case here).
# ---------------------------------------------------------------------------

DOWNLOAD_EXTENSIONS = (
    ".pdf", ".doc", ".docx", ".ppt", ".pptx", ".xls", ".xlsx", ".csv", ".txt", ".rtf",
    ".odt", ".ods", ".odp", ".key", ".numbers", ".pages",
    ".zip", ".rar", ".7z", ".tar", ".gz",
    ".mp3", ".wav", ".m4a", ".mp4", ".mov", ".m4v",
    ".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg",
    ".epub",
)

# Substrings checked (case-insensitively) against BOTH the querystring's parameter names and
# their values. "sldownload" is one real-world platform's own param name for this and is
# already covered by the substring "download" — listed anyway so the next maintainer can see
# a concrete example of the shape this is generalizing away from.
DOWNLOAD_QUERY_PARAM_HINTS = ("download", "sldownload", "attachment", "export")


# A generic "any anchor with an href" matcher — single or double quoted, attributes in any
# order. We do not try to fully parse HTML (no external deps allowed here); this is the same
# regex-scraping approach the reference implementation used, just not locked to one site.
ANCHOR_RE = re.compile(
    r'<a\s+[^>]*href=["\']([^"\']+)["\'][^>]*>(.*?)</a>',
    re.IGNORECASE | re.DOTALL,
)


def looks_like_download(url: str) -> bool:
    """True if `url`'s path extension or querystring suggests it triggers a file download."""
    parsed = urlsplit(url)
    if any(parsed.path.lower().endswith(ext) for ext in DOWNLOAD_EXTENSIONS):
        return True
    params = parse_qs(parsed.query.lower())
    haystack = set(params.keys()) | {v for values in params.values() for v in values}
    return any(hint in item for item in haystack for hint in DOWNLOAD_QUERY_PARAM_HINTS)


def expects_binary(filename_hint: str | None) -> bool:
    """Best-effort guess of whether an asset should be a binary file, used only to flag a
    text/html response as a likely bot-challenge page rather than a generic failure. A
    filename with no recognizable "this is a webpage" extension is assumed binary — course
    assets almost never legitimately arrive as a bare HTML fragment."""
    ext = Path(filename_hint or "").suffix.lower()
    return ext not in (".html", ".htm")


# ---------------------------------------------------------------------------
# HTTP
# ---------------------------------------------------------------------------

def build_opener(config: Config, cookie_jar_path: Path | None):
    """Build a urllib opener carrying whatever auth course.config.json describes."""
    if cookie_jar_path:
        import http.cookiejar
        jar = http.cookiejar.MozillaCookieJar()
        jar.load(str(cookie_jar_path), ignore_discard=True, ignore_expires=True)
        opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
    else:
        opener = urllib.request.build_opener()
        cookie_header = config.cookie_header()
        if cookie_header:
            opener.addheaders.append(("Cookie", cookie_header))

    referer = config.get("auth.referer")
    if referer:
        opener.addheaders.append(("Referer", referer))

    user_agent = config.get("auth.user_agent")
    if user_agent:
        # Replace urllib's own default UA rather than sending two User-Agent headers.
        opener.addheaders = [(k, v) for k, v in opener.addheaders if k.lower() != "user-agent"]
        opener.addheaders.append(("User-Agent", user_agent))

    return opener


def fetch_page_html(opener, page_url: str) -> str:
    with opener.open(page_url, timeout=60) as resp:
        return resp.read().decode("utf-8", errors="replace")


def harvest_download_links(html: str, base_url: str) -> list[tuple[str, str]]:
    """Return (absolute_url, anchor_text) for every download-looking anchor on the page."""
    out: list[tuple[str, str]] = []
    for m in ANCHOR_RE.finditer(html):
        href = unescape(m.group(1)).strip()
        if not href or href.startswith("javascript:") or href.startswith("#"):
            continue
        absolute = urljoin(base_url, href)
        if not looks_like_download(absolute):
            continue
        text = re.sub(r"<[^>]+>", "", m.group(2))
        text = re.sub(r"\s+", " ", text).strip()
        out.append((absolute, text))
    return out


def title_match_score(asset_title: str, anchor_text: str) -> int:
    """Crude title-matching: number of shared lowercase words. Used to disambiguate multiple
    downloads on the same page (e.g. 'Me Sheet Blank' vs 'Me Sheet Example'). Proven in the
    reference implementation — kept as-is."""
    a = set(re.findall(r"\w+", asset_title.lower()))
    b = set(re.findall(r"\w+", anchor_text.lower()))
    return len(a & b)


def best_match(asset: dict, candidates: list[tuple[str, str]]) -> tuple[str, str] | None:
    """Pick the candidate anchor that best matches this asset's title."""
    if not candidates:
        return None
    title = asset.get("title") or asset.get("filename_hint", "")
    scored = sorted(candidates, key=lambda c: title_match_score(title, c[1]), reverse=True)
    top_score = title_match_score(title, scored[0][1])
    if top_score == 0:
        logging.warning("No title overlap for '%s' against candidates %s",
                        title, [c[1] for c in candidates])
        return None
    return scored[0]


def diagnose_challenge(resp, data: bytes, expected_binary: bool) -> str | None:
    """Return a short diagnosis if this response looks like a bot-challenge/interstitial page
    rather than the actual asset, else None.

    None of these signals is individually proof by itself — a one-page PDF can legitimately be
    a few KB, and some platforms genuinely wrap a download behind an HTML redirect page. But
    this script has no business trying to solve a CAPTCHA or a JS challenge, so when a signal
    fires we surface it clearly and move on rather than guessing further.
    """
    cf = resp.headers.get("cf-mitigated")
    if cf:
        return f"Cloudflare bot-mitigation header present (cf-mitigated: {cf})"
    content_type = (resp.headers.get("Content-Type") or "").lower()
    if expected_binary and "text/html" in content_type:
        return f"expected a binary file but received Content-Type: {content_type or '(none)'}"
    if "text/html" in content_type and len(data) < 4096:
        return f"small ({len(data)}-byte) HTML response — looks like a login/challenge page"
    return None


def download_to_disk(opener, url: str, target: Path, binary_expected: bool, dry_run: bool,
                     referer: str | None = None) -> str:
    """Fetch `url` and write it to `target`. Returns 'downloaded', 'challenged', or 'failed'.

    `referer` overrides the opener's configured Referer for THIS request. That matters: several
    platforms gate a download route on the Referer being the specific lesson page the file belongs
    to, and reject the site root with a bare 403 that carries no challenge header and so looks like
    an auth failure. Measured on a real course — the identical request 403s with the site root and
    302s to a presigned URL with the lesson page.

    Deliberately does not retry or rotate headers on a challenge — see module docstring.
    """
    if dry_run:
        logging.info("DRY-RUN would download %s -> %s", url, target)
        return "downloaded"
    req = urllib.request.Request(url)
    if referer:
        req.add_header("Referer", referer)
    try:
        with opener.open(req, timeout=120) as resp:
            data = resp.read()
            diagnosis = diagnose_challenge(resp, data, binary_expected)
    except urllib.error.URLError as e:
        logging.error("[%s] download failed: %s", target.name, e)
        return "failed"

    if diagnosis:
        logging.warning(
            "[%s] %s. This looks like a bot challenge, not your file — capture this asset "
            "from the logged-in browser instead (open the lesson page, click the download "
            "link yourself, save it to: %s).",
            target.name, diagnosis, target,
        )
        return "challenged"

    if len(data) < 1024:
        logging.warning(
            "[%s] response is only %d bytes but doesn't look like a challenge page; "
            "saving anyway — verify it manually.", target.name, len(data),
        )

    target.write_bytes(data)
    logging.info("[%s] saved %d bytes", target.name, len(data))
    return "downloaded"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0].strip())
    add_common_args(parser)
    parser.add_argument(
        "--cookie-jar", type=Path, default=None,
        help="Mozilla/Netscape cookies.txt path, overriding auth.cookie_jar_path in course.config.json.",
    )
    args = parser.parse_args()
    resolve_paths(args)
    configure_logging(args.verbose)

    config = Config.load(args.config)
    cookie_jar_path = args.cookie_jar
    if cookie_jar_path is None:
        configured_jar = config.get("auth.cookie_jar_path")
        cookie_jar_path = Path(configured_jar) if configured_jar else None

    # --list-todo is a read-only query answered from the filesystem. It must not require the
    # prerequisites a real run needs (a session cookie, a model id) — an agent asks what is
    # left BEFORE setting those up, and a worklist query that errors out is one nobody uses,
    # which puts us straight back to hand-written lists.
    if not (cookie_jar_path or config.cookie_header()) and not args.list_todo:
        cookie_env_var = config.get("auth.cookie_env_var", "COURSE_COOKIE")
        logging.error(
            "No cookie source. Set $%s in the environment, set auth.cookie_jar_path in "
            "course.config.json, or pass --cookie-jar.", cookie_env_var,
        )
        return 2

    opener = build_opener(config, cookie_jar_path)
    manifest = load_manifest(args.manifest)
    layout = NoteLayout(args.corpus_root, config, manifest)
    lessons = list(iter_lessons(manifest, only=args.only, config=config))
    if args.list_todo:
        return print_todo(
            lessons,
            lambda ls: note_dir(args.corpus_root, ls.slug, layout)
            / (ls.assets[0].get("filename_hint") if ls.assets else "__none__"),
            phase="P5 assets", applies=lambda ls: bool(ls.assets))

    lock = PhaseLock(args.corpus_root, "P5 assets").__enter__()
    atexit.register(lock.__exit__, None, None, None)

    stats = {
        "downloaded": 0, "skipped": 0, "failed": 0, "challenged": 0,
        "no_assets": 0, "page_fetch_failed": 0, "no_match": 0,
    }

    for lesson in lessons:
        if not lesson.assets:
            stats["no_assets"] += 1
            continue

        ndir = note_dir(args.corpus_root, lesson.slug, layout)
        ndir.mkdir(parents=True, exist_ok=True)

        # Split into assets the manifest already gave us a durable URL for (no page re-visit
        # needed) vs. assets that need fresh links harvested from the live page.
        direct: list[tuple[dict, Path]] = []
        needs_harvest: list[tuple[dict, Path]] = []
        for asset in lesson.assets:
            filename = asset.get("filename_hint") or "asset"
            target = ndir / filename
            if should_skip(target, args.force):
                logging.debug("[%s/%s] exists, skip.", lesson.slug, filename)
                stats["skipped"] += 1
                continue
            (direct if asset.get("url") else needs_harvest).append((asset, target))

        for asset, target in direct:
            # A stored URL may legitimately be SITE-RELATIVE. Some platforms expose a durable
            # application route (e.g. "/courses/downloads/<id>/<slug>") that redirects to a
            # short-lived presigned CDN URL — the route is the durable thing worth storing, and
            # it is the relative form that appears in the page markup.
            #
            # Resolve against the lesson's own page URL rather than a configured origin: the
            # lesson URL is already in the manifest, is guaranteed to share the course's scheme
            # and host, and needs no extra config key. urljoin() leaves an absolute URL
            # untouched, so this is safe for both forms.
            asset_url = urljoin(lesson.source_url or "", asset["url"])
            # Referer must be the LESSON PAGE, not the site root: platforms commonly gate a
            # download route on it and return a bare 403 otherwise (no challenge header, so it
            # is easily misread as an auth failure).
            result = download_to_disk(opener, asset_url, target,
                                      expects_binary(target.name), args.dry_run,
                                      referer=lesson.source_url)
            stats[result] += 1

        if not needs_harvest:
            continue

        logging.info("[%s] page-fetch %s (%d asset(s) need fresh link(s))",
                     lesson.slug, lesson.source_url, len(needs_harvest))
        try:
            html = fetch_page_html(opener, lesson.source_url)
        except Exception as e:
            logging.error("[%s] page fetch failed: %s", lesson.slug, e)
            stats["page_fetch_failed"] += 1
            stats["failed"] += len(needs_harvest)
            continue

        candidates = harvest_download_links(html, lesson.source_url)
        logging.debug("[%s] found %d download-looking anchor(s): %s",
                      lesson.slug, len(candidates), [c[1] for c in candidates])

        for asset, target in needs_harvest:
            match = best_match(asset, candidates)
            if not match:
                logging.error("[%s] couldn't match asset '%s' to any download link on the page",
                              lesson.slug, asset.get("title") or asset.get("filename_hint"))
                stats["no_match"] += 1
                stats["failed"] += 1
                continue
            url, anchor_text = match
            logging.info("[%s] matched '%s' -> '%s'", lesson.slug,
                         asset.get("title") or asset.get("filename_hint"), anchor_text)
            result = download_to_disk(opener, url, target, expects_binary(target.name),
                                      args.dry_run, referer=lesson.source_url)
            stats[result] += 1

    logging.info(
        "Phase 5 done. downloaded=%d skipped=%d challenged=%d failed=%d no_match=%d "
        "page_fetch_failed=%d lessons_without_assets=%d",
        stats["downloaded"], stats["skipped"], stats["challenged"], stats["failed"],
        stats["no_match"], stats["page_fetch_failed"], stats["no_assets"],
    )
    return 0 if stats["failed"] == 0 and stats["challenged"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
