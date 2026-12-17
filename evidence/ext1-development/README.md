# EXT-1: improvers on one outside benchmark task, work so far

**Development only. No improver has been compared yet, and the benchmark's sealed scorer has not been used.** Paused so that IMPROVER-1 can finish first.

**Aim:** take the improvers from IMPROVER-1 without changes, and let each tune 16 settings of a solver for one public RSI-Exam task, `feeder_phase_impedance_inversion` (exact version and file hashes in `SOURCE.txt`). Does a self-improved improver tune better than the original?

| On the 12 public practice cases | Score |
|---|---:|
| The task's starter method | 0.433 |
| Our solver, default settings | 0.724 |
| Our solver, settings chosen by hand | 0.659 |
| The same, without one of those choices | 0.728 |

**Read this with care**
- Claude wrote the solver, so 0.724 is not a gain found by a self-improving system.
- These are practice scores. They say nothing yet about the sealed test.
- Tuning one solver is an adapted use of the task, not a normal RSI-Exam system result.
- The comparison plan will be public before any evolved improver is used.

`solver/` holds the solver and the practice-case generator, `study/` the tuning code. The task's own files are not copied here. Some scripts contain paths from our server.
