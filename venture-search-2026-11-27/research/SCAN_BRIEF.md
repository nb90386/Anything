# Shared brief for problem-scan agents (read fully)

Today is 2026-11-27. You are scanning for EXPENSIVE, EVIDENCED PROBLEMS (not products) for a 17-year-old technical founder in Fremont, CA (full-stack, Python/TS, document-grounded retrieval with citations, human review workflows; limited capital; Bay Area proximity). Do not propose a generic "AI copilot". Start from a transaction, failure, bottleneck, dated rule/tech change, or workaround.

## Three search modes — use all three in your sector
A. Follow the money: recurring spend (contracts awarded, POs, budgets, board packets, pricing pages) that produces an outcome buyers still complain about. Distinguish award vs solicitation, ceiling vs actual spend.
B. Follow the newly possible: a DATED technical/economic/regulatory change, traced to a person whose behavior/budget could change.
C. Follow the workaround: people keeping unofficial spreadsheets, hiring intermediaries, writing scripts, forming communities, manually reconciling records.

## Rules
- Prefer primary sources: agency pages, Federal Register, audit reports (OIG/GAO/state auditor), board packets/staff reports, contract award records, official datasets, vendor docs/pricing pages, job postings, practitioner forums. Use practitioners' vocabulary in searches.
- OPEN every source you cite (fetch the page). A search snippet alone = lead, mark it `unknown`/lead. Never invent a URL, number, quote, or date. If a page fails to load, say so.
- Three articles repeating one press release = one source; trace to the original.
- Check CURRENT status (2025–2026) of every rule/deadline — many changed in 2025–2026 (extensions, rescissions, injunctions). Say what changed and when.
- Note incumbents/startups already selling into the problem (name + URL) and any failed/stalled attempts you see. Don't do full competitor analysis.
- Be economical: ~25–40 tool calls total. Depth on the best 2 problems beats breadth on weak ones.
- Scope limits: no weapons, targeting, offensive cyber.

## Output (write both files with the Write tool; paths given in your task)
1. `scan-<sector>.md`: 6–9 numbered problem observations. For each: one-line problem; who suffers (role); trigger event & frequency; money/loss evidence; workaround observed; what changed recently (dated); who currently sells into it; who has authority to buy (role); reachability by a Bay Area student founder within 2 weeks (be concrete: public meeting, association, forum, local entity); your evidence-quality caveat. Then a short "strongest 2" paragraph with why, and "what I could not verify".
2. `evidence-<sector>.csv`: one row per decisive source, header exactly:
claim_id,claim,source_url,publisher,document_date,access_date,page_section,excerpt_or_number,evidence_type,limitations
Use claim_id prefix given in your task (e.g. DR-01). access_date=2026-11-27. evidence_type ∈ {direct_observation, official_data, inference, estimate, vendor_claim, unknown}. Quote short excerpts (<30 words) verbatim; quote CSV fields properly.
Final reply to orchestrator: ≤250 words: the strongest 2 problems with their best evidence IDs, plus anything surprising.
