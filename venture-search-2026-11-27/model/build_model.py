"""Builds MODEL.csv from model_inputs.csv and checks the arithmetic two ways.

Run: python3 -I model/build_model.py   (from the project root)
Every output row records its formula. Change any input value and rerun.
"""
import csv, math, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = list(csv.DictReader(open(os.path.join(ROOT, "model", "model_inputs.csv"))))
P = {}
for r in rows:
    P.setdefault(r["finalist"], {})[r["param"]] = float(r["value"])

out = []  # (finalist, param, value, unit, kind, formula)

def put(f, name, value, unit, formula):
    out.append((f, name, round(value, 2), unit, "calc", formula))
    P[f][name] = value
    return value

def unit_econ(f, price, var_cost, hrs, rate, cac, life, tag=""):
    servicing = var_cost + hrs * rate
    gp = price - servicing
    gm = gp / price if price else 0
    payback_m = cac / (gp / 12) if gp > 0 else math.inf
    ltv = gp * life  # bounded horizon, no discounting (per unit-economics skill: bounded, not churn-forever)
    put(f, f"servicing_cost_per_customer{tag}", servicing, "USD/yr", "var_cost + hrs*rate")
    put(f, f"gross_profit_per_customer{tag}", gp, "USD/yr", "price - servicing")
    put(f, f"gross_margin{tag}", gm, "fraction", "gross_profit / price")
    put(f, f"cac_payback_months{tag}", payback_m if payback_m != math.inf else -1, "months (-1 = never)", "cac / (gross_profit/12)")
    put(f, f"bounded_ltv{tag}", ltv, "USD", "gross_profit * expected_life_yrs")
    put(f, f"ltv_to_cac{tag}", ltv / cac, "ratio", "bounded_ltv / cac")
    return gp

def must_be_true(f, price, reachable):
    for target in (1e6, 1e7, 1e8):
        n = target / price
        put(f, f"customers_for_{int(target/1e6)}M_ARR", n, "customers", f"{int(target)}/price")
        put(f, f"share_of_reachable_for_{int(target/1e6)}M", n / reachable, "fraction", f"customers_needed / {reachable:.0f} reachable")

# ---------- FEMA PA evidence desk ----------
f = "FEMA"; p = P[f]
ca_total = put(f, "ca_local_govts", p["ca_counties"] + p["ca_cities"] + p["ca_special_districts"], "count", "counties+cities+special districts")
ca_active = put(f, "ca_active_applicants", ca_total * p["share_active_pa_applicant_3yr"], "count", "ca_local_govts * share_active")
ca_cust = put(f, "ca_customers", ca_active * p["entry_adoption"], "count", "ca_active * entry_adoption")
put(f, "entry_revenue_CA", ca_cust * p["price_per_customer_yr"], "USD/yr", "ca_customers * price")
us_active = put(f, "us_active_applicants", p["us_local_govts"] * p["us_share_active"], "count", "us_local_govts * us_share_active")
us_rev = put(f, "expansion_revenue_US_local", us_active * p["us_adoption"] * p["us_price"], "USD/yr", "us_active * us_adoption * us_price")
st_rev = put(f, "expansion_revenue_states", p["states_recipients"] * p["state_adoption"] * p["state_price"], "USD/yr", "56 * state_adoption * state_price")
put(f, "finance_transaction_volume", p["receivables_advanced"], "USD outstanding", "input (volume, NOT revenue)")
fin_net = put(f, "finance_net_revenue", p["receivables_advanced"] * p["net_interest_margin"], "USD/yr", "receivables_advanced * net_interest_margin")
put(f, "finance_gross_profit_after_10pct_loss_reserve", fin_net - 0.10 * fin_net, "USD/yr", "net revenue - 10% loss reserve (ASSUMPTION)")
put(f, "scaled_total_revenue", us_rev + st_rev + fin_net, "USD/yr", "US local + states + finance net revenue")
unit_econ(f, p["price_per_customer_yr"], p["var_cost_inference_per_customer"], p["var_cost_human_review_hrs"] + p["onboarding_support_hrs"], p["human_cost_per_hr"], p["cac_usd"], p["expected_customer_life_yrs"])
unit_econ(f, p["price_per_customer_yr"] / 2, 2 * p["var_cost_inference_per_customer"], 2 * (p["var_cost_human_review_hrs"] + p["onboarding_support_hrs"]), p["human_cost_per_hr"], p["cac_usd"], p["expected_customer_life_yrs"], "_DOWNSIDE")
must_be_true(f, p["us_price"], us_active)

