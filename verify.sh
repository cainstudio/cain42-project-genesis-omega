#!/bin/bash
# Offline check: file hashes, no unlisted files, valid index, and the random-number test. Exit code 0 means everything passed.
cd "$(dirname "$0")" || exit 1; ok=0; export LC_ALL=C
sha256sum --quiet -c MANIFEST.sha256 && echo "PASS file hashes" || { echo "FAIL file hashes"; ok=1; }
x=$(comm -3 <(find . -type f ! -path './.git/*' ! -name MANIFEST.sha256 | sort) <(cut -c67- MANIFEST.sha256 | sort)); [ -z "$x" ] && echo "PASS no unlisted or missing files" || { echo "FAIL: $x"; ok=1; }
python3 -I -c "import json;[open(r['file']) for r in json.load(open('index.json'))['records'] if 'file' in r]" && echo "PASS index" || { echo "FAIL index"; ok=1; }
t=$(mktemp -d); g++ -O2 -o $t/r reviews/rngcheck.cpp && $t/r && echo "PASS random-number test" || { echo "FAIL random-number test"; ok=1; }; rm -rf $t; exit $ok
