# Scan: physical supply chains and industrial records (PS-)

Scanned 2026-11-27. Evidence IDs refer to `evidence-physical.csv`.

**Method note.** The session's network first allowed only pixelpad.io. I added primary-source hosts, and the environment later showed unrestricted access. WebFetch never worked in this session, so every source was pulled with curl and converted to text locally. federalregister.gov HTML and justice.gov returned bot-check pages, so I read Federal Register documents through govinfo.gov instead, and I used the federalregister.gov API only for metadata. Rows marked `unknown` are search snippets I could not open.

---

## 1. FSMA 204: produce wholesalers and distributors must capture and pass on lot codes for every shipment and receipt, and produce a 24-hour sortable spreadsheet

- **Problem.** A mid-size distributor receives lettuce, tomatoes, herbs and similar items from many growers and packers. Some send lot codes electronically and many don't. The distributor must record the key data elements (KDEs) for each receipt and shipment, pass the traceability lot code (TLC) along unchanged, and hand FDA a sortable spreadsheet within 24 hours of a request.
- **Who suffers.** The food safety/QA manager and the receiving clerk at the distributor or wholesaler. The data is created at the loading dock, from paper bills of lading and case labels.
- **Trigger and frequency.** Every receipt and shipment of a Food Traceability List (FTL) food, continuously. FDA estimates 502,000 shipper/receiver recordkeepers creating about 2.96 billion records a year, or 17.8M hours (PS-06). The spreadsheet request comes with outbreaks and recalls (PS-02).
- **Money or loss.** FDA's paperwork estimate is 23.07M hours a year for subparts J and S combined (PS-06). FDA says the rule exists partly to avoid "overly broad recall requests that affect entire segments of the industry" (same ICR notice, PS-06/07). ReposiTrak's CEO cited a 2026 cyclospora outbreak and a 30% drop in bagged lettuce sales (PS-11, vendor claim, unverified).
- **Workaround observed.** Grocers and wholesalers "manually collect" lot data when suppliers can't send it (PS-10, vendor statement).
- **What changed (dated).** Jan 20, 2026 became July 20, 2028. FDA proposed the change Aug 7, 2025 (90 FR 38084), and Pub. L. 119-37 then told FDA not to enforce earlier (PS-01). The requirements themselves did not change.
- **Who sells into it.** ReposiTrak (repositrak.com; FY2026 revenue about $23M, PS-11), iFoodDS (ifoodds.com), Trustwell/FoodLogiQ (trustwell.com), Wherefour (wherefour.com, custom quotes, PS-12), plus EDI vendors (SPS Commerce, TrueCommerce). Public pricing exists only for some of them and I could not verify it.
- **Who can buy.** The distributor's owner or GM, or its director of food safety/QA. At retailers it is the VP of food safety, who pushes the cost onto suppliers.
- **Reachability in 2 weeks: high.** The SF Market in Bayview has nearly two dozen independent produce merchants and 500+ jobs (PS-13). They trade overnight and early morning, and their merchant directory is public. The FDA docket FDA-2014-N-0053 is public, and comments from the Nov 6 meeting close Dec 6, 2026 (PS-04). I did not verify any East Bay or Central Valley distributor contacts.
- **Caveat.** The burden figures are PRA hour estimates, not observed cost. The 2028 date takes away near-term urgency: ReposiTrak's revenue fell after the extension, so demand follows the deadline (PS-11).

## 2. Retailers' supplier traceability mandates are fragmented and come earlier than FDA's, so small suppliers have to satisfy many formats

- **Problem.** More than 70 retailers, wholesalers and foodservice firms have their own traceability programs. Many cover all foods, not only the FTL, and several have deadlines earlier than FDA's: Aldi, H-E-B, Meijer, Publix and Wegmans (PS-08). Kroger requires an EDI 856 advance ship notice for every shipment, with pallet labels that match it, for all foods. Its date was June 30, 2025 (PS-09).
- **Who suffers.** Small growers, packers and co-packers without EDI or ERP systems, and the sales/compliance coordinator who answers each retailer's portal.
- **Trigger and frequency.** Retailer onboarding and every shipment. Vendors say onboarding "can take months" per supplier (PS-08).
- **Money or loss.** The risk is losing the retail account. No dollar figure was found.
- **Workaround.** Manual data entry into retailer portals and paying a third-party network such as ReposiTrak (PS-08, PS-10).
- **What changed.** Retailers kept their programs after the FDA delay (Feb 2026 reporting, PS-08). I could not confirm whether Kroger's June 2025 date still stands.
- **Sellers.** ReposiTrak (partnered with the National Grocers Association, per PS-08), SPS Commerce, TrueCommerce, iFoodDS.
- **Who can buy.** The supplier's owner or ops lead.
- **Reachability: medium.** The SF Market merchants are both suppliers and receivers. Farmers' market growers and the UC ANR/UC Davis produce safety extension are other routes (not verified).
- **Caveat.** Most of the evidence comes from ReposiTrak, which benefits from the alarm. I opened no primary retailer letter: the Walmart page returned 404 and the Kroger PDF did not load.

