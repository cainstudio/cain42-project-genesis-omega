# Qualification ladder and definitions of order

AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED

Eight levels set by the project owner, and the evidence each one needs. **Published while the final runs of [IMPROVER-1](https://github.com/cainstudio/cain42-improver-1-self-improvement-test) were under way and before any of its final scores were opened.** This is our own ladder, not a scientific standard. No level on it implies AGI. It replaces the seven levels in [MISSION.md](MISSION.md).

## What "order" means
Let `V(s)` be how well solver `s` does on fresh tasks. Let `E(x)` be what improver `E` makes of `x` with a fixed budget. `s0` and `E0` are the same starting solver and starting improver for everyone.

- **Skill at improving solvers:** `Q1(E) = average of V(E(s0)) - V(s0)`
- **Skill at improving improvers:** `Q2(E) = average of Q1(E(E0)) - Q1(E0)`
- **In general:** `Qn+1(E) = average of Qn(E(E0)) - Qn(E0)`

| Order | Claim, for a changed improver `E'` | In IMPROVER-1 |
|---|---|---|
| First | A solver got better: `V(s') > V(s)` | What every improver does to a solver |
| Second | The improver got better at improving solvers: `Q1(E') > Q1(E0)` | S1 (practised kinds) and S2 (sealed kinds): A8 - I0 |
| Third | The improver got better at improving improvers: `Q2(E') > Q2(E0)` | P1: CAP8 - CAP0 |
| Higher | The same for `Q3` and above | Not tested |

Both sides get the same start, the same budget and the same fresh tasks. The number of generations is not an order.

**"Recursive" needs one more thing: cause.** An improver can get better because something else improved it. Self-improvement is the cause only if the self-edited improver also beats one that the original edited for the same number of rounds: S4 for second order, P2 for third.

**Comparing with other work.** The same-start tests in Hyperagents, Waiting for Gödel and AIDE² ask how well an improver improves a *task system*. By these definitions they are second-order tests, like S1 and S2, not like P1. Other authors use the words differently.

## What each level needs
Every level needs a plan published before the final run, fresh seeds, the pass marks in that plan, and the same verdict from a second, separately written scorer.

| Level | Needs | Standing on 17 December 2026 |
|---|---|---|
| 1. Better task solving | Beats a frozen baseline at equal total compute, learning included | **Met in some worlds** (CIE-1 T1 and T3). Not where tasks share nothing (T11) |
| 2. Better invention and discovery | Later generations find more new, useful parts than an engine that starts fresh, at equal compute | **Not met** (CIE-1 T12: 7.4 points worse) |
| 3. Better research procedures | The system chooses its own experiments better than a fixed rule, at equal compute, practice included | **Partly met** (SCI-1: learned choices helped, but practice did not repay its cost) |
| 4. Transfer and inheritance | Both: inheritance repays its cost, and something carried from one domain helps in another | **Partly met** (inheritance in CIE-1; nothing was carried between domains there) |
| 5. A better improvement mechanism | Second order: S1 **and** S2. It is called *self-improved* only if S4 is supported too | Being tested |
| 6. Repeated over generations, reproducibly | Level 5, plus P1, P2, S5 **and S6**. Then a second study with a public plan, new seeds and improvers of a different form (not these 22 numbers) supports the same tests | Being tested, first half only |
| 7. Higher order, reproduced by outsiders | A supported matched test of `Q3` or above, and an outside person who repeats the main result with their own run | Not tested |
| 8. General recursive improvement | Level 6 in at least three materially different environments, one of them not built by us; no loss at equal compute; outside replication | Not tested |

**Why level 6 asks for third order.** The owner's level 6 is "multi-generational second-order" improvement. A gain can feed the next round only if improvers get better at improving improvers, so we ask for P1. S6 is there because a longer chain proves little if the original does as well with the same total compute.

## How each IMPROVER-1 outcome will be read
- **S1 and S2 supported, P1 not:** level 5. The improver got better at improving solvers, not at improving improvers. No self-feeding growth shown.
- **S1 and S2 supported, S4 not:** level 5, but the gain is not credited to self-editing: the original's edits did about as well.
- **S1 supported, S2 not:** the gain stays with the kinds of task it practised on. Level 5 is not met.
- **P1 and P2 supported:** a third-order, self-caused step in these small worlds. Level 6 still needs S5, S6 and the second study.
- **C1 not supported:** nothing is concluded about P1.
- **In every case:** the gain is over *this* original, a weak hill climber with a known flaw. Beside it we report the evolved improver against a hand-written one, against random search, and, for improving solvers, against the original given all the compute (A8 - LONG, no verdict).

## What we knew when writing this
- Two development lineages gave S1 +5.6 points, P1 +0.1 and S6 -4.0. Level 5 therefore looked likely and level 6 unlikely. S2 had never been run.
- The standings for levels 1 to 4 describe finished studies. Their criteria were written afterwards, so they are not advance tests.
- Claude, an AI agent, wrote the criteria, the engines and the worlds.

## Outcome, added 17 December 2026 after both scorings were locked
Everything above is unchanged since it was published at 51f21fa. [IMPROVER-1 result](reviews/rescore/RESULTS.md): C1, S1 and S2 supported; P1, P2, S3, S4, S5 and S6 not supported.

- **Level 5 is met, and the gain is not credited to self-editing,** because S4 is not supported.
- **Level 6 is not met.** P1, P2, S5 and S6 would all be needed. P1 missed its pass mark by 0.0008 points in one scoring; P2 was negative in both.
