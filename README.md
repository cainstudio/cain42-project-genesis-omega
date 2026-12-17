# CAIN-42 Project Genesis Ω

AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED

**The question: can CAIN-42 build an improver that is better at producing further improvements than the one before it? Not shown yet.** The deciding tests are still being prepared, and their results will be published here or linked from here, whatever they show.

## What is here (17 December 2026)
| | Status |
|---|---|
| [Mission and success levels](MISSION.md) | Fixed |
| [Competitor report](competitors/COMPETITOR_INTELLIGENCE_REPORT.md): 16 papers, 14 repositories | Version 1. **On this question CAIN-42 is behind Hyperagents**, which reports a positive same-start result |
| [Known weaknesses](BOTTLENECKS.md): what earlier studies already explained, and what is still open | Version 1 |
| [Design review of the two improver tests](reviews/REVIEW_V15_before_freeze.md) | Done before any final run. It found a random-number flaw in one test, since fixed |
| [Independent scorer and hidden seed](reviews/rescore/COMMITMENT.md) for the lead improver test | Fixed before any final run. The first scorer had a bug: see [Correction 1](reviews/rescore/CORRECTION_1.md) |
| Two same-start improver tests | In development. No final run yet |
| Outside benchmark: the improvers tune a method on one public RSI-Exam task | In development. The sealed scorer has not been used |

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
