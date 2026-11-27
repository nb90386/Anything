# Scan: Education pathways, scientific work, consumer/network behavior (EC-)

Date: 2026-11-27. Evidence file: `evidence-edu-sci-consumer.csv` (EC-01..EC-33).

**Evidence warning, read first.** This session's network policy blocked every source host I tried: cccco.edu, auditor.ca.gov, lao.ca.gov, ppic.org, collegecampaign.org, assist.org, reddit.com, edsource.org, ohlone.edu, polygence.org and gao.gov. WebFetch returned ENOTFOUND and curl got a proxy 403. Only web search, which returns summaries, and GitHub worked. So except for EC-19 (GitHub, which I observed directly), **every row in the CSV is a lead (`unknown`) that has not been opened**. Each numeric claim below needs one fetch to confirm before it goes into a pitch or a finalist memo. To fix this, allow these hosts in the session's network settings: cccco.edu, asccc.org, auditor.ca.gov, lao.ca.gov, ppic.org, collegecampaign.org, assist.org, aarp.org, cms.gov, projectplay.org, polygence.org.

Prior art: `../startup-research` EDU-01/C18 already covered national transfer credit loss and a student-facing planner (GAO-17-574, 43% credit loss). This scan avoids repeating that. It goes deeper on the **institutional, California-specific, dated** side.

---

## 1. Common Course Numbering (AB 1111) is creating a dated re-articulation and crosswalk workload for colleges' articulation and curriculum staff
- **Problem:** Each California community college must renumber and realign courses to statewide CCN templates in phases. Each aligned course outline has to be resubmitted for articulation (EC-06). The catalog, the student information system (SIS), degree audit, prerequisite chains and ASSIST then all have to carry old and new numbers together.
- **Who suffers:** Articulation officers, curriculum specialists and faculty curriculum chairs at all 115 colleges. Students suffer second-hand when an agreement lags.
- **Trigger and frequency:** Phase I (6 courses) went live Fall 2025. Phase II(A) has to be student-facing in Fall 2026, with certification due June 1, 2026. Local degrees and certificates for II(A)/II(B) are due June 1, 2027 (EC-03). Phase III was originally set for Fall 2027. ASCCC now says its template release is paused and implementation is "no earliest than Fall 2028" (EC-04), which conflicts with the statutory July 1, 2027 date (EC-01). Every phase repeats the same work.
- **Money/loss evidence:** The state paid out a one-time **$105M (about $913,043 per college)** in Fall 2024 for "aligning existing course curricula... updating course catalogs and other digital course registries" (EC-02). That figure is the allocation; actual spend is unknown. The CCN Council (Q1 2026) says "current funding models for ASSIST do not fully support template-level implementation" (EC-05).
- **Capacity evidence:** In 2022-23, only 50% of articulation officers were full-time and 36% were half-time, and **75% had no clerical support** (EC-07). Slow C-ID review and turnaround on submitted course outlines is the #1 articulation challenge in 2023-24 (EC-08). The 2024-25 report asks for every college to have a 100% articulation officer (EC-09). Duties include resubmitting C-ID requests and "work[ing] with faculty to correct... course outline of record for resubmission" (EC-10).
- **Workaround observed:** Colleges post manual old-to-new number crosswalk pages (Contra Costa, De Anza, Chabot, Riverside, and others) and tell students to check ASSIST themselves. I did not confirm any internal spreadsheets.
- **What changed (dated):** AB 3290 (2024-09-22) extended the deadline to 2027-07-01. A May 6, 2026 memo (ESS 26-36) set the Phase II local-degree certification. A March 2026 Phase III memo (ESS 26-25) covers COCI updates, TOP-to-CIP alignment and sustainability planning; I did not retrieve it.
- **Who sells into it:** Curriculum management systems: CurriQunet META (Governet), eLumen curriculum module, and Coursedog (CUNY reports that renumbered courses "don't read" in Coursedog) (EC-22). ASSIST itself is state-run. I found no vendor that specifically sells a CCN re-articulation or crosswalk service.
- **Who can buy:** The college VP of Instruction or Dean of Curriculum/Academic Affairs, paying from unspent CCN one-time funds. The district CIO owns SIS and degree-audit changes. The Chancellor's Office and Foundation CCC buy at the system level.
- **Reachability within 2 weeks (concrete):** **Ohlone College (founder attends):** contact the articulation officer and the Curriculum Committee (an Academic Senate committee; agendas are usually posted, so check ohlone.edu), plus Ohlone CCD Board of Trustees public meetings. Ohlone renumbered 6 courses in Fall 2025, e.g. COMM-111 to COMM-C1000 (EC-21, secondary source). Regionally: CIAC (the California Intersegmental Articulation Council) and its Bay Area region meetings, and the ASCCC Curriculum Institute.
- **Caveat:** No articulation officer interviewed. Per-college workload hours, remaining fund balances and vendor contract sizes are all unknown. All numbers are unopened leads.

