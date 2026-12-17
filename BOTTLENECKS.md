# Known weaknesses: what is explained and what is open

Version 1, 17 December 2026. H numbers are from [V13](https://github.com/cainstudio/cain42-superorganism-v13-meta-eval-transfer). All are internal studies on puzzles we built.

| Weakness | What later studies found | Status | Next step |
|---|---|---|---|
| **H6: no second-round gain** (-0.37 points) | [HIERCOMP-1](https://github.com/cainstudio/cain42-hiercomp-1-rsi-study) (+0.00) and [HIERCOMP-2](https://github.com/cainstudio/cain42-hiercomp-2-inverse-rsi) (-0.21) saw the same flat second round. HIERCOMP-1's authors found that later rounds solved too few hard practice tasks to yield new building blocks | **Open.** Seen three times | The same-start improver tests |
| **H9: logic circuits too hard** (6.0% v 2.3%, below the bar) | [MERT-2](https://github.com/cainstudio/cain42-mert2-targetpool-meta-rsi) reached 20.5%. An [audit](https://github.com/cainstudio/cain42-mert2-hiercomp-fair-baseline-audit) on fresh seeds confirmed 19.4% v 0.0% for a fair baseline, and traced most of it to the algebra it finds, not its learned library | **Partly solved** | None planned: choosing is now the limit (next row) |
| **H10: the judge did not transfer** (+0.00) and wrong answers | [RSE-2](https://github.com/cainstudio/cain42-rse-2-logiccirc-study): 256 circuits fit every puzzle. With ten times the search, the right one is found in 62% of puzzles, but simple rules pick it in 9% to 16% | **Explained.** The shown rows do not hold enough information | Let the solver ask for more rows: 57.2% v 48.5% for random rows, in a follow-up without a published plan |
| **Larger answer pool** | [Pilot](https://github.com/cainstudio/cain42-target-pool-pilot): pool 4.5 times larger, 49% more operations, still 12 of 220 solved | **Dropped** | None. The evaluator never saw a right and a wrong answer together |
| **Learning costs more than it returns** | [V13 audit](https://github.com/cainstudio/cain42-v13-fair-baseline-audit): learning took 38% to 63% of operations and did not pay for itself against a fair baseline | **Open** | [CIE-1](https://github.com/cainstudio/cain42-cie-1-inheritance-study), published 17 December: inheriting repaid its full cost when the world stayed the same, not when it kept changing |

## What this changes
1. Do not repeat H9, H10 or the larger pool as they were. The causes are known.
2. The most useful open question is whether an improver can become a better improver. H6 is one form of it.
3. Every test so far used puzzles we made. A task made by others is overdue.
