#!/usr/bin/env python3
"""Weekly Resource Kit refresh (T-002804). Checks every pointer in map.yaml (utopia-models/resource-kit) for a newer release or a
better fleet per domain and opens ONE PR with the edits. `--dry-run` writes nothing and opens nothing: it prints
"no change" or the would-be diff. Exit 0 either way; a failed lookup is recorded in the report, never fatal.

map.yaml shape (see README.md):
  domains:
    <name>:
      search: ["github search query", ...]     # optional; looks for better fleets
      entries:
        - {id: x, repo: owner/name, version: v1.2.0, note: "..."}
"""
import argparse, datetime, json, os, re, subprocess, sys
import yaml

MAP = "map.yaml"
REPO = os.environ.get("RESOURCE_KIT_REPO", "utopia-models/resource-kit")


def gh_api(path):
    r = subprocess.run(["gh", "api", path], capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        raise RuntimeError(r.stderr.strip()[:200] or "gh api failed")
    return json.loads(r.stdout)


def latest_version(repo, api=gh_api):
    try:
        return api(f"repos/{repo}/releases/latest")["tag_name"]
    except RuntimeError:
        tags = api(f"repos/{repo}/tags?per_page=1")
        return tags[0]["name"] if tags else None


GH = re.compile(r"^https://github\.com/([\w.-]+/[\w.-]+?)(?:\.git)?/?$")


def refresh_flat(doc, api, today):
    """Resource-kit shape: top-level `entries`, each with pointers.repo (a GitHub URL or list of them).
    Records `version` (latest release/tag) per entry and flags archived repos. Private repos fail the lookup
    and are skipped quietly."""
    changes = []
    for e in doc.get("entries") or []:
        p = e.get("pointers")
        raw = p.get("repo") if isinstance(p, dict) else None
        urls = raw if isinstance(raw, list) else [raw] if raw else []
        repos = [m.group(1) for m in (GH.match(u) for u in urls if isinstance(u, str)) if m]
        if not repos:
            continue
        repo = repos[0]
        try:
            meta = api(f"repos/{repo}")
            if meta.get("archived") and not e.get("archived"):
                e["archived"] = True
                changes.append(f"{e['id']}: {repo} is archived")
            new = latest_version(repo, api)
        except RuntimeError:
            continue
        if new and new != e.get("version"):
            changes.append(f"{e['id']}: {e.get('version')} -> {new}")
            e["version"] = new
    return changes


def refresh(doc, api=gh_api, today=None):
    """Mutate doc; return a list of human-readable change lines."""
    today = today or datetime.date.today().isoformat()
    changes = []
    changes += refresh_flat(doc, api, today)
    doms = doc.get("domains")
    for dname, dom in (doms.items() if isinstance(doms, dict) else []):
        entries = dom.get("entries") or []
        known = {e.get("repo") for e in entries}
        for e in entries:
            repo = e.get("repo")
            if not repo:
                continue
            try:
                meta = api(f"repos/{repo}")
                if meta.get("archived") and not e.get("archived"):
                    e["archived"] = True
                    changes.append(f"{dname}/{e['id']}: {repo} is archived")
                new = latest_version(repo, api)
            except RuntimeError as ex:
                changes.append(f"{dname}/{e['id']}: lookup failed ({ex})")
                continue
            if new and new != e.get("version"):
                changes.append(f"{dname}/{e['id']}: {e.get('version')} -> {new}")
                e["version"] = new
            e["checked"] = today
        cands = dom.setdefault("candidates", []) if dom.get("search") else []
        seen = known | {c.get("repo") for c in cands}
        for q in dom.get("search") or []:
            try:
                items = api("search/repositories?per_page=5&sort=stars&q=" + q.replace(" ", "+"))["items"]
            except RuntimeError as ex:
                changes.append(f"{dname}: search failed ({ex})")
                continue
            for it in items:
                if it["full_name"] not in seen and not it.get("archived"):
                    seen.add(it["full_name"])
                    cands.append({"repo": it["full_name"], "stars": it["stargazers_count"], "found": today})
                    changes.append(f"{dname}: candidate {it['full_name']} ({it['stargazers_count']} stars)")
        if not cands:
            dom.pop("candidates", None)
    # `checked` stamps alone are not a change worth a PR
    return changes


def git(*a, check=True):
    return subprocess.run(["git", *a], capture_output=True, text=True, check=check)


def main(argv=None):
    """Runs from anywhere: clones REPO into a scratch directory (never edits the box's read-only checkout), edits map.yaml
    there and opens one pull request against REPO. `--map FILE` checks an existing file instead (dry runs)."""
    import tempfile
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--map", help="use this map.yaml in place instead of a fresh clone of the repository")
    a = ap.parse_args(argv)
    work = None
    if a.map:
        path = a.map
    else:
        work = tempfile.mkdtemp(prefix="resource-kit-refresh-")
        subprocess.run(["gh", "repo", "clone", REPO, work, "--", "--depth", "1", "-q"], check=True, timeout=300)
        path = os.path.join(work, MAP)
    if not os.path.exists(path):
        print(f"ERROR: {path} does not exist: the resource kit is missing", file=sys.stderr)
        return 1
    with open(path) as f:
        doc = yaml.safe_load(f) or {}
    changes = refresh(doc)
    if not changes:
        print("no change")
        return 0
    print("\n".join(changes))
    if a.dry_run or work is None:
        print(f"dry run: would open one PR with {len(changes)} change(s) to {path}")
        return 0
    branch = "refresh-" + datetime.date.today().isoformat()
    def g(*x):
        return subprocess.run(["git", "-c", "credential.helper=!gh auth git-credential",
                               "-c", "user.name=fleet-copy-map-refresh", "-c", "user.email=noreply@utopiamodels.ai", "-C", work, *x],
                              capture_output=True, text=True, check=True)
    g("checkout", "-B", branch)
    with open(path, "w") as f:
        yaml.safe_dump(doc, f, sort_keys=False)
    g("add", MAP)
    g("commit", "-m", "resource-kit: weekly refresh\n\n" + "\n".join(changes))
    g("push", "-f", "origin", branch)
    body = "Weekly Resource Kit refresh. The checker merges it.\n\n" + "\n".join(f"- {c}" for c in changes)
    subprocess.run(["gh", "pr", "create", "-R", REPO, "--base", "main", "--head", branch,
                    "--title", "resource-kit: weekly refresh", "--body", body], check=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
