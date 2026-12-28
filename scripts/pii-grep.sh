#!/usr/bin/env bash
# Fails if the tree holds a phone number, a personal email or a private path. Copied from utopia-models/eagle-eye
# scripts/pii-grep.sh. sources/fazio/ is the course as received (NOTICE): its transcripts hold caption timings and the
# course's own sample numbers, so the phone and private-path checks skip it (its sample paths are the course author machine); the email check still reads it.
# Names of clients and contacts are checked before a push by the fleet's private list (eagle/kit/publish_check.py in
# the fleet repository), never written here: a list of private names in a public file would be the leak.
set -u
bad=0
files=$(git ls-files)
chk(){ out=$(echo "$files" | grep -v -E "${4:-^$}" | tr '\n' '\0' | xargs -0 grep -n -I -E "$2" 2>/dev/null | grep -v -E "$3" || true); [ -n "$out" ] && { echo "PII/private match ($1):"; echo "$out"; bad=1; }; }
chk phone '(\+?1[-. ])?\(?[0-9]{3}\)?[-. ][0-9]{3}[-. ][0-9]{4}' '(doi\.org|springer\.com|repec\.org|/10\.[0-9]{4,})' '^sources/fazio/'
chk email '[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}' '(@example\.|\.example(\b|\.)|noreply@|name@yourdomain\.com|send@getnike\.com|support@nike\.com|@users\.noreply\.github\.com)'
chk private-path '(/home/[a-z]+/|/Users/[a-z]+/)' '/home/you/' '^sources/fazio/'
[ $bad = 0 ] && echo "✓ no PII matches."
exit $bad
