# IMPROVER-1: what the independent scoring found

**The system produced an improver that is clearly better at improving solvers, also on kinds of problem it never practised on. It was not shown to be better at making improvers, and improving itself was not shown to be the reason.**

This is **level 5** of the [qualification ladder](../../QUALIFICATION_LADDER.md), whose reading rules were public before any score was opened: a better improvement mechanism, with the gain not credited to self-editing. Level 6 is not met. A test counts only if both scorings support it.

| Test | Pass mark | Study's scoring | Independent scoring | Verdict |
|---|---:|---:|---:|---|
| C1 The test can see a better improver | 1.0 | +1.89 | +2.13 | **Supported** |
| **P1** The evolved improver makes better improvers | 1.0 | +0.9992 | +1.31 | **Not supported** |
| **P2** Improving itself is what mattered | 0.5 | -0.69 | -0.51 | **Not supported** |
| S1 It is better at improving solvers | 1.0 | +4.36 | +5.13 | **Supported** |
| S2 So it is on sealed kinds of problem | 1.0 | +4.15 | +4.07 | **Supported** |
| S3 The improvers it makes are better on sealed kinds | 0.5 | +0.77 | +0.83 | Not supported |
| S4 Improving itself beats being improved by the original | 0.5 | -0.15 | +0.36 | Not supported |
| S5 Later generations still add | 0.5 | +0.53 | +0.65 | Not supported |
| S6 It beats the original given all the computing | 0 | -0.18 | +0.24 | Not supported |

Values are percentage points, averaged over 24 lineages.

## It was not just more computing
Eight rounds of self-improvement also did better than one long run by the original with slightly more computing: +2.41 and +3.19 points on practised kinds, +2.26 and +2.17 on sealed kinds, with all four 95% intervals above zero. This comparison was added while the runs were under way, before any final score existed, and was declared to carry no verdict. (`ADDENDUM.txt` prints "SUPPORTED" because our general program always prints one.)

Improvers edited eight times by the *original* did as well as the self-edited ones (S4). So several short rounds beat one long run, whoever does the editing.

## P1 missed by 0.0008 points
Its corrected p was below 0.05 in both scorings, and the independent gain was above the pass mark. The study's own gain was 0.9992 against a mark of 1.0. The mark was published before the runs, so the verdict stays "not supported". A reader may fairly say that there is **some sign of a better improver, of about 1 point**.

**P2 is the clearer answer, and it is not close.** Improvers built by the *original*, with the same compute, did as well or slightly better. So even if P1 is real, improving itself did not cause it. Ordinary repeated improvement explains it equally well.

## A correction to the p values
Both analysis programs estimate p with random draws. On the independent scores, the study's program gave a corrected p of 0.0488 for S3 and S5, and ours gave 0.0528. `exact.py` counts all 16.8 million sign patterns and gives **0.0521** for both. They miss 0.05 in both scorings. `exact.py` was written after the scores were opened. It changes no final verdict.

## Files
- `final/scores.tar.gz`: all 24 score files. Their hashes are in `LOCKED.sha256`, published at be53bed before either side was opened.
- `final/SECRET.txt`: the hidden seed. Its SHA-256 matches [COMMITMENT.md](COMMITMENT.md).
- `final/TESTS_INDEPENDENT.txt`, `final/ADDENDUM.txt`: output of the frozen analysis. `final/EXACT.txt`: exact p values for both scorings.

## Limits
- Both scorings come from sessions of the same AI model on the same server. This is not outside replication.
- The improvers are small programs in small made-up worlds. Nothing here is about language models or general intelligence.
- The original improver is a weak hill climber, so "better" means better than that.

Study, code and raw data: [cain42-improver-1-self-improvement-test](https://github.com/cainstudio/cain42-improver-1-self-improvement-test).