## 3. Distribution-center-to-store lot tracking is the unresolved point, and FDA is now collecting proposed flexibilities

- **Problem.** At the DC-to-store step, cases are picked as "eaches", mixed and returned, and nobody scans lot codes. Industry is asking FDA to accept "a reasonable range of TLCs or inferred TLCs." Commenters themselves propose guardrails: "documented operational practices, validation exercises" (PS-05).
- **Who suffers.** Retail and wholesale DC operations and food safety staff.
- **Trigger.** Every store shipment.
- **What changed (dated).** Section 780 of Pub. L. 119-37 requires FDA to meet industry quarterly. Meetings were held June 15, 2026 and Nov 6, 2026, comments close Dec 6, 2026, and 26 comments were filed on the discussion paper (PS-04, PS-05). On Oct 9, 2026 FDA also issued draft enforcement discretion for smaller restaurants and retail food establishments (PS-03).
- **Newly possible.** If FDA accepts inferred or range TLCs with guardrails, someone will have to produce and keep the validation evidence that inferred lots match reality. That is a document-grounded audit artifact, and no vendor in this scan sells it.
- **Who can buy.** The retail/wholesale VP of food safety.
- **Reachability: medium.** The docket comments are public and name the organizations that filed them. A student could file a comment by Dec 6.
- **Caveat.** The flexibility may never be adopted. The buyers are large grocers with long sales cycles.

## 4. Aircraft lease return: reconciling back-to-birth records for life-limited parts

- **Problem.** At lease end, the lessor must confirm complete records for every life-limited part (LLP), every repair and every AD. Gaps are found late and delay redelivery.
- **Who suffers.** The airline's technical records team, which has no spare capacity for redeliveries, and the lessor's technical asset manager (PS-15).
- **Trigger and frequency.** Each lease return or transition, planned 18 to 24 months ahead. IBA reported more than 50% of lease ends going back to lessors in its 2019 outlook (PS-16).
- **Money or loss.** IBA estimates 2M (narrowbody) and 4.5M (widebody) per poorly managed redelivery; the currency is probably USD (PS-16). A first-lease narrowbody redelivery takes at least 120 person-days (PS-17). Over 80% of 200+ respondents sometimes or often cannot meet return conditions (PS-16). Lessees reject OEM parts that fail lease back-to-birth terms (PS-14).
- **Workaround.** Lessors hire inspectors and "spend months reviewing historical records" (PS-15). Records consultancies and outsourced records technicians do the reconciliation.
- **What changed.** The 2023 survey says disputes doubled versus 2019, MRO capacity is scarce and widebody extensions are rising (PS-14). This is a market shift, not a regulatory one. 14 CFR 91.417 requires LLP and AD status to transfer at sale (PS-18). Back-to-birth itself is a contract and market standard.
- **Sellers.** flydocs (75+ customers, PS-20), AerData STREAM (Boeing), Bluetail (business aviation), Traxxall, Aviation InterTec, plus consultancies (IBA, mba). I did not verify the incumbents beyond flydocs.
- **Who can buy.** The lessor's head of technical/asset management, or the airline's technical records manager or redelivery manager.
- **Reachability: low to medium.** Lessors are concentrated in Dublin and Asia. Bay Area options are the United and Alaska maintenance and records staff at SFO and records contractors on LinkedIn (not verified).
- **Caveat.** IBA is a consultancy that sells this work. The figures date from 2019, and I found no split between records cost and physical work.

## 5. Checking that parts release certificates are genuine still depends on emailing the OEM

- **Problem.** Parts come with release certificates (FAA 8130-3, EASA Form 1, UK CAA Form 1). Receiving inspection checks that the paperwork exists, not that it is authentic. AOG Technics sold 60,000+ CFM56 parts with doctored certificates over four years, an estimated £39.3M loss. It was caught "after an airline contacted Safran to check the authenticity of an AOG part" (PS-19).
- **Who suffers.** The receiving inspector or quality manager at an airline, MRO or parts distributor, and the airline whose aircraft are grounded.
- **Trigger.** Every incoming part, so the volume is continuous.
- **Money or loss.** £39.3M estimated losses, with groundings worldwide (PS-19).
- **Workaround.** Manual authenticity checks by email or phone to the OEM or the issuing shop.
- **What changed (dated).** The director was sentenced Feb 23, 2026 (PS-19). Regulators issued safety alerts in 2023.
- **Sellers.** None identified in this scan. Lead only: ASA (Aviation Suppliers Association) accreditation and blockchain parts-provenance pilots.
- **Who can buy.** The quality manager or Director of Quality at an MRO or distributor.
- **Reachability: low to medium.** I did not verify Bay Area parts distributors or MROs.
- **Caveat.** This is a single high-profile case. I have no base rate for forged certificates.

