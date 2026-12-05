# Contributing to the resource kit

Issues and pull requests are welcome.

1. Fork, then branch from `main`.
2. Add or change an entry in `map.yaml` (the format is in the README). Point at the source; never paste a copy of it.
3. Run the checks: `python3 scripts/check-map.py` (ids, domains, the ADR-0049 mapping) and `bash scripts/pii-grep.sh`.
4. Never commit real data, credentials or personal details: no client or contact names, no prices tied to a person, no phone
   numbers or personal emails. The `guard` workflow runs gitleaks over full history, the PII grep and the map check; all must pass.
5. Open a PR describing what changed and why. Squash merges only.

By contributing you agree your work is released under the [Apache License 2.0](LICENSE).
