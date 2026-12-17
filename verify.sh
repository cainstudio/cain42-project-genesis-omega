#!/bin/bash
# Offline check: file hashes, no unlisted files, valid index and databases, and the random-number test. Exit code 0 means everything passed.
cd "$(dirname "$0")" || exit 1; ok=0; export LC_ALL=C
sha256sum --quiet -c MANIFEST.sha256 && echo "PASS file hashes" || { echo "FAIL file hashes"; ok=1; }
x=$(comm -3 <(find . -type f ! -path './.git/*' ! -name MANIFEST.sha256 | sort) <(cut -c67- MANIFEST.sha256 | sort)); [ -z "$x" ] && echo "PASS no unlisted or missing files" || { echo "FAIL: $x"; ok=1; }
python3 -I -c "import json;[open(r['file']) for r in json.load(open('index.json'))['records'] if 'file' in r]" && echo "PASS index" || { echo "FAIL index"; ok=1; }
python3 -I -c "
import json,glob
d=json.load(open('observatory/systems.json'))['systems']; assert len({x['id'] for x in d})==len(d)
for x in d: assert x['publication']['url'] and x['publication']['authors'] and x['what_changes'] and x['main_result'] and x['reproduced_by_cain'] is False and (x['code'] is None or len(x['code']['commit'])==40),x['id']
for x in json.load(open('INVENTION_REGISTRY.json'))['entries']: assert all(x[k] for k in('mechanism','prior_art','hypothesis','controls','fails_if')) and x['label'] in('original','adaptation','reproduction','combination')
[json.load(open(f)) for f in glob.glob('observatory/snapshots/*.json')]" && echo "PASS observatory and invention registry" || { echo "FAIL observatory or invention registry"; ok=1; }
t=$(mktemp -d); g++ -O2 -o $t/r reviews/rngcheck.cpp && $t/r && echo "PASS random-number test" || { echo "FAIL random-number test"; ok=1; }; rm -rf $t; exit $ok
