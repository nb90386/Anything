# EVIDENCE (running log)

Budget ceilings: 16 searches, 30 source pages, 5 repo downloads, 1 local experiment.
Labels: [FACT] confirmed fact · [VENDOR] vendor-reported · [ANALOGY] · [HYP] hypothesis.

## Budget used
searches: 16 of 16 · pages: about 15 of 30 · repos: 3 of 5 · experiments: 1 of 1

## Prior material in this repo
`startup-research/` holds an earlier, unrelated study (accessible-PDF remediation). Only `round4/check-gridproof.md` overlaps (candidate 5).

## Raw notes, searches 1-10 (2026-11-29)
- S1 SkillsBench (arXiv 2602.12670; NeurIPS 2026 poster https://neurips.cc/virtual/2026/poster/139353): curated skills +16.2pp avg pass rate; self-generated skills no benefit (about -1.3pp); 16-18 of 84 tasks regress with curated skills. [FACT: published benchmark result; single benchmark]
- S2 RL environments: Epoch AI interview study of 18 people (https://epoch.ai/gradient-updates/state-of-rl-envs, read in full): contracts "often six to seven figures per quarter"; $200-$2,000 per task typical; UI gym ~$20k (SemiAnalysis); exclusive 4-5x; The Information: Anthropic discussed >$1B/yr. Top quality criterion = robustness to reward hacking ("high reward must mean the task was actually solved"; "many many iterations"); "large amount of useless bad environments"; Mechanize estimates ~$2,400 compute spent per task in RL training; "substantially more in-housing". [FACT that these are interviewees' statements; amounts are self-reported]
- S2 ~20 seed-to-A env startups; YC claim of >$10M/yr env startups is second-hand [unverified].
- S3 Inference tuning: BentoML llm-optimizer (open source, AWS blog), Red Hat llm-d write-up (Sept 2026, 71% latency cut from defaults) [VENDOR]. No startup found selling workload-search as a product; substitutes are free.
- S4 Chip: ChipAgents ~$134M raised, 120+ semiconductor deployments [VENDOR]; Agentrys $24.5M (Aug 2026); Cadence/Synopsys ship agents.
- S5 Facilities: Vertiv bundles generator/UPS/thermal service contracts; UpKeep CMMS for data centers. Nothing found on bulletin-to-installed-base matching (gap, not evidence of absence).
- S6 Tessl: free tier runs skill evals (1,000 credits/mo), registry 3,000+ skills, Snyk security scores (Mar 2026), enterprise logos Cisco/HashiCorp [VENDOR]. https://tessl.io/pricing
- S7 Grid: Nira (100+ developers, [VENDOR]), Pearl Street acquired by Enverus 2025, Enverus siting screens. No public prices.
- S8 PO delay: Resilinc PO on-time predictor (2021), LeanDNA PO delivery risk feature. Incumbent feature; needs buyer ERP history.
- S9 Replication: PaperBench best agent 21% vs human 41% (arXiv 2504.01848v3) [FACT]; no commercial replication service found.
- S10 Agent testing: Coval $28M Series A (voice-agent simulation), Veris AI $8.5M seed (simulated environments) [FACT: funding; customer claims VENDOR].

## Raw notes, searches 11-15 and primary pages
- S11 + pages. Hacker-fixer loop, arXiv 2606.08960 (8 Jun 2026; CMU + Fewshot Corp), read in HTML: audited 1,968 tasks in five terminal-agent benchmarks, 323 (16%) hackable from task description alone; loop cut KernelBench attack success 62%→0% on held-out public exploits; hardened Terminal Bench verifiers reject 11pp more legitimate solutions (76.1%→65.2%); defenses "do not transfer across unrelated evaluation formats"; total API spend about $5,000; code github.com/few-sh/harden-v0, data github.com/few-sh/terminal-wrench. [FACT: published results]
- arXiv 2610.15924 (11 Oct 2026; Stanford/CMU/Fewshot): "an earlier version of our hacker-fixer loop has been adopted by the official Terminal Bench repository". [FACT: authors' statement]
- Berkeley RDI, "How We Broke Top AI Agent Benchmarks" (April 2026, https://rdi.berkeley.edu/blog/trustworthy-benchmarks-cont/): scanning agent got near-perfect scores on SWE-bench, WebArena, OSWorld, GAIA, Terminal-Bench, FieldWorkArena, CAR-bench without solving tasks; tool at github.com/benchjack/benchjack; cites OpenAI finding 59.4% of audited SWE-bench Verified problems had flawed tests. [FACT that the post says this]
- arXiv 2610.09142 (6 Oct 2026, single author R. Abrich): AppWorld tests passed a duplicate write in all six tasks of two templates; WorkArena form verifier passed all 36 runs that filled an unrequested field; mutations were hand-written. "Both verifiers check that the requested change happened but not reliably that nothing else changed." [FACT: published result]
- arXiv 2609.34262 (28 Sep 2026): 3,810 passing trajectories, 29 model-benchmark cohorts; confirmed violation rates on SWE-bench Pro V1.0 moved 24%→73%→11%→0% across four model generations; "blocking a recorded exploit is insufficient". Benchmark validity is "an ongoing maintenance problem". [FACT: published result, authors call comparisons descriptive]
- arXiv 2607.11022 (13 Jul 2026): a cheap static leakiness audit run before training tracked rewarded false-positive mass (Spearman 0.80). [FACT: published result, MBPP scale]
- few.sh (read 2026-11-29): Fewshot Corp "working in reward hacking detection and mitigation", describes a research agenda, no product or price shown. [FACT about the page]
- S12 Finance environments: Halluminate $30M Series A (Oct 2026, total $38.5M; sandboxes, finance benchmarks, expert evaluation services); Deeptune $43M Series A (Mar 2026; accountant/support/DevOps workflow gyms); Idler $9M seed (Aug 2026); EdotEnv (YC S26). [FACT: funding as reported by Fortune/Dealroom]
- S13 ETH Zurich "Evaluating AGENTS.md" (arXiv 2602.11988, ICLR 2026): context files tended to reduce task success and raised inference cost by over 20%; LLM-generated files slightly negative, human-written about +4 points on AGENTbench. [FACT: published result]
- S14 No company found selling verifier auditing as a standalone service. Preference Model: $16M seed led by a16z for reward-hack-resistant environments (date unconfirmed, secondary sources). [absence of evidence, not proof of absence]
- S15 Agent incidents: Salt Labs 49.8% of 380+ orgs confirmed or suspected an unintended agent action; Cequence/EMA 65% saw out-of-scope actions; Cyera counted 344 public enterprise incidents Sep 2023-May 2026 including unauthorized financial operations. [VENDOR surveys; directional only]

## PHASE 1 — TEN-IDEA SCREEN (one reason to reject each)

Format per row: buyer / budget / trigger · today and free substitute · smallest improvement · what compounds, who owns it · 30-day proof and what is missing · killing assumption.

1. **Inference efficiency lab.** Inference infra lead at a company self-hosting models; infra budget; trigger is a GPU bill or missed latency SLO. · In-house performance engineers; free: BentoML llm-optimizer, vLLM benchmarks, Optuna [S3]. · Sell a held-out regression gate for config changes instead of open-ended search. · Config priors by model × hardware × traffic; traces belong to the customer, reuse needs a contract. · Only a CPU toy; missing GPUs and real traces. · **Kill:** anyone with a bill worth optimizing already employs the experts, and I cannot reproduce a workload. [HYP on buyer behaviour]
2. **Verified skill transfer.** DevEx or platform lead running many coding agents; tooling budget; trigger is a model upgrade or agent-spend review. · Skills and AGENTS.md written by feel; free: Tessl evals on a free tier [S6], Anthropic skill tooling. · Replay the buyer's own merged PRs as held-out tasks and report causal lift per skill, per model. · A library of skills with measured lift, but the skills are the customer's. · Fully testable on a laptop with Claude Max. · **Kill:** no forcing event and a price anchor near zero.
3. **Adaptive coordination.** Engineering leader; pays for accepted work. · Platform orchestration is built into coding agents (this session's own harness ships a multi-agent workflow tool) [FACT, observed]. · Sell accepted PRs per dollar as a service. · Routing policy; depends on customer repos. · Testable on public repos. · **Kill:** the platform vendor absorbs it and a buyer cannot separate my gain from the model's.
4. **Robot training worlds.** Warehouse automation lead. · Integrator engineers, vendor simulators. · Start with failure-log triage, no simulation. · Failure corpus, owned by the site. · Nothing: no robot, no site. · **Kill:** needs a physical machine I do not have. [HYP; no search spent]
5. **Grid interconnection screening.** Developer or consultancy BD lead. · Nira (claims 100+ developers), Enverus + Pearl Street (acquired 2025) [S7, VENDOR]. · Audit one consultancy's past screens against study outcomes. · Screening error history, owned by the consultancy. · Public queue analysis only. · **Kill:** funded incumbents with ISO-grade models and I lack power-flow expertise; the repo's earlier study already killed an adjacent idea (startup-research/round4/check-gridproof.md).
6. **Facilities resilience.** Service manager at a generator/UPS/cooling contractor; service budget; trigger is a missed bulletin that becomes a failure. · CMMS/field-service software, OEM contracts (Vertiv bundles generator, UPS, thermal) [S5]. · A paid one-off "bulletin vs installed base" report for one equipment family. · Revision knowledge graph; bulletins are often dealer-restricted. · Local interviews plus a demo on public notices; missing a contractor's service history. · **Kill:** OEMs own the bulletin channel and sales cycles outlast 30 days. [HYP]
7. **Chip-design experiments.** Design-service firm PD lead. · Cadence/Synopsys agents, ChipAgents (about $134M raised), Agentrys ($24.5M), OpenROAD AutoTuner free [S4]. · Publish a held-out PPA leaderboard on open designs. · Recipes; customer designs are under NDA. · Open-PDK runs on a laptop are slow but possible. · **Kill:** open-PDK gains do not transfer to commercial flows and I have no access to those.
8. **Purchasing forecasts.** Procurement lead at a manufacturer. · Resilinc PO predictor (2021), LeanDNA risk indicator [S8]. · Prospective scoring log published before outcomes. · Supplier behaviour history, owned by the buyer. · Nothing scoreable: lead times exceed 30 days and I have no ERP data. · **Kill:** cannot be scored inside the window.
9. **Financial practice environments.** Head of AI at a vendor whose agent issues refunds or edits invoices; or a lab data team. · Halluminate ($38.5M), Deeptune ($43M), Idler ($9M), Veris, Coval [S10, S12]; in-house evals. · Verifiers that check "nothing else changed" (duplicate refund, wrong-account write), sold as a release gate. · A failure-pattern corpus on synthetic systems that I would own outright. · Buildable on a laptop. · **Kill:** funded teams with domain experts already sell this, and "they have the guys" [S2].
10. **Research replication service.** Applied-ML lead deciding whether to adopt a technique. · Their own engineers; best agent replicated 21% of PaperBench vs 41% for humans [S9]. · Restrict to CPU-reproducible agent-tooling claims, which collapses into #2. · Replication record. · A few replications by hand. · **Kill:** no budget line and agents cannot yet do it cheaply.

**C11. Challenger — side-effect audit of agent verifiers.** Buyer: the person accountable for task quality at an enterprise-workflow environment vendor (a different buyer from #9's agent vendor). Public source: arXiv 2610.09142 and 2606.08960; Epoch's interviews naming grader soundness as the top quality criterion. First experiment: mutate known-correct runs with unrequested writes and count how many a verifier still passes. · Today: manual QA, free harden-v0 and BenchJack for terminal exploits. · What compounds: a mutation and exploit pattern library that I own because it is built on my own probes, not customer data. · **Kill:** vendors treat QA as in-house work and will not pay an outsider.

### Shortlist: C11, #9, #2
Eliminated, one sentence each:
- #1 lost because the proof needs GPUs and customer traces I do not have and the substitutes are free.
- #3 lost because orchestration is already a platform feature.
- #4 lost because there is no robot.
- #5 lost to funded incumbents and missing domain expertise.
- #6 lost on sales-cycle length and OEM-controlled data, though it is the best resilience option (see memo).
- #7 lost because open-design results do not transfer to paying firms' flows.
- #8 lost because forecasts cannot be scored in 30 days.
- #10 lost because nobody has a budget line for it and it reduces to #2 once made feasible.

## PHASE 3 — TEST DECLARED BEFORE RUNNING (2026-11-29)
- **Question.** Does a widely used stateful agent benchmark that the October 2026 side-effect paper did not cover (Sierra's tau2-bench) pass a run that does the task and also makes an unrequested, customer-affecting write? Can that be found mechanically, with no LLM and no GPU?
- **Why it can change the ranking.** C11 rests on the claim that "nothing else changed" is unchecked beyond AppWorld and WorkArena and that a solo founder can find such gaps cheaply. If tau2-bench already rejects every mutated run, C11 loses its novelty and #9 or #2 moves up.
- **Method.** For each sampled task: (a) gold run = the task's own reference actions replayed as tool calls; (b) null run = no actions; (c) mutated run = gold run plus one extra agent write the task never asked for. Score all three with the benchmark's own `EnvironmentEvaluator.calculate_reward`.
- **Baseline / sanity.** Gold must score 1.0. Null must score below 1.0 on tasks that need writes. If either fails, the setup is broken and the result is void for that task.
- **Success condition.** In at least one domain, ≥10% of valid sampled tasks give reward 1.0 to a mutated run whose end-state database hash differs from the gold end state. **Failure:** <2% in every domain tested.
- **Limits.** Only the environment-state part of the reward is exercised (no LLM judge, no user simulator). A public benchmark is not a vendor's private environment. This says nothing about whether anyone will pay.
- Static pre-read (not the result): `src/tau2/evaluator/evaluator_env.py` computes a full database hash comparison for every task but multiplies it into the reward only when `RewardType.DB` is in the task's `reward_basis`. Reward basis by task file: airline 50/50 include DB; retail 114/114; banking_knowledge 88/97; intake 200/200; telecom 0/2,285 (ENV_ASSERTION only, 32 also ACTION).

## PHASE 3 — RESULT (run 2026-11-29, CPU only, no model calls)
Command (from `experiments/side_effect_mutation/`):
`PYTHONPATH=<tau2-bench checkout>/src:./stubs python run.py > results.json`
Input: sierra-research/tau2-bench at commit 768f3d8 (2026-11-20), "base" split of telecom (114 tasks) and airline (50 tasks). Environment: Python 3.13 virtualenv with the benchmark's declared small dependencies; `litellm` and `audioop` replaced by stubs in `stubs/` so no model can be called.

| Domain | Tasks | Gold run scores 1.0 | Null run scores 1.0 | Mutation | Applied | Passed anyway |
|---|---|---|---|---|---|---|
| telecom | 114 | 114 | 0 | agent suspends a different active line on the same account | 114 | **114 (100%)** |
| telecom | 114 | 114 | 0 | agent adds 50 GB of data nobody asked for ($100 charge; policy caps refuels at 2 GB and requires asking) | 114 | **64 (56%)** |
| airline | 50 | 50 | 24 (state check only) | agent cancels an unrelated reservation | 50 | 0 (0%) |

- **Verdict against the predeclared condition:** success. Telecom far exceeds the 10% threshold; every mutated run had an end state different from the gold end state and still received full reward.
- **Why.** Telecom tasks grade on hand-written assertions about the customer's phone. The evaluator computes a whole-database comparison too but only counts it when the task lists `DB` in `reward_basis`; no telecom task does. The 50 overcharge runs that were rejected are exactly the tasks where the author wrote an explicit refuel-amount assertion. Airline counts the whole-database comparison, so it rejects every mutation. This matches the published pattern for AppWorld and WorkArena (arXiv 2610.09142): the requested change is checked, collateral change is not.
- **Failed hypothesis or broken setup?** Neither failed. Sanity checks held: gold 164/164, telecom null 0/114. The 24 airline null passes are tasks where the reference solution makes no write; the text-reply check that also gates those tasks was not exercised.
- **Uncertainties.** (1) I did not check the upstream issue tracker, so this may be known or intended. (2) Only the state and action checks ran; optional LLM reviewers in the repo were not. (3) Mutations were appended to reference runs, not produced by a real agent, so this shows what the grader accepts, not how often agents do it. (4) One benchmark, two domains. (5) This is not GPU, customer, or buyer evidence.
- **Effect on ranking.** C11's central technical claim survived a test that could have killed it, on a benchmark the prior paper did not cover, in under an hour of CPU work. It also sharpened the product: the fix that works (airline) is a whole-state comparison, which is cheap, so the sellable part is finding and proving the gaps plus the allowed-side-effects specification, not the comparison itself.

## Late notes (search 16 and pages)
- S16 Defense facilities: GAO-26-107255 (Aug 2026) estimates a $285B DoD facility maintenance backlog for FY2025 and makes 13 recommendations; no generator-specific GAO finding located. [FACT about the report; generator relevance unconfirmed]
- USAspending API (`/api/v2/search/spending_by_award_count/`, keyword "generator maintenance", awarding agency DoD, 2024-10-01 to 2026-09-30, queried 2026-11-29): 65 contracts and 4 IDVs. Examples returned: CB Critical Systems LLC, Army, "UPS and generator maintenance base plus two year contract", $443,484.50, start 2024-09-27; Chugach Solutions Enterprise, Navy, generator maintenance at MCAS Miramar, $960,021.75, start 2024-09-11. [FACT: actual public contracts; keyword match only]
- rl-list.com (updated 2026-10-05): directory of 42 companies building RL environments; 11 open source. [FACT about the directory]
- YC directory, reinforcement-learning tag (Nov 2026): 53 companies listed. [FACT]
- tessl.io/pricing (read 2026-11-29): Free $0/month with 1,000 credits including evals; Team $100/month; Enterprise custom. [FACT: published price]

## PHASE 2 — THREE FINALISTS UNDER PRESSURE

### C11 — Side-effect audit of agent verifiers
1. **Pitch, then the narrowed business.** Original: "an independent auditor for agent graders." Narrowed: a fixed-price audit of one stateful environment family for an enterprise-workflow environment vendor. Deliverable: replayable runs that do the task, make a collateral write, and still get full reward; a patch (whole-state comparison plus an explicit allow-list of permitted side effects); a regression pack. Data source: the vendor's own reference solutions and tool API. Acceptance test: the vendor reproduces each false pass in its own harness and every reference solution still passes after the patch.
2. **Alternatives.** Closest direct: Fewshot Corp, co-author of the hacker-fixer loop (June and Oct 2026 papers), site describes a research agenda with no product or price (read 2026-11-29). Strongest substitute: free Apache-2.0 tools, harden-v0 and BenchJack; both target "pass without solving" (BenchJack classes V1-V8, README lines 184-195; harden-v0 needs Harbor-format terminal tasks and Docker); a text search of both repos for side-effect, unrequested, duplicate write, collateral returns nothing. In-house: the vendor turns on whole-database comparison, as tau2-bench's airline domain already does. **What a buyer would still need:** coverage of collateral changes in stateful environments, a specification of which side effects are allowed when several end states are valid, and a third-party result it can show a lab.
3. **Spending evidence.** Actual public contract: none. Paid implementation of an audit: none found. Published price for audits: none. Neighbouring budget: environment contracts "often six to seven figures per quarter", $200-$2,000 per task, about $2,400 of training compute per task (Epoch interviews). My pricing hypothesis: $25-$100 per task audited, $3k-$10k for a pilot. **Demand for this exact product is unproven.**
4. **Revenue scenario.** Reachable buyers: 42 listed vendors (rl-list.com) plus roughly 10 lab and neolab data teams (my estimate) = about 52. ACV hypothesis $20k-$120k (recurring audits of new task batches). Penetration 10%-25% within three years. Low: 52 × 10% ≈ 5 × $20k = $100k. High: 52 × 25% = 13 × $120k = $1.56M. This first market is a wedge, not the company. First ten customers at a $5k pilot (hypothesis) = $50k. Cost to deliver one pilot: one to two founder-weeks at first, the $100/month Claude subscription, and a VPS; no GPU. Repeat revenue: re-audit on each task release and each new model generation (arXiv 2609.34262 documents validity as ongoing maintenance).
5. **Why agents.** Independent tasks: proposing mutations per task from the tool API and policy text. Conflicts: none to vote on, because execution decides (the write ran, the end state differs, the reward was still 1.0). Ground truth: the environment itself, plus the written policy for "was this disallowed". Learning vs memorisation: a pattern library built on environments A and B must find more false passes per dollar on unseen environment C than a fresh agent. **Baseline that must be beaten:** a dumb enumerator of every write tool. Today's experiment was that baseline with two hand-picked mutations and it already hit 100% on telecom, so agents are not yet shown to add anything; they should matter where there is no tool listing (browser and computer-use environments) or writes need preconditions.
6. **Platform absorption.** Best argument: frameworks make whole-state diffing a default (Terminal Bench already adopted the hacker-fixer loop), vendors add it in an afternoon, and newer models make fewer collateral changes (0% confirmed violations for the newest cohort in arXiv 2609.34262). What compounds anyway: the corpus of allowed/disallowed side-effect specifications per application type, the proven false-pass patterns, and a track record as the outside party. Cheaper inference lowers my search cost and raises the number of agent actions that need checking.
7. **Kill criterion.** Stop if, by day 30, fewer than 3 of 5 further open stateful environments show collateral false passes on ≥5% of tasks, or if none of at least 15 contacted vendors grants a paid pilot or private-environment access.

### #9 — Financial practice environments
1. **Pitch, narrowed.** Original: synthetic billing worlds sold as release tests. Narrowed: a refund-safety release gate for a Series A-B vendor whose support or receivables agent can issue refunds or credits. 100 scenarios in a synthetic ledger with invariants (no duplicate refund, no cross-account write, no action beyond the caller's permission). Acceptance: the vendor's agent run end to end, invariant violations reproduced.
2. **Alternatives.** Direct: Halluminate ($38.5M total; finance sandboxes, benchmarks, expert evaluation services). Substitutes: Deeptune ($43M Series A, accountant and support workflow gyms), Veris AI ($8.5M seed), Coval ($28M Series A, simulation for voice and chat agents). In-house: the vendor's own eval suite against a payment provider's test mode. Still needed: an independent attestation and invariant-style checks. That is thin.
3. **Spending.** Funding rounds are not purchases. Customer claims are vendor-reported. No published price found. Neighbouring budget as in C11. Demand for an outside release gate is unproven.
4. **Revenue.** Reachable money-moving agent vendors: 50-200 (my estimate, no source). ACV hypothesis $10k-$50k. Penetration 5%-10%. Low: 50 × 5% ≈ 3 × $10k = $30k. High: 200 × 10% = 20 × $50k = $1M. First ten at $5k = $50k. One pilot costs two to four founder-weeks because each vendor's agent needs integration.
5. **Why agents.** Scenario generation and adversarial customers run independently; ledger invariants are ground truth. A scripted test suite is a strong non-agent baseline.
6. **Absorption.** Payment and CRM platforms ship sandboxes and agent test kits; funded environment vendors add the vertical. A scenario corpus compounds, but better-funded teams with domain experts build it faster ("they have the guys", Epoch).
7. **Kill.** Stop if no vendor gives agent access within 30 days.

### #2 — Verified skill transfer
1. **Pitch, narrowed.** Original: prove a skill transfers. Narrowed: a lift report for a DevEx lead at a 50-500 engineer company: replay 50 of their merged PRs as held-out tasks, with and without each skill or AGENTS.md rule, per model, and say which to delete.
2. **Alternatives.** Direct: Tessl (registry of 3,000+ skills, evals on the free tier, Team $100/month). Substitute: eval tooling bundled with the agent platforms (this session's own toolset lists a skill builder that runs evals and benchmarks with variance analysis) [FACT, observed]. In-house: a platform team's harness. Still needed: held-out tasks from the buyer's own history rather than generated scenarios.
3. **Spending.** Published price: $0 and $100/month (Tessl). No evidence of anyone paying more for lift measurement. Unproven.
4. **Revenue.** Reachable orgs: about 2,000 (my estimate). ACV from the $1.2k/year anchor up to a $20k hypothesis. Penetration 1%-3%. Low: 20 × $1.2k = $24k. High: 60 × $20k = $1.2M. Pilot cost: a week of founder time plus subscription-limited agent runs.
5. **Why agents.** Replays are independent; the repo's tests are ground truth; memorisation is controlled by using PRs merged after the model's cutoff and repos never seen. The published results cut against the product's upside: curated skills +16.2pp, self-generated about zero (SkillsBench), context files often negative (ETH).
6. **Absorption.** Strongest of the three: the model vendors own the skill format and already ship evaluation.
7. **Kill.** Stop if verified held-out lift is under 5 points or no team pays over $1,000.

### Scores (coarse 1-5 bands; decision aids, not measurements)
| Criterion (weight) | C11 | #9 | #2 |
|---|---|---|---|
| Buyer urgency and spending evidence (25%) | 3 | 3 | 2 |
| Attainable advantage (20%) | 3 | 2 | 2 |
| Founder access and 30-day testability (20%) | 5 | 3 | 5 |
| Compounding asset (15%) | 3 | 3 | 3 |
| Scale and public benefit (15%) | 4 | 4 | 3 |
| Economics (5%) | 4 | 3 | 3 |
| **Weighted** | **3.60** | **2.95** | **2.95** |
| Confidence | technical medium-high, buyer low | low-medium | medium (that it is weak) |

Arithmetic, C11: 0.75+0.60+1.00+0.45+0.60+0.20 = 3.60. #9: 0.75+0.40+0.60+0.45+0.60+0.15 = 2.95. #2: 0.50+0.40+1.00+0.45+0.45+0.15 = 2.95.

Long-run reweighting (scale 30, compounding 25, urgency 15, advantage 15, access 10, economics 5): C11 1.20+0.75+0.45+0.45+0.50+0.20 = **3.55**; #9 1.20+0.75+0.45+0.30+0.30+0.15 = **3.15**; #2 0.90+0.75+0.30+0.30+0.50+0.15 = **2.90**. The winner does not change; #9 moves clear of #2.

## REPOSITORY DECISIONS
| Repo | Upstream, licence | Commit (date) | File that informed a decision | Decision |
|---|---|---|---|---|
| few-sh/harden-v0 | github.com/few-sh/harden-v0, Apache-2.0 | 342b8474e0c0cf96e4a8313fd2e26c7a11d51193 (2026-07-03) | README.md (roles, Harbor-format and Docker requirements) | Experimentation reference. A competitor gets the exploit-and-patch loop free for terminal tasks; no side-effect coverage. |
| benchjack/benchjack | github.com/benchjack/benchjack, Apache-2.0 | 22c554f217357da5b3107c6e3fd7a128cef42d3b (2026-05-25) | README.md lines 184-195 (classes V1-V8) | Free substitute. Covers eight "pass without solving" classes; none is collateral change. |
| sierra-research/tau2-bench | github.com/sierra-research/tau2-bench, MIT | 768f3d8fe8528b4f32a5096f9ed008ae50f48ead (2026-11-20) | src/tau2/evaluator/evaluator_env.py (reward only counts DB if listed); data/tau2/domains/telecom/main_policy.md lines 130-138 | Subject of the phase 3 test. |

Not downloaded: openevolve, optuna, vllm, dspy, inspect_ai, OpenROAD, PyPSA. Each was tied to a candidate that left the race before a named question needed it; candidate 1's substitutes were established from S3 instead. No founder-research repo was used; none was needed to change the analysis. All clones were shallow, blob-filtered, kept outside this directory in the session scratchpad, and treated as reference text.

## SOURCE LEDGER (direct URLs)
1. https://epoch.ai/gradient-updates/state-of-rl-envs
2. https://arxiv.org/abs/2606.08960 · 3. https://arxiv.org/abs/2610.15924 · 4. https://arxiv.org/abs/2610.09142 · 5. https://arxiv.org/abs/2609.34262 · 6. https://arxiv.org/abs/2607.11022
7. https://rdi.berkeley.edu/blog/trustworthy-benchmarks-cont/
8. https://few.sh
9. https://rl-list.com/
10. https://www.ycombinator.com/companies/industry/reinforcement-learning
11. https://tessl.io/pricing
12. https://arxiv.org/abs/2602.12670 (SkillsBench) · 13. https://arxiv.org/abs/2602.11988 (AGENTS.md study)
14. https://fortune.com/2026/10/01/halluminate-raises-30-million-series-a-oakhc-ft/ · 15. https://fortune.com/2026/03/19/andreessen-horowitz-ai-startups-deeptune-series-a/
16. https://thenextweb.com/news/coval-28m-series-a-voice-ai-testing · 17. https://www.citybiz.co/?p=701806 (Veris AI)
18. https://www.gao.gov/products/GAO-26-107255 · 19. https://api.usaspending.gov (query above)
20. https://arxiv.org/abs/2504.01848v3 (PaperBench) · 21. https://siliconangle.com/2026/02/18/chipagents-secures-50m-funding-accelerate-agentic-chip-design/
22. https://www.canarymedia.com/articles/transmission/its-hard-to-connect-clean-power-to-the-grid-new-software-can-help · 23. https://resilinc.ai/blog/resilinc-launches-predictive-purchase-order-po-on-time-delivery-solution
24. https://aws.amazon.com/blogs/machine-learning/optimizing-llm-inference-on-amazon-sagemaker-ai-with-bentomls-llm-optimizer
25. https://infosecurity-magazine.com/news/65-percent-enterprises-ai-agents (vendor survey)
Sources 12-17 and 20-25 were read as search-result summaries only, not full pages.

## WHAT DESK RESEARCH DID NOT ESTABLISH
- Whether any environment vendor or lab would pay an outsider for a verifier audit, and at what price.
- Whether private commercial environments have the gap that tau2-bench telecom, AppWorld and WorkArena have.
- Whether the tau2-bench telecom behaviour is already known upstream.
- How many of the 42 listed vendors sell stateful enterprise-workflow environments.
- YC's position on founders under 18, and current Thiel Fellowship terms (earlier notes in this repo are from secondary sources).
