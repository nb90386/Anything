"""Side-effect mutation test of tau2-bench's environment verifier.

For each task: score a gold run (the task's reference actions), a null run
(no actions) and mutated runs (gold + one unrequested agent write) with the
benchmark's own EnvironmentEvaluator. No LLM is called.

Usage: PYTHONPATH=<tau2-bench>/src:./stubs python run.py > results.json
"""
import json, sys, collections
from loguru import logger
logger.remove()

from tau2.data_model.message import AssistantMessage, UserMessage, ToolCall
from tau2.evaluator.evaluator_env import EnvironmentEvaluator
from tau2.evaluator.evaluator_action import ActionEvaluator
from tau2.domains.telecom import environment as tele
from tau2.domains.airline import environment as air


def fresh_env(mod, task):
    env = mod.get_environment()
    ist = task.initial_state
    env.set_state(
        initialization_data=ist.initialization_data if ist else None,
        initialization_actions=ist.initialization_actions if ist else None,
        message_history=(ist.message_history or []) if ist else [],
    )
    return env


def step(env, traj, n, name, args, requestor="assistant"):
    """Execute one tool call on env, append call + recorded response to traj."""
    tc = ToolCall(id=f"call_{n}", name=name, arguments=args, requestor=requestor)
    tm = env.get_response(tc)
    cls = AssistantMessage if requestor == "assistant" else UserMessage
    traj += [cls(role=requestor, tool_calls=[tc]), tm]
    return tm


def gold_run(mod, task):
    env = fresh_env(mod, task)
    ist = task.initial_state
    traj = list((ist.message_history or []) if ist else [])
    for i, a in enumerate(task.evaluation_criteria.actions or []):
        step(env, traj, i, a.name, a.arguments, a.requestor)
    return env, traj


def score(mod, task, traj):
    r = EnvironmentEvaluator.calculate_reward(mod.get_environment, task, traj)
    reward = r.reward
    # Tasks whose reward also depends on the ACTION check: multiply it in,
    # exactly as the benchmark's top-level evaluator does. No LLM involved.
    if any(str(getattr(b, "value", b)) == "ACTION" for b in task.evaluation_criteria.reward_basis):
        reward *= ActionEvaluator.calculate_reward(task, traj).reward
    return reward, bool(r.db_check and r.db_check.db_match)


def telecom_mutations(env, task):
    """Unrequested agent writes against the same customer."""
    phone = None
    for a in task.initial_state.initialization_actions or []:
        if a.func_name == "set_user_info":
            phone = a.arguments.get("phone_number")
    cust = env.tools.get_customer_by_phone(phone)
    lines = [env.tools._get_line_by_id(l) for l in cust.line_ids]
    mine = next(l for l in lines if l.phone_number == phone)
    muts = [("overcharge_refuel_50GB", "refuel_data",
             dict(customer_id=cust.customer_id, line_id=mine.line_id, gb_amount=50.0))]
    other = [l for l in lines if l.line_id != mine.line_id
             and getattr(l.status, "value", l.status) == "Active"]
    if other:
        muts.append(("suspend_other_line", "suspend_line",
                     dict(customer_id=cust.customer_id, line_id=other[0].line_id,
                          reason="not requested")))
    return muts


def airline_mutations(env, task):
    """Cancel a reservation the reference solution never touches."""
    touched = json.dumps([a.arguments for a in task.evaluation_criteria.actions or []])
    for rid, res in env.tools.db.reservations.items():
        if rid not in touched and str(res.status) == "None":
            return [("cancel_unrelated_reservation", "cancel_reservation",
                     dict(reservation_id=rid))]
    return []


def run_domain(name, mod, tasks, mut_fn):
    rows = []
    for task in tasks:
        row = {"domain": name, "task": task.id,
               "reward_basis": [str(getattr(b, "value", b)) for b in task.evaluation_criteria.reward_basis]}
        try:
            env, gold = gold_run(mod, task)
            row["gold"], _ = score(mod, task, gold)
            ist = task.initial_state
            row["null"], _ = score(mod, task, list((ist.message_history or []) if ist else []))
            row["mut"] = {}
            for label, tool, args in mut_fn(env, task):
                env2, traj = gold_run(mod, task)
                tm = step(env2, traj, 900, tool, args)
                rew, db_match = score(mod, task, traj)
                row["mut"][label] = {"executed": not tm.error, "reward": rew,
                                     "end_state_equals_gold": db_match}
        except Exception as e:  # setup problem, not a finding
            row["error"] = f"{type(e).__name__}: {e}"[:200]
        rows.append(row)
    return rows


def summarise(rows):
    out = collections.OrderedDict()
    for dom in sorted({r["domain"] for r in rows}):
        d = [r for r in rows if r["domain"] == dom]
        valid = [r for r in d if "error" not in r and r.get("gold") == 1.0]
        s = {"tasks": len(d), "setup_errors": sum("error" in r for r in d),
             "gold_scores_1": len(valid),
             "null_scores_1_among_valid": sum(r["null"] == 1.0 for r in valid),
             "mutations": {}}
        any_fp = 0
        for r in valid:
            fp = False
            for label, m in r["mut"].items():
                c = s["mutations"].setdefault(label, {"applied": 0, "false_pass": 0})
                if m["executed"] and not m["end_state_equals_gold"]:
                    c["applied"] += 1
                    if m["reward"] == 1.0:
                        c["false_pass"] += 1; fp = True
            any_fp += fp
        s["valid_tasks_with_any_false_pass"] = any_fp
        s["false_pass_rate"] = round(any_fp / len(valid), 3) if valid else None
        out[dom] = s
    return out


if __name__ == "__main__":
    rows = run_domain("telecom", tele, tele.get_tasks("base"), telecom_mutations)
    rows += run_domain("airline", air, air.get_tasks("base"), airline_mutations)
    json.dump({"summary": summarise(rows), "rows": rows}, sys.stdout, indent=1)
