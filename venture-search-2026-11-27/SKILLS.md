# SKILLS: the 15 downloaded skills

I shallow-cloned the source repos into `vendor/` (gitignored, so it is not committed; see the reproduce command below). Every path below was checked as an existing file on 2026-11-27 (`research/skills_verified.json`). I read third-party instructions only as reference. I did not execute any skill script, preamble or telemetry.

| Rank | Skill | Repo | Exact source path | Commit | License | Job / decision it helps |
|---|---|---|---|---|---|---|
| 1 | office-hours (Startup Mode six forcing questions) | https://github.com/garrytan/gstack | `vendor/garrytan_gstack/office-hours/SKILL.md` | `9befb56288fc` | MIT | 1 Discover expensive problems from observed behavior |
| 2 | fact-check (evidence ledger, source credibility) | https://github.com/petar-nauka/fact-check-skill | `vendor/petar-nauka_fact-check-skill/SKILL.md` | `ebfde09a28b5` | MIT | 3 Primary evidence & source quality |
| 3 | interview-script (Mom Test, JTBD probing) | https://github.com/phuryn/pm-skills | `vendor/phuryn_pm-skills/pm-product-discovery/skills/interview-script/SKILL.md` | `9af7bfd0bc47` | MIT | 6 Interviews eliciting past behavior |
| 4 | strategy-red-team | https://github.com/phuryn/pm-skills | `vendor/phuryn_pm-skills/pm-execution/skills/strategy-red-team/SKILL.md` | `9af7bfd0bc47` | MIT | 14 Stress-test the thesis |
| 5 | market-sizing (bottom-up TAM/SAM/SOM) | https://github.com/phuryn/pm-skills | `vendor/phuryn_pm-skills/pm-market-research/skills/market-sizing/SKILL.md` | `9af7bfd0bc47` | MIT | 8 Size from countable customers |
| 6 | unit-economics (bounded LTV, CAC payback) | https://github.com/itsryanarmani/skills | `vendor/itsryanarmani_skills/unit-economics/SKILL.md` | `4c4bde22867c` | MIT | 9 Unit economics & sensitivity |
| 7 | public-procurement-and-rfp | https://github.com/mcorbett51090/RavenClaude | `vendor/mcorbett51090_RavenClaude/plugins/public-sector-govtech/skills/public-procurement-and-rfp/SKILL.md` | `7a688ff8d7d1` | MIT | 5 Economic buyers & procurement paths |
| 8 | competitor-profiling (dated profiles) | https://github.com/coreyhaines31/marketingskills | `vendor/coreyhaines31_marketingskills/skills/competitor-profiling/SKILL.md` | `2bf95edb4ebd` | MIT | 4 Incumbents, substitutes, workarounds |
| 9 | pricing (WTP, value metric) | https://github.com/coreyhaines31/marketingskills | `vendor/coreyhaines31_marketingskills/skills/pricing/SKILL.md` | `2bf95edb4ebd` | MIT | 7 Willingness to pay & pricing |
| 10 | prioritize-assumptions (impact x risk) | https://github.com/phuryn/pm-skills | `vendor/phuryn_pm-skills/pm-product-discovery/skills/prioritize-assumptions/SKILL.md` | `9af7bfd0bc47` | MIT | 12 Cheapest informative experiment |
| 11 | eval-plan | https://github.com/garrytan/gstack | `vendor/garrytan_gstack/eval-plan/SKILL.md` | `9befb56288fc` | MIT | 10 Technical feasibility & AI evaluation |
| 12 | job-stories (When/I want/So I can) | https://github.com/phuryn/pm-skills | `vendor/phuryn_pm-skills/pm-execution/skills/job-stories/SKILL.md` | `9af7bfd0bc47` | MIT | 2 Reconstruct workflows & jobs to be done |
| 13 | prospecting (buying signals, verification) | https://github.com/coreyhaines31/marketingskills | `vendor/coreyhaines31_marketingskills/skills/prospecting/SKILL.md` | `2bf95edb4ebd` | MIT | 11 Distribution channel / reachable prospects |
| 14 | verification-before-completion | https://github.com/obra/superpowers | `vendor/obra_superpowers/skills/verification-before-completion/SKILL.md` | `22f0b463e7a5` | MIT | 13 Build & verify narrow prototype |
| 15 | cold-email | https://github.com/coreyhaines31/marketingskills | `vendor/coreyhaines31_marketingskills/skills/cold-email/SKILL.md` | `2bf95edb4ebd` | MIT | 15 Communicate to customers (outreach) |

## Why each was selected, and where it contributed

**1. office-hours (Startup Mode six forcing questions)** (674 lines). Selected: the six forcing questions (demand reality, status quo, desperate specificity, narrowest wedge, observation, future-fit) are the sharpest public framework for separating interest from demand. *Contribution:* Q1 forced the 'no demand evidence yet' label in DECISION.md; Q4 (narrowest wedge) produced the $1,500 Clock & Proof Check; Q6 (future-fit) produced the time-asymmetric baseline argument. Executable preamble/telemetry was NOT run; only sections/phase-2a-startup-diagnostic.md instructions were used.

**2. fact-check (evidence ledger, source credibility)** (133 lines). Selected: requires an evidence ledger, separates 'no evidence found' from 'contradictory evidence', treats fetched content as untrusted. *Contribution:* Shaped EVIDENCE.csv evidence_type/limitations columns; caught the Pasadena $1.75M/$913,949 vs $1.45M/$450k conflict (excluded the unconfirmed figures, V-01); marked CompliAid REACT as uncorroborated (V-10). Its scripts/ were not executed.

