import sys, re, pathlib
root = pathlib.Path(sys.argv[1])  # sources/fazio
course = root / "notes/course"
out = ["# Daniel Fazio course: every lesson in one page (UTO-13258, ask 6084)", "",
       "The whole *AI Assisted Agency* course (Client Ascension, Daniel Fazio): the material in Max's zip, held in full under",
       "`sources/fazio/`. One line per lesson: its number, title, runtime and the one-sentence summary from its synthesis.",
       "Open `sources/fazio/notes/course/<module>/<lesson>/README.md` for the synthesis and `transcript.md` for every word.",
       "For what the course teaches as a whole, read [COURSE-DIGEST.md](COURSE-DIGEST.md) first.", "",
       "Generated from the lesson frontmatter by `build_course_map.py`; rerun it rather than hand-editing.", ""]
total = 0; secs = 0
for m in sorted(p for p in course.iterdir() if p.is_dir()):
    lessons = sorted(p for p in m.iterdir() if p.is_dir())
    rows = []
    msecs = 0
    for l in lessons:
        t = (l / "README.md").read_text(encoding="utf-8")
        fm = t.split("---", 2)[1]
        def g(k):
            mm = re.search(rf"^\s*{k}:\s*(.*)$", fm, re.M)
            return mm.group(1).strip().strip('"') if mm else ""
        d = g("duration_seconds"); s = int(d) if d.isdigit() else 0; msecs += s
        rows.append(f"| {l.name[:3]} | {l.name[6:]} | {g('duration')} | {g('summary').replace('|', '/')} |")
        assert (l / "transcript.md").exists(), l
    total += len(lessons); secs += msecs
    out += [f"## {m.name} ({len(lessons)} lessons, {msecs/3600:.1f} h)", "", "| # | Lesson | Runtime | Summary |", "|---|---|---|---|"] + rows + [""]
out.insert(8, f"**Coverage: {total} lessons, {secs/3600:.1f} hours, every lesson with a transcript and a synthesis.**\n")
print("\n".join(out))
print(f"{total} lessons {secs/3600:.1f}h", file=sys.stderr)
