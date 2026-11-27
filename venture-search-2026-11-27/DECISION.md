# DECISION: the company I would test

**Status: VALIDATE FIRST.** This is the thesis most worth testing. It is not yet a company recommendation: no buyer has acted, and this session's own test killed the first version of the idea.

| | |
|---|---|
| **Winner** | **Recovery Clock**: deadline tracking and proof-of-condition records so small California public agencies stop losing FEMA disaster money. |
| **Customer** | The finance director or "authorized agent" of a small city, county or special district with open FEMA Public Assistance projects. Examples: City of Fremont, San Lorenzo Valley Water District, County of Santa Cruz. |
| **Price hypothesis** | First agency free. Then a $1,500 fixed-fee "Clock & Proof Check" for up to 15 projects, $3,000 for up to 40. Then about $500/month, plus $5–15k for a pre-disaster baseline survey. |
| **Strongest evidence** | Napa County lost an $853,597 appeal and Long Beach a $749,254 appeal, both because they filed after FEMA's 60-day window, which cannot be extended (V-25, V-26, V-23). In this run's sample of 26 adverse appeal decisions, 35% were lost on deadlines (experiment/). |
| **Largest uncertainty** | Whether a small agency will pay anyone, let alone a 17-year-old, for clocks and baseline records, when it already pays consultants after the fact and its management-cost reimbursement is capped at 5% (V-01, V-04). |
| **Tomorrow morning** | Send the two outreach emails in SPRINT.md, to SLVWD and the CSMFO East Bay chapter, after you approve them. Then build the deadline-rule table from the Napa and Long Beach decisions (SPRINT.md, Day 1). |

## The strongest case for the runner-up first: the lot-code relay for produce wholesalers
- **Fast buyers:** about two dozen SF Market merchants in Bayview decide on the spot, with no procurement process (PS-13).
- **A forcing requirement:** FDA counts 502,000 businesses that must record lot codes on 2.96 billion shipments a year (PS-06). Retailers like Kroger already demand it on every shipment (PS-09).
- **A network:** every merchant you sign has suppliers and customers who need the same data.
- **An open gap:** nobody yet sells the validation records behind the "inferred" lot codes industry wants FDA to accept (PS-05).

Why it loses:
- **Urgency is gone.** The deadline moved to July 2028, and the leading vendor's revenue fell when it did (PS-01, PS-11).
- **Prices are already low.** Incumbents charge $49 a month (V-24).
- **The ceiling is low.** $10M a year would require 74% of every US produce wholesaler (MODEL.csv).

## The decision and the tradeoff
Wholesalers buy fast but face no deadline and offer a small ceiling. Agencies buy slowly but are losing large, documented sums now, and a dated pre-storm condition record cannot be recreated afterward. I choose the slow buyer with the compounding asset.

**The new fact most likely to reverse this ranking:** five or more Bay Area finance or recovery staff saying "our consultant tracks every FEMA clock and keeps our maintenance proof, and we've lost nothing to either." That would mean the gap I measured in appeals is handled elsewhere. A second reversal would be produce merchants reporting chargebacks or delisting *now* for missing lot data.

## What this run did and did not prove
- **Tested.** I coded 28 recent FEMA appeal decisions against thresholds set before collecting any data. Missing cost documentation decided only **15%** of the adverse ones, below my 20% kill line. That killed the original idea, a closeout paperwork review. Legal eligibility decided 50%, and five of those 13 were failures to *prove* pre-disaster condition. Missed deadlines decided 35%. With only 28 decisions, treat the result as a direction, not a finding.
- **The reshape.** The losses that can be prevented have to be prevented *before or during* the disaster. This is a post-hoc reading of the data, not a pre-registered result.
- **Not proven:** willingness to pay, how long sales take, whether management-cost (Cat Z) funds can pay for this, and whether FEMA accepts phone-captured baselines.

## The company

**Pitch a finance director would recognize:** "We make sure your agency never loses FEMA money to a missed deadline or to not being able to prove what your roads looked like before the storm."

**A day in their working life (an illustrative case, not an observed one).** A water district's authorized agent is juggling 30 FEMA projects. A memo denies $220k on a culvert because "predisaster deterioration was not distinguished." She has 60 days to appeal, on top of running payroll. Her log says "cleared as needed," which FEMA does not accept (V-27). Recovery Clock would have put the deadline on her calendar the day the memo arrived, pulled up the culvert's baseline photos, and flagged a year earlier that no dated record existed.

