"""Fleet resource kit lookup (Rust-RFC-style prior art, lenient: a filing is refused only when a strong adopt-ring match
exists and the filing neither cites it nor gives a reason; otherwise it suggests the top 3 and files).

The kit is map.yaml in utopia-models/resource-kit: a flat `entries` list (domain, target, how, status, pointers, what_we_copy).
Found via $FLEET_RESOURCE_KIT, else the gitops checkout /srv/resource-kit (both servers). There is no other location.
A missing or unreadable kit is an error everywhere it is asked for prior art: `load()` raises, `kit lookup` exits 1, the filer
warns, and nothing writes "Prior art: none found" for a kit it could not read (Tyler 11-29: 'test it to ensure it's wired').
"""
from __future__ import annotations

import math
import os
import re
import sys
from pathlib import Path

import yaml

KIT_DIR = Path(__file__).resolve().parents[1]   # this checkout: a stranger needs no /srv path
MAP_NAME = "map.yaml"
PRIOR = re.compile(r"prior art:[ \t]*([^\n]+)", re.I)
STOP = {"the", "and", "for", "with", "from", "into", "our", "a", "of", "to", "in", "on", "is", "as", "by"}


def kit_path() -> Path | None:
    env = os.environ.get("FLEET_RESOURCE_KIT")
    if env:    # an explicit path is the only path: a typo must not quietly read another copy
        return Path(env) if Path(env).is_file() else None
    return KIT_DIR / MAP_NAME if (KIT_DIR / MAP_NAME).is_file() else None


def require_kit() -> Path:
    """The map's path, or FileNotFoundError saying where it looked: a missing kit is never an empty one."""
    p = kit_path()
    if p is None:
        raise FileNotFoundError(f"resource kit map.yaml not found (looked at $FLEET_RESOURCE_KIT={os.environ.get('FLEET_RESOURCE_KIT')!r} "
                                f"and {KIT_DIR / MAP_NAME}; utopia-models/resource-kit is checked out there by gitops)")
    return p


def kit_ref(x: str) -> str:
    """A `refs`/`local` string that names a file inside the kit repository, as an absolute path on this box."""
    p = kit_path()
    return f"{p.parent}/{x}" if p and isinstance(x, str) and x.startswith(("sources/", "fazio-applied/")) else x


def slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", str(s).lower()).strip("-")[:48]


def norm_domain(d: str) -> str:
    return slug(re.sub(r"^domain_", "", str(d or "other")))


def load(path: Path | None = None) -> list[dict]:
    """Entries with a stable id (domain/slug-of-target) and keywords from domain + target words."""
    p = path or require_kit()
    data = yaml.safe_load(p.read_text())
    raw = data.get("entries", []) if isinstance(data, dict) else data
    out = []
    for e in raw:
        dom = norm_domain(e.get("domain"))
        tid = slug(e.get("target") or e.get("name") or "")
        words = set(re.findall(r"[a-z0-9]+", f"{dom.replace('-', ' ')} {e.get('target', '')}".lower())) - STOP
        out.append(e | {"id": f"{dom}/{tid}", "ref": e.get("id") or "", "domain": dom, "keywords": words})
    return out


def _stem(w: str) -> str:
    return w[:-1] if len(w) > 4 and w.endswith("s") and not w.endswith("ss") else w


GENERIC = {"task", "tasks", "file", "files", "code", "check", "checks", "make", "build", "add", "new", "run", "runs",
           "fleet", "fix", "using", "use", "work", "done", "real", "live", "tyler", "architect", "prior", "art", "map",
           "yaml", "entry", "entries", "must", "when", "that", "has", "have", "does", "its", "any", "refs", "ledger"}
STRONG_SCORE = 14.0      # adopt-ring entry + this IDF-weighted overlap (and >= 2 shared words) is a strong match
_index_cache: dict = {}


def _tokens(text: str) -> set[str]:
    return {_stem(w) for w in re.findall(r"[a-z][a-z0-9]{2,}", str(text).lower())} - STOP - GENERIC


def _index(es: list[dict]) -> tuple[dict, dict]:
    hit = _index_cache.get(id(es))
    if hit and hit[0] is es:
        return hit[1], hit[2]
    bags, df = {}, {}
    for e in es:
        names = _tokens(f"{e['ref']} {e['id']} {e.get('target', '')} {e['domain']}".replace("-", " ").replace("/", " "))
        body = _tokens(f"{e.get('copy', '')} {e.get('what_we_copy', '')}") - names
        bags[e["id"]] = (names, body)
        for t in names | body:
            df[t] = df.get(t, 0) + 1
    _index_cache[id(es)] = (es, bags, df)
    return bags, df


