#!/usr/bin/env python3
"""map.yaml checks for the guard workflow: it parses, entry ids are unique and kebab-case, every entry's domain is listed in
`domains`, every domain holds an entry, and `fleet_domains` maps each kit domain to exactly one of the seven ADR-0049 domains
(the grouping Eagle Eye's Playbooks view shows). copy_kinds name real ids. Every entry names a `how` verb (copy|clone|fork|run) and `feeds:` (the ADR-0049 domains it feeds), and an `aliases:`
slug (a merged duplicate) never collides with a live id (fleet#2926). Exit 1 lists every problem."""
import re
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import groups  # noqa: E402

ADR_0049 = ["hunts", "universe", "funnel", "roosts", "finance", "life", "platform"]
doc = yaml.safe_load((Path(__file__).resolve().parents[1] / "map.yaml").read_text())
bad = []
domains, entries = doc.get("domains") or [], doc.get("entries") or []
ids = [e.get("id") for e in entries]
for i in sorted({i for i in ids if ids.count(i) > 1}):
    bad.append(f"duplicate id {i}")
for e in entries:
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", str(e.get("id"))):
        bad.append(f"id not kebab-case: {e.get('id')!r}")
    if e.get("domain") not in domains:
        bad.append(f"{e.get('id')}: domain {e.get('domain')!r} not in domains")
    if e.get("fleet_domain") and e["fleet_domain"] not in ADR_0049:
        bad.append(f"{e.get('id')}: fleet_domain {e['fleet_domain']!r} is not an ADR-0049 domain")
for e in entries:
    if e.get("how") not in ("copy", "clone", "fork", "run"):
        bad.append(f"{e.get('id')}: how {e.get('how')!r} is not copy|clone|fork|run")
    if not e.get("feeds") or any(f not in ADR_0049 for f in e["feeds"]):
        bad.append(f"{e.get('id')}: feeds must list ADR-0049 domains, got {e.get('feeds')!r}")
    for a in e.get("aliases") or []:
        if a in ids:
            bad.append(f"{e.get('id')}: alias {a} is also a live entry id")
    for f in ("target", "how", "tags"):
        if not e.get(f):
            bad.append(f"{e.get('id')}: missing {f}")
    if not any(isinstance(x, str) and x.startswith("http") for v in (e.get("pointers") or {}).values() for x in (v if isinstance(v, list) else [v])):
        bad.append(f"{e.get('id')}: pointers hold no https link")
for d in domains:
    if not any(e.get("domain") == d for e in entries):
        bad.append(f"domain {d} holds no entry")
fd = doc.get("fleet_domains") or {}
for k in fd:
    if k not in ADR_0049:
        bad.append(f"fleet_domains key {k!r} is not an ADR-0049 domain")
seen = {}
for k, ds in fd.items():
    for d in ds or []:
        if d in seen:
            bad.append(f"kit domain {d} maps to both {seen[d]} and {k}")
        seen[d] = k
for d in domains:
    if d not in seen:
        bad.append(f"kit domain {d} maps to no ADR-0049 domain (fleet_domains)")
for kind, eid in (doc.get("copy_kinds") or {}).items():
    if eid not in ids:
        bad.append(f"copy_kinds {kind} -> {eid}: no such entry")
for e in entries + (doc.get("owned") or []):      # an unquoted "word: word" in a list line is a mapping to YAML, and `kit lookup` breaks on it
    bad += [f"{e.get('id')}: {f} holds a line that is no text (quote it): {str(x)[:80]}" for f in ("local", "refs", "tags", "aliases") for x in (e.get(f) if isinstance(e.get(f), list) else []) if isinstance(x, (dict, list))]
bad += groups.problems(doc)
print("\n".join(bad) if bad else f"✓ map.yaml: {len(entries)} entries, {len(domains)} kit domains, all mapped to ADR-0049")
sys.exit(1 if bad else 0)