**The smallest thing to sell: the "Clock & Proof Check."**
- **Input:** the agency exports its project list from FEMA's Grants Portal and shares its determination memos and requests for information. Redacted copies are fine.
- **Output, in 5 business days:**
  - every live deadline, by project;
  - a proof checklist for each project, citing the FEMA guide;
  - a 30-minute walkthrough.
- **Price:** $1,500. That is about 0.2% of a single lost appeal like Napa's. It is small enough to fall under typical staff purchasing authority (to be checked per agency), and it may be reimbursable as management cost (to be confirmed with Cal OES).

**What changed, and when:**
1. **2025–26:** FEMA reimbursements fell about $10B behind, and California got nothing in the February 2026 release (DR-01 to DR-05; re-checked in V-34: estimates run $10–17B). Every lost dollar now hurts more.
2. **May 2026:** the FEMA Review Council proposed a 50% federal share and estimate-based block grants (V-07, V-12). Both make verified baselines matter more.
3. **2026 law (§313):** FEMA must post every reimbursement request within 90 days (V-08), giving a federal feed to reconcile against.
4. **Cheap capture:** phone video plus vision models (about $0.004–$0.06 per page in prior measurements) make dated condition records affordable without a consultant's field crew.

**The first ten users:**
- Finance or authorized-agent staff at Fremont, SLVWD, Santa Cruz County, Capitola, Oakland, Hayward and Napa County, reached through public board meetings, published contact routes and CSMFO East Bay.
- Two emergency managers through the CESA Coastal Chapter.
- One recovery consultant at a small firm. Consultants are also possible buyers of the tool.

**The smallest market you could dominate:** special districts and cities under 100k population in Cal OES Coastal Region II with open 2023-storm or later FEMA projects. That is probably 100–200 entities. The count is an ASSUMPTION; get it from OpenFEMA's PublicAssistanceApplicants dataset, which was blocked here.

## From first product to industry-scale company
| Step | Asset carried forward | Next buyer | New risk |
|---|---|---|---|
| 1. Clock & Proof Check (post-disaster) | Deadline engine; corpus of which evidence wins | Agency finance director | Seen as a nice-to-have; consultants copy it |
| 2. Pre-disaster baseline surveys | Dated condition records of each agency's vulnerable assets | Public works director; risk pools (hypothesis) | No FEMA money pays for pre-disaster work; budget must come from operations or insurance pools |
| 3. Recovery file subscription | All projects, receivables vs. the §313 dashboard | Finance director / CFO | Integration with Grants Portal exports |
| 4. State and consultant platform | Statewide outcome data | Cal OES and other states; consultancies | Procurement measured in years; a much larger sales motion |
| 5. Recovery finance | Verified receivables | Agencies needing bridge cash; capital partners | **Effectively a second company** (lending licenses, credit risk tied to federal policy). Only attempt it with a partner |

## Bear case, fragile assumption, fastest exposure
- **Bear case:** block grants make the clocks disappear, consultants give deadline tracking away free, agencies never buy anything before a disaster, and nobody will sign a contract with a minor, which the minor can void (FD-19).
- **Most fragile assumption:** that pre-disaster baseline records are something an agency will pay for before a disaster.
- **Fastest way to expose it:** in the week-one interviews, ask: "What did you spend, before the last storm, on documenting asset condition?" If the answer from every agency is "nothing, and we wouldn't," step 2 dies, and the company shrinks to a clocks tool.

## Year one, honestly
- **The tedious work:** reading FEMA's policy guide (PAPPG v5) and a hundred appeal decisions, sitting through board meetings, filing public-records requests, chasing W-9s and vendor registrations, walking culverts in the rain, and setting up a parent co-signer or an LLC with an adult manager.
- **A test of whether you care:** after five conversations, ask yourself whether you remember the people or only the market size. Then spend one Saturday at a county recovery center or with a CERT team. If you come back wanting to fix their problem, stay. If you come back bored, switch to the runner-up. Either answer is a useful week-one result.

Supporting files: FINALISTS.md, SPRINT.md, MODEL.csv, EVIDENCE.csv, FUNDING.md, experiment/README.md.
