#!/bin/bash
# The fixed final analysis for IMPROVER-1. usage: final.sh FILE   (all rescored lineages in one file)
# Pass marks are fractions (0.01 = 1 point). Each call is one Holm family, as the plan says. Kinds and streams have equal numbers of worlds, so plain means weight them equally.
cd "$(dirname "$0")" || exit 1; f=$1; v() { python3 -I verdict.py "$f" "$@"; }
echo "GATE";      v 0,1 CAPH-CAP0@0.01
echo "PRIMARY (P1, P2)";   v 0,1 CAP8-CAP0@0.01 CAP8-CAPF@0.005
echo "SECONDARY (S1, S4, S5, S6, then S2, S3 on sealed kinds)"; python3 -I verdict.py "$f" mixed 0,1:A8-I0@0.01 0,1:A8-F8@0.005 0,1:CAP8-CAP4@0.005 0,1:CAP8-LONG@0 2,3,4:A8-I0@0.01 2,3,4:CAP8-CAP0@0.005
echo "NO VERDICT, for context"; v 0,1 CAP8-CAPH CAPR-CAP0 HAND-I0 LONG-CAP0 | sed -E 's/  p .*//'
