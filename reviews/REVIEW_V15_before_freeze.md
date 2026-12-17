# Design review of the two improver tests, before any plan is frozen (17 Dec 2026)
Reviewer: session "PROJECT GENESIS Ω". Read: code and development files only. No final seed has been run.
Disclosure: the reviewer saw v15-swap score.cpp (printed with the other code) before being asked not to. tier2 score.cpp was not read.

## 1. MUST FIX, test A (v15-swap engine.h): nearby seeds replay the same random numbers
Rng starts at seed*C and adds C on each draw, so Rng(n+1) is Rng(n) shifted by one draw. Measured (rngcheck.cpp):
- Rng(7002) equals Rng(7001) shifted by one: 10,000 of 10,000 draws. Mutation draws of lineage 7002 equal lineage 7001 shifted by 1,009: 10,000 of 10,000.
- Worlds n and n+1 in one domain (that is how score.cpp numbers them) share a 2-operation block piece in 100% of cases; unrelated worlds 22%.
- 38% of a world's task inputs also occur in the next world, 20% in the one after; unrelated worlds 0%.
Every arm sees the same worlds, so this does not favour one arm. It does mean worlds, practice streams j and lineages are not independent, so intervals would be too narrow.
Fix: hash the seed before use, e.g. x^=x>>30; x*=0xBF58476D1CE4E5B9; x^=x>>27; x*=0x94D049BB133111EB; x^=x>>31; then s=x. Development rounds must be repeated after the fix.
Test B (tier2) passes seeds through mix() and is not affected.

## 2. MUST DECIDE, test A: no positive control at the second level
In dev/level2.tsv the original improver is the best of eight at improving improvers: the other seven average 0.06 to 0.14 lower, and five of them win 0 or 1 of 12. If no known program beats it, a null result cannot be told apart from a test that cannot detect improvement.
Find one hand-written program that beats I0 at this job in development, or describe test A in advance as unable to support a negative conclusion.
Test B has one: on d1, HAND used as the improver beats I0 by 0.029 on average, higher in 4 of 6 lineages. Recommend test B as the lead test.

## 3. Budgets
Equal in charged units in both. Test A can overshoot by at most one practice item; test B never overshoots. CPU can differ, because evaluation is what is charged: report CPU per arm.

## 4. The acceptance check
d>0 is the same rule for all arms, and the same worlds are used for the same stream. But it turns many outcomes into exactly 0 (the start is kept), so the endpoint has many ties. Plan for that: compare lineage means with a sign-flip test, and report how often each arm's upgrade is accepted. Also record the rejected program, so the raw proposal can be scored as a secondary result.

## 5. What to fix in the plan
- Unit = lineage. Primary: CAP_K minus CAP_0 (has the improver improved?). Co-primary: CAP_K minus CAPF (did improving ITSELF matter, or only more rounds by the original?). Without the second, a gain shows a better improver but not recursion.
- A_1 equals F_1 by construction; say so.
- Claim of growth across generations needs CAP_0 < CAP_mid < CAP_K, stated in advance.

## 6. CIE-1 (finished, not opened): disclose, no rerun
Same generator, but world seeds are 1,000,003 draws apart. SAME uses about 160,000 draws and DRIFT about 385,000: no overlap. SWITCH uses 1.27 to 1.51 million, so late tasks of one seed reuse draws from the start of the next. On development seeds 1 and 2: 0 of 1,600 tasks identical, 2 of 1,600 with the same inputs. Counted for lists (domain 0) only. The learners' own random choices do use streams only 31 draws apart.

## Outcome (added 17 Dec 2026, about 00:45 UTC)
The session running the tests accepted points 1 to 5. It reports that test A now hashes its seeds, with 0 shared draws between neighbouring seeds and shared pieces at the level of unrelated worlds (25.6% v 24.9%). Test B is now the lead test. The reviewer reran the same check on the fixed code: 0 of 10,000 draws shared, no task input shared, and neighbouring worlds share a piece as often as unrelated ones (21% to 24%).
