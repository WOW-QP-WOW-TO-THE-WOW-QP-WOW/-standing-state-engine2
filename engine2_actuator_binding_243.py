# engine2_actuator_binding_243.py
# Standing State 243 — Engine 2 Actuator Binding
#
# Purpose:
# Bind governance outputs into a runner-enforceable execution plan.
#
# Law:
# Governance may restrict execution.
# Governance may not redefine identity.
# Scheduler remains hardware authority.
# Runner remains execution authority.
# Actuator Binding only merges constraints.
# Input may authorize attention.
# Input may not bypass governance.
#
# I* remains invariant.

import json
import time
import argparse
from pathlib import Path


BINDING_DIR = Path("sbp_binding")
BINDING_FILE = BINDING_DIR / "engine2_actuator_binding_report.jsonl"
LATEST_FILE = BINDING_DIR / "engine2_actuator_binding_latest.json"

HARDWARE_FILE = Path("sbp_hardware/hardware_guard_latest.json")
SCHEDULER_FILE = Path("sbp_scheduler/execution_scheduler_latest.json")
STATE_FILE = Path("sbp_state/state_transition_latest.json")
HANDSHAKE_FILE = Path("sbp_handshake/organ_handshake_latest.json")
INPUT_FILE = Path("sbp_input/input_console_latest.json")
M073_RUNTIME_FILE = Path("sbp_runtime/m073_runtime_signal_latest.json")
META_RUNTIME_FILE = Path("sbp_runtime/meta_runtime_signal_latest.json")

META_FILE = Path("sbp_meta/meta_governor_latest.json")
BUDGET_FILE = Path("sbp_budget/budget_reallocation_latest.json")
LATTICE_FILE = Path("sbp_lattice/engine2_phase_locked_maintenance_latest.json")
CONNECTIVITY_FILE = Path("sbp_connectivity/connectivity_governor_latest.json")

CONTINUITY_MODULES = [
    "hardware_guard_243.py",
    "execution_scheduler_243.py",
    "thesis_memory_243.py",
    "state_transition_243.py",
    "organ_handshake_243.py",
]

RESTORE_MODULES = CONTINUITY_MODULES + [
    "jurisdictional_closure_243.py",
    "k_auto_governance.py",
    "engine2_phase_locked_maintenance.py",
]

HEAVY_MODULES = {
    "thesis_trajectory_simulator_243.py",
    "thesis_phase_lock_243.py",
    "thesis_drift_predictor_243.py",
    "organism_forecast_243.py",
    "run_full_governance_stack",
}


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


def unique_ordered(items):
    seen = set()
    out = []

    for item in items:
        if item not in seen:
            seen.add(item)
            out.append(item)

    return out


def restrict_to(base_allowed, permitted):
    permitted = set(permitted)
    return [m for m in base_allowed if m in permitted]


def merge_blocked(original_blocked, removed):
    blocked = list(original_blocked or [])

    for module in removed:
        if module not in blocked:
            blocked.append(module)

    return unique_ordered(blocked)


