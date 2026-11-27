# Pre-registered hands-on test (written BEFORE collecting data) — 2026-11-27

## Question
Leading thesis: small/mid local agencies lose FEMA Public Assistance (PA) dollars because their *documentation* fails to prove eligible costs, and a pre-submission evidence review could catch it.
If most losses instead come from legal eligibility determinations (pre-existing damage, not legal responsibility, ineligible facility/work) that better paperwork cannot fix, the documentation wedge is weak.

## Data
FEMA's public PA appeal decisions (fema.gov/appeal/...). Direct fetch is blocked in this session, so decisions are
sampled from web-search extracts restricted to fema.gov using NEUTRAL queries (by year, region, work category),
not queries containing "documentation". Every case is recorded with its URL. Decisions dated 2023-01-01 or later only.

## Coding (one primary basis per decision for the denied portion)
- DOC: applicant did not provide / could not support costs or work with documentation (timesheets, logs, invoices, photos, tie to eligible work, cost reasonableness support)
- PROC: procurement noncompliance (2 CFR 200.317-327)
- TIME: missed deadline / untimely appeal or request
- ELIG: legal eligibility (disaster causation, pre-existing condition, legal responsibility, ineligible facility/applicant/work, duplication of benefits)
- OTHER / UNCLEAR
Outcome: granted / partial / denied.

## Thresholds (set before collection)
- SUPPORT the documentation wedge if DOC ≥ 40% of adverse (denied or partial) decisions AND DOC+PROC+TIME ≥ 55%.
- WEAKEN (reshape to procurement/timeliness or appeals) if DOC is 20–39%.
- KILL the documentation wedge if DOC < 20%.
Minimum sample: 30 decisions. If < 30 obtainable, report as inconclusive-directional.

## Known limitations (stated in advance)
Appeals are a biased slice (only disputes that applicants chose to fight). Search ranking is not random. Coding from extracts, not full text.
This tests the loss mechanism, not willingness to pay. Only buyer behavior establishes demand.
