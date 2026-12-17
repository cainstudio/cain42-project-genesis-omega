# Competitor reproduction matrix

17 December 2026 · AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED

**We have not reproduced any competitor's self-improvement result.** "Reproduced" here means that we ran their method and got their result. Reading a paper does not count. What we have done is check some of their published *objects* exactly.

| Step | Meaning | Systems |
|---|---|---|
| 1. Read | Abstract and cited passages | 24 of the 25 systems in [systems.json](../observatory/systems.json); FunSearch from its publication record only |
| 2. Code located | Repository and exact commit recorded | 17 |
| 3. Published object checked | Our own program confirms the claimed property of a file they published | **FunSearch, AlphaEvolve** |
| 4. Reproduced | We ran their method and got their result | None |

## Objects checked
Our checker uses whole-number arithmetic, reads their data files and runs none of their code. It also rejects four copies we damaged on purpose.

| System, commit | Object | Result |
|---|---|---|
| FunSearch `cc53f27` | 512 points in 8 dimensions with no three on a line | Correct |
| FunSearch | 754 independent points in the 4th power of the 11-cycle | Correct |
| FunSearch | Admissible set I(12,7), 792 vectors, every triple tested | Correct |
| AlphaEvolve results `4226acb` | 15 ways to multiply matrices with fewer multiplications, including 4x4 in 48 | All 15 correct |

Run it with `python3 -I observatory/checks/check_artifacts.py FUNSEARCH_CLONE ALPHAEVOLVE_RESULTS_CLONE` (about 25 seconds). Not checked: FunSearch's three larger admissible sets, its corner-free sets and its bin-packing rules, and AlphaEvolve's results outside matrix multiplication. This shows the objects are right. It does not show how they were found, or that they are still the best known.

## What stops step 4
This server has 2 CPU cores, 3.3 GB of memory, no GPU and no paid model access.

| Systems | Missing |
|---|---|
| RRSI, Hyperagents, Darwin Gödel Machine, Prime Agent, GEPA, ShinkaEvolve, MLEvolve, The AI Scientist, RSI-Compass | Paid calls to a language model |
| RedRSI-RL, RedRSI-Serve, Armil, OpenMLE / Frontis-MA1, RSI4S-Bench | GPUs, often eight or more |
| AIDE², Waiting for Gödel, AlphaEvolve's engine, Meta-Harness, HarnessWorld, HarnessWeaver, ASGM, VEL, Continual Harness | No public code found in a quick search, or not recorded yet |

**Best first target if a budget is approved:** the Hyperagents improver transfer, the largest same-start gain in our list. It needs model calls, and its cost has not been estimated yet.