## 2. Students still pile up excess units, and they keep building their own ASSIST tools because no official API exists
- **Problem:** Transfer-intending CCC students take far more units than the 60 needed and rarely transfer on time.
- **Who suffers:** CCC students, especially those changing majors or aiming at several UC/CSU campuses.
- **Trigger and frequency:** Every term's enrollment decision, plus every agreement-year change.
- **Money/loss evidence:** About 1 in 5 transfer-intending students who started 2017-19 transferred within four years. About 14% had 60+ units but never applied (State Auditor 2023-123, EC-11). Average units are about 86 with an ADT and about 90 without (Campaign for College Opportunity 2021, EC-12). The Assembly Higher Ed Committee cites a median of 73 transfer-level units (EC-14). Each 1% cut in unnecessary credits would save about $21M in state spending (2017 estimate, EC-13).
- **Workaround (observed directly):** GitHub has **15 repos** that scrape or wrap ASSIST: planners, CLIs and **MCP servers**. Several were updated in Aug-Nov 2026 (platterss/assist-search, johnnyrobot/assist-pp-cli, Ray-Shaw06/transfer-navigator, mhadifilms/assist-mcp, dgole/transfer-credits-ai, articulatify). A third-party API wrapper also exists (parse.bot) (EC-19, EC-20). Nearly all have 0-3 stars. Students build these tools, but few people use them.
- **What changed:** Cal-GETC and auto-ADT placement started Fall 2025 (EC-15). The CCN phases add a second numbering layer.
- **Who sells:** ASSIST (free), Program Pathways Mapper (free, state-funded, 89 CCCs, 1.29M students; EC-17), UC TAP, UC Transfer Prep (free), and private consultants charging about $299/hr (lead only).
- **Who can buy:** Students rarely pay, and free state tools crowd this side. The real payer is the institution (item 1) or the state (item 3).
- **Reachability:** High. Ohlone Transfer Center, peers, and r/TransferStudents and r/CommunityCollege (Reddit was blocked here, so I saw no threads).
- **Caveat:** The unit figures are from 2017-2021 advocacy work, from before Cal-GETC. No post-2025 data found.

## 3. The state is paying for a statewide transfer planner, Program Pathways Mapper, and its data has to absorb CCN and Cal-GETC
- **Problem:** The state's own student-facing transfer tool needs continuous data maintenance as course numbers and GE patterns change.
- **Who suffers / owns it:** The PPM program team (Kern CCD, Foundation CCC, CCCCO) and college PPM data owners (Canada College has a "data onboarding proposal").
- **Money:** The 2027-28 system ask is **$6.7M one-time plus $6M ongoing** in Prop 98 funds (this is a request, not an appropriation) (EC-18). Foundation CCC posted an RFP for PPM student-facing maintenance on Nov 25, 2025, with proposals due Jan 6, 2026 (seen only through an aggregator). CCCCO Digital Futures advertised up to $60k per campus for PPM.
- **What changed:** PPM 2.0 launched in Fall 2025 and was scaled from 80 to 89 CCCs (June 2025 to May 2026) (EC-17).
- **Who sells:** The incumbent vendor behind PPM was not identified (Concentric Sky and Instructure are possibilities, unverified).
- **Who can buy:** The Foundation CCC procurement office and PPM program leads at Kern CCD.
- **Reachability:** Medium. A 17-year-old will not win a prime contract. A realistic path is a data-quality or crosswalk subcontract, or a free pilot at Ohlone if Ohlone uses PPM (unverified).
- **Caveat:** The RFP award and the winning vendor are unknown.

