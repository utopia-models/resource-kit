# Rule files derived from the Fazio course

`founder_email_copy.md`, `upwork_oneshot_fazio.md`, `vsl_winning_rubric.md`, `offer_positioning_fazio.md`: current rules. `conflicts_for_card.md`: where the course disagrees with Tyler. `fazio_applied_1130.md`: what was read and changed. `applied.json`: sha256 of every transcript the rules were derived from.

## The routine (T-005086, Tyler card 11-30 "Auto re-apply as modules land")
`fleet-fazio-reapply.timer` on the ledger host runs `control/fazio_reapply/reapply.py --repo /srv/resource-kit file` hourly against the gitops checkout of this repository (the fleet repository holds the script). It uses no model. When a lesson in modules 02, 03, 04, 05 or 08 of `sources/fazio/notes/course/` has a `transcript.md` that is new or changed against `applied.json`, and no `fazio-reapply` task is open, it files one task (feature VSL). A worker then:
1. `python3 control/fazio_reapply/reapply.py pending`, and reads each lesson listed. A re-transcribed lesson also moves its line numbers: `reapply.py cites` names each citation to redo.
2. Diffs it against the four rule files and the generator prompts (`oneshot/upwork/sources/oneshot-auto-sources.md`, `oneshot/upwork/script_rules.py`, `oneshot/upwork/judge_rubric.yaml`, `oneshot/founder/`).
3. Applies what the words support. A line that disagrees with a decision of Tyler's changes no rule: it goes to `conflicts_for_card.md`.
4. Cites each change as `[[C module/lesson.md:LINE]]`, then `reapply.py expand <rule file>` copies the transcript line in (a transcript with no timestamps: `:LINE#N` or `:LINE#N-M` picks the sentence(s) of that paragraph). Never retype a quote.
5. `reapply.py cites` (every citation must resolve), `reapply.py mark <lesson>...`, and adds the module to the ledger in `fazio_applied_1130.md`.

## Where the course text is (changed 2026-11-30)
The single copy of the course is `sources/fazio/` (Max's 2026-10-18 zip of our own LLM-friendly version, unchanged: `notes/course/<module>/<lesson>/transcript.md`). The rule files below were first derived from an earlier capture of the course site whose paths looked like `sources/fazio/text/<module>/<lesson>.md`; those capture files are not in this repository, so the `[F ...]` citations written before 2026-11-30 do not resolve here. The re-apply routine re-reads every lesson of the modules above and redoes each citation against `transcript.md` (`reapply.py cites` lists what is left). `applied.json` keys are `<module>/<lesson>/transcript.md`; the earlier keys were dropped.
