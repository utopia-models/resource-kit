#!/usr/bin/env python3
"""Resource kit pointer check (T-002802). Every pointer URL in map.yaml (repository root) must answer HTTP 200
(after redirects) and every domain must hold at least one entry.

Public URLs are fetched with curl. URLs under github.com/utopia-models/ are fetched with curl first (the public
repositories answer 200); the ones that do not are private and are checked through the GitHub API with $GH_TOKEN, else against local bare mirrors (--mirrors), or reported as `private-unchecked` when no token works (not a failure).
`--stamp` sets last_checked to today on every entry whose pointers all passed. Exit 1 when a pointer failed,
an entry has no pointer URL, or a domain is empty.
"""
import argparse, datetime, json, os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor

import yaml

MAP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "map.yaml")
URL_KEYS = ("repo", "docs", "blog", "pricing")
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
PRIVATE = re.compile(r"https://github\.com/(utopia-models/[\w.-]+)(?:/(?:blob|tree)/([\w.-]+)/(.+))?/?$")


def urls(entry):
    for k in URL_KEYS:
        v = (entry.get("pointers") or {}).get(k)
        yield from (v if isinstance(v, list) else [v] if v else [])


def fetch(url, tries=3):
    for i in range(tries):
        r = subprocess.run(["curl", "-sS", "-L", "-o", "/dev/null", "-m", "25", "-A", UA, "-w", "%{http_code}", url],
                           capture_output=True, text=True)
        code = r.stdout.strip() or "000"
        if code not in ("429", "000"):  # rate limit or network blip: retry, then report it as is
            return code
        time.sleep(5 * (i + 1))
    return code


def fetch_private(url, token):
    repo, ref, path = PRIVATE.match(url).groups()
    api = f"https://api.github.com/repos/{repo}" + (f"/contents/{path}?ref={ref}" if path else "")
    r = subprocess.run(["curl", "-sS", "-o", "/dev/null", "-m", "25", "-w", "%{http_code}",
                        "-H", f"Authorization: Bearer {token}", api], capture_output=True, text=True)
    code = r.stdout.strip() or "000"
    return "private-unchecked" if code == "401" else code


def in_mirror(url, mirrors):
    """Private URL checked against a local bare mirror (<mirrors>/utopia-models__<repo>.git) on its ref."""
    repo, ref, path = PRIVATE.match(url).groups()
    m = os.path.join(mirrors, repo.replace("/", "__") + ".git")
    if not os.path.isdir(m):
        return "private-unchecked"
    if not path:
        return "200"
    r = subprocess.run(["git", "-C", m, "cat-file", "-e", f"refs/heads/{ref}:{path}"], capture_output=True)
    return "200" if r.returncode == 0 else "404"


def check(doc, get=fetch, get_private=fetch_private, token=None, mirrors=None):
    """Return (results {url: code}, problems [str])."""
    entries = doc.get("entries") or []
    every = sorted({u for e in entries for u in urls(e)})
    def one(u):
        if PRIVATE.match(u):
            if get(u) == "200":   # a public repository: a stranger sees it too
                return "200"
            code = get_private(u, token) if token else "private-unchecked"
            return in_mirror(u, mirrors) if code == "private-unchecked" and mirrors else code
        return get(u)
    with ThreadPoolExecutor(8) as ex:
        results = dict(zip(every, ex.map(one, every)))
    problems = []
    for e in entries:
        us = list(urls(e))
        if not us:
            problems.append(f"{e['id']}: no pointer URL")
        problems += [f"{e['id']}: {u} -> {results[u]}" for u in us if results[u] not in ("200", "private-unchecked")]
    for dom in doc.get("domains") or []:
        if not any(e.get("domain") == dom for e in entries):
            problems.append(f"domain {dom}: no entry")
    return results, problems


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--map", default=MAP)
    ap.add_argument("--mirrors", help="dir of bare utopia-models__<repo>.git mirrors, used when no token works")
    ap.add_argument("--stamp", action="store_true", help="set last_checked=today on entries whose pointers passed")
    a = ap.parse_args(argv)
    with open(a.map) as f:
        doc = yaml.safe_load(f)
    results, problems = check(doc, token=os.environ.get("GH_TOKEN"), mirrors=a.mirrors)
    for u, c in sorted(results.items()):
        print(c, u)
    if a.stamp:
        today = datetime.date.today()
        for e in doc["entries"]:
            if all(results[u] == "200" for u in urls(e)) and list(urls(e)):
                e["last_checked"] = today
        with open(a.map, "w") as f:
            yaml.safe_dump(doc, f, sort_keys=False, width=200, allow_unicode=True)
    print(json.dumps({"urls": len(results), "problems": problems}, indent=1))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
