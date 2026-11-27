# Search log: FEMA PA appeal decisions (collection run 2026-11-27)

Tool: WebSearch, `allowed_domains: ["fema.gov"]`, standard mode. WebFetch/curl were not used (fema.gov DNS blocked).
Thresholds and coding scheme in PREREGISTRATION.md were not changed.

## How the data was collected (read this before using the CSV)
1. **The search tool returns a generated summary, not per-result snippets.** Sampling queries returned a list of 10 URLs plus a prose summary that often described cases without saying which URL they came from. In one case the summary got it wrong: query 1 tied the $613,630 IT-support case to San Luis Obispo, and the URL query showed it belongs to CDCR (immediate-threat-150).
2. To attribute cases to URLs, I ran a **slug query** for each candidate (e.g. `fema.gov/appeal/appeals-106`). These returned a summary of that one page. 25 decisions were checked this way ("verified via slug query" in `query_used`).
3. Another 10 rows come from a sampling query whose summary gave an explicit `(Source: fema.gov/appeal/...)` link for the case (queries 8 and 21). These were **not** slug-verified.
4. **Extracts:** `[Q]` means text the search tool presented in decision voice (likely verbatim from the page). `[P]` means the search tool's paraphrase of the decision. I have not seen any page directly. No extract was written by me.
5. **Dates:** where no decision or signature date was visible, `decision_date` starts with `unknown`. Those rows are excluded from the main tally, as the instructions require. Where only a page "last updated" date or only a year was visible, that is stated in the field. One decision dated 2014 (debris-removal-72, LA County) was excluded as pre-2023 and is not in the CSV.
6. **The search budget ran out.** The session's web-search limit (200 per turn, shared across agents) was hit during URL verification, and 5 slug queries were refused. Many cases described in the sampling summaries could not be tied to a URL, so they are **not in the CSV** (listed below).
7. **Sample size:** 28 rows have a date of 2023 or later, which is below the pre-registered minimum of 30. By the pre-registration, the result is therefore inconclusive-directional.

## Coding judgment calls (borderline cases)
- Causation and pre-existing-damage denials were coded ELIG, as the pre-registration defines them, even when the extract says the applicant "has not demonstrated" or lacked records. This applies to result-declared-incident-105, -106, -114 and -115. The Windom decision (-115) also mentions missing "predisaster structural documentation, repair records". Under a looser reading these could be DOC.
- immediate-threat-150 (CDCR) was coded DOC ("unable to substantiate"). The decision also calls the costs ineligible increased operating costs.
- immediate-threat-148 (Valley Hospital) was coded DOC, because the dispositive sentence is about failing to separate hours. The tasks themselves were also found ineligible.
- immediate-threat-142 (San Luis Obispo) was coded ELIG, because toilets are not on FEMA's COVID-19 measure list and handwashing stations were not linked to an eligible facility.
- immediate-threat-snow-assistance-1 (Town of Alabama) was coded ELIG, because the county had no snow-assistance authorization. The extract also says the costs were not tied to eligible emergency protective measures (EPM).
- force-account-labor-equipment-1 (North Memorial) was coded ELIG, because there was no predisaster written labor policy.
- appeals-91 (Mohawk Valley CC) was coded TIME, because the appeal was rejected as not a timely or valid second appeal.
- Remands (ehp-other-compliance, legal-responsibility-60) have outcome=unclear and basis=UNCLEAR. A granted decision has basis=NA, since basis codes apply only to adverse portions.

