# IMPROVER-1: development scores from the independent scorer

**Development only. These are not results.** They were used to set up the test, on 8 lineages that are not part of the final 24.

| Comparison (points, kinds 0 and 1) | Round d1: 6 lineages, 3 generations | Round d3: 2 lineages, 8 generations |
|---|---:|---:|
| Evolved improver v original, at improving **improvers** (the main question) | +0.97 [-0.60, +2.92] | +0.05, +0.07 |
| Evolved improver v one upgraded only by the original, same job | -0.11 [-1.11, +1.04] | +1.42, -0.01 |
| Evolved improver v original, at improving **solvers** | +2.04 [+0.12, +4.24] | +6.83, +4.04 |
| Evolved improver v the original given all the compute, at improving improvers | not run | -4.56, -5.50 |
| Hand-written improver v original, at improving improvers (check) | +2.61 [+0.35, +4.90] | +1.51, +3.38 |
| Evolved improver v blind random search, at improving improvers | not calculated | -1.37, -0.74 |

Brackets are 95% bootstrap intervals over lineages. With 2 lineages, the two values are shown instead.

**So far:** self-improvement made improvers that are better at improving solvers. It has not shown improvers that are better at making improvers. The frozen plan predicts that the main test will fail.

- `rescored_d1.tsv.gz`, `rescored_d3.tsv.gz`: name, lineage, problem kind, world, gain. Made by `reviews/rescore/rescore.cpp` with the throwaway seed 12345, on 60 (d1) and 100 (d3) worlds per kind.
- `python3 -I reviews/rescore/verdict.py FILE 0,1 CAP3-CAP0` recomputes a row from the unzipped file (use CAP8 for d3).
- The improvers themselves are in the [IMPROVER-1 repository](https://github.com/cainstudio/cain42-improver-1-self-improvement-test), folder `dev`.
