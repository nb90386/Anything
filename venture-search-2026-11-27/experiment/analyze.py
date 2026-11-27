"""Scores appeals_coded.csv against PREREGISTRATION.md thresholds. Run: python3 -I experiment/analyze.py"""
import csv, os, re, collections, json
D = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(D, "data", "appeals_coded.csv"))))
def dated(r):  # keep decisions with a visible year >= 2023
    m = re.match(r"(\d{4})", r["decision_date"].strip())
    return bool(m) and int(m.group(1)) >= 2023
main = [r for r in rows if dated(r)]
adverse = [r for r in main if r["outcome"] in ("denied", "partial")]
c = collections.Counter(r["basis_code"] for r in adverse)
n = len(adverse)
def amt(r):
    m = re.match(r"[\d.]+", r["amount_at_issue_usd"].replace(",", ""))
    return float(m.group()) if m else 0.0
dollars = collections.defaultdict(float)
for r in adverse: dollars[r["basis_code"]] += amt(r)
doc = c["DOC"] / n; dpt = (c["DOC"] + c["PROC"] + c["TIME"]) / n
verdict = "SUPPORT" if doc >= .40 and dpt >= .55 else ("WEAKEN" if doc >= .20 else "KILL (documentation wedge)")
if len(main) < 30: verdict += " — INCONCLUSIVE-DIRECTIONAL (n<30)"
# Sensitivity (post hoc, NOT pre-registered): ELIG cases whose stated basis is a failure to PROVE something with records
proof_slugs = ("result-declared-incident", "force-account-labor")
proof = [r for r in adverse if r["basis_code"] == "ELIG" and any(s in r["url"] for s in proof_slugs)]
res = {
  "decisions_recorded": len(rows), "decisions_dated_2023_plus": len(main), "adverse": n,
  "outcomes": dict(collections.Counter(r["outcome"] for r in main)),
  "basis_counts_adverse": dict(c), "basis_share_adverse": {k: round(v / n, 3) for k, v in c.items()},
  "dollars_at_issue_by_basis_where_shown": {k: round(v) for k, v in dollars.items()},
  "DOC_share": round(doc, 3), "DOC+PROC+TIME_share": round(dpt, 3), "preregistered_verdict": verdict,
  "posthoc_proof_failures_in_ELIG": len(proof), "posthoc_DOC_plus_proof_share": round((c["DOC"] + len(proof)) / n, 3),
  "posthoc_DOC_plus_proof_plus_TIME_share": round((c["DOC"] + len(proof) + c["TIME"]) / n, 3),
}
json.dump(res, open(os.path.join(D, "results.json"), "w"), indent=1)
print(json.dumps(res, indent=1))