## Queries run and new decisions recorded in the CSV
| # | Query | Purpose | New CSV rows |
|---|---|---|---|
| 1 | second appeal 2025 Region 9 Public Assistance | sampling | 9 |
| 2 | first appeal 2024 debris removal | sampling | 3 |
| 3 | second appeal 2026 permanent work roads | sampling | 4 |
| 4 | appeal 2025 COVID-19 emergency protective measures | sampling | 5 |
| 5 | City of Long Beach 4482 appeal force account labor | attribution test | 0 |
| 6 | fema.gov/appeal/appeals-106 | slug verify | 0 |
| 7 | fema.gov/appeal/appeals-160 fema.gov/appeal/appeals-90 fema.gov/appeal/appeals-95 | slug verify (only -95 returned) | 0 |
| 8 | second appeal 2024 Region 6 Public Assistance | sampling | 4 |
| 9 | appeal 2023 Region 4 hurricane | sampling | 1 |
| 10 | appeal 2025 Region 10 | sampling | 0 |
| 11 | appeal 2024 Region 1 flooding | sampling | 2 |
| 12 | appeal 2025 snow | sampling | 1 |
| 13 | second appeal 2026 | sampling | 0 (cases described, URLs not attributable) |
| 14 | appeal Region 8 2024 | sampling | 0 |
| 15 | appeal 2025 utilities | sampling | 0 (two cases attributed later via query 21) |
| 16 | appeal 2024 buildings and equipment | sampling | 0 |
| 17 | appeal 2025 direct administrative costs | sampling | 0 |
| 18 | appeal 2023 Region 9 California | sampling | 0 |
| 19 | first appeal 2025 Region 4 Florida | sampling | 0 (extract reused for other-federal-agency-12) |
| 20 | appeal 2024 Region 2 Puerto Rico municipality | sampling | 0 |
| 21 | appeal 2025 Region 5 Public Assistance | sampling | 6 |
| 22 | second appeal 2023 Region 7 | sampling | 0 |
| 23 | appeal 2024 Region 3 Public Assistance | sampling | 0 |
| 24 | appeal 2026 Region 6 Texas Louisiana | sampling | 0 (date for application-procedures-20) |
| 25 | appeal 2025 school district Public Assistance | sampling | 0 |
| 26 | appeal 2024 tribe tribal nation Public Assistance | sampling | 0 (no decisions, guidance only) |
| 27 | appeal 2025 contract costs Region 4 county | sampling | 0 |
| 28-52 | slug verification queries: appeals-160, immediate-threat-142, immediate-threat-150, legal-responsibility-69, result-declared-incident-106, appeals-90, appeals-91, increased-operating-costs-5, result-declared-incident-115, result-declared-incident-105, immediate-threat-131, -147, -148, -146, -141, public-interest-immediate-threat-0, public-interest-immediate-threat-2, immediate-threat-136, debris-removal-72 (2014, excluded), application-procedures-38 (page not found), other-federal-agency-12, inactive-or-alternative-use-facility-5, result-declared-incident-114, ehp-other-compliance, immediate-threat-snow-assistance-1 | verify | 0 (verification only) |
| 53-57 | slug queries refused (budget exhausted): snow-assistance-0, result-declared-incident-87, legal-responsibility-61, direct-administrative-costs-management-costs-11, procurement-contracting-requirements-0 | not run | 0 |

Total: 52 searches performed, 5 refused, 35 CSV rows. 28 rows are dated 2023 or later; 7 have unknown dates.

## Tally of CSV rows dated 2023 or later (n=28), for reference only (no conclusion drawn)
- Outcome: denied 25, partial 1, granted 1, unclear (remand) 1.
- Basis among adverse (denied + partial, n=26): ELIG 13, TIME 9, DOC 4, PROC 0, OTHER 0, UNCLEAR 0.
- Unknown-date rows (excluded, n=7): ELIG 3 (increased-operating-costs-5, public-interest-immediate-threat-0, immediate-threat-136), TIME 1 (appeals-73), UNCLEAR 3 (two Harris County appeals with outcome not shown, and the Santa Cruz County remand).