def score(text: str, e: dict, es: list[dict]) -> tuple[float, int]:
    """IDF-weighted overlap between `text` and an entry (its id/target words count 1.5x); and the shared-word count."""
    bags, df = _index(es)
    names, body = bags[e["id"]]
    shared = (names | body) & _tokens(text)
    total = sum((1.5 if t in names else 1.0) * math.log(len(es) / df[t]) for t in shared)
    if e.get("ref") and e["ref"].lower() in str(text).lower():
        total += 20
    return total, len(shared)


GENERIC_ID = {"copy", "clone", "fork", "run", "cr", "rk", "agents", "oneshot", "kit"} | STOP


def _norm(text: str) -> str:
    return " " + " ".join(re.findall(r"[a-z0-9]+", str(text).lower())) + " "


def _phrases(tags) -> list[str]:
    if isinstance(tags, str):
        tags = tags.split(",")
    return [p.strip() for t in (tags or []) if (p := _norm(t).strip())]


def _hit(phrase: str, normed: str) -> bool:
    return f" {phrase} " in normed


def rank(text: str, entries: list[dict] | None = None, limit: int = 6) -> list[dict]:
    """Entries ranked for a brief: a tag phrase ('cold email') scores 3, an id word ('fazio') 3, a target word 1,
    the domain 1. Score 3 or more is a match. Tagged hits on locally held material (`local:`) rank first, then other
    tagged hits, then by score, so a brief about cold email always leads with the course that teaches it."""
    normed = _norm(text)
    words = set(normed.split()) - STOP
    es = entries if entries is not None else load()
    scored = []
    for e in es:
        tags = _phrases(e.get("tags")) + [p for m in e.get("modules") or [] for p in _phrases(m.get("tags"))]
        tag_hits = len({t for t in tags if _hit(t, normed)})
        score = 3 * tag_hits + 3 * len((set(re.findall(r"[a-z0-9]+", e.get("ref", "").lower())) - GENERIC_ID) & words)
        score += len(e["keywords"] & words) + (1 if set(e["domain"].split("-")) & words else 0)
        if score >= 3:   # a tagged hit on material we hold locally ranks first: it is what we own
            scored.append(((tag_hits > 0 and bool(e.get("local")), tag_hits > 0, score), e))
    scored.sort(key=lambda t: t[0], reverse=True)
    return [e for _, e in scored[:limit]]


def local_paths(e: dict, text: str, root: Path | None = None) -> list[str]:
    """Absolute local paths for an entry: the modules whose tags the text names, else its index and root."""
    if root is None:
        p = kit_path()
        root = p.parent if p else Path(".")
    normed = _norm(text)
    mods = [m["path"] for m in e.get("modules") or [] if any(_hit(t, normed) for t in _phrases(m.get("tags")))]
    keys = [e.get(k) for k in ("local_principles", "local_index", "local")]
    return [str(root / x) for x in dict.fromkeys([*mods, *keys]) if x]


def brief_context(text: str, limit: int = 6, max_chars: int = 4000) -> str:
    """The resource-kit block appended to an Agent/research brief ('' when nothing matches or the kit can't load)."""
    try:
        hits = rank(text, limit=limit)
    except (OSError, yaml.YAMLError) as e:
        print(f"copymap: resource kit unreadable: {e}", file=sys.stderr)
        return ("## Resource kit UNREADABLE: " + str(e)[:200] + "\nThe kit could not be read, so absence of entries below means nothing: "
                "do not conclude there is no prior art; tell the Architect.")
    if not hits:
        return ""
    out = ["## Resource kit (utopia-models/resource-kit map.yaml): read these first; we own them, so do not search the web for free substitutes"]
    for e in hits:
        what = str(e.get("what_we_copy") or e.get("copy") or "").replace("\n", " ")
        out.append(f"- {e.get('ref') or e['id']} ({e.get('target', '')}) [{e.get('how', 'copy')}]: {what[:300]}")
        for path in local_paths(e, text):
            out.append(f"  local: {path}")
        ptrs = e.get("pointers") or {}
        for k, v in ptrs.items() if isinstance(ptrs, dict) else []:
            if k != "people":
                out.append(f"  {k}: {', '.join(v) if isinstance(v, list) else v}")
    body = "\n".join(out)
    return body if len(body) <= max_chars else body[: max_chars - 20].rstrip() + "\n[... kit truncated]"



