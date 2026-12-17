# Addendum 2: the final analysis, fixed in advance

17 December 2026, 01:10 UTC. No final lineage had been run and the study's plan was still a draft.

- `final.sh`, SHA-256 `20bb7d70a3ea175600e2c1dc8c83073383d062004c61a3bc60bda44aa281161c`, runs every test in the plan with its pass mark. The check C1, the two primary tests and the six secondary tests are three separate Holm families.
- `verdict.py`, SHA-256 `3dc4f78ef881daf553a07dfc3d596dfe24c0ca1e03a848144c8b1ea7804c3da7`, replaces the version listed in Correction 1. It can now take different problem kinds for different tests in one family. The statistics are unchanged.
- On made-up data for 24 lineages with known effects, it supported the five real effects and none of the four zero effects.
- A test counts as supported only if this scoring and the study's own scoring both support it.

If the frozen plan differs from `final.sh`, a further addendum will say so before any result is opened.
