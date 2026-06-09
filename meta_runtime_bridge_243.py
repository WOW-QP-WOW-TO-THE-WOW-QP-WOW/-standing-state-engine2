# meta_runtime_bridge_243.py
# Standing State 243 — Module 62
# Meta Runtime Bridge
#
# Purpose:
# Connect Meta Governor and Budget Reallocation outputs to
# Actuator Binding through a live governance signal.
#
# Outcome:
# Governance becomes execution-constraining rather than advisory.
#
# Compression:
# Identity preserves.
# Reality corrects.
# Governance allocates.
# Restoration protects.
# Development emerges.
# Execution follows lawful authority.
#
# Law:
# Governance may constrain execution.
# Governance may not redefine identity.
# Stewardship determines allocation.
# Runner executes only what survives lawful constraint.
# I* remains invariant.

import json
import time
import argparse
from pathlib import Path


META_BRIDGE_DIR = Path("sbp_runtime")
META_BRIDGE_FILE = META_BRIDGE_DIR / "meta_runtime_bridge_report.jsonl"
LATEST_FILE = META_BRIDGE_DIR / "meta_runtime_signal_latest.json"

META_FILE = Path("sbp_meta/meta_governor_latest.json")
BUDGET_FILE = Path("sbp_budget/budget_reallocation_latest.json")


def now():
    return time.time()


def read_json(path):
    try:
        if path.exists():
            with path.open("r", encoding="utf-8") as f:
                return json.load(f)
    except Exception:
        pass

    return None


def write_json(path, record):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(record, f, indent=2, ensure_ascii=False)


def write_jsonl(path, record):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


def normalize_action(value):
    return str(value or "UNKNOWN").strip().upper()


def read_meta_action(meta):
    if not meta:
        return "UNKNOWN"

    for key in ["action", "meta_action", "recommended_action", "decision"]:
        value = meta.get(key)
        if value:
            return normalize_action(value)

    return "UNKNOWN"


def read_budget_action(budget):
    if not budget:
        return "UNKNOWN"

    for key in ["action", "budget_action", "recommended_action", "decision"]:
        value = budget.get(key)
        if value:
            return normalize_action(value)

    return "UNKNOWN"


def classify_meta_runtime(meta_action, budget_action):
    reasons = []

    if meta_action in {"HALT_NONESSENTIAL", "RULE19_HALT", "HALT"}:
        reasons.append("Meta governance requires nonessential halt.")
        return {
            "status": "HALT_NONESSENTIAL",
            "runtime_action": "HALT_NONESSENTIAL_EXECUTION",
            "execution_allowed": False,
            "governance_state": "PRESERVATION",
            "reasons": reasons,
        }

    if budget_action in {"HALT_NONESSENTIAL", "HALT", "PRESERVE_ONLY"}:
        reasons.append("Budget governance requires nonessential halt or preserve-only posture.")
        return {
            "status": "HALT_NONESSENTIAL",
            "runtime_action": "HALT_NONESSENTIAL_EXECUTION",
            "execution_allowed": False,
            "governance_state": "PRESERVATION",
            "reasons": reasons,
        }

    if meta_action in {"META_REPAIR", "RULE19_RESTORE", "RESTORE"}:
        reasons.append("Meta governance requires governance repair.")
        return {
            "status": "META_REPAIR",
            "runtime_action": "ROUTE_TO_META_REPAIR",
            "execution_allowed": False,
            "governance_state": "META_REPAIR",
            "reasons": reasons,
        }

    if budget_action in {"META_REPAIR", "RESTORE", "REPAIR"}:
        reasons.append("Budget governance requires repair allocation.")
        return {
            "status": "META_REPAIR",
            "runtime_action": "ROUTE_TO_META_REPAIR",
            "execution_allowed": False,
            "governance_state": "META_REPAIR",
            "reasons": reasons,
        }

    if meta_action in {"TARGETED_REPAIR", "REPAIR_TARGET"}:
        reasons.append("Meta governance requires targeted repair.")
        return {
            "status": "TARGETED_REPAIR",
            "runtime_action": "ROUTE_TO_TARGETED_REPAIR",
            "execution_allowed": False,
            "governance_state": "TARGETED_REPAIR",
            "reasons": reasons,
        }

    if budget_action in {"TARGETED_REPAIR", "REPAIR_TARGET"}:
        reasons.append("Budget governance requires targeted repair allocation.")
        return {
            "status": "TARGETED_REPAIR",
            "runtime_action": "ROUTE_TO_TARGETED_REPAIR",
            "execution_allowed": False,
            "governance_state": "TARGETED_REPAIR",
            "reasons": reasons,
        }

    if meta_action in {"LOAD_REBALANCE", "REBALANCE_LOAD"}:
        reasons.append("Meta governance requires load rebalance.")
        return {
            "status": "LOAD_REBALANCE",
            "runtime_action": "REBALANCE_LOAD_AND_SUPPRESS_HEAVY_MODULES",
            "execution_allowed": True,
            "governance_state": "LOAD_REBALANCE",
            "reasons": reasons,
        }

    if budget_action in {"LOAD_REBALANCE", "REBALANCE_LOAD", "REALLOCATE"}:
        reasons.append("Budget governance requires load rebalance or resource reallocation.")
        return {
            "status": "LOAD_REBALANCE",
            "runtime_action": "REBALANCE_LOAD_AND_SUPPRESS_HEAVY_MODULES",
            "execution_allowed": True,
            "governance_state": "LOAD_REBALANCE",
            "reasons": reasons,
        }

    if meta_action in {"EARLY_REBALANCE", "REBALANCE_EARLY"}:
        reasons.append("Meta governance recommends early rebalance.")
        return {
            "status": "EARLY_REBALANCE",
            "runtime_action": "RUN_LIGHTWEIGHT_EARLY_REBALANCE",
            "execution_allowed": True,
            "governance_state": "EARLY_REBALANCE",
            "reasons": reasons,
        }

    if budget_action in {"EARLY_REBALANCE", "REBALANCE_EARLY"}:
        reasons.append("Budget governance recommends early rebalance.")
        return {
            "status": "EARLY_REBALANCE",
            "runtime_action": "RUN_LIGHTWEIGHT_EARLY_REBALANCE",
            "execution_allowed": True,
            "governance_state": "EARLY_REBALANCE",
            "reasons": reasons,
        }

    if meta_action in {"CONTINUE", "ALLOW", "EXECUTE"} or budget_action in {"CONTINUE", "ALLOW", "EXECUTE"}:
        reasons.append("Meta or budget governance permits continuation.")
        return {
            "status": "CONTINUE",
            "runtime_action": "ALLOW_GOVERNED_CONTINUATION",
            "execution_allowed": True,
            "governance_state": "CONTINUE",
            "reasons": reasons,
        }

    reasons.append("No live meta/budget restriction detected.")
    return {
        "status": "CONTINUE",
        "runtime_action": "ALLOW_GOVERNED_CONTINUATION",
        "execution_allowed": True,
        "governance_state": "CONTINUE",
        "reasons": reasons,
    }