def top(text: str, n: int = 3, entries: list[dict] | None = None, min_shared: int = 2) -> list[tuple[float, dict]]:
    """The n best-matching kit entries for `text`, best first: [(score, entry)]."""
    es = entries if entries is not None else load()
    scored = [(s, e) for e in es for s, k in [score(text, e, es)] if k >= min_shared and s > 0]
    scored.sort(key=lambda x: (-x[0], x[1]["ref"]))
    return scored[:n]


def is_strong(s: float, e: dict) -> bool:
    return e.get("ring") == "adopt" and s >= STRONG_SCORE


def lookup(text: str, entries: list[dict] | None = None, n: int = 8) -> list[dict]:
    return [e for _, e in top(text, n, entries)]


def _devices():
    """The registry's device module (lib/_infra/scripts/devices.py), loaded by path; None when this checkout lacks it."""
    import importlib.util
    f = Path(__file__).resolve().parents[2] / "lib/_infra/scripts/devices.py"
    if not f.is_file():
        return None
    spec = importlib.util.spec_from_file_location("fleet_devices", f)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def owned_sources(text: str) -> list[dict]:
    """Owned material the map only points at (map.yaml `owned:`), when the text names one of its keywords.
    An entry with `render: devices` takes its keywords (every registry alias of 5+ chars, plus 571/719) and its note
    (one line per device) from the device registry, so the brief carries the live map and nothing is copied here."""
    kit = require_kit()
    data = yaml.safe_load(kit.read_text()) or {}
    low = str(text).lower()
    out = []
    for o in data.get("owned") or []:
        o = dict(o)
        # `local:` items that live in the kit are kit-relative in the map (public repo): hand agents the absolute path
        o["local"] = [kit_ref(x) for x in o.get("local", [])]
        if o.get("render") == "devices":
            dv = _devices()
            if dv is None:
                continue
            try:
                devs = dv.load()
            except SystemExit:
                continue
            kws = set(o.get("keywords", [])) | {a.lower() for d in devs for a in d.get("aliases", []) if len(a) >= 5 or a.isdigit()}
            if not any(k in low for k in kws):
                continue
            o["note"] = "DEVICE MAP (one name per device; tools resolve aliases through it): " + " || ".join(dv.line(d) for d in devs)
            out.append(o)
        elif any(k in low for k in o.get("keywords", [])):
            out.append(o)
    return out


def display(e: dict) -> str:
    return (f"{e['ref'] or e['id']} [{e['domain']}, ring {e.get('ring', '?')}]: {str(e.get('target', ''))[:80]}"
            f" | copy: {str(e.get('what_we_copy') or e.get('copy', ''))[:140]}")


def is_plan(doc: dict) -> bool:
    return (doc.get("type") == "plan" or "plan" in doc.get("labels", []) or "feature" in doc.get("labels", [])
            or doc.get("title", "").lower().startswith(("plan:", "feature:")))


def needs_prior_art(doc: dict) -> bool:
    """Every Feature and every code or research task carries a Prior art line."""
    return doc.get("type") in ("code", "research") or is_plan(doc)


def citation(doc: dict, es: list[dict]) -> dict:
    """What the filing says: {"ids": [map ids], "unknown": [text], "none": reason or None}."""
    by_name = {}
    for e in es:
        for k in (e["id"], e["ref"], slug(e.get("target", ""))):
            if k:
                by_name.setdefault(str(k).lower(), e)
    out = {"ids": [], "unknown": [], "none": None}
    for m in PRIOR.finditer(doc.get("objective", "")):
        val = m.group(1).strip().rstrip(".")
        if re.match(r"none\b", val, re.I):
            out["none"] = re.sub(r"^none( found)?\s*[:(-]?\s*", "", val, flags=re.I).strip(" ()")
            continue
        for part in re.split(r"[,;]\s*", val):
            part = part.strip().strip("`'\"")
            if not part:
                continue
            e = by_name.get(part.lower()) or by_name.get(slug(part))
            if e:
                out["ids"].append(e["ref"] or e["id"])
            else:
                out["unknown"].append(part)
    return out