# ---------- FSMA lot-code relay ----------
f = "FSMA"; p = P[f]
ca_w = put(f, "ca_produce_wholesalers", p["us_produce_wholesalers"] * p["ca_share"], "count", "us_wholesalers * ca_share")
put(f, "entry_revenue_CA", ca_w * p["entry_adoption"] * p["price_per_customer_yr"], "USD/yr", "ca_wholesalers * adoption * price")
put(f, "expansion_revenue_US_wholesalers", p["us_produce_wholesalers"] * p["entry_adoption"] * p["price_per_customer_yr"], "USD/yr", "us_wholesalers * adoption * price")
put(f, "expansion_revenue_all_recordkeepers", p["all_recordkeepers"] * p["broad_adoption"] * p["broad_price"], "USD/yr", "502k * broad_adoption * broad_price")
unit_econ(f, p["price_per_customer_yr"], p["var_cost_per_customer"], p["support_hrs"], p["human_cost_per_hr"], p["cac_usd"], p["expected_customer_life_yrs"])
unit_econ(f, p["price_per_customer_yr"] / 2, 2 * p["var_cost_per_customer"], 2 * p["support_hrs"], p["human_cost_per_hr"], p["cac_usd"], p["expected_customer_life_yrs"], "_DOWNSIDE")
must_be_true(f, p["price_per_customer_yr"], p["us_produce_wholesalers"])

# ---------- Zone 0 inspection record ----------
f = "ZONE0"; p = P[f]
put(f, "entry_revenue_CA_agencies", p["ca_fire_agencies_whp"] * p["entry_adoption"] * p["price_per_customer_yr"], "USD/yr", "agencies * adoption * price")
put(f, "expansion_revenue_insurer_data", p["structures_zone0"] * p["insurer_coverage_share"] * p["insurer_data_fee_per_structure_yr"], "USD/yr", "structures * coverage * fee")
unit_econ(f, p["price_per_customer_yr"], p["var_cost_per_customer"], p["support_hrs"], p["human_cost_per_hr"], p["cac_usd"], p["expected_customer_life_yrs"])
unit_econ(f, p["price_per_customer_yr"] / 2, 2 * p["var_cost_per_customer"], 2 * p["support_hrs"], p["human_cost_per_hr"], p["cac_usd"], p["expected_customer_life_yrs"], "_DOWNSIDE")
must_be_true(f, p["price_per_customer_yr"], p["ca_fire_agencies_whp"])

# ---------- independent re-check of headline numbers (hand-written arithmetic) ----------
chk = {
    ("FEMA", "ca_local_govts"): 57 + 482 + 2949,
    ("FEMA", "entry_revenue_CA"): (57 + 482 + 2949) * 0.25 * 0.10 * 12000,
    ("FEMA", "expansion_revenue_US_local"): 90837 * 0.15 * 0.10 * 15000,
    ("FEMA", "expansion_revenue_states"): 56 * 0.35 * 750000,
    ("FEMA", "finance_net_revenue"): 1e9 * 0.035,
    ("FEMA", "gross_profit_per_customer"): 12000 - (300 + 55 * 60),
    ("FEMA", "gross_profit_per_customer_DOWNSIDE"): 6000 - (600 + 110 * 60),
    ("FSMA", "expansion_revenue_US_wholesalers"): 7518 * 0.10 * 1800,
    ("FSMA", "gross_profit_per_customer_DOWNSIDE"): 900 - (500 + 16 * 60),
    ("ZONE0", "entry_revenue_CA_agencies"): 150 * 0.10 * 15000,
}
ok = True
for (fin, name), expected in chk.items():
    got = P[fin][name]
    if abs(got - expected) > 0.01:
        ok = False
        print(f"MISMATCH {fin}.{name}: model {got} vs hand {expected} (expected if you edited inputs)")
print("hand-check:", "PASS" if ok else "MISMATCH (see above)")

with open(os.path.join(ROOT, "MODEL.csv"), "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["finalist", "param", "value", "unit", "kind", "source_ids_or_formula", "note"])
    for r in rows:
        w.writerow([r["finalist"], r["param"], r["value"], r["unit"], r["kind"], r["source_ids"], r["note"]])
    for (fin, name, value, unit, kind, formula) in out:
        w.writerow([fin, name, value, unit, kind, formula, ""])
for (fin, name, value, unit, kind, formula) in out:
    print(f"{fin:6} {name:48} {value:>16,.2f} {unit}")
sys.exit(0 if ok else 1)
