#!/usr/bin/env python3
"""Deterministic natural-writing check (human-writing.md). Zero dependencies (stdlib only).

Usage:
  python3 tools/human_writing.py FILE...
  python3 tools/human_writing.py --stdin
  python3 tools/human_writing.py --self-test

Exit 0 = clean (warnings allowed); exit 1 = hard violations (em/en dash, AI-slop word, filler opener, unbalanced text).
"""
import json
import re
import sys
from pathlib import Path

AI_WORDS = [
    "delve", "delves", "delving", "tapestry", "testament", "underscore", "underscores", "underscoring",
    "pivotal", "crucial", "seamless", "seamlessly", "robust", "vibrant", "meticulous", "meticulously",
    "intricate", "realm", "beacon", "unleash", "unleashing", "elevate", "elevating", "game-changer",
    "game-changing", "cutting-edge", "best-in-class", "boasts", "showcasing", "showcases", "foster",
    "fostering", "facilitate", "facilitates", "leverage", "leveraging", "utilize", "utilizes", "utilized",
]
FILLER_OPENERS = [
    "it's important to note", "it is important to note", "in today's fast-paced world", "great question",
    "certainly!", "absolutely!", "moreover,", "furthermore,", "additionally,", "in conclusion,",
    "in summary,", "overall,", "needless to say", "at the end of the day,", "when it comes to",
]
INFLATED_VERBS = ["serves as", "serve as", "stands as", "stand as", "a testament to", "in order to", "a number of"]
WORD_RE = re.compile(r"[A-Za-z0-9']+")
SENT_RE = re.compile(r"(?<=[.!?])\s+")


def split_sentences(text: str) -> list[str]:
    clean = re.sub(r"\s+", " ", text.strip())
    return [s for s in SENT_RE.split(clean) if s] if clean else []


def check_text(text: str) -> dict:
    errors, warnings = [], []
    for ch, name in [("—", "em dash"), ("–", "en dash"), (";", "semicolon")]:
        if ch in text:
            errors.append(f"{name} '{ch}' used {text.count(ch)}x; use a comma or a period")
    low = text.lower()
    for w in AI_WORDS:
        n = len(re.findall(rf"\b{re.escape(w)}\b", low))
        if n:
            errors.append(f"AI-slop word '{w}' ({n}x); use a plain word")
    for p in FILLER_OPENERS:
        if p in low:
            errors.append(f"filler phrase '{p}'; cut it and lead with the point")
    for v in INFLATED_VERBS:
        if v in low:
            warnings.append(f"wordy/inflated phrase '{v}'; prefer plain active wording")
    if re.search(r"\bnot\b[^.!?]{2,60}\bbut\b", low):
        warnings.append("negative antithesis ('not X, but Y'); state what it is directly")
    if re.search(r"\b\w+ing,\s+(ensuring|highlighting|underscoring|showcasing|reflecting|demonstrating)\b", low):
        warnings.append("superficial trailing -ing clause; cut it or make it a real sentence")

    sents = split_sentences(text)
    lengths = [len(WORD_RE.findall(s)) for s in sents]
    for i, n in enumerate(lengths, 1):
        if n > 35:
            warnings.append(f"sentence {i} is {n} words (>35); split it")
    if len(lengths) >= 5:
        mean = sum(lengths) / len(lengths)
        var = sum((n - mean) ** 2 for n in lengths) / len(lengths)
        if var < 9.0:
            warnings.append("sentences are nearly the same length; mix short and medium sentences")
    starts = [s.split()[0].lower().strip(",'\"") for s in sents if s.split()]
    for i in range(len(starts) - 2):
        if starts[i] and starts[i] == starts[i + 1] == starts[i + 2]:
            warnings.append(f"three sentences in a row start with '{starts[i]}'")
    return {"ok": not errors, "errors": errors, "warnings": warnings, "sentences": len(sents), "words": len(WORD_RE.findall(text))}


GOOD = (
    "No. The snack packet covers only 0.8% of the frame, below the 2% minimum needed to box and match reliably. "
    "It sits on the pillow in the background, so I skipped it."
)
BAD = (
    "It's important to note that the product serves as a mere 0.8% of the frame — a testament to its seamless, "
    "meticulous design — and furthermore, we must delve into the vibrant tapestry of the realm."
)


def self_test() -> int:
    g = check_text(GOOD)
    b = check_text(BAD)
    assert g["ok"], f"good fixture failed: {g}"
    assert not b["ok"] and len(b["errors"]) >= 4, f"bad fixture passed: {b}"
    print("ok: human_writing self-test passed")
    return 0


def main(argv: list[str]) -> int:
    if "--self-test" in argv:
        return self_test()
    as_json = "--json" in argv
    paths = [a for a in argv[1:] if not a.startswith("--")]
    if "--stdin" in argv or not paths:
        results = {"<stdin>": check_text(sys.stdin.read())}
    else:
        results = {p: check_text(Path(p).read_text(encoding="utf-8")) for p in paths}
    if as_json:
        print(json.dumps(results, indent=1))
    else:
        for name, r in results.items():
            print(f"{name}: {'OK' if r['ok'] else 'FAIL'} ({r['words']} words, {r['sentences']} sentences)")
            for e in r["errors"]:
                print(f"  ERROR: {e}")
            for w in r["warnings"]:
                print(f"  warn:  {w}")
    return 0 if all(r["ok"] for r in results.values()) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