def check(doc: dict, es: list[dict] | None = None) -> dict:
    """{"errors", "warnings", "labels", "suggest": top 3 ids}. Refuses only when an adopt-ring entry matches strongly and
    the filing neither cites it nor gives a reason for passing it by; otherwise it suggests and the task files."""
    out = {"errors": [], "warnings": [], "labels": [], "suggest": []}
    if not needs_prior_art(doc):
        return out
    try:
        es = es if es is not None else load()
    except (OSError, yaml.YAMLError) as e:
        out["warnings"].append(f"WARNING: resource kit unreadable ({e}); prior art not checked")
        return out
    got = top(f"{doc.get('title', '')}\n{doc.get('objective', '')}", 3, es)
    out["suggest"] = [e["ref"] or e["id"] for _, e in got]
    sugg = "; ".join(display(e) for _, e in got) or "no kit entry matches"
    cite = citation(doc, es)
    strong = [(s, e) for s, e in got if is_strong(s, e)]
    if cite["unknown"]:
        out["errors"].append(f"objective: 'Prior art: {', '.join(cite['unknown'])}' is not a resource kit map.yaml id "
                             f"(cite one, or 'Prior art: none found (searched: ...)'). Top matches: {sugg}")
    elif cite["ids"]:
        out["labels"] = [f"prior-art:{i}"[:60] for i in cite["ids"]]
    elif cite["none"] is not None and len(cite["none"]) >= 8:
        out["labels"] = ["prior-art:none"]
    elif strong:
        e = strong[0][1]
        out["errors"].append(
            f"objective: a strong prior-art match exists ({e['ref']}, ring adopt) and the filing neither cites it nor gives "
            f"a reason: add 'Prior art: {e['ref']}' or 'Prior art: none found (searched: <where>; <why it does not fit>)'. "
            f"Top matches: {sugg}")
    else:
        out["labels"] = ["prior-art:unset"]
        out["warnings"].append("WARNING: no 'Prior art:' line (filing continues); add 'Prior art: <map.yaml id>' or "
                               f"'Prior art: none found (searched: ...)'. Top matches: {sugg}")
    return out


def autocite(doc: dict) -> dict:
    """For filings the filer builds itself (do, idea): append its own choice, the strong match or 'none found'."""
    if PRIOR.search(doc.get("objective", "")):
        return doc
    got = top(f"{doc.get('title', '')}\n{doc.get('objective', '')}", 1)   # an unreadable kit raises: never "none found" for it
    line = (f"Prior art: {got[0][1]['ref']}" if got and is_strong(*got[0])
            else "Prior art: none found (searched: the resource kit map.yaml via the filer's lookup)")
    return doc | {"objective": f"{doc['objective']}\n\n{line}"}


def errors(doc: dict) -> list[str]:
    """What the filing door refuses (T-005021): check()'s errors, plus a code task or Feature with no Prior art line (or a
    'none' that gives no reason). check() itself stays the advisory report; research tasks are still only warned."""
    c = check(doc)
    if not c["errors"] and "prior-art:unset" in c["labels"] and (doc.get("type") == "code" or is_plan(doc)):
        return ["objective: no 'Prior art:' line; a code task or Feature must carry 'Prior art: <map.yaml id>[, ...]' or "
                f"'Prior art: none: <why>'. Top matches: {', '.join(c['suggest']) or 'none'}"]
    return c["errors"]


def warnings(doc: dict) -> list[str]:
    return check(doc)["warnings"]


def plan_start(topic: str) -> str:
    es = load()   # an unreadable kit raises: the plan must not claim "no kit entry" for a kit nobody read
    hits = list({id(e): e for e in rank(topic, es) + lookup(topic, es)}.values())
    line = ", ".join(e["id"] for e in hits[:8]) or "none: no kit entry for this domain"
    tpl = require_kit().parent / "plan-template.md"
    body = tpl.read_text() if tpl.is_file() else "Prior art: <entry id>\n"
    body = re.sub(r"Prior art:[^\n]*", f"Prior art: {line}", body, count=1)
    notes = "".join(f"- {e['id']} [{e.get('how', 'copy')}/{e.get('status', '?')}]: {e.get('what_we_copy') or e.get('copy', '')}\n" for e in hits[:8])
    ctx = brief_context(topic)
    return body + ("\n## Resource kit entries\n" + notes if notes else "") + ("\n" + ctx + "\n" if ctx else "")


def domain_names() -> str:
    try:
        return ", ".join(sorted({e["domain"] for e in load()}))
    except OSError:
        return "resource kit unreadable"
