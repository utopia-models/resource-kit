#!/usr/bin/env python3
"""The kit's six shelves (map.yaml `groups:`): hermes, campaigns, recruiters, marketing, video, building.

  python3 tools/groups.py build     write groups/<name>.md and the table in README.md from map.yaml
  python3 tools/groups.py check     exit 1 when one of them is older than map.yaml (the guard workflow runs it)

An entry stands on the shelf of its domain, or on those its own `groups:` names. A play is an entry with a `play:` block:
when to use it, the rule (`copy`), an example word for word, where the example is from, and what it is worth
(measured | first-hand | opinion) with its weakness. `letter: true` marks a rule a program may follow by itself when it writes a job letter.
Plays come first on a page, the other entries as one line each.
"""
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
WORTH = ("measured", "first-hand", "opinion")
PLAY = ("use_when", "example", "example_from", "worth", "weakness")
START, END = "<!-- groups:start -->", "<!-- groups:end -->"
NOTE = "<!-- Made by tools/groups.py from map.yaml. Change the entry there, then run: python3 tools/groups.py build -->"


def load(path=None):
    return yaml.load(Path(path or ROOT / "map.yaml").read_text(), getattr(yaml, "CSafeLoader", yaml.SafeLoader))


def shelves(entry, doc):
    return list(entry.get("groups") or [g for g, v in doc["groups"].items() if entry.get("domain") in v["domains"]])


def members(doc, name):
    """(plays, other entries) of one shelf, in map order."""
    es = [e for e in doc["entries"] if name in shelves(e, doc)]
    return [e for e in es if e.get("play")], [e for e in es if not e.get("play")]


def links(entry):
    ptr = entry.get("pointers") or {}
    return [u for v in ptr.values() for u in (v if isinstance(v, list) else [v]) if isinstance(u, str) and u.startswith("http")]


def rule(entry):
    return " ".join(str(entry.get("copy") or entry.get("what_we_copy") or "").split())


def problems(doc):
    """What scripts/check-map.py reports about the shelves and the plays."""
    bad, gs = [], doc.get("groups") or {}
    homes = [d for v in gs.values() for d in v.get("domains") or []]
    bad += [f"kit domain {d} stands on {homes.count(d)} shelves (groups), not one" for d in doc.get("domains") or [] if homes.count(d) != 1]
    bad += [f"groups name an unknown domain {d}" for d in homes if d not in (doc.get("domains") or [])]
    for e in doc.get("entries") or []:
        bad += [f"{e.get('id')}: unknown group {g!r}" for g in e.get("groups") or [] if g not in gs]
        p = e.get("play")
        if p is None:
            continue
        bad += [f"{e.get('id')}: play has no {k}" for k in PLAY if not (isinstance(p, dict) and p.get(k))]
        if isinstance(p, dict) and p.get("worth") not in WORTH:
            bad.append(f"{e.get('id')}: worth {p.get('worth')!r} is not {' | '.join(WORTH)}")
        if len(re.findall(r"[.!?](?:\s|$)", rule(e))) != 1:
            bad.append(f"{e.get('id')}: the rule of a play (copy) is one sentence")
        if isinstance(p, dict) and p.get("letter", True) is not True:
            bad.append(f"{e.get('id')}: letter is true or left out")
    return bad


def text(entry):
    p = entry["play"]
    quote = "\n".join(f"> {ln}".rstrip() for ln in str(p["example"]).strip().splitlines())
    return (f"### {entry['target']}\n`{entry['id']}`\n\n**Use it when:** {p['use_when']}\n\n**The rule:** {rule(entry)}\n\n**Example** ({p['example_from']}):\n{quote}\n\n"
            f"**Worth:** {p['worth']}. {p['weakness']}\n\n**Source:** " + " · ".join(f"<{u}>" for u in links(entry)))


def page(doc, name):
    g = doc["groups"][name]
    plays, rest = members(doc, name)
    out = [NOTE, f"# {g['title']}", f"For {g['for']}. {len(plays)} plays, {len(rest)} more entries. In a terminal: `python3 tools/kit group {name}`."]
    if plays:
        out.append("## At a glance\n" + "\n".join(f"- **{e['target']}** ({e['play']['worth']}): {rule(e)}" for e in plays))
        out.append("## The plays\n\n" + "\n\n".join(text(e) for e in plays))
    if rest:
        out.append("## Also on this shelf\n" + "\n".join(f"- `{e['id']}` " + (f"[{str(e['target']).replace('[', '(').replace(']', ')')}]({links(e)[0]})" if links(e) else str(e["target"])) for e in rest))
    return "\n\n".join(out) + "\n"


def table(doc):
    rows = ["| Shelf | For | Plays | Entries |", "|---|---|---|---|"]
    for n, g in doc["groups"].items():
        plays, rest = members(doc, n)
        rows.append(f"| [{g['title']}](groups/{n}.md) | {g['for']} | {len(plays)} | {len(plays) + len(rest)} |")
    return "\n".join(rows)


def files(doc):
    readme = (ROOT / "README.md").read_text()
    head, rest = readme.split(START, 1)
    out = {ROOT / "groups" / f"{n}.md": page(doc, n) for n in doc["groups"]}
    out[ROOT / "README.md"] = f"{head}{START}\n{table(doc)}\n{END}{rest.split(END, 1)[1]}"
    return out


def main(argv):
    if argv not in (["build"], ["check"]):
        print(__doc__, file=sys.stderr)
        return 2
    stale = [(p, t) for p, t in files(load()).items() if not p.is_file() or p.read_text() != t]
    for p, t in stale:
        if argv == ["build"]:
            p.parent.mkdir(exist_ok=True)
            p.write_text(t)
        print(f"{'wrote' if argv == ['build'] else 'older than map.yaml'}: {p.relative_to(ROOT)}")
    if stale and argv == ["check"]:
        print("run: python3 tools/groups.py build")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
