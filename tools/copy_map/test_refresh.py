import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import refresh

def fake(path):
    if path.endswith("/releases/latest"):
        return {"tag_name": "v2"}
    if path.startswith("search/"):
        return {"items": [{"full_name": "a/known", "stargazers_count": 1}, {"full_name": "b/new", "stargazers_count": 9}]}
    return {"archived": False}

def test_release_and_candidate():
    doc = {"domains": {"d": {"search": ["q x"], "entries": [{"id": "k", "repo": "a/known", "version": "v1"}]}}}
    ch = refresh.refresh(doc, fake, "2026-11-29")
    assert any("v1 -> v2" in c for c in ch) and any("b/new" in c for c in ch)
    assert doc["domains"]["d"]["candidates"][0]["repo"] == "b/new"

def test_no_change():
    doc = {"domains": {"d": {"entries": [{"id": "k", "repo": "a/known", "version": "v2"}]}}}
    assert refresh.refresh(doc, fake, "2026-11-29") == []

def test_flat_resource_kit_shape():
    doc = {"entries": [{"id": "e", "pointers": {"repo": ["https://github.com/a/known", "https://github.com/a/x"]}, "version": "v1"},
                       {"id": "n", "pointers": {"docs": "https://x"}}]}
    ch = refresh.refresh(doc, fake, "2026-11-29")
    assert ch == ["e: v1 -> v2"] and doc["entries"][0]["version"] == "v2"
