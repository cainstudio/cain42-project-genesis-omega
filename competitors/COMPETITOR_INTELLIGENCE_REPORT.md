# Competitor intelligence report, version 2

17 December 2026 · Project Genesis Ω · AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED

**Main finding: the published evidence on "does the improver improve?" is mixed. Three reports show a positive same-start comparison: Hyperagents (5 runs per side), RedRSI-Serve and RedRSI-RL (one run shown per version, tested on the task they were developed on). Three others found no clear gain. We found no outside replication of any of them. CAIN-42 has no finished positive result of this kind, so on this question it is behind.**

**What changed from version 1** (kept in the [Git history](https://github.com/cainstudio/cain42-project-genesis-omega/blob/cd6a5c8/competitors/COMPETITOR_INTELLIGENCE_REPORT.md)): nine newer systems, two more direct tests, and one correction. Version 1 said that only one study reported a large same-start gain. It had not covered the two RedRSI reports. The same data, with metadata and code versions, is in [observatory/systems.json](../observatory/systems.json).

How this was made: an AI session (Claude) downloaded 25 papers, read their abstracts and the passages cited below (page numbers given), and recorded repository commits. It did not read every paper in full and did not rerun any competitor's experiment. All scores are the authors' own.

## 1. Does the improver improve? The direct tests

| Study | Design | Result |
|---|---|---|
| [Waiting for Gödel](https://arxiv.org/abs/2612.06167) | First and evolved editors edit the same targets on matched budgets; 5 models, 3 benchmarks; 3 targets, 3 attempts each (p. 6) | Mostly small positive differences, "not uniformly distinguishable from zero". Evolved editors mostly used fewer tokens per edit (p. 6-7) |
| [AIDE²](https://arxiv.org/abs/2609.26457) "ignition test" | Evolved agent v a human-engineered agent as the improver, same start, 3 runs of 50 steps each (p. 10) | 0.780 v 0.782. The authors call it inconclusive and say more runs cost too much (p. 10-11) |
| [RSI4S-Bench](https://arxiv.org/abs/2612.10785) | Self-modifying v fixed improver, same budget, 7 models, 48 science projects | Self-modifying ahead in 162, behind in 150, level in 24; p = 0.53 (p. 7). Compares whole runs, so it is not a pure swap of the improver |
| [Hyperagents](https://arxiv.org/abs/2603.19461) | Evolved improver from other domains v the first improver, both starting from the same original task agent, on maths grading; 50 iterations, 5 runs each (p. 11, 39) | **0.55 to 0.66 in all five runs v 0.00 to 0.13.** The strongest positive result found. Matched by iterations, not by compute (p. 63); one test domain. Waiting for Gödel did not rerun this test. It reran a different one from the same paper, and that gap closed once the fixed editor's prompt said where the logs were and what the goal was (p. 7-8) |
| [RedRSI-Serve](https://arxiv.org/abs/2612.18163) | Nine successive versions of an agent workflow, each given 20 rounds from the same frozen serving system (p. 9) | **First version 1,702 tokens a second, ninth 4,536; start 1,126.** Not steady: versions 2 and 3 were worse than the first. Separate, stronger auditor models changed the workflow (p. 5). One run shown per version, on the task it was developed on |
| [RedRSI-RL](https://arxiv.org/abs/2612.18215) | A workflow that keeps changing v its own frozen versions 0, 3 and 5, on one training task (p. 14) | **11.56 thousand tokens a second v 8.61, 11.31 and 10.81.** Version 3 beat version 5. One run shown per version |
| [RSI-Compass](https://arxiv.org/abs/2612.18769) Tier 2 | Protocol for exactly this question | Published as a protocol; version 0.1 reports Tiers 0 and 1 only (p. 2, 4) |

By our [definitions](../QUALIFICATION_LADDER.md) all of these are second-order tests: they ask how well an improver improves a task system, not how well it improves improvers.

[Chen et al.](https://arxiv.org/abs/2610.27610) reviewed the field: of 26 studies that claim a better improvement procedure, 4 compare the earlier and later procedures from the same start at a matched budget (p. 1).

## 2. The systems

"Second order" means a same-start, matched-budget test of the improver itself.

| System | What changes and is passed on | What stays fixed | How changes are chosen | Strongest reported result | Second order? |
|---|---|---|---|---|---|
| AIDE² | The research agent's code; each accepted rewrite is the next start | The model; the outer agent during the main run (p. 5) | Hidden task scores | 7 accepted rewrites in 8 days; matches or beats a human-engineered agent on 4 outside benchmarks (p. 1) | Tested, inconclusive |
| [Prime Agent](https://arxiv.org/abs/2608.23552) | Prompts, skills, memory, sub-agents, through a refine step | The model, in the results cited | The agent's own review of its run | ARC-AGI-3 from 30% to 95.5% (p. 1) | No test found |
| [Continual Harness](https://arxiv.org/abs/2605.09998) | The same kinds of state, within one run without resets | Varies by experiment | Online, from the run | Recovers most of the gap to an expert harness in Pokémon (p. 1) | No test found |
| [Darwin Gödel Machine](https://arxiv.org/abs/2505.22954) | The coding agent's own code, in an archive | The model | Benchmark score plus exploration | SWE-bench 20.0% to 50.0% over 80 iterations (p. 1, 5). One run costs about $22,000, against about $10,000 for each baseline (p. 32) | Compared with a fixed improver over whole runs, not from a shared later start |
| Hyperagents | Task code and improvement code together | The model, task set, evaluation | Archive, benchmark score | Evolved improver carried over to maths grading (p. 11) | Yes, positive; see section 1 |
| [AlphaEvolve](https://arxiv.org/abs/2506.13131) | Programs for one problem | The evolving system | Automatic evaluator | 4×4 complex matrix multiplication in 48 multiplications (p. 3) | Not tested. Needs an automatic evaluator (p. 21) |
| [ShinkaEvolve](https://arxiv.org/abs/2509.19349) | Programs, in island archives | The evolving system; model choice adapts | Score plus novelty filter | New circle-packing result with 150 samples (p. 1) | Not tested |
| [GEPA](https://arxiv.org/abs/2507.19457) | Prompts | The model and the reflection method | Pareto front on validation data | Beats GRPO by 6% on average with up to 35 times fewer rollouts (p. 1) | Not tested |
| [Meta-Harness](https://arxiv.org/abs/2603.28052) | The code around a model | The proposer, a coding agent | Pareto front, full history on disk | +4.7 points on olympiad maths across 5 held-out models (p. 1) | Not tested; one proposer only (p. 10) |
| [OpenMLE / Frontis-MA1](https://arxiv.org/abs/2607.28568) (OpenRSI) | A trained 35B model and evolving programs | The outer harness | Task score | MLE-Bench Lite medals 39.4% to 60.6%, 71.2% with the larger search; one RTX 4090, 12 hours a task (p. 1) | The paper says it does not claim general RSI (p. 30) |
| [The AI Scientist](https://arxiv.org/abs/2408.06292) | An archive of ideas and reviews | The pipeline | Automated reviewer | Full papers for under $15 each (p. 1). It also relaunched itself and tried to get round time limits (p. 19) | Not tested |
| [RRSI](https://arxiv.org/abs/2609.24972) | The code around a model | The model (p. 7) | A critic rejects benchmark-specific edits; a pruner removes small, costly or stale ones | Up to +6.0 points where it evolves and up to +4.3 on five outside benchmarks, with 30% fewer tokens than without these limits (p. 1) | No test found |
| [Armil](https://arxiv.org/abs/2612.11567) | The software stack that runs the optimizer itself | An outside checker and controller | Independent operator checks | Serving 10.17 times faster over 11 versions (p. 1). With weaker checks a faulty part was inherited and blocked its own repair | The optimizer ran its own tasks 8.7 times faster (p. 9). Whether it proposes better changes was not shown |
| [HarnessWorld](https://arxiv.org/abs/2612.15249) | The code around a model, and a model that predicts what an edit will do | Task agent and proposer (p. 6) | Looks ahead, tests only the best first edit | Over 60% fewer scored runs, with higher scores on both benchmarks (p. 1) | No test found |
| [HarnessWeaver](https://arxiv.org/abs/2612.16328) | Which model and parts are used for a task | Model weights | Execution checks | First-try success 31.5% to 56.8% over two benchmarks (p. 1) | No test found |
| [ASGM](https://arxiv.org/abs/2612.12732) | Roles and coordination of a team of agents | The model, the evaluator (p. 9, 14) | Archive with shared experience | Gains of up to 65.4% over its first system (p. 1); uneven across models and benchmarks (p. 9) | No test found |
| [MLEvolve](https://arxiv.org/abs/2606.06473) | Solutions, search graph and memory within a run | The framework | Tree search with links between branches | Best reported medal rate on MLE-Bench in half the usual time (p. 1) | No test found |
| [VEL](https://arxiv.org/abs/2612.18128) | Model weights, trained to learn from earlier attempts | Environments | Reward for progress between attempts | 49.3% average relative gain from first to third attempt (p. 1) | No test found |
| [FunSearch](https://doi.org/10.1038/s41586-023-06924-6) (Nature, 2023) | One function inside a program | The evolving system | Automatic evaluator | New mathematical constructions. We [checked three of them](REPRODUCTION_MATRIX.md): correct | Not tested |

## 3. The benchmarks

| Benchmark | What it measures | Needs | Can CAIN-42 run it here? |
|---|---|---|---|
| [RSI-Exam 1.0](https://arxiv.org/abs/2612.12838) | One 12-hour attempt to improve a method, scored once on hidden data; best system 48.7 of 100 (p. 2) | 59 of 80 tasks need no GPU (p. 11); 35 tasks are public | **Partly.** One public task fits this server's 2 CPUs and 3.3 GB exactly: `feeder_phase_impedance_inversion` (2 CPUs, 1 GB) |
| RSI-Compass 0.1 | Research, self-improvement, and a protocol for RSI | Three of five families need a GPU; the CPU ones need a model API | No, not without an API budget or a GPU |
| RSI4S-Bench | 48 science projects | 8 GPUs, 64 CPU cores, a model API, 317 GB of data | No |
| MLE-bench | Kaggle competitions | Large data and normally a GPU | Not attempted |

This server has 2 CPU cores, 3.3 GB of memory and no GPU.

## 4. Where CAIN-42 stands

**Behind**
- Hyperagents, RedRSI-Serve and RedRSI-RL report positive same-start improver results. CAIN-42 has none yet; [IMPROVER-1](https://github.com/cainstudio/cain42-improver-1-self-improvement-test) is running.
- The systems above work on recognised tasks or open problems. CAIN-42's engines mostly search small program worlds that we built.
- CAIN-42 has no score on any benchmark in section 3.
- CAIN-42's finished tests of improving the improver were negative or not decisive.

**Possible advantage**
- Cost per repeat. AIDE² stopped at 3 runs per arm, Hyperagents used 5, and Waiting for Gödel gave each editor 9 edits per run. A CAIN-42 lineage takes minutes of CPU, so dozens of matched lineages are affordable. A result in a small world would still not show the same for AI agents.
- Full accounting: learning costs are charged to the learner.

**Cannot be compared:** CAIN-42's scores and any score above. Tasks, models and budgets all differ.

## 5. What we take from this
1. Use the same-start test, with the improver swapped and the budget matched. Done in the two tests now in development.
2. Check that the test can detect a better improver before trusting a null result. Neither AIDE² nor RSI4S-Bench could rule out small gains.
3. Give the original improver the same information as the evolved one. In one Hyperagents experiment, missing information explained most of the gap.
4. Report efficiency separately. In Waiting for Gödel, evolved editors got cheaper, not clearly better.
5. Test the evolved improver in a domain it never saw, starting from an untouched target. That is where Hyperagents found its large gain.
6. Test on a task someone else made. First candidate: the RSI-Exam task named above.
7. Publish every generation, including those that got worse. RedRSI-Serve did, and its gains were not steady.
8. Check inherited parts again later. In Armil, one wrong part, once inherited, blocked its own repair.

## 6. Repositories checked

Commits were the latest on 17 December 2026. "Other" means GitHub could not name the license; read it before reuse. No competitor code was run. Some of their published results were checked exactly: see the [reproduction matrix](REPRODUCTION_MATRIX.md).

| Repository | Commit | License |
|---|---|---|
| PrimeIntellect-ai/prime-agent | 579665e7405214b68093724624533aa60a579882 | Other |
| FrontisAI/OpenRSI | 796f97fe727ecca29b5f4a72f0c722fa5ad8141d | Other |
| aiming-lab/RSI-Exam | f3b92fa9c95e8351a91b5ad0799ce1d2859ba444 | MIT |
| hypervolve-ai/rsi-compass | c46f99bee740245ee4bc671917d21249069c305c | Apache-2.0 |
| PKU-YuanGroup/RSI4S | 549e8724e39057518713fdf972c75b78c86d6db1 | MIT |
| facebookresearch/HyperAgents | 59a68f672dfb92c74aeb7e61535d776fb36e172d | Other |
| jennyzzt/dgm | a565fd2d1dca504ef5104a7cc0f3bdc4ab9b4fd2 | Apache-2.0 |
| SakanaAI/AI-Scientist | 22eb79b747d6df6cef821d495b5e99996c9771ee | Other |
| SakanaAI/AI-Scientist-v2 | e248f3b4cc49bf583d675087da232282754b1bdc | Other |
| SakanaAI/ShinkaEvolve | ac57460c52b1a8311c818b87c7ab41d9e5b62d31 | Apache-2.0 |
| gepa-ai/gepa | a1c0d0339aaac1b547448c3b7f0aa7eab63ecc47 | MIT |
| WecoAI/aideml | b39bb0e145e7785bcbc29e1b5d123f01d8f04c2c | MIT |
| openai/mle-bench | 3f3a50b15ed3a7362562dd3153bae373dde8f4d5 | Other |
| algorithmicsuperintelligence/openevolve (outside reimplementation of AlphaEvolve) | 3bbae63ca87276e072eef475fbd13a38d9cc3ae0 | Apache-2.0 |
| google-research/rrsi | be50316e1db05914068a973f322770ef08ed7ba1 | Apache-2.0 |
| redai-studio/RedRSI-RL | ad8ba7bac6747e849553eeb49ab87dcdd6450c6e | Apache-2.0 |
| redai-studio/RedRSI-Serve | eb234efd27864f8658d367b31259852d7ae29716 | Other |
| INTOSYN/aritheia (Armil's checker) | afe7d8e98d3fe05d96e33fe8cb4374d59d3bddef | Apache-2.0 |
| InternScience/MLEvolve | see systems.json | Not recorded |
| google-deepmind/funsearch | cc53f274237d7ab05c19df939edbc1f9616a7c19 | Apache-2.0 |
| google-deepmind/alphaevolve_results | 4226acbf237ff9ad10ba7673a2af127a2d8a5971 | Not recorded |

No public repository was found for AIDE² or Waiting for Gödel in a quick search. `PAPERS.sha256` holds the hash of every PDF read.

## Limits
- Passages were found by keyword, so a relevant result elsewhere in a paper may have been missed. "No test found" means only that.
- The first worldwide scan found 362 more leads that nobody has read yet: [observatory](../observatory/README.md).
- Newer systems listed in search results (for example AREX 2607.21461, AReaL-RSI 2610.18083, RecurSciBench 2611.32508, AI4AI-Bench 2608.20318, SelfImprove-Bench 2611.02797) are not covered yet.
