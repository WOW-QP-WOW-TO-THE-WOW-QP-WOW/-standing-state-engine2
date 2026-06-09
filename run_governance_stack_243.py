# run_governance_stack_243.py
# Standing State 243 — Governance Stack Runner
#
# Purpose:
# Execute only modules permitted by scheduler and actuator binding.
#
# Law:
# Survivability precedes optimization.
# The first principle is arriving alive.
#
# Specialization:
# This module does NOT decide hardware safety.
# This module does NOT create scheduler policy.
# This module does NOT redefine identity.
# This module only executes the final admissible module plan.
#
# Governance order:
# Scheduler permits.
# Actuator Binding restricts.
# Runner enforces.
#
# I* remains invariant.

import json
import time
import subprocess
from pathlib import Path


SCHEDULER_FILE = Path("sbp_scheduler/execution_scheduler_report.jsonl")
BINDING_FILE = Path("sbp_binding/engine2_actuator_binding_latest.json")

RUNNER_DIR = Path("sbp_runner")
RUNNER_FILE = RUNNER_DIR / "governance_stack_run_report.jsonl"
RUNNER_LATEST_FILE = RUNNER_DIR / "governance_stack_run_latest.json"


MODULE_COMMANDS = {
    "hardware_guard_243.py": ["python", "hardware_guard_243.py", "--auto", "--quiet"],
    "execution_scheduler_243.py": ["python", "execution_scheduler_243.py", "--auto"],
    "engine2_actuator_binding_243.py": ["python", "engine2_actuator_binding_243.py", "--auto"],

    "oracle_codex_engine_243.py": ["python", "oracle_codex_engine_243.py"],
    "jurisdictional_closure_243.py": ["python", "jurisdictional_closure_243.py"],
    "thesis_memory_243.py": ["python", "thesis_memory_243.py", "--auto"],
    "thesis_auditor_243.py": ["python", "thesis_auditor_243.py"],
    "state_transition_243.py": ["python", "state_transition_243.py", "--auto"],
    "organ_handshake_243.py": ["python", "organ_handshake_243.py"],

    "thesis_trajectory_simulator_243.py": ["python", "thesis_trajectory_simulator_243.py"],
    "thesis_phase_lock_243.py": ["python", "thesis_phase_lock_243.py"],
    "thesis_drift_predictor_243.py": ["python", "thesis_drift_predictor_243.py"],
    "organism_forecast_243.py": ["python", "organism_forecast_243.py"],

    "k_auto_governance.py": ["python", "k_auto_governance.py"],
    "engine2_phase_locked_maintenance.py": ["python", "engine2_phase_locked_maintenance.py"],
}


HEAVY_MODULES = {
    "thesis_trajectory_simulator_243.py",
    "thesis_phase_lock_243.py",
    "thesis_drift_predictor_243.py",
    "organism_forecast_243.py",
    "run_full_governance_stack",
}


SAFE_FALLBACK_MODULES = [
    "hardware_guard_243.py",
    "execution_scheduler_243.py",
    "engine2_actuator_binding_243.py",
    "thesis_memory_243.py",
    "state_transition_243.py",
    "organ_handshake_243.py",
]


def now():
    return time.time()


def write_json(path, record):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(record, f, indent=2, ensure_ascii=False)


def write_jsonl(path, record):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


def read_json(path):
    try:
        if path.exists():
            with path.open("r", encoding="utf-8") as f:
                return json.load(f)
    except Exception:
        pass
    return None


def read_latest_jsonl(path):
    if not path.exists():
        return None

    latest = None

    with path.open("r", encoding="utf-8") as f:
        for line in f:
            try:
                latest = json.loads(line)
            except Exception:
                continue

    return latest


def unique_ordered(items):
    seen = set()
    output = []

    for item in items:
        if item not in seen:
            seen.add(item)
            output.append(item)

    return output


def file_exists(module_name):
    if module_name == "run_full_governance_stack":
        return True

    return Path(module_name).exists()


def run_module(module_name, timeout_seconds=45):
    if module_name == "run_full_governance_stack":
        return {
            "module": module_name,
            "status": "SKIPPED",
            "reason": "Meta-stack command skipped to prevent recursion.",
            "returncode": None,
        }

    if module_name not in MODULE_COMMANDS:
        return {
            "module": module_name,
            "status": "SKIPPED",
            "reason": "No command registered for this module.",
            "returncode": None,
        }

    if not file_exists(module_name):
        return {
            "module": module_name,
            "status": "MISSING",
            "reason": "Module file not found in current folder.",
            "returncode": None,
        }

    try:
        if module_name == "hardware_guard_243.py":
            result = subprocess.run(
                MODULE_COMMANDS[module_name],
                timeout=timeout_seconds,
            )
        else:
            result = subprocess.run(
                MODULE_COMMANDS[module_name],
                capture_output=True,
                text=True,
                timeout=timeout_seconds,
            )

        if result.returncode == 0:
            status = "EXECUTED"
            reason = "Module completed successfully."
        else:
            status = "ERROR"
            reason = "Module returned nonzero exit code."

        return {
            "module": module_name,
            "status": status,
            "reason": reason,
            "returncode": result.returncode,
            "stdout_tail": getattr(result, "stdout", "")[-1000:] if getattr(result, "stdout", None) else "",
            "stderr_tail": getattr(result, "stderr", "")[-1000:] if getattr(result, "stderr", None) else "",
        }

    except subprocess.TimeoutExpired:
        return {
            "module": module_name,
            "status": "TIMEOUT",
            "reason": "Module exceeded runner timeout.",
            "returncode": None,
        }

    except KeyboardInterrupt:
        raise

    except Exception as e:
        return {
            "module": module_name,
            "status": "ERROR",
            "reason": str(e),
            "returncode": None,
        }


