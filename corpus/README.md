# Interview answer corpus

JSONL, one row per line, one file per question type (`corpus/all.jsonl` is the build output of `tools/interview build`; do not edit it).
Fields: `question_type`, `question`, `answer`, `structure[]`, `source_url`, `source_title`, `license`, `license_evidence_url`, `quote` (`verbatim` | `close_paraphrase`), `role`, `seniority`, `fetched`; some rows add `answer_quality` (good|bad), `source_path`, `source_commit`, `license_note`.

License per row. Openly licensed (MIT, Apache-2.0, CC-BY-4.0) rows hold the full answer; `GPL-3.0` rows (awesome-behavioral-interviews) are copyleft, drop them with `--no-copyleft` before training or redistribution; `all rights reserved; excerpt/paraphrase` rows are short excerpts (about 60 words or fewer) kept for retrieval with a link. Link-only sources (Hello Interview, Exponent, Glassdoor) are never stored: see `interview/sources.yaml`.
Most answers are model answers written by guide authors, not real candidates' transcripts. Bank notes fill slots only; they never set structure or wording.
