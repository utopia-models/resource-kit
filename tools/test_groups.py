"""The six shelves: every entry stands on one, a play is complete, the printed shelf is the one asked for. No network."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import groups  # noqa: E402

PLAY = {"use_when": "always", "example": "Hi Ada,\n\nOne line.", "example_from": "our own text", "worth": "opinion", "weakness": "Nobody measured it."}


def doc(**entry):
    e = {"id": "a", "domain": "x", "target": "A", "copy": "Do one thing.", "pointers": {"docs": "https://example.com/a"}, **entry}
    return {"domains": ["x", "y"], "groups": {"one": {"title": "One", "for": "x", "domains": ["x"]}, "two": {"title": "Two", "for": "y", "domains": ["y"]}}, "entries": [e]}


def kit(*args):
    return subprocess.run([sys.executable, str(ROOT / "tools" / "kit"), *args], capture_output=True, text=True)


class Shelves(unittest.TestCase):
    def test_every_entry_of_the_real_map_stands_on_a_shelf(self):
        d = groups.load()
        self.assertEqual(groups.problems(d), [])
        self.assertEqual([e["id"] for e in d["entries"] if not groups.shelves(e, d)], [])
        self.assertEqual(list(d["groups"]), ["hermes", "campaigns", "recruiters", "marketing", "video", "building"])

    def test_an_entry_goes_where_its_domain_goes_unless_it_says_otherwise(self):
        d = doc()
        self.assertEqual(groups.shelves(d["entries"][0], d), ["one"])
        d = doc(groups=["two"])
        self.assertEqual((len(groups.members(d, "one")[1]), len(groups.members(d, "two")[1])), (0, 1))

    def test_a_play_says_when_what_example_and_worth(self):
        self.assertEqual(groups.problems(doc(play=PLAY)), [])
        for k in groups.PLAY:
            self.assertTrue(groups.problems(doc(play={**PLAY, k: ""})), k)
        self.assertTrue(groups.problems(doc(play={**PLAY, "worth": "great"})))
        self.assertEqual(groups.problems(doc(play={**PLAY, "letter": True})), [])
        self.assertTrue(groups.problems(doc(play={**PLAY, "letter": "maybe"})))
        self.assertTrue(groups.problems(doc(play=PLAY, copy="Do this. And that.")))
        self.assertTrue(groups.problems(doc(groups=["nowhere"])))
        self.assertTrue(groups.problems({**doc(), "domains": ["x", "y", "z"]}))

    def test_the_page_shows_the_example_as_a_quote_and_its_source(self):
        page = groups.page(doc(play=PLAY), "one")
        for want in ("**Use it when:** always", "**The rule:** Do one thing.", "> Hi Ada,\n>\n> One line.", "**Worth:** opinion", "<https://example.com/a>"):
            self.assertIn(want, page)

    def test_the_command(self):
        r = kit("group", "hermes", "--json")
        got = json.loads(r.stdout)
        self.assertEqual((r.returncode, got["group"]), (0, "hermes"))
        for p in got["plays"]:
            self.assertTrue(p["rule"] and p["example"] and p["use_when"] and p["worth"] and p["where"], p["id"])
        self.assertGreaterEqual(len([p for p in json.loads(kit("group", "campaigns", "--json").stdout)["plays"] if p.get("letter")]), 4)
        self.assertEqual(len(kit("group").stdout.splitlines()), 6)
        bad = kit("group", "nowhere")
        self.assertEqual((bad.returncode, "hermes" in bad.stderr), (2, True))
        self.assertEqual(kit("lookup", "cold email follow-up").returncode, 0)


if __name__ == "__main__":
    unittest.main()