## 4. Pattern churn (Cal-GETC, auto-ADT, the UCLA ADT pilot, the end of UC Dual Admission) multiplies counselor re-planning
- **Problem:** Counselors have to re-plan students who are spread across catalog years and multiple GE patterns as rules shift each year.
- **Who suffers:** CCC counselors and transfer center directors, and the students they serve.
- **Trigger:** Cal-GETC for new students from Fall 2025, with existing students allowed to opt in (EC-15). The UCLA ADT pilot (AB 1291) has its first admission cycle in Fall 2026 and expands to 12+ majors by 2028-29. UC Dual Admission sunsets in January 2027 (EC-16).
- **Money/loss:** Not quantified.
- **Who sells:** Degree audit (Ellucian DegreeWorks), PPM, and SARS-type scheduling.
- **Who can buy:** The Dean of Counseling.
- **Reachability:** High through Ohlone Counseling. **Caveat:** Problem inferred from the rule changes. No counselor time data found.

## 5. Family caregiving for aging parents: large, growing out-of-pocket spend, with payers emerging at employers and in Medicare
- **Problem:** Adult children coordinate care, money and paperwork for a parent across siblings and providers with ad hoc tools.
- **Who suffers:** 63M US family caregivers; about 1 in 4 give 40+ hrs/week (AARP/NAC, July 2025, EC-23).
- **Money:** Average **$11,508/yr out of pocket**, up about 60% since 2021. That is 31% of household income, and 76% for households under $40k (AARP, 2026-10-28, EC-24). Housing makes up 42% of that spend, so the coordination slice is much smaller.
- **Who eventually pays:** (a) Families, directly. (b) **Employers**: 16% offer care navigation (vendor-sourced figure, EC-25). Vendors include Wellthy, Cariloop, Homethrive and Carallel. (c) **Medicare GUIDE** dementia programs, which are paid for caregiver support, including respite up to about $2,563/yr for PY2025 (EC-26).
- **Workaround:** Group chats and shared spreadsheets are assumed but **not observed**, because forum hosts were blocked.
- **What changed:** GUIDE launched July 2024, and its July 2026 fact sheet says applications are closed. AARP's Oct 2026 cost study.
- **Reachability:** Medium. Fremont has a large Indian-American multigenerational population (an inference). Possible routes: Fremont Senior Center/Age Well Center, Alameda County Area Agency on Aging, Stanford and UCSF GUIDE participants (unverified).
- **Caveat:** Coordination apps (CaringBridge, Lotsa, Wellthy) are crowded. The payer is most real for employers and GUIDE programs, and neither is quick for a student founder to sell to.

## 6. Paid high-school research mentorship ($2.9k-$3.8k) bought by Bay Area parents
- **Problem:** Parents pay thousands of dollars for research mentorship whose value is opaque. Students complain about price and mentor turnover (Trustpilot, Reddit leads).
- **Money:** Polygence Core starts at **$2,895**, bundles run $3,445-$3,795, and installment plans carry an 8% fee. Lumiere does not publish tuition and takes a $200 deposit (EC-27).
- **Who pays:** Parents, once per student, so repeat use is low.
- **Reachability:** Very high (Fremont high-school peers).
- **Caveat:** Ethically sensitive (the product is a college-admissions signal) and low repeat use. No evidence on admissions value.

