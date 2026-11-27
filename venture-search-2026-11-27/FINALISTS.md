# Finalists on trial

Evidence IDs refer to `EVIDENCE.csv`. **Read this first:** this session could not open web pages, because the fetch tool's DNS lookups failed and the permission classifier refused shell downloads. Most evidence is therefore a search-engine extract of the cited page, labelled `search_extract`, or a lead the agent could not open, labelled `unknown`. The exceptions are the PS- rows marked `official_data`, which a scan agent did download. No customer, buyer or user was contacted, and every demand claim below is unverified until a buyer acts. Arithmetic is in `MODEL.csv` (`python3 -I model/build_model.py`). The hands-on test is in `experiment/`.

The 10 theses and the reasons for the selection are in `research/THESES.md`. The 31 problem observations behind them are in `research/scan-*.md`.

---

## Finalist A: recovery money for small public agencies (FEMA Public Assistance)

### 1. One real workflow, trigger to completion
- **Trigger:** the January 2023 storms (DR-4683 and DR-4699). Alameda and Santa Cruz counties were declared for Public Assistance (V-28, V-29). Fremont applied separately for CDAA and FEMA PA (V-28).
- **Sequence:** Request for Public Assistance, then the exploratory call and recovery scoping meeting, then a damage inventory, site inspections, and project development. That is followed by the determination memo, obligation, the work itself, and a final reconciliation and closeout. Large projects are certified within 180 days of completion (V-23). Any denial must be appealed within 60 days, and FEMA cannot extend that window (V-23, V-25).
- **Roles:**
  - The user is the authorized agent, usually a finance or OES manager, plus public works staff.
  - The beneficiary is the agency's general fund and ratepayers.
  - The budget owner is the finance director, the city manager or the district GM.
  - The approver is the council or board above the manager's signing limit.
- **Artifacts:**
  - force account labor summaries, timesheets and activity logs;
  - the pre-disaster written pay policy;
  - equipment logs and FEMA equipment rates;
  - procurement files and contracts;
  - invoices;
  - pre- and post-disaster photos;
  - maintenance records proving the facility's pre-disaster condition (V-22, V-27).
- **Frequency:** several California declarations a year. Each one creates 1 to 50+ projects per agency, and those projects stay open for 2 to 10+ years (DR-08, V-07).
- **Cost of failure:**
  - Napa County lost $853,597 when it filed an appeal about 112 days after a determination with a 60-day window (V-25).
  - Long Beach lost $749,254 on the same 60-day clock (V-26).
  - Santa Cruz County borrowed about $48M to make payroll while it waited for reimbursement (V-06).
  - Pasadena authorized up to $1.45M for recovery consultants, against an estimated $450k in reimbursable management costs (V-01, V-02).

### 2. Purchase evidence, by category
| Category | Evidence |
|---|---|
| Money paid for our exact offer | **None.** Unverified. |
| Money paid for a close substitute | Recovery consultants: Pasadena authorized up to $1.45M and 16 firms bid (V-01, V-03). Ventura, Malibu and LA are also using consultants (DR-16 to DR-18). Software: Veoci, Tidal Basin OneCase, ICF disasTRAX and IEM GrantWise (V-09). |
| Existing internal labor or loss | Dedicated cost-recovery staff (DR-28). Cal OES is hiring a PA closeout manager (DR-27). Appeals lost on deadlines and proof (V-25, V-26, experiment). Payroll loans (V-06). |
| Stated interest | None collected. |
| Conjecture | That small agencies will pay a student-founded vendor, and that the fee is reimbursable as Category Z management cost (inference from V-04; must be confirmed with Cal OES). |