## Cases described in summaries but NOT attributable to a URL (not in CSV; unverified)
These come from the search tool's summaries only. Some may be first-appeal stages of decisions already in the CSV, or duplicates of each other. The codes are tentative and from the summaries. Several DOC and PROC cases sit here, so leaving them out may bias the CSV toward ELIG and TIME, because the cases that could be verified were those with clearer summaries. Use this list for sensitivity analysis only.
- Village of Akron NY snow, 2025-05-05, partial (grant $1,332.05 of $12,616.82). Work fell outside the 48-hour window and was "not documented as necessary". ELIG/DOC.
- Town of Louisville NY snow, 2025-06-24, $65,695.41, denied. No snow authorization. ELIG.
- City of Bradenton Beach FL roads, Oct 2026, ~$194K, denied. Late damage reporting. TIME.
- City of O'Neill NE Hancock St, May 2026, ~$1.38M sought, scope limited to original design. Outcome unclear.
- Sonoma County CA roads/slope, Oct 2026, ~$573K, denied. Basis not shown. UNCLEAR.
- Noyo Harbor District CA embankment, 2026, ~$561K, denied. UNCLEAR.
- Mecklenburg County NC NCS contract labor, 2026, ~$257K, granted after added documentation ("supporting documentation that allows FEMA to link the claimed costs").
- Mecklenburg County NC NCS unused rooms, 2025-10-01, $843,664.51. Not "reasonable and necessary". OTHER/ELIG.
- Hillsborough County FL unused hotel nights, 2025-02-07, $1,532,940, denied. OTHER/ELIG.
- City of Biloxi MS improved project, 2025-06-06, $60,879,690.43, denied. "did not provide documentation substantiating the reasonableness". DOC.
- City of Hattiesburg MS DAC, $41,035.10, denied. Invoices had "generic tasks descriptions". DOC. Date not shown.
- Talquin Electric Coop FL management costs, first appeal denied 2025-04-04. Deadline issue plus lack of documentation. TIME/DOC.
- SC Law Enforcement Division management costs, second appeal filed 2025-12-01. Management-cost maximum already obligated. OTHER.
- Oklahoma applicant, debris project management, partial ($231,968.75 denied as management cost). ELIG.
- Region 4 applicant, contract markup $32,019.45, first appeal denied 2025-09-12. Federal procurement noncompliance (T&M/CPPC). PROC.
- Region 4 applicant, general contractor costs, 2025-09-24, partial ($9,222.12 approved, $29,371.29 denied). Costs not shown to be reasonable or necessary. DOC.
- Texas DSHS contract personnel, 2026, $124,835.67 at issue; first appeal partially granted 2026-05-08. Outcome of second appeal not shown.
- West ISD TX duplication of benefits, $6,326,538.68, first appeal partial 2025-12-04. ELIG.
- Humble ISD TX late RPA, 2025, denied. TIME.
- Byram Hills CSD NY temp staff, ~$2.08M, denied. "has not directly tied the claimed costs" to eligible EPM. DOC/ELIG.
- Buffalo City SD NY building repairs, ~$638K, denied. Not legally responsible. ELIG.
- Butler Area SD PA meal-distribution overtime, denied. Food policy indicators not met. ELIG.
- City of Maplewood MO late RPA, second appeal filed 2023-04-24, denied. TIME.
- Lake Ozark FPD MO COVID equipment, ~$124,119, second appeal filed 2023-02-01, denied. Not related to an eligible EPM. ELIG.
- Region 3 applicant, untimely first appeal (79 days), denied Dec 2024. TIME.
- Region 3 applicant, duplication of benefits, denied (date flagged as possibly mistyped). ELIG.
- Region 9 COVID applicant, untimely appeal, 2024-03-11, denied. TIME.
- Region 9 applicant, work-completion deadline extension, granted.
- Region 9 transitional-housing nonprofit, $338,000, denied for legal responsibility. Possibly the same as Shipps, legal-responsibility-69.
- Region 10 applicant, EHP: work done without prior approval, first appeal denied 2025-05-14. OTHER/ELIG.
- Oregon Shakespeare Festival, project time extension, 2025-02-05, denied. TIME.
- Plaquemines Parish LA leased pump service charges, $20,190. Did not show the pumps were used for eligible work. DOC. Second appeal pending.
- Municipality of Isabela PR electrical repairs, $1,132,136.41. Not legally responsible / notification requirement. ELIG.
- Municipality of Arecibo PR parking lot, $450,000, denied. Causation; pre- and post-disaster photos the same. ELIG (documentation-framed).
- Ponce port authority PR, 2024-10-21, denied. Not legal owner at time of disaster. ELIG.
- Blue Ridge HealthCare equipment, $108,759.70, denied. Costs not eligible. ELIG.
- Riverside Christian Training School, denied. Insurance requirement from a prior disaster. ELIG.
- Horseheads CSD NY desks, water fountains, storage, denied. Not eligible EPM. ELIG.
- Bay County FL contents, $1,349,264.11. Outcome not shown.
- Oneida County NY equipment rental and FAL overtime, $30,819.26. Outcome not shown.
- City of Long Beach FAL, 2026-05-15, partial ($1,559,155.27 approved). Some duty descriptions "generic or mixed"; General Fund straight time excluded. DOC/ELIG. URL not confirmed; immediate-threat-force-account-labor-and-equipment-costs-1 likely.
- City of Long Beach overtime, 2024, partial ($218,241.27 eligible). Straight time not shown to be unbudgeted. ELIG/DOC.
- City of Long Beach hazard pay, premium pay, contracted security and sanitation (several decisions), denied. Mixed DOC/ELIG.
- Sonora Community Hospital overtime (~$43K), King's Daughters Medical Center duplication of benefits (~$457K, denied, ELIG), Mesivta & Yeshiva Gedolah codes & standards (~$22.6M), all 2026. Bases mostly not shown.
- Florida debris cases from query 2 and query 19: natural land, first appeal filed 2024-11-15 ("had not substantiated" immediate threat), ELIG/DOC; private or unproven public roads, first appeal denied 2025-04-01, ELIG/DOC; partial grant of $40,323.68 for debris blocking emergency access; partial grant covering clearance and lodging; canal bank untimely appeal, 2025-08-20, TIME; federal-aid road, 2025-09-18, ELIG; gated community roads, 2025-03-13, ELIG; debris not on public roads, 2025-01-17, ELIG/DOC; annex not in use, 2025-01-13, ELIG.
