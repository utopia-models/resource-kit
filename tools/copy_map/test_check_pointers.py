import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import check_pointers as cp

DOC = {"domains": ["a", "b"], "entries": [
    {"id": "x", "domain": "a", "pointers": {"docs": ["https://ok.example", "https://dead.example"], "people": ["P"]}},
    {"id": "y", "domain": "a", "pointers": {"repo": "https://github.com/utopia-models/fleet"}},
    {"id": "z", "domain": "a", "pointers": {"people": ["only a name"]}},
]}


def get(u):
    return "404" if "dead" in u else "200"


def test_problems():
    res, probs = cp.check(DOC, get=get)
    assert res["https://github.com/utopia-models/fleet"] == "private-unchecked"
    assert "x: https://dead.example -> 404" in probs
    assert "z: no pointer URL" in probs
    assert "domain b: no entry" in probs
    assert not any(p.startswith("y:") for p in probs)


def test_private_uses_token():
    res, _ = cp.check(DOC, get=get, get_private=lambda u, t: "200", token="t")
    assert res["https://github.com/utopia-models/fleet"] == "200"


def test_clean_map_passes():
    doc = {"domains": ["a"], "entries": [{"id": "x", "domain": "a", "pointers": {"docs": "https://ok.example"}}]}
    assert cp.check(doc, get=get)[1] == []
