# Sayable pricing model (v2, November 8, 2026)

Goal: customers can buy one page at a time, see exactly how much they save by committing to volume, and see how Sayable compares with what they would pay elsewhere. All competitor figures are public list or cap prices found in research; real quotes vary.

## 1. Page types (what the customer is charged for)

| Type | What counts | Why priced this way |
|---|---|---|
| Standard page | Text, headings, simple lists, simple images | Mostly automated; our pipeline fully finished ~41% of real pages with no human work |
| Complex page | Tables, multi-column layouts, charts, scanned pages (OCR included) | Hand work in Acrobat; industry speed is 2–12 pages/hour |
| Form page | Fillable form fields (names, tab order, instructions) | AI labels fields (19/20 correct in our test), a person checks every field |

Every page is checked by the official PDF/UA validator (veraPDF) and the Sayable semantic checker, and every complex and form page is fixed or approved by a person.

## 2. Price list

| Plan | Commitment (12 months) | Standard | Complex | Form | Extras |
|---|---|---|---|---|---|
| Pay as you go | none | $2.00 | $7.50 | $10.00 | 5-business-day turnaround; 48-hour rush +25% |
| Bulk 2,500 | 2,500+ pages | $1.75 | $6.75 | $9.00 | about 10% off |
| Bulk 10,000 | 10,000+ pages | $1.50 | $6.00 | $8.00 | about 20% off; audit fee credited |
| Readiness Contract | 25,000+ pages or annual contract | $1.25 | $5.50 | $7.50 | 25–37% off; audit included free; Agenda Desk 20% off |

- Readiness Audit: $1,500–5,000 flat by size, 100% credited toward any bulk plan signed within 60 days.
- Agenda Desk: from $750/month including up to 400 pages with 48-hour turnaround; extra pages at the customer's bulk rate.
- Prepaid page credits: buy a block now, use it within 12 months. Useful for California cities whose fiscal year ends June 30.
- Free re-fix for 12 months if anyone reports a problem with a delivered page.
- Contracts can be sized under the customer's purchasing limits (for example ≤ $10k, ≤ $25k, ≤ $50k).

## 3. Example: a city with 10,000 must-fix pages (70% standard, 25% complex, 5% forms)

| Option | Cost | vs. Sayable Bulk 10,000 |
|---|---|---|
| Sayable pay as you go | $37,750 | +$8,250 |
| **Sayable Bulk 10,000** | **$29,500** | — |
| Washington State contract 02024 caps ($3.34 simple / $4.60 complex) | $37,180 | Sayable 21% less |
| Vendor at Harvard list rates ($4 / $8) | $52,000 | Sayable 43% less |
| Allyant at Ohio State list rate ($5/page flat; complex likely higher) | $50,000 | Sayable 41% less |
| Deque at Ohio State list rate ($15/page) | $150,000 | Sayable 80% less |
| AI-only tools (~$0.30/page) | $3,000 | No person fixes tables, forms or scans; in our tests automation alone fully handled only ~4 in 10 real pages |

## 4. Example: a county with 25,000 must-fix pages (same mix)

| Option | Cost |
|---|---|
| Sayable pay as you go | $94,375 |
| **Sayable Readiness Contract** | **$65,625** (saves $28,750, 30%) |

## 5. The biggest saving: pages you don't have to fix

The audit sorts every PDF into must fix, archive candidate, delete candidate and convert-to-web-page candidate. If a city has 30,000 posted pages and 10,000 must be fixed, the other 20,000 pages would cost about $30,000 even at $1.50 a page, or about $66,800 at the Washington contract's simple-page cap. The customer makes the final archive and delete decisions; Sayable gives recommendations, not legal advice.

## 6. Human value proposition (customer-facing copy)

> Real people, real checks. Software does the routine work so you pay less. A trained person fixes every table, form and scanned page, and every file is checked twice, by the official accessibility validator and by our own checker, before it reaches you. You get one local contact who answers the phone, a written report for every document, and free re-fixes for a year. We never call a document "compliant"; we show you exactly what we checked.

## 7. Margins (internal; assumptions to verify)

Assumptions: AI ~$0.15/page; labor valued at $30/hour; standard pages need ~1 minute on average, complex ~10 minutes, forms ~20 minutes.

| Plan | Average price/page (mix above) | Average cost/page | Gross margin |
|---|---|---|---|
| Pay as you go | $3.78 | $2.26 | ~40% |
| Bulk 10,000 | $2.95 | $2.26 | ~24% |

If complex pages take 15 minutes instead of 10, Bulk 10,000 margin falls to about 2%. Minutes per complex page is the number to measure on the first real job; adjust complex prices before signing large bulk contracts. Every hand fix that gets automated raises margin.
