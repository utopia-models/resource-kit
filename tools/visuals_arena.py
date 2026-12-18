#!/usr/bin/env python3
"""visuals_arena.py: the tagged visual library pulled from the 'Good Visuals = Good Content' reel's Are.na sources (map.yaml id `visuals-arena`).

  python3 tools/visuals_arena.py pull            # re-pull the channels via the Are.na public API (api.are.na/v2/channels/<slug>/contents) into assets/visuals-arena/
  python3 tools/visuals_arena.py query --tag diagram [--brand tyler-brand|utopia] [-n 5] [--text WORDS] [--json]

Also importable (B-roll engine, post-makers): `from visuals_arena import query; query(tag="diagram", brand="tyler-brand", n=3)` -> list of dicts
(path absolute, tags, title, source, channel_url, block_url, credit). Every image keeps its credit line; use it in the caption or the post notes."""
import argparse, io, json, sys, textwrap, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "assets" / "visuals-arena"
INDEX = ROOT / "index.json"
API = "https://api.are.na/v2/channels/{slug}/contents?per=100&page=1"
# slug -> (tag for its images, owner credit, per-channel cap). Text blocks of a channel become quote-card images.
CHANNELS = {
    "diagrams-of-thought": ("diagram", "Martin Murphy", 40),
    "pained-expressions": ("portrait-glitch", "Chattering Teeth", 30),
    "false-planets": ("object", "Chattering Teeth", 30),
    "justesses": ("collage", "Amélie Barnathan", 25),
}
BRANDS = {  # how to use per brand (map.yaml visuals-arena carries the prose)
    "tyler-brand": ["diagram", "quote-card"],
    "utopia": ["collage", "portrait-glitch", "object", "quote-card"],
}


def _get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "resource-kit-visuals/1"})
    return urllib.request.urlopen(req, timeout=60).read()


def pull():
    from PIL import Image, ImageDraw, ImageFont
    (ROOT / "img").mkdir(parents=True, exist_ok=True)
    items = []
    for slug, (tag, owner, cap) in CHANNELS.items():
        meta = json.loads(_get(f"https://api.are.na/v2/channels/{slug}?per=1"))
        ch = json.loads(_get(API.format(slug=slug)))
        title = meta["title"]
        curl = f"https://www.are.na/{meta['user']['slug']}/{slug}"
        n_img = n_txt = 0
        for b in ch["contents"]:
            base = {"channel": title, "channel_url": curl, "owner": owner, "block_url": f"https://www.are.na/block/{b['id']}"}
            if b["class"] == "Image" and n_img < cap:
                u = (b.get("image") or {}).get("display", {}).get("url")
                if not u:
                    continue
                try:
                    im = Image.open(io.BytesIO(_get(u))).convert("RGB")
                except Exception:
                    continue
                im.thumbnail((900, 900))
                f = f"{slug}-{b['id']}.jpg"
                im.save(ROOT / "img" / f, quality=82)
                items.append({**base, "id": f"{slug}-{b['id']}", "file": f"img/{f}", "tags": [tag], "title": (b.get("title") or "").strip()})
                n_img += 1
            elif b["class"] == "Text" and slug == "justesses" and n_txt < 10:
                txt = (b.get("content") or "").strip().strip('"')
                if not (20 <= len(txt) <= 220):
                    continue
                im = Image.new("RGB", (1080, 1080), "#0b0b0c")
                d = ImageDraw.Draw(im)
                try:
                    fnt = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf", 54)
                    sm = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 26)
                except OSError:
                    fnt = sm = ImageFont.load_default()
                d.multiline_text((90, 200), textwrap.fill(txt, 28), font=fnt, fill="#f2efe8", spacing=14)
                d.text((90, 980), f"{title} / {owner} (Are.na)", font=sm, fill="#d4af37")
                f = f"{slug}-{b['id']}-quote.jpg"
                im.save(ROOT / "img" / f, quality=88)
                items.append({**base, "id": f"{slug}-{b['id']}-quote", "file": f"img/{f}", "tags": ["quote-card"], "title": txt[:80], "text": txt})
                n_txt += 1
    for it in items:
        it["credit"] = f"{it['channel']} / {it['owner']} on Are.na: {it['block_url']}"
    INDEX.write_text(json.dumps({"principle": "Good content starts with good visuals; the best visuals make you think.", "items": items}, indent=1, ensure_ascii=False))
    return len(items)


def query(tag=None, brand=None, n=5, text=None):
    items = json.loads(INDEX.read_text())["items"]
    if brand:
        allowed = BRANDS[brand]
        items = [i for i in items if set(i["tags"]) & set(allowed)]
    if tag:
        items = [i for i in items if tag in i["tags"]]
    if text:
        w = text.lower().split()
        items = [i for i in items if all(x in (i["title"] + " " + i.get("text", "")).lower() for x in w)]
    return [{**i, "path": str(ROOT / i["file"])} for i in items[:n]]


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("pull")
    q = sub.add_parser("query")
    q.add_argument("--tag"); q.add_argument("--brand", choices=BRANDS); q.add_argument("-n", type=int, default=5)
    q.add_argument("--text"); q.add_argument("--json", action="store_true")
    a = ap.parse_args()
    if a.cmd == "pull":
        print(pull(), "images")
    else:
        for r in query(a.tag, a.brand, a.n, a.text):
            print(json.dumps(r, ensure_ascii=False) if a.json else f"{r['path']}\t{','.join(r['tags'])}\t{r['credit']}")