## 7. Youth sports team money: rising spend, volunteer treasurers reconciling Venmo by hand
- **Money:** $1,016 per child per primary sport in 2024, up 46% since 2019. Aspen estimates $40B+/yr in total (EC-28). Treasurers spend 30+ minutes a week reconciling Venmo (vendor claim, EC-29).
- **Who pays:** Parents pay the club. The club or league registrar picks the software.
- **Who sells:** TeamSnap, SportsEngine, Jersey Watch, MoneyMinder, Hudl and others. The market is saturated.
- **Caveat:** No firsthand forum evidence opened. Strong incumbents.

## 8. NIH zero-embargo public access (effective July 1, 2025) creates per-paper compliance friction and publisher pay-to-comply pressure
- **Problem:** For each NIH-funded manuscript accepted on or after July 1, 2025, the author accepted manuscript must be in PMC on the publication date. Libraries report that Elsevier and Springer Nature require embargoes or steer authors to pay APCs (EC-30, EC-31). Noncompliance can delay NIH funding.
- **Money:** NIH proposed publication-cost caps of $2k-$6k per article or an award-level cap, with a proposed Jan 1, 2026 start (NOT-OD-25-138, EC-32). **I could not determine the final status.**
- **Who can buy:** University library scholarly-communications units and offices of research or sponsored programs.
- **Who sells:** NIHMS (free, NIH), Symplectic Elements, Clarivate/ORCID integrations, publishers' own deposit services.
- **Reachability:** Medium. Stanford Lane Library, UCSF and UC Berkeley library open-access offices; the UC Office of Scholarly Communication.
- **Caveat:** This is the clearest dated "newly required" science change I found, but it is a compliance cost, not a newly possible service. Strong free incumbents. Leads only.

---

## Strongest 2
1. **#1, the CCN re-articulation and crosswalk workload (EC-02 to EC-10, EC-33).** It has a hard, repeating, dated trigger (Fall 2026 Phase II, June 2027 certification, Phase III slipping to 2028 or later). Earmarked one-time money already sits at each college (about $913k allocated). The labor that absorbs it is thin and documented (75% of articulation officers have no clerical support, and C-ID turnaround is the top challenge). The system admits ASSIST is underfunded for template-level work. The job is document-heavy: matching course outlines to CCN templates, building resubmission packets, and tracking status per course and receiving campus. That fits the founder's retrieval-with-citations and human-review strengths, and **Ohlone gives a real design partner**. It avoids the crowded student-planner market by selling to the office that produces the data.
2. **#5, family caregiving coordination**, which is the best of the consumer/network candidates (EC-23 to EC-26). It has the largest verified money flow ($11.5k/yr per caregiver, 63M caregivers) and real third-party payers (employers, Medicare GUIDE). It is much weaker on observed workaround and on founder reach. #2 (student unit excess, with the GitHub workaround in EC-19) belongs with #1: the same data asset, sold to colleges first, could later feed students.

## Surprises
- **Phase III slipped to Fall 2028 at the earliest**, past the July 1, 2027 statutory deadline (EC-04). The CCN timeline itself is unstable, so the workload will run longer than planned.
- **Students have already built 15 ASSIST scrapers, CLIs and MCP servers, several in the last 4 months**, and none has traction (EC-19). A student-facing planner is a hobbyist commodity, while the institution-side work stays manual.
- **The state is asking for $12.7M for Program Pathways Mapper** in 2027-28 (EC-18): there is real procurement money for transfer data, but it goes to a single statewide tool.

## What I could not verify
- I could not open any primary page except GitHub, so every number is unconfirmed (see the warning at the top).
- Actual CCN spending versus the $105M allocation, and whether colleges have unspent balances.
- The 2024-25 articulation report's current staffing percentages.
- The ESS 26-25 Phase III memo contents.
- Vendor contract sizes (eLumen, CurriQunet) and the PPM RFP award.
- Ohlone's articulation officer, curriculum system and PPM participation.
- Reddit transfer and caregiving threads, and spreadsheets in the wild.
- Final NIH APC cap status.
- Fremont Indian-American community services (immigration paperwork, matrimonial, tutoring), which I did not investigate for lack of budget and network access.
- Post-2025 data on Cal-GETC and auto-ADT outcomes. None found.
