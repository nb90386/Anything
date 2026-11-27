# Hands-on test: why do local agencies lose FEMA Public Assistance appeals?

**Question this test was chosen to answer.** The leading thesis was an after-the-fact documentation review that helps small agencies avoid losing FEMA reimbursement. That only works if missing proof is a large share of the losses. If most losses come from legal eligibility rulings that paperwork cannot change, the wedge is wrong. The test was picked because it was the result most likely to change the recommendation.

**Pre-registration.** The thresholds, coding scheme and minimum sample size were written to `PREREGISTRATION.md` before any data was collected. Nothing in it was changed afterward.

## Method
- **Source:** FEMA's public appeal decisions at fema.gov/appeal. Direct page fetches were blocked in this session, so decisions came from web-search extracts restricted to fema.gov. The queries were neutral: year, region and work category, with no "documentation" terms (`data/search_log.md`).
- **Coding:** One primary basis per adverse decision: DOC, PROC, TIME, ELIG or OTHER. A collection agent coded the decisions conservatively, and the orchestrator audited every row. Two cases (appeals-106 and immediate-threat-141) were re-checked by independent search, and both matched.
- **Scoring:** `python3 -I experiment/analyze.py` reads `data/appeals_coded.csv` and writes `results.json`.

## Results (`results.json`)
| | Count | Share of adverse | Dollars at issue (where shown) |
|---|---|---|---|
| Decisions recorded / dated 2023+ | 35 / 28 | | |
| Adverse (denied or partial) | 26 | 100% | |
| ELIG: legal eligibility | 13 | 50% | $4.54M |
| TIME: missed deadline | 9 | 35% | $2.11M |
| DOC: costs not supported or not tied to eligible work | 4 | 15% | $1.51M |
| PROC: procurement | 0 | 0% | |

**Pre-registered verdict: KILL the after-the-fact documentation wedge. The result is inconclusive-directional because only 28 decisions were dated 2023 or later, short of the 30 required.** The DOC share of 15.4% is below the 20% kill line.

**Post-hoc observation (not pre-registered; treat it as a hypothesis).** Five of the 13 ELIG denials turn on the applicant failing to *prove* something it should have recorded *before or during* the event:
- that the damage was caused by the disaster rather than by pre-existing deterioration (result-declared-incident-105, -106, -114, -115);
- that a written pay policy existed before the disaster (force-account-labor-equipment-1).

Combining DOC, these proof failures and TIME gives 69% of adverse decisions. These failures are preventable, but only with records captured *before* the disaster and with deadline tracking. Reviewing the file afterward cannot fix them.

Example: the City of Long Beach (FEMA-4482-DR-CA) lost a second appeal on $749,254.01 of force-account labor because the submission arrived after the 60-day deadline (fema.gov/appeal/appeals-106). Napa County, Clay County and Union Township lost appeals on the same timeliness ground.

## What changed in the recommendation
The product shifts from "we review your paperwork at closeout" to "we keep your recovery clocks and your proof-of-condition evidence, starting before the disaster." See DECISION.md.

## Limitations
- **Biased slice.** Appeals are only the disputes an applicant chose to fight. Documentation problems that were fixed at the Request for Information stage, or abandoned, never show up here. OIG audits show large unsupported-cost findings (DR-19 to DR-22), but those audits date from 2003 to 2018.
- **Non-random sample.** The search tool returned summaries, not full text, and its ranking is not random. About 45 more cases appeared in summaries but could not be tied to a URL before the search quota ran out. The collection agent reports that several of them were DOC or PROC, so the recorded set may undercount DOC.
- **Heavy COVID weighting.** Many decisions involve COVID-era disasters (DR-4482 and similar), whose eligibility rules were unusual.
- **Mechanism only.** This test measures how losses happen. It says nothing about whether anyone will pay. Only buyer behavior can establish demand.