def run_bridge():
    meta = read_json(META_FILE)
    budget = read_json(BUDGET_FILE)

    meta_action = read_meta_action(meta)
    budget_action = read_budget_action(budget)

    signal = classify_meta_runtime(meta_action, budget_action)

    record = {
        "timestamp": now(),
        "module": "meta_runtime_bridge_243.py",
        "source_presence": {
            "meta_governor": meta is not None,
            "budget_reallocation": budget is not None,
        },
        "meta_action": meta_action,
        "budget_action": budget_action,
        **signal,
        "state_family": [
            "CONTINUE",
            "EARLY_REBALANCE",
            "LOAD_REBALANCE",
            "TARGETED_REPAIR",
            "META_REPAIR",
            "HALT_NONESSENTIAL",
        ],
        "authority": "Governance Authority",
        "function": "Governance allocation becomes execution-constraining.",
        "compression": "Identity preserves. Reality corrects. Governance allocates. Restoration protects. Development emerges. Execution follows lawful authority.",
        "governance_law": "Governance may constrain execution. Governance may not redefine identity.",
        "allocation_law": "Stewardship determines allocation.",
        "runner_law": "Runner executes only what survives lawful constraint.",
        "identity_rule": "I* remains invariant.",
        "jurisdiction": "meta runtime bridge",
    }

    write_json(LATEST_FILE, record)
    write_jsonl(META_BRIDGE_FILE, record)

    return record


def print_report(record):
    print("\n==============================")
    print("META RUNTIME BRIDGE 243")
    print("==============================")
    print("status             :", record["status"])
    print("runtime action     :", record["runtime_action"])
    print("execution allowed  :", record["execution_allowed"])
    print("governance state   :", record["governance_state"])
    print("meta action        :", record["meta_action"])
    print("budget action      :", record["budget_action"])

    print("\n--- SOURCE PRESENCE ---")
    for key, value in record["source_presence"].items():
        print(key + ":", value)

    print("\n--- REASONS ---")
    for reason in record["reasons"]:
        print("-", reason)

    print("\n--- STATE FAMILY ---")
    for item in record["state_family"]:
        print("-", item)

    print("\nLAW:")
    print(record["governance_law"])
    print(record["allocation_law"])
    print(record["runner_law"])
    print(record["identity_rule"])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--auto", action="store_true")
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args()

    record = run_bridge()

    if args.quiet:
        print(record["status"])
    else:
        print_report(record)


if __name__ == "__main__":
    main()
