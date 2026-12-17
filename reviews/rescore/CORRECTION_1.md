# Correction 1 to the scoring commitment

17 December 2026, 01:01 UTC. Still before any final lineage was run and before the study's plan was frozen.

**The first version of `rescore.cpp` had a bug, now fixed.** To save time it remembered each improver's results, but it did not check which lineage they came from. Two lineages with the same improver were therefore scored on the same worlds, and some comparisons inside a lineage mixed worlds from different lineages. The first cross-check could not see this, because it never scored the same improver twice.

It was found by running the scorer on development lineages: the hand-written improver's lead over the original came out identical in all six, which cannot be right.

| | SHA-256 |
|---|---|
| First version (kept as `rescore_v1_superseded.cpp`) | `13a2b458375fa24859ad553c789d58f14a00cfb419ed08553c884bf593025015` |
| **Version to be used** (`rescore.cpp`) | `f09de84201b4016ef5c3f26043463fced58eddeac17baaa5481ace637cf60bf6` |
| Verdict script (`verdict.py`) | `d045a72699880ec49648dfbb6eea066867c6bb9076750a7ae94241d77b9ba3a6` |

The change is one line. The fixed version again matches the study's engine on 300 of 300 runs. On development lineages, improvers in different lineages now get different worlds, and identical improvers in one lineage get identical results. The hidden seed and its hash are unchanged.