def execution_plan_from_scheduler(scheduler_record):
    if not scheduler_record:
        return {
            "scheduler_found": False,
            "execution_mode": "NO_SCHEDULER",
            "heavy_compute_allowed": False,
            "allowed_modules": [
                "hardware_guard_243.py",
                "execution_scheduler_243.py",
                "engine2_actuator_binding_243.py",
            ],
            "blocked_modules": list(HEAVY_MODULES),
            "runner_action": "RUN_GUARD_SCHEDULER_AND_BINDING_FIRST",
            "reason": "No scheduler record found. Establish hardware, scheduler, and binding state first.",
        }

    allowed = scheduler_record.get("allowed_modules", [])
    blocked = scheduler_record.get("blocked_modules", [])

    mode = scheduler_record.get("execution_mode", "UNKNOWN")
    heavy = bool(scheduler_record.get("heavy_compute_allowed", False))

    return {
        "scheduler_found": True,
        "execution_mode": mode,
        "heavy_compute_allowed": heavy,
        "allowed_modules": allowed,
        "blocked_modules": blocked,
        "runner_action": "EXECUTE_ADMISSIBLE_MODULES",
        "reason": "Scheduler record found. Runner will execute only scheduler-allowed modules.",
    }


def apply_actuator_binding(plan):
    binding = read_json(BINDING_FILE)

    if not binding:
        plan["binding_found"] = False
        plan["binding_status"] = "NO_BINDING"
        plan["binding_action"] = "FOLLOW_SCHEDULER"
        plan["plan_source"] = "SCHEDULER_ONLY"
        plan["reason"] = plan.get("reason", "") + " No actuator binding found."
        return plan

    binding_allowed = binding.get("allowed_modules", [])
    binding_blocked = binding.get("blocked_modules", [])

    scheduler_allowed = plan.get("allowed_modules", [])
    scheduler_blocked = plan.get("blocked_modules", [])

    if scheduler_allowed and binding_allowed:
        final_allowed = [
            module for module in scheduler_allowed
            if module in binding_allowed
        ]

        removed_by_binding = [
            module for module in scheduler_allowed
            if module not in binding_allowed
        ]

        final_blocked = unique_ordered(
            list(scheduler_blocked)
            + list(binding_blocked)
            + removed_by_binding
        )

        plan_source = "SCHEDULER_AND_ACTUATOR_BINDING"

    elif binding_allowed:
        final_allowed = binding_allowed
        final_blocked = binding_blocked
        plan_source = "ACTUATOR_BINDING_ONLY"

    else:
        final_allowed = SAFE_FALLBACK_MODULES
        final_blocked = list(HEAVY_MODULES)
        plan_source = "SAFE_FALLBACK_CONTINUITY"

    plan["binding_found"] = True
    plan["binding_status"] = binding.get("binding_status", "UNKNOWN")
    plan["binding_action"] = binding.get("binding_action", "UNKNOWN")
    plan["plan_source"] = plan_source
    plan["allowed_modules"] = unique_ordered(final_allowed)
    plan["blocked_modules"] = unique_ordered(final_blocked)
    plan["runner_action"] = "EXECUTE_FINAL_BOUND_MODULES"
    plan["reason"] = (
        plan.get("reason", "")
        + " Actuator Binding applied as final governance constraint."
    )

    return plan


def build_final_plan():
    scheduler = read_latest_jsonl(SCHEDULER_FILE)
    scheduler_plan = execution_plan_from_scheduler(scheduler)
    final_plan = apply_actuator_binding(scheduler_plan)
    return final_plan