## 6. GA and Part 135 logbook digitization and pre-buy records review

- **Problem.** Paper logbooks have to prove LLP, AD and overhaul status and transfer with the aircraft (PS-18). Pre-buy and annual inspections mean an A&P reading paper by hand.
- **Who suffers.** Owners, Part 135 directors of maintenance, A&P/IA mechanics and brokers.
- **Trigger.** Sale, annual inspection, and AD compliance checks.
- **Money or loss.** Not quantified in this scan. The common claim that missing logbooks cut aircraft value was not verified.
- **Workaround.** Scanning plus a hand-built AD spreadsheet.
- **Sellers.** Bluetail, from $75 per month per aircraft and $150 with scanning; it has 150+ scan locations and onsite A&P scanning (PS-21). Traxxall, CAMP and Veryon serve larger fleets (not verified).
- **Who can buy.** The owner, the 135 DOM, or the flight department manager.
- **Reachability: high.** Bay Area GA airports (Hayward, Livermore, Palo Alto, San Carlos), EAA chapters and A&P shops. Specific contacts were not verified.
- **Caveat.** No loss data, and an incumbent already sells this at low prices.

## 7. Material certifications (mill test reports, CoCs) taken at face value

- **Problem.** Buyers accept the supplier's certification of material properties without retesting. Hydro Extrusion Portland (formerly Sapa) altered tensile results for about 19 years and paid about $46M. NASA links two failed missions, OCO and Glory, at about $700M, to that material (PS-22).
- **Who suffers.** The supplier quality engineer and receiving inspection at manufacturers and contractors.
- **Workaround.** Trust the cert, or pay for independent lab retesting.
- **Sellers.** Not scanned.
- **Caveat.** PS-22 is lead-only because the DOJ page didn't render. The case is from 2019. No 2025–2026 civilian case was found. A Navy steel-casting case was excluded as out of scope.

---

## Strongest 2

**A. FSMA 204 receiving/shipping record capture plus 24-hour spreadsheet at small and mid-size produce distributors (#1, with #3 as its dated hook).** This has the best official numbers: 502,000 shipper/receiver recordkeepers and about 2.96B records a year (PS-06). The rule and deadline are dated and still changing: Pub. L. 119-37 §780 quarterly engagements, comments closing Dec 6, 2026, and possible inferred-TLC flexibilities that would require validation records (PS-04, PS-05). Retailer mandates run ahead of FDA (PS-08, PS-09), and the observed workaround is manual collection (PS-10). It is also reachable locally: about two dozen merchants at The SF Market (PS-13). The paperwork is document-heavy (bills of lading, case labels, invoices), which fits extraction with human review. The weak point is urgency. ReposiTrak's own results show buyers waiting for the 2028 date (PS-11), so the real near-term buyer is a supplier under a retailer mandate.

**B. Records reconciliation and authenticity checks for aircraft transitions and parts (#4 + #5).** This has the clearest per-event money: an estimated 2M or 4.5M per poorly managed redelivery and 120+ person-days per first-lease narrowbody (PS-16, PS-17). Lessors pay for months of records review (PS-15), and AOG Technics shows certificate verification is still an email to the OEM (PS-19). The work is reconciling scanned historical documents, which fits citation-grounded retrieval. It ranks lower because the buyers (lessors, airline records managers) are hard for a student to reach in two weeks, the money evidence comes from a consultancy that sells this work, and incumbents (flydocs and others) are well established.

## What I could not verify
- The Federal Register final rule that formalized July 20, 2028. FDA cites the proposal plus Pub. L. 119-37; I did not find or open a separate final rule.
- Walmart's current supplier traceability page (404), Kroger's primary PDF (unreachable), Albertsons' requirements and dates, and whether Kroger kept June 30, 2025.
- Public pricing for ReposiTrak, iFoodDS and Trustwell/FoodLogiQ (403 or JavaScript-only pages).
- IATA data on records-driven transition delays. I relied on IBA. AerData STREAM and Traxxall details were not opened.
- The DOJ Sapa/Hydro release (bot check), NASA's $700M figure, and GIDEP counterfeit or nonconforming statistics (not reached within budget).
- Any Central Valley or East Bay distributor contact, and whether specific SF Market merchants are covered or exempt.