### 3. Competitors and the smallest remaining gap
- **Consultants** (Hagerty, Tetra Tech, Witt O'Brien's, Tidal Basin, CDR Maguire, Frame Group, DMCM, and solo practitioners) win where an agency has a large award and needs bodies after the event. They are paid hourly or not-to-exceed, because percentage-of-recovery fees are prohibited (V-05).
- **Platforms** (Veoci, Tidal Basin OneCase, ICF disasTRAX, IEM GrantWise, plus the Woolpert/Esri toolkit) already handle forms, force-account tracking and portal-ready packets (V-09). Most of them sell to states or large agencies.
- **AI policy Q&A** with PAPPG citations already exists (Wellesley Cove's PAPPAIA, V-10), so citation search on its own is a commodity.
- **The strongest incumbent workflow:** a consultant team assembling project packets after the disaster. Its smallest remaining gap, shown by this run's test, is that the losses that look preventable come from missed clocks (35% of adverse appeals) and from failures to *prove pre-disaster condition* (5 of 13 eligibility losses). Both have to be handled before and during the event, which is exactly when no consultant is engaged.
- **Doing nothing:** most small agencies rely on Cal OES reminders and staff memory.

### 4. Failed or stalled attempt
- A 2025 article described "CompliAid REACT," an AI PA compliance tool seeking pilot partners. A follow-up search found no further trace (V-10). Its status is unknown.
- RoadBotics, which turned smartphone video into pavement-condition ratings, was acquired by Michelin in 2022 (V-33). The capability exists, but it was sold into pavement management, not disaster proof.
- Search terms used: "FEMA Public Assistance software startup", "CompliAid REACT", "PA cost recovery AI". I found no documented shutdown.

### 5. Bottom-up market (MODEL.csv)
- **Entry market:** California has 3,488 local governments (counties, cities and special districts, V-20). Assume 25% have an open PA project in a three-year window (ASSUMPTION; the OpenFEMA count was blocked), 10% of those adopt, and each pays $12k a year. That is 87 customers and about **$1.05M ARR**.
- **Expansion:** 90,837 US local governments, 15% active, 10% adoption, $15k a year gives about $20.4M. States as recipients (56, with 35% at $750k) add $14.7M. A finance product advancing $1B of receivables at a 3.5% net margin earns $35M net revenue. **$1B is transaction volume, not revenue.**
- **What must be true:**
  - $1M ARR needs about 67 customers.
  - $10M needs about 667, 5% of active US applicants.
  - $100M from software alone needs 6,667, 49% of active applicants, which is **implausible**. Reaching $100M needs states plus the finance product.

### 6. Costs and downside
- **Base case:** servicing costs $3,600 per customer per year (inference $300, plus 55 hours at $60). Gross margin is 70%, CAC payback 8.6 months, and bounded 3-year LTV:CAC is 4.2.
- **Downside** (half the price, double the servicing): gross profit is −$1,200 per customer. The model only works if human review hours fall well below 55 a year, so automating the clocks and the evidence capture is the business.
- **Sales effort is the hidden cost:** 2 to 9 months per public agency (ESTIMATE).

### 7. Why it could survive copying
- **The pre-disaster condition record is time-asymmetric data.** It has to exist *before* the event, and nobody can backfill it afterward.
- **Ownership and permission:** the agency owns the data. Permission comes through the service contract, plus opt-in for anonymized outcome learning.
- **The decision it improves:** FEMA's causation determination (V-27). Measured by approval rate and dollars on result-of-incident disputes, for customers versus matched non-customers, using public appeal and determination data.
- **A second asset:** an outcome-labelled corpus of which evidence FEMA accepted.
- **What doesn't protect it:** a model-provider upgrade makes our extraction cheaper but cannot create a 2025 baseline in 2027. A consultant could copy the clocks feature in a month, so the clocks are the wedge, not the moat.

### 8. Five reachable organizations
1. **City of Fremont:** the founder's home city, with FEMA work from the 2023 storms (V-28).
2. **San Lorenzo Valley Water District:** about $5M of storm damage, reimbursement lag, public board meetings (V-29).
3. **County of Santa Cruz OR3:** a public "Ask the Recovery Team" route (V-06).
4. **CSMFO East Bay Chapter:** finance officers meeting in Hayward (V-31).
5. **CESA Coastal Chapter:** emergency managers, workshops with Cal OES Region II (V-32).

Why the first three conversations are realistic:
- Fremont is local and residents can speak during public comment.
- SLVWD and Santa Cruz post agendas, board meetings take public comment, and both have documented FEMA pain.
- Most importantly, the founder can arrive with a free clock audit built from the agency's *own public records*, so the first question is "is this right?", not "will you buy?".

### 9. Hardest technical assumption
- **Input:** phone or dashcam video plus existing maintenance logs for an agency's top 50 vulnerable assets (roads, culverts, slopes).
- **Output:** a dated, geolocated, component-level condition record in FEMA's evidentiary form: location ID, scale reference, and component condition notes (V-27). After an event, it has to match damaged components to their baseline frames.
- **Baseline today:** sporadic photos and "as needed" maintenance notes, which FEMA rejects (V-27).
- **Acceptable failure:** under 5% of assets mis-matched or mis-dated, with every record human-attested.
- **Who bears an error:** the agency, through a denied claim. A false attestation could be fraud, so the human signs.
- **Division of labor:**
  - *Deterministic:* deadline clocks (pure date rules), timestamps, hashing, geotags.
  - *AI:* frame selection, component tagging, drafting condition descriptions, mapping documents to rules.
  - *Human:* the condition attestation, eligibility judgment and appeal strategy.

### 10. Best reason for Neel to avoid it
- Government buyers are slow. Some may not take a 17-year-old vendor seriously, and a minor's contracts can be voided by the minor (FD-19).
- Demand depends on disasters and on a federal program that the FEMA Review Council wants to shrink: the federal share would drop from 75% to 50% and block grants would go to states (V-07).
- He would spend years on PAPPG minutiae and council agendas.

---

## Finalist B: lot-code relay for small produce wholesalers (FSMA 204 and retailer mandates)

### 1. Workflow
- **Trigger:** a 3 a.m. pallet arrives at an SF Market merchant (PS-13).
- **Receiving:** the clerk reads case labels and the bill of lading, and should record the traceability lot code and the other key data elements.
- **Selling:** product goes to restaurants and grocers. Retailers such as Kroger require an EDI 856 advance ship notice for every shipment (PS-09). FDA can demand a sortable spreadsheet within 24 hours (PS-02).
- **Roles:** the user is the receiving clerk and the QA manager. The beneficiary is the retailer and the public. The budget owner and approver is the owner or GM.
- **Frequency:** continuous. FDA estimates 2.96B records a year across 502,000 recordkeepers (PS-06).
- **Cost of failure:** delisting or manual collection by the retailer (PS-10), plus broad recalls (PS-06 notice).

### 2. Purchase evidence
- **Exact offer:** none.
- **Substitutes:** ReposiTrak from $49/month, with 4,000 suppliers claimed (V-24). Its revenue was about $23M in FY2026 and fell after the deadline slipped (PS-11).
- **Internal labor:** manual lot capture (PS-10). FDA's estimate is 17.8M hours a year (PS-06).
- **Stated interest:** none.

### 3. Competitors
- **The field:** ReposiTrak (network and flat fee), iFoodDS Trace Exchange (it bought HarvestMark from Trimble), Trustwell/FoodLogiQ, Wherefour, and EDI vendors (SPS Commerce, TrueCommerce) (PS scan, V-24).
- **ReposiTrak's strength:** retailer-mandated onboarding with a flat price.
- **Smallest gap:** capturing lot codes from labels and paper at the dock, for merchants who don't key anything into software today, and producing the "inferred lot code" validation records that industry is asking FDA to allow (PS-05). Nobody sells those records yet (PS scan).

### 4. Failed or stalled attempt
- The Produce Traceability Initiative's slow adoption since 2008 is widely discussed but **not verified in this run**.
- IBM Food Trust's status was not confirmed.
- Trimble selling HarvestMark is consolidation, not failure.
- Search terms used: "PTI adoption stalled", "ripe.io shut down", "IBM Food Trust discontinued".

### 5. Market
- **Entry:** about 1,200 California produce wholesalers (an undated directory count of 7,518 nationally, times a 16% ASSUMPTION), with 10% at $1,800 a year, gives about $217k.
- **Expansion:** US wholesalers give $1.35M. 2% of all 502k recordkeepers at $600 gives $6.0M.
- **What must be true:** $10M needs 74% of US produce wholesalers, and $100M needs 7× the whole segment. **Both are implausible** as a compliance product. The public leader, ReposiTrak, makes about $23M across all foods (PS-11).

### 6. Costs and downside
- **Base case:** gross margin 59%, payback 10 months.
- **Downside:** gross profit is −$560 per customer. Low contract values cannot carry any human support.

### 7. Defensibility
- A merchant-to-merchant lot-data network at a single market is a real local network.
- But ReposiTrak already has the retailer side of the network, and the data mostly belongs to each trading pair.
- The data that would help is validated inferred-lot-code records. FDA has not yet accepted them (PS-04, PS-05).

### 8. Reachable
- SF Market merchants, in person at the market (PS-13).
- FDA docket FDA-2014-N-0053 (PS-04).
- Oakland and LA produce markets.
- A first conversation is realistic in week one if Neel shows up at 5 a.m. with photos he took of public case labels.

### 9. Hardest technical assumption
- **Input:** phone photos of case labels and handwritten receiving sheets.
- **Output:** structured traceability lot codes and key data elements at 99%+ field accuracy.
- **Baseline:** manual typing.
- **Failure cost:** a wrong lot code breaks a recall trace, which is a public-health consequence.
- **Division of labor:** barcode/GS1 parsing is deterministic, the model handles messy labels, and the clerk confirms exceptions.

### 10. Best reason to avoid
- Urgency has slipped to July 2028 and may soften further (PS-01, PS-04).
- The work happens at 3 a.m. for $150 a month.
- The business tops out as a feature of a bigger network.

---

## Finalist C: defensible-space and Zone 0 inspection record that insurers accept

### 1. Workflow
- **Trigger:** an annual inspection, an AB 38 home sale, or (once effective) Zone 0.
- **Inspection loop:** the inspector fills a form, using Fulcrum, Survey123, DSI or CAL FIRE's platform (V-16). Violations trigger a notice, the owner gets 45 days and sends photos, and the agency re-inspects (RP-17).
- **Insurer side:** the homeowner later forwards documents to the insurer for a discount, and the insurer must accept agency inspections (RP-26).
- **Roles:** users are inspectors and owners. The budget owner is the fire marshal, or a JPA director (RP-20).
- **Frequency:** Oakland does 25k+ inspections a year (RP-17). About 2M structures are in Zone 0 scope (RP-21).

### 2. Purchase evidence
- **Substitutes:** agencies pay for inspection software (V-16) and charge $115 to $321 per AB 38 inspection (RP-15). MWPA spends about $4M a year (RP-20).
- **Internal labor:** re-inspection loops (RP-17).
- **Stated interest:** none.

### 3. Competitors
- CAL FIRE's model platform (free to agencies), Fulcrum, Survey123, DSI, consumer "proof" vendors, and Zesty.ai, Verisk and Cotality on the insurer side (V-16, RP-24, RP-29).
- **Smallest gap:** a structured agency-to-insurer record. But no statute requires it (RP-22), and insurers' wildfire discounts are small (RP-27).

### 4. Failed or stalled attempt
- None found. Search terms: "defensible space app discontinued", "wildfire mitigation verification startup shut down".

### 5. Market
- **Entry:** 150 agencies (ASSUMPTION), 10% adoption at $15k gives $225k.
- **Expansion:** insurer data on 2M structures, 25% coverage at $2 each, gives $1M.
- **What must be true:** $10M needs 444% of the California agency market. **Impossible without a national insurer product.**

### 6. Costs and downside
- **Base case:** gross margin 74%.
- **Downside:** gross profit is −$300.
- **Unit-economics read:** strong per agency, but the market is tiny.

### 7. Defensibility
- An agency-certified parcel history.
- Undercut by CAL FIRE's free platform and by insurers' own models.

### 8. Reachable
- Fremont Fire Prevention, Oakland Vegetation Management, MWPA public board, and Firewise sites (RP-25). These are realistic first meetings.

### 9. Hardest technical assumption
- **Task:** confirm 0–5 ft compliance from owner photos.
- **Who bears an error:** a false pass could cost a home. That makes this a high-consequence AI judgment that needs an inspector.

### 10. Best reason to avoid
- This is a feature inside software agencies already have, sold to cost-recovery-funded buyers with small budgets.

---

## Head-to-head (High/Medium/Low; evidence IDs; my confidence)

| Criterion | A: Recovery money | B: Lot-code relay | C: Zone 0 record |
|---|---|---|---|
| Urgency | **H**: lost appeals, payroll loans (V-25, V-26, V-06); confidence medium | L: deadline is 2028 and vendor revenue fell (PS-01, PS-11); confidence high | M: Zone 0 effective date unknown (V-17); confidence medium |
| Evidence of spending | **H**: consultants at up to $1.45M, platforms (V-01, V-09); confidence medium | M: $49/mo substitutes, about $23M leader (V-24, PS-11); confidence high | M: inspection fees and software (RP-15, V-16); confidence medium |
| Buyer access | M: public meetings, Fremont, SLVWD (V-28, V-29); confidence medium | **H**: walk into SF Market (PS-13); confidence medium | M: local fire agencies; confidence medium |
| Timing | M: FEMA turmoil helps the pain and hurts stability (V-07, V-08); confidence low | L: urgency deferred (PS-01); confidence high | M (V-17); confidence low |
| Technical feasibility | M: clocks are trivial, baseline capture unproven; confidence medium | M: label OCR is mature, field accuracy unknown; confidence medium | L-M: compliance judgment from photos is high-stakes; confidence medium |
| Distribution | M: CSMFO/CESA chapters, Cal OES briefings (V-31, V-32); confidence medium | M: one physical market, then a long tail; confidence low | M: agency by agency; confidence medium |
| Defensibility | M-H: time-asymmetric baseline record (V-27); confidence low (unproven) | L: ReposiTrak network (V-24); confidence medium | L: free CAL FIRE platform (V-16); confidence medium |
| Expansion potential | **H**: states, finance, other recovery programs (MODEL); confidence low | L: $10M needs 74% share (MODEL); confidence medium | L: $10M impossible in CA (MODEL); confidence medium |

### The decisive tradeoff, in plain English
- **B** has the fastest buyers: private merchants who decide on the spot. But their urgency was postponed to 2028, the ceiling is a feature-sized business, and the incumbent charges $49 a month.
- **A** has slow, public buyers, but the losses are large, recent and documented, the money is already moving to consultants, and the asset (a pre-disaster record nobody can backfill) gets more valuable over time.
- I would rather fight a slow sales cycle toward a big, compounding asset than win quick sales of something whose deadline just moved two and a half years out.

### Most instructive rejected idea: T6, community-college Common Course Numbering
- **For it:** this had the best personal access of anything found. The founder can walk into Ohlone's articulation office. It also has real allocated money: about $913k per college (EC-02) and a dated workload (V-13).
- **Against it:** the state is centralizing the work. AB 2236 moves articulation to template-level review (V-13), the system is asking for $12.7M for its own statewide planner (EC-18), and there are only 116 buyers, all coordinated by one Chancellor's Office.
- **The lesson:** access is not demand. "A requirement that forces thousands to do the same task" only creates a market when each of them must solve it *independently*. Use Ohlone as a place to learn and recruit, not as a market.
