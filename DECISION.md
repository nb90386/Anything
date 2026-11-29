# DECISION — FINAL FOR CUSTOMER VALIDATION

Written 2026-11-29. Sources are numbered as in the ledger in `EVIDENCE.md`. Anything marked *hypothesis* or *illustrative* is mine and unproven.

## The answer

**Build the side-effect auditor for AI agent graders.** It is a challenger, not one of the ten.

**Pitch:** I find the runs your grader passes that it should fail (the agent did the task and also broke something nobody asked it to touch) and I hand you a fix that still passes every correct solution.

**Exact first buyer:** the person accountable for task quality at a company selling stateful enterprise-workflow training environments (CRM, billing, support) to AI labs. A public directory lists 42 environment vendors [9]; how many sell stateful workflow environments is not yet established. Several are in San Francisco and Mountain View [9].

**Why it won.** It is the only candidate where three things held at once: buyers already spend heavily next to the problem, the gap is published and I reproduced it on a new target today, and a solo founder with a laptop can prove it in 30 days.

**Biggest risk.** The fix is cheap once the gap is known, the buyer list is short, and nobody has yet been shown to pay an outsider for this.

## What changed, and what changed my mind

I started with #2 (verified skill transfer) as the provisional pick. It lost because the closest substitute runs evaluations on a free tier and charges $100/month for teams [11], the agent platforms bundle skill evaluation, and nothing forces a purchase. The research on skills also caps the upside: curated skills add 16.2 points, self-written ones add nothing [12].

Four pieces of evidence moved me to the challenger:

1. **Buyers rank grader soundness first.** Epoch AI interviewed 18 people who buy and sell environments. They named resistance to reward hacking as the top quality criterion, reported contracts "often six to seven figures per quarter" and $200–$2,000 per task, and one lab researcher said there is "a large amount of useless bad environments" [1].
2. **The defect rate is measured.** An audit of 1,968 terminal tasks found 323 (16%) hackable from the task description alone [2].
3. **A specific class is uncovered.** An October 2026 paper showed AppWorld passed a duplicate write in all six tasks of two templates and WorkArena passed all 36 runs that filled an unrequested field; the mutations were written by hand [4]. The two free audit tools I downloaded target "pass without solving" and contain no mention of side effects (`EVIDENCE.md`, repository table).
4. **I reproduced it on a benchmark that paper did not cover.** Details below.

## Today's test

Sierra's tau2-bench, commit 768f3d8. I replayed each task's own reference solution, added one write nobody requested, and scored it with the benchmark's own evaluator. No model calls, CPU only.

| Domain | Tasks | Extra action | Still given full reward |
|---|---|---|---|
| Telecom | 114 | Suspend a different active line on the account | 114 (100%) |
| Telecom | 114 | Add 50 GB of data, a $100 charge; written policy caps this at 2 GB and requires asking | 64 (56%) |
| Airline | 50 | Cancel an unrelated reservation | 0 (0%) |

Sanity checks held: all 164 reference runs scored 1.0, and no telecom do-nothing run did. Telecom grades on hand-written assertions; airline compares the whole database. The result could have killed the idea and did not.

Limits: one benchmark; mutations appended to reference runs, not produced by a real agent; I did not check whether maintainers already know; this is not buyer evidence. Script and output: `experiments/side_effect_mutation/`.

The test also taught me something uncomfortable. Two hand-picked mutations were enough. Agents added nothing here. See "strongest objection."

## Worked customer example (illustrative)

A vendor sells a lab a 300-task billing-system environment at $500 per task, inside the reported range [1], so $150,000. Before delivery I take their reference solutions and tool API, generate three collateral mutations per task (900 runs), and report every one that still gets full reward, each replayable in their harness. I deliver a patch: whole-state comparison plus an explicit list of side effects that are allowed, because some tasks have several valid end states. I then re-run every reference solution to prove none is newly rejected; published hardening work lost 11 points of legitimate solutions [2], so this check is the product, not an extra. Price: $7,500, or $25 per task (*hypothesis*), 5% of the contract.

## Business model

- **Pilot:** fixed price per environment family, free if I find fewer than five reproducible false passes. *Hypothesis:* $3k–$10k.
- **Repeat:** re-audit every new task batch and every new model generation. Published work shows violation rates on one benchmark swinging from 24% to 73% to 0% across model generations, and that blocking one recorded exploit leaves other routes open [5].
- **First market, bottom-up:** about 52 reachable buyers (42 vendors [9] plus roughly 10 lab data teams, my estimate) × $20k–$120k a year (*hypothesis*) × 10–25% penetration = $100k to $1.56M a year. That is a wedge, not a company.
- **Cost of one pilot:** one to two weeks of my time, the $100 subscription, a VPS.

## Ten-year upside

Every agent that is trained, graded, or paid by outcome needs something that says the outcome was achieved and nothing else changed. The path: training environments first, because task quality is already bought there; then release gates for vendors whose agents move money or edit records, which is candidate #9 reached through a paying wedge instead of a crowded front door; then continuous attestation for enterprises running agents on systems of record. The analogy is an independent assurance firm for agent actions. It is an analogy, not evidence. What compounds is a cross-application corpus of allowed and disallowed side effects and proven false-pass patterns, built from my own probes, so I own it.

If models improve tenfold and inference gets much cheaper, they take more actions per human, which raises the number of things to verify, and my search cost falls.

## Closest competitor, strongest objection, reversal condition