def determine_binding_status(inputs):
    scheduler = inputs.get("scheduler") or {}
    state = inputs.get("state") or {}
    connectivity = inputs.get("connectivity") or {}
    connectivity_status = connectivity.get("status", "UNKNOWN")
    handshake = inputs.get("handshake") or {}
    input_record = inputs.get("input") or {}
    meta = inputs.get("meta") or {}
    lattice = inputs.get("lattice") or {}
    m073_runtime = inputs.get("m073_runtime") or {}
    m073_status = m073_runtime.get("status", "UNKNOWN")
    meta_runtime = inputs.get("meta_runtime") or {}
    meta_runtime_status = meta_runtime.get("status", "UNKNOWN")

    reasons = []

    scheduler_mode = scheduler.get("execution_mode", "UNKNOWN")
    selected_state = state.get("selected_state", "UNKNOWN")
    handoff = handshake.get("handoff_signal", "UNKNOWN")
    input_status = input_record.get("status", "UNKNOWN")
    meta_action = meta.get("action", "UNKNOWN")
    meta_allowed = meta.get("execution_allowed", True)
    lattice_status = lattice.get("global_status", "UNKNOWN")

    if connectivity_status == "OFFLINE":
        reasons.append("Connectivity governor reports OFFLINE.")
        return "PRESERVE_ONLY", reasons

    if connectivity_status in {"ROUTE_UNSTABLE", "ROUTE_UNVERIFIED"}:
        reasons.append("Connectivity route is unstable or unverified.")
        return "RESTORE", reasons

    if connectivity_status in {"DNS_RESTORE", "PARTIAL_NETWORK_ROUTE"}:
        reasons.append("Connectivity requires lightweight execution while route restores.")
        return "LIGHTWEIGHT", reasons

    if m073_status == "HALT":
        reasons.append("M073 runtime signal requires HALT.")
        return "PRESERVE_ONLY", reasons

    if m073_status == "RESTORE":
        reasons.append("M073 runtime signal requires restoration before execution.")
        return "RESTORE", reasons

    if m073_status in {"PROJECTION_UPDATE", "MAP_UPDATE"}:
        reasons.append("M073 runtime signal requires correction before execution.")
        return "LIGHTWEIGHT", reasons

    if meta_runtime_status == "HALT_NONESSENTIAL":
        reasons.append("Meta runtime signal requires nonessential halt.")
        return "PRESERVE_ONLY", reasons

    if meta_runtime_status in {"META_REPAIR", "TARGETED_REPAIR"}:
        reasons.append("Meta runtime signal requires repair before execution.")
        return "RESTORE", reasons

    if meta_runtime_status in {"EARLY_REBALANCE", "LOAD_REBALANCE"}:
        reasons.append("Meta runtime signal requires rebalance before expansion.")
        return "LIGHTWEIGHT", reasons

    if input_status == "HALT":
        reasons.append("Input console halted routing.")
        return "PRESERVE_ONLY", reasons

    if input_status == "RESTORE":
        reasons.append("Input console requires restoration.")
        return "RESTORE", reasons

    if input_status in {"MAP_REQUIRED", "ORIENT_FIRST"}:
        reasons.append("Input console requires map/orientation before execution.")
        return "ORIENT_FIRST", reasons

    if scheduler_mode in {"PRESERVE_ONLY_MODE", "COOLDOWN_MODE"}:
        reasons.append("Scheduler requires preservation.")
        return "PRESERVE_ONLY", reasons

    if selected_state == "PRESERVE_ONLY_STATE":
        reasons.append("State transition selected preserve-only.")
        return "PRESERVE_ONLY", reasons

    if handoff in {"SAVE_STATE_AND_STOP", "PRESERVE_OR_HALT"}:
        reasons.append("Organ handshake requires preserve or halt.")
        return "PRESERVE_ONLY", reasons

    if meta_allowed is False or meta_action in {
        "RULE19_HALT",
        "RULE19_RESTORE",
        "RULE19_WITNESS",
        "META_REPAIR",
        "HALT_NONESSENTIAL",
    }:
        reasons.append("Meta governance restricts execution.")
        return "RESTORE", reasons

    if lattice_status == "HALT":
        reasons.append("Lattice global status is HALT.")
        return "PRESERVE_ONLY", reasons

    if lattice_status == "RESTORE":
        reasons.append("Lattice global status requires RESTORE.")
        return "RESTORE", reasons

    if selected_state == "LIGHTWEIGHT_STATE" or scheduler_mode == "LIGHTWEIGHT_MODE":
        reasons.append("Lightweight state active.")
        return "LIGHTWEIGHT", reasons

    if selected_state == "ORIENT_FIRST_STATE":
        reasons.append("Memory/state requires orientation first.")
        return "ORIENT_FIRST", reasons

    if scheduler_mode == "EXPANSION_MODE" and selected_state == "EXPANSION_STATE":
        reasons.append("Scheduler and state both permit expansion.")
        return "EXPANSION", reasons

    reasons.append("Normal execution remains admissible.")
    return "NORMAL", reasons