def run_stack():
    plan = build_final_plan()

    print("\n==============================")
    print("GOVERNANCE STACK RUNNER 243")
    print("==============================")
    print("scheduler found:", plan.get("scheduler_found", False))
    print("execution mode:", plan.get("execution_mode", "UNKNOWN"))
    print("heavy compute allowed:", plan.get("heavy_compute_allowed", False))
    print("runner action:", plan.get("runner_action", "UNKNOWN"))
    print("plan source:", plan.get("plan_source", "UNKNOWN"))
    print("binding found:", plan.get("binding_found", False))
    print("binding status:", plan.get("binding_status", "UNKNOWN"))
    print("binding action:", plan.get("binding_action", "UNKNOWN"))
    print("reason:", plan.get("reason", ""))

    print("\n--- BLOCKED MODULES ---")
    if not plan["blocked_modules"]:
        print("- NONE")
    else:
        for module in plan["blocked_modules"]:
            print("-", module)

    print("\n--- EXECUTING FINAL ALLOWED MODULES ---")

    results = []

    for module in plan["allowed_modules"]:
        if module == "execution_scheduler_243.py" and plan.get("scheduler_found"):
            results.append({
                "module": module,
                "status": "SKIPPED",
                "reason": "Scheduler already supplied current execution plan.",
                "returncode": None,
            })
            print("-", module, "=> SKIPPED")
            continue

        if module == "engine2_actuator_binding_243.py" and plan.get("binding_found"):
            results.append({
                "module": module,
                "status": "SKIPPED",
                "reason": "Actuator Binding already supplied current execution plan.",
                "returncode": None,
            })
            print("-", module, "=> SKIPPED")
            continue

        result = run_module(module)
        results.append(result)
        print("-", module, "=>", result["status"])

    record = {
        "timestamp": now(),
        **plan,
        "results": results,
        "runner_law": "Runner enforces the final allowed module set.",
        "binding_law": "Actuator Binding may further restrict execution.",
        "scheduler_law": "Scheduler remains hardware authority.",
        "arrival_rule": "The first principle is arriving alive.",
        "identity_rule": "I* remains invariant. Runner changes execution, not identity.",
    }

    write_jsonl(RUNNER_FILE, record)
    write_json(RUNNER_LATEST_FILE, record)

    print_summary(record)


def print_summary(record):
    counts = {}

    for r in record["results"]:
        status = r.get("status", "UNKNOWN")
        counts[status] = counts.get(status, 0) + 1

    print("\n--- RUN SUMMARY ---")
    print("executed:", counts.get("EXECUTED", 0))
    print("skipped:", counts.get("SKIPPED", 0))
    print("missing:", counts.get("MISSING", 0))
    print("errors:", counts.get("ERROR", 0))
    print("timeouts:", counts.get("TIMEOUT", 0))

    print("\nRUNNER LAW:")
    print("Scheduler permits.")
    print("Actuator Binding restricts.")
    print("Runner enforces.")
    print("Execution changes workload.")
    print("Execution does not redefine identity.")
    print("I* remains invariant.")


def summarize():
    if not RUNNER_FILE.exists():
        print("\nNo runner records found.")
        return

    records = []

    with RUNNER_FILE.open("r", encoding="utf-8") as f:
        for line in f:
            try:
                records.append(json.loads(line))
            except Exception:
                continue

    print("\n==============================")
    print("GOVERNANCE STACK RUNNER SUMMARY")
    print("==============================")
    print("records:", len(records))

    for r in records[-5:]:
        print("\nmode:", r.get("execution_mode"))
        print("heavy allowed:", r.get("heavy_compute_allowed"))
        print("action:", r.get("runner_action"))
        print("plan source:", r.get("plan_source"))
        print("binding status:", r.get("binding_status"))
        print("binding action:", r.get("binding_action"))
        print("reason:", r.get("reason"))

        counts = {}

        for item in r.get("results", []):
            status = item.get("status", "UNKNOWN")
            counts[status] = counts.get(status, 0) + 1

        print("executed:", counts.get("EXECUTED", 0))
        print("skipped:", counts.get("SKIPPED", 0))
        print("missing:", counts.get("MISSING", 0))
        print("errors:", counts.get("ERROR", 0))
        print("timeouts:", counts.get("TIMEOUT", 0))


def show_latest_plan():
    plan = build_final_plan()

    print("\n==============================")
    print("LATEST FINAL EXECUTION PLAN")
    print("==============================")
    print("scheduler found:", plan.get("scheduler_found", False))
    print("execution mode:", plan.get("execution_mode", "UNKNOWN"))
    print("heavy compute allowed:", plan.get("heavy_compute_allowed", False))
    print("runner action:", plan.get("runner_action", "UNKNOWN"))
    print("plan source:", plan.get("plan_source", "UNKNOWN"))
    print("binding found:", plan.get("binding_found", False))
    print("binding status:", plan.get("binding_status", "UNKNOWN"))
    print("binding action:", plan.get("binding_action", "UNKNOWN"))
    print("reason:", plan.get("reason", ""))

    print("\n--- FINAL ALLOWED ---")
    for module in plan["allowed_modules"]:
        print("-", module)

    print("\n--- FINAL BLOCKED ---")
    if not plan["blocked_modules"]:
        print("- NONE")
    else:
        for module in plan["blocked_modules"]:
            print("-", module)


def main():
    while True:
        print("\n==============================")
        print("STANDING STATE GOVERNANCE RUNNER")
        print("==============================")
        print("1. Show latest final execution plan")
        print("2. Run final admissible stack")
        print("3. Summary")
        print("4. Exit")

        choice = input("Select > ").strip()

        if choice == "1":
            show_latest_plan()

        elif choice == "2":
            run_stack()

        elif choice == "3":
            summarize()

        elif choice == "4":
            print("Governance runner closed.")
            break

        else:
            print("Invalid selection.")


if __name__ == "__main__":
    main()