- **Closest competitor:** Fewshot Corp, co-author of the hacker-fixer loop that Terminal Bench adopted [2][3]. Its site describes a research agenda on reward-hacking detection with no product or price shown [8]. Its released tool is free, needs terminal-style tasks, and does not cover collateral changes.
- **Strongest objection:** this is a feature. A vendor can count the whole-database comparison in the reward in an afternoon, as the airline domain already does, and a dumb enumerator found today's result without any agent. If that holds on private environments, there is no product and no role for collective intelligence.
- **The one observation that reverses the choice:** five vendors in a row say "we already diff full state, and your mutations find nothing in ours." Then switch to #9.

## First 48 hours

**Tomorrow morning, first action:** on your MacBook, clone tau2-bench at commit 768f3d8, run `experiments/side_effect_mutation/run.py`, and confirm you get 114/114, 64/114, 0/50. Then search the repo's issues for whether the telecom gap is known.

- Day 1 afternoon: replace my two hand-picked mutations with an enumerator that tries every write tool against every reachable entity. Record false-pass rate and runtime.
- Day 2 morning: run it on a second open stateful environment. Start with the open-source vendors in the directory [9].
- Day 2 afternoon: build a list of 20 vendors from [9] with the named person who owns task quality. Draft a one-page finding. Do not send anything yet.

## 30-day plan (8 hours a day)

| Week | You control | Needs someone else |
|---|---|---|
| 1 | Audit five open stateful environments with the enumerator. Publish nothing; keep a table of rates and replayable examples. | Privately notify maintainers of each affected benchmark. |
| 2 | Build the agent mutator. Hold out two environments entirely. Measure distinct false-pass classes per dollar: enumerator vs fresh agent vs agent with the pattern library from the other three. Write the allow-list format and patch generator. | Send 20 vendors one specific finding each from a public environment resembling theirs. Ask for 20 minutes. |
| 3 | Run pilots. Verify every reference solution still passes after patching. | Two or three vendors grant access to a private environment under a written agreement. |
| 4 | Turn pilot results into a priced offer. Write the YC and fellowship applications around measured results. | A vendor signs and pays. |

**Concrete constraints.** You are a minor, so have a parent or guardian involved before signing any paid agreement; I did not research the legal specifics. Being in Fremont helps because several listed vendors are a train ride away [9].

## Day-30 decision, declared now

**Technical threshold (continue only if both):**
- On five open stateful environments other than tau2-bench, the pipeline finds reproducible collateral false passes in at least three, affecting at least 10% of tasks in the median affected environment, with at least 95% of reference solutions still passing after the patch.
- On the two held-out environments, the agent with the pattern library finds at least 30% more distinct false-pass classes than the enumerator at equal or lower cost. If this half fails but the first holds, continue as plain software and drop the agent claim.

**Buyer threshold (separate):** from at least 20 vendors contacted, at least one signed paid pilot of $2,000 or more, or two written grants of private-environment access with a stated continuation price.

**Stop** if the first technical bullet fails, or if there is no paid pilot and no access grant. Investor interest does not count toward either.

## 90-second pitch

"Labs pay six to seven figures a quarter for environments that train agents on real work, and the people buying them say the first thing they need is that high reward means the task was done. Researchers showed this year that 16% of nearly two thousand terminal tasks can be passed without solving them, and free tools now exist for that.

There is a second failure those tools do not look for. The agent does the task and also does something nobody asked. I took a well-known customer-service benchmark, replayed its own correct solutions, and added one harmful action: suspending another phone line on the customer's account. The grader gave full marks on 114 of 114 tasks. In the airline half of the same benchmark the identical trick failed 50 of 50, because that half compares the whole database. So the fix exists, it is applied unevenly, and nobody is checking.

That is what models are being rewarded for. I sell the audit: replayable proof of every collateral change your grader accepts, a patch, and proof that the patch still passes every correct solution. I have no customers. In 30 days I will know whether this holds on five more environments and whether one vendor will pay. The testable claim is that a library of these patterns, learned on some environments, finds more on unseen ones than starting fresh. If it does not, it is a script, and I will say so."

## Strongest defense facilities and resilience opportunity

Not the winner, but the best version is commercial-first software for the small contractors who already hold backup-power maintenance contracts: match manufacturer service notices against each site's installed equipment and service history, and produce the overdue-action list a technician takes on the next visit. The spending is real. A keyword query of USAspending returned 65 Defense contracts and 4 indefinite-delivery vehicles for "generator maintenance" between October 2024 and September 2026, including a $443,484.50 Army UPS-and-generator maintenance contract and a $960,021.75 Navy award at MCAS Miramar [19], and GAO estimated a $285 billion Defense facility maintenance backlog for fiscal 2025 [18]. It lost because manufacturers control the notices, the contractor owns the service history, and a first sale will not close in 30 days. The entry point would be those small contractors, not the government.

## Confidence and what is missing

- **That the technical gap is real and findable cheaply:** medium-high. Three benchmarks: two in one published paper [4], one in my run.
- **That a vendor will pay an outsider:** low. No contract, no paid implementation, and no published price for audits was found. Demand is unproven.
- **That agents add value over a script:** low. Today's result needed none.
- **That this becomes an important independent company:** low, and conditional on the wedge leading to release gates and attestation.

Research limits: 16 searches; about a dozen sources were read only as search summaries; no interviews; no private environment was examined. One recommendation is made here, and it is conditional on the day-30 thresholds above.