def bind_execution_plan():
    inputs = {
        "hardware": read_json(HARDWARE_FILE),
        "scheduler": read_json(SCHEDULER_FILE),
        "state": read_json(STATE_FILE),
        "handshake": read_json(HANDSHAKE_FILE),
        "input": read_json(INPUT_FILE),
        "meta": read_json(META_FILE),
        "budget": read_json(BUDGET_FILE),
        "lattice": read_json(LATTICE_FILE),
        "connectivity": read_json(CONNECTIVITY_FILE),
        "m073_runtime": read_json(M073_RUNTIME_FILE),
        "meta_runtime": read_json(META_RUNTIME_FILE),
    }

    scheduler = inputs["scheduler"] or {}

    base_allowed = scheduler.get("allowed_modules", [])
    base_blocked = scheduler.get("blocked_modules", [])

    if not base_allowed:
        base_allowed = CONTINUITY_MODULES
        base_blocked = list(HEAVY_MODULES)

    binding_status, reasons = determine_binding_status(inputs)

    allowed = list(base_allowed)
    blocked = list(base_blocked)
    binding_action = "FOLLOW_SCHEDULER"

    if binding_status == "PRESERVE_ONLY":
        new_allowed = restrict_to(allowed, CONTINUITY_MODULES)
        removed = [m for m in allowed if m not in new_allowed]
        allowed = new_allowed
        blocked = merge_blocked(blocked, removed)
        binding_action = "SAVE_STATE_AND_STOP_NONESSENTIAL"

    elif binding_status == "RESTORE":
        new_allowed = restrict_to(allowed, RESTORE_MODULES)
        removed = [m for m in allowed if m not in new_allowed]
        allowed = new_allowed
        blocked = merge_blocked(blocked, removed)
        binding_action = "RUN_RESTORE_AND_CONTINUITY_ONLY"

    elif binding_status in {"LIGHTWEIGHT", "ORIENT_FIRST"}:
        new_allowed = [m for m in allowed if m not in HEAVY_MODULES]
        removed = [m for m in allowed if m in HEAVY_MODULES]
        allowed = new_allowed
        blocked = merge_blocked(blocked, removed)
        binding_action = "RUN_LIGHTWEIGHT_CONTINUITY"

    elif binding_status == "EXPANSION":
        binding_action = "ALLOW_SCHEDULER_EXPANSION"

    else:
        new_allowed = [m for m in allowed if m not in HEAVY_MODULES]
        removed = [m for m in allowed if m in HEAVY_MODULES]
        allowed = new_allowed
        blocked = merge_blocked(blocked, removed)
        binding_action = "ALLOW_NORMAL_NON_HEAVY_EXECUTION"

    record = {
        "timestamp": now(),
        "binding_status": binding_status,
        "binding_action": binding_action,
        "allowed_modules": unique_ordered(allowed),
        "blocked_modules": unique_ordered(blocked),
        "reasons": reasons,
        "input_presence": {
            key: value is not None for key, value in inputs.items()
        },
        "connectivity_status": (inputs["connectivity"] or {}).get("status", "UNKNOWN"),
        "connectivity_action": (inputs["connectivity"] or {}).get("action", "UNKNOWN"),
        "connectivity_route": (inputs["connectivity"] or {}).get("route_class", "UNKNOWN"),
        "m073_runtime_status": (inputs["m073_runtime"] or {}).get("status", "UNKNOWN"),
        "m073_runtime_action": (inputs["m073_runtime"] or {}).get("runtime_action", "UNKNOWN"),
        "m073_development_state": (inputs["m073_runtime"] or {}).get("development_state", "UNKNOWN"),
        "meta_runtime_status": (inputs["meta_runtime"] or {}).get("status", "UNKNOWN"),
        "meta_runtime_action": (inputs["meta_runtime"] or {}).get("runtime_action", "UNKNOWN"),
        "meta_governance_state": (inputs["meta_runtime"] or {}).get("governance_state", "UNKNOWN"),
        "scheduler_mode": (inputs["scheduler"] or {}).get("execution_mode", "UNKNOWN"),
        "selected_state": (inputs["state"] or {}).get("selected_state", "UNKNOWN"),
        "handoff_signal": (inputs["handshake"] or {}).get("handoff_signal", "UNKNOWN"),
        "input_status": (inputs["input"] or {}).get("status", "UNKNOWN"),
        "input_action": (inputs["input"] or {}).get("action", "UNKNOWN"),
        "input_route_class": (inputs["input"] or {}).get("route_class", "UNKNOWN"),
        "input_attention_mode": (inputs["input"] or {}).get("attention_mode", "UNKNOWN"),
        "meta_action": (inputs["meta"] or {}).get("action", "UNKNOWN"),
        "lattice_status": (inputs["lattice"] or {}).get("global_status", "UNKNOWN"),
        "binding_law": "Governance constrains execution. Governance does not redefine identity.",
        "input_law": "Input may authorize attention. Input may not bypass governance.",
        "map_law": "The map may guide navigation. The map is not the territory.",
        "territory_law": "Reality verifies the route.",
        "scheduler_law": "Scheduler remains hardware authority.",
        "runner_law": "Runner enforces the final allowed module set.",
        "identity_rule": "I* remains invariant.",
        "jurisdiction": "actuator binding",
    }

    write_jsonl(BINDING_FILE, record)
    write_json(LATEST_FILE, record)

    return record


def print_report(record):
    print("\n==============================")
    print("ENGINE 2 ACTUATOR BINDING 243")
    print("==============================")
    print("binding status :", record["binding_status"])
    print("binding action :", record["binding_action"])
    print("scheduler mode :", record["scheduler_mode"])
    print("selected state :", record["selected_state"])
    print("handoff signal :", record["handoff_signal"])
    print("input status   :", record["input_status"])
    print("input action   :", record["input_action"])
    print("input route    :", record["input_route_class"])
    print("attention mode :", record["input_attention_mode"])
    print("meta action    :", record["meta_action"])
    print("lattice status :", record["lattice_status"])
    print("connectivity   :", record["connectivity_status"])
    print("connect action :", record["connectivity_action"])
    print("connect route  :", record["connectivity_route"])
    print("m073 status   :", record["m073_runtime_status"])
    print("m073 action   :", record["m073_runtime_action"])
    print("m073 develop  :", record["m073_development_state"])
    print("meta runtime :", record["meta_runtime_status"])
    print("meta rt act  :", record["meta_runtime_action"])
    print("meta gov     :", record["meta_governance_state"])

    print("\n--- REASONS ---")
    for reason in record["reasons"]:
        print("-", reason)

    print("\n--- ALLOWED MODULES ---")
    for module in record["allowed_modules"]:
        print("-", module)

    print("\n--- BLOCKED MODULES ---")
    if record["blocked_modules"]:
        for module in record["blocked_modules"]:
            print("-", module)
    else:
        print("- NONE")

    print("\nLAW:")
    print(record["binding_law"])
    print(record["input_law"])
    print(record["map_law"])
    print(record["territory_law"])
    print(record["scheduler_law"])
    print(record["runner_law"])
    print(record["identity_rule"])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--auto", action="store_true")
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args()

    record = bind_execution_plan()

    if args.quiet:
        print(record["binding_status"])
    else:
        print_report(record)


if __name__ == "__main__":
    main()
