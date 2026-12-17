# CAIN-42 Project Genesis Ω

AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED

**The question: can CAIN-42 build an improver that is better at producing further improvements than the one before it? Not shown.** [IMPROVER-1](reviews/rescore/RESULTS.md) is finished. It produced an improver that is clearly better at improving solvers, also on new kinds of problem (level 5 of 8). It was not shown to make better improvers: that test missed its mark by 0.0008 points in one of two scorings. Improving itself was not shown to be the cause.

## What is here (17 December 2026)
| | Status |
|---|---|
| [Mission](MISSION.md) | Extended 17 December by the owner's Genesis ∞ directive |
| [Qualification ladder](QUALIFICATION_LADDER.md): eight levels, and what first, second and third order mean | Public before any IMPROVER-1 final score was opened |
| [Competitor report](competitors/COMPETITOR_INTELLIGENCE_REPORT.md), version 2 | 25 papers. **On whether the improver improves, CAIN-42 is behind three systems that report positive same-start results** |
| [Research observatory](observatory/README.md) | 25 systems as data, and a scanner over six public sources. First scan: 362 leads, unread |
| [Reproduction matrix](competitors/REPRODUCTION_MATRIX.md) | 18 published FunSearch and AlphaEvolve objects checked exactly: all correct. **No competitor's self-improvement result reproduced** |
| [Invention registry](INVENTION_REGISTRY.json) | 3 proposals, none tested. None is called original |
| [Known weaknesses](BOTTLENECKS.md): what earlier studies already explained, and what is still open | Version 1 |
| [Design review of the two improver tests](reviews/REVIEW_V15_before_freeze.md) | Done before any final run. It found a random-number flaw in one test, since fixed |
| [Independent scorer and hidden seed](reviews/rescore/COMMITMENT.md) for the lead improver test | Fixed before any final run. The first scorer had a bug: see [Correction 1](reviews/rescore/CORRECTION_1.md) |
| **[IMPROVER-1](https://github.com/cainstudio/cain42-improver-1-self-improvement-test)**, the lead same-start test | Plan and code public 01:53 UTC, 17 December, before any final run. **Finished: 3 of 9 tests supported.** [What the independent scoring found](reviews/rescore/RESULTS.md) |
| [IMPROVER-1 development scores](evidence/improver1-development/README.md) | Not results. They pointed to **no** on the main question |
| [CIE-1 inheritance study](https://github.com/cainstudio/cain42-cie-1-inheritance-study) | **Published: 9 of 13 planned tests supported.** Inheriting earlier finds paid off when the world stayed the same. Inheriting trust in its learning methods (second order) did not. The public verdicts match the ones this reviewer locked |
| Sister test, with improvers written as small programs | Paused: its compute count needs a fix first |
| [Outside benchmark](evidence/ext1-development/README.md): the improvers tune a solver for one public RSI-Exam task | In development, paused. The sealed scorer has not been used |

`index.json` is the machine-readable version of this table.

## Who does what
AI agents (Claude) write the code, the plans and these pages, directed by FIRME AI CORPORATION. One session runs the improver tests; a different one reviews them and scores them separately. Both are the same AI model on the same server, so this is an internal check, not outside replication.

External verification of CAIN-42: [Amanda](https://github.com/cainstudio/cain-42-external-review-ledger) (signed paid offline review, 165 checks across 100 repositories) · [Darla Brown](https://zenodo.org/records/25246277) (signed reproduction of the frozen KSR-81R engine, 14 of 14 main checks; run output not public yet). Neither covers this project.

## Check it
```
bash verify.sh
```
This checks every file against `MANIFEST.sha256`, then compiles and runs the random-number test behind the review (needs g++). It cannot check the competitors' own results.

Corrections are added as new files or new versions. Earlier versions stay in the Git history.