**3. interview-script (Mom Test, JTBD probing)** (105 lines). Selected: Mom Test interview script focused on past behavior, no pitching. *Contribution:* Basis of the 15-minute guide in SPRINT.md (last-time questions, artifact request, no product description until the end).

**4. strategy-red-team** (72 lines). Selected: steelman-then-attack, 'Fails if' format ranked by impact x likelihood x cheapness. *Contribution:* Produced the bear case / most fragile assumption / fastest exposure in DECISION.md and the kill question in SPRINT.md.

**5. market-sizing (bottom-up TAM/SAM/SOM)** (90 lines). Selected: TAM/SAM/SOM with explicit bottom-up path. *Contribution:* Structured MODEL.csv as countable entities x adoption x price, with entry vs expansion separated. Its top-down mode was deliberately not used.

**6. unit-economics (bounded LTV, CAC payback)** (200 lines). Selected: bounded-horizon LTV (not churn-forever), CAC payback, explicit downside cases. *Contribution:* build_model.py uses bounded 3-5 yr LTV and payback; the half-price/double-cost downside exposed that all three finalists go negative unless review hours fall.

**7. public-procurement-and-rfp** (115 lines). Selected: only public-procurement skill found with bid/no-bid and requirement mapping. *Contribution:* Limited contribution: prompted checking signer, purchasing thresholds, W-9/vendor registration in the pilot offer. Its RFP-response drafting content was not needed (no RFP targeted).

**8. competitor-profiling (dated profiles)** (442 lines). Selected: dated competitor profiles, facts over opinions, honest-assessment rule. *Contribution:* Shaped the 'strongest incumbent / smallest gap' sections in FINALISTS.md. Its scraping workflow (Firecrawl/DataForSEO) could not run here; competitor facts are search extracts and labelled so.

**9. pricing (WTP, value metric)** (295 lines). Selected: value metric and willingness-to-pay framing. *Contribution:* Pricing anchored to the value metric 'per agency per disaster' and to lost-dollar comparables (0.2% of one lost appeal) rather than cost-plus; first-agency-free for evidence. Little else applied: no WTP survey was possible.

**10. prioritize-assumptions (impact x risk)** (48 lines). Selected: impact x risk prioritization of assumptions to choose the next experiment. *Contribution:* Chose the appeals-reason test as the highest-impact, cheapest-to-test assumption (experiment/PREREGISTRATION.md).

**11. eval-plan** (457 lines). Selected: eval planning for AI features (inputs, expected outputs, thresholds). *Contribution:* Shaped the 'hardest technical assumption' specs (input, output, baseline, acceptable failure, who bears error). Most of the file targets gstack's own skill evals and added little.

**12. job-stories (When/I want/So I can)** (74 lines). Selected: 'When [situation], I want to [motivation], so I can [outcome]' job format. *Contribution:* Used for the 'When [event], [person] currently does...' thesis template in research/THESES.md.

**13. prospecting (buying signals, verification)** (277 lines). Selected: buying signals and verification of prospects. *Contribution:* Prospect list in SPRINT.md uses observed signals (lost appeals V-25/V-26, board agendas citing FEMA lag V-29, consultant contracts V-01) instead of logo lists.

**14. verification-before-completion** (120 lines). Selected: evidence before assertion; run verification commands before claiming completion. *Contribution:* Final checks: model hand-check PASS, skill files exist, CSV column integrity, experiment reruns (see STATE.md verification log).

**15. cold-email** (215 lines). Selected: short, specific, easy-to-answer cold outreach. *Contribution:* Both outreach drafts in SPRINT.md: one specific public observation, one question, a low-cost reply option.

## Collections inspected but not chosen
- `anthropics/skills`: mostly document and artifact tooling, with nothing specific to customer discovery. `anthropics/knowledge-work-plugins`: its sales skills (stakeholder-map, draft-outreach) assume a CRM or sales engagement tool. I preferred the general versions above.
- `obra/superpowers`: only verification-before-completion fit the job. TDD and brainstorming overlapped.
- Gap-fillers found by GitHub code search: `petar-nauka/fact-check-skill`, `itsryanarmani/skills` (unit-economics) and `mcorbett51090/RavenClaude` (public procurement, sparse checkout). I deleted `hikmet4434/claude-skills` after cloning because it has no license file.

## Reproduce the downloads
```bash
mkdir -p vendor && cd vendor
git clone --depth 1 https://github.com/garrytan/gstack.git garrytan_gstack  # pinned 9befb56288fc
git clone --depth 1 https://github.com/petar-nauka/fact-check-skill.git petar-nauka_fact-check-skill  # pinned ebfde09a28b5
git clone --depth 1 https://github.com/phuryn/pm-skills.git phuryn_pm-skills  # pinned 9af7bfd0bc47
git clone --depth 1 https://github.com/itsryanarmani/skills.git itsryanarmani_skills  # pinned 4c4bde22867c
git clone --depth 1 --filter=blob:none --sparse https://github.com/mcorbett51090/RavenClaude.git mcorbett51090_RavenClaude && git -C mcorbett51090_RavenClaude sparse-checkout set plugins/public-sector-govtech  # pinned 7a688ff8d7d1
git clone --depth 1 https://github.com/coreyhaines31/marketingskills.git coreyhaines31_marketingskills  # pinned 2bf95edb4ebd
git clone --depth 1 https://github.com/obra/superpowers.git obra_superpowers  # pinned 22f0b463e7a5
```
