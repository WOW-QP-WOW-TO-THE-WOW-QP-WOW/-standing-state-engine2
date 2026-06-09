# execution_scheduler_243.py
# Standing State 243 — Execution Scheduler
#
# Purpose:
# Decide WHEN heavy compute is allowed.
# Shift workload by hardware state.
#
# Law:
# Survivability precedes optimization.
# The first principle is arriving alive.
#
# Specialization:
# This module does NOT run the lattice.
# This module does NOT repair thesis logic.
# This module does NOT allocate organ budget.
# This module only schedules admissible execution intensity.
#
# I* remains invariant.
# Hardware state may schedule execution.
# Hardware state may not redefine identity.

import json
import time
from pathlib import Path


HARDWARE_FILE = Path("sbp_hardware/hardware_guard_report.jsonl")
SCHEDULER_DIR = Path("sbp_scheduler")
SCHEDULER_FILE = SCHEDULER_DIR / "execution_scheduler_report.jsonl"


HEAVY_MODULES = [
    "thesis_trajectory_simulator_243.py",
    "thesis_phase_lock_243.py",
    "thesis_drift_predictor_243.py",
    "organism_forecast_243.py",
    "run_full_governance_stack",
]

LIGHT_MODULES = [
    "oracle_codex_engine_243.py",
    "jurisdictional_closure_243.py",
    "thesis_memory_243.py",
    "thesis_auditor_243.py",
    "hardware_guard_243.py",
]

CONTINUITY_MODULES = [
    "hardware_guard_243.py",
    "thesis_memory_243.py",
    "state_transition_243.py",
]


def now():
    return time.time()


def write_jsonl(path, record):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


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


def safe_float(value, default=-1.0):
    try:
        return float(value)
    except Exception:
        return default


def schedule_from_hardware(hw):
    if not hw:
        return {
            "hardware_status": "UNKNOWN",
            "execution_mode": "LIGHTWEIGHT_MODE",
            "heavy_compute_allowed": False,
            "scheduler_action": "RUN_HARDWARE_GUARD_FIRST",
            "allowed_modules": CONTINUITY_MODULES,
            "blocked_modules": HEAVY_MODULES,
            "reason": "No hardware record found. Run hardware guard before scheduling.",
        }

    status = hw.get("status", "UNKNOWN")
    action = hw.get("action", "UNKNOWN")
    battery = safe_float(hw.get("battery_level", -1))
    thermal = safe_float(hw.get("thermal_celsius", -1))
    memory = safe_float(hw.get("memory_available_mb", -1))
    risk = safe_float(hw.get("hardware_risk", -1))

    charging = hw.get("charging", False)

    # Expansion condition:
    # cool / charged / memory available / low risk.
    expansion_ready = (
        status == "FULL_EXECUTION"
        and battery >= 60
        and thermal >= 0
        and thermal <= 37
        and memory >= 1500
        and risk <= 0.20
    )

    if expansion_ready:
        return {
            "hardware_status": status,
            "execution_mode": "EXPANSION_MODE",
            "heavy_compute_allowed": True,
            "scheduler_action": "ALLOW_HEAVY_COMPUTE",
            "allowed_modules": LIGHT_MODULES + HEAVY_MODULES,
            "blocked_modules": [],
            "reason": "Phone is cool, charged, and memory-stable. Expansion execution is admissible.",
        }

    if status == "FULL_EXECUTION":
        return {
            "hardware_status": status,
            "execution_mode": "NORMAL_MODE",
            "heavy_compute_allowed": False,
            "scheduler_action": "ALLOW_NORMAL_COMPUTE",
            "allowed_modules": LIGHT_MODULES,
            "blocked_modules": HEAVY_MODULES,
            "reason": (
            "Hardware guard permits execution. "
            "Normal execution is admissible, but expansion conditions "
            "for heavy compute have not been satisfied."
        ),
        }

    if status == "LIMITED_EXECUTION":
        return {
            "hardware_status": status,
            "execution_mode": "LIMITED_MODE",
            "heavy_compute_allowed": False,
            "scheduler_action": "REDUCE_SIMULATION_LOAD",
            "allowed_modules": LIGHT_MODULES,
            "blocked_modules": HEAVY_MODULES,
            "reason": "Battery or hardware state limits heavy execution. Use light governance only.",
        }

    if status == "THROTTLE":
        return {
            "hardware_status": status,
            "execution_mode": "LIGHTWEIGHT_MODE",
            "heavy_compute_allowed": False,
            "scheduler_action": "LIMIT_TO_LIGHT_MODULES",
            "allowed_modules": LIGHT_MODULES,
            "blocked_modules": HEAVY_MODULES,
            "reason": "Hardware pressure or low battery detected. Preserve continuity with light modules.",
        }

    if status == "REST_PHONE":
        return {
            "hardware_status": status,
            "execution_mode": "COOLDOWN_MODE",
            "heavy_compute_allowed": False,
            "scheduler_action": "SAVE_STATE_AND_REST_PHONE",
            "allowed_modules": CONTINUITY_MODULES,
            "blocked_modules": HEAVY_MODULES,
            "reason": "Hardware risk is high. Cooldown required before further execution.",
        }

    if status == "HALT_COMPUTE":
        return {
            "hardware_status": status,
            "execution_mode": "PRESERVE_ONLY_MODE",
            "heavy_compute_allowed": False,
            "scheduler_action": "SAVE_STATE_AND_STOP",
            "allowed_modules": CONTINUITY_MODULES,
            "blocked_modules": HEAVY_MODULES,
            "reason": "Hardware substrate cannot safely support heavy compute. Preserve state and stop.",
        }

    return {
        "hardware_status": status,
        "execution_mode": "LIGHTWEIGHT_MODE",
        "heavy_compute_allowed": False,
        "scheduler_action": "UNKNOWN_STATUS_LIGHT_ONLY",
        "allowed_modules": LIGHT_MODULES,
        "blocked_modules": HEAVY_MODULES,
        "reason": "Unknown hardware status. Defaulting to survivability-first lightweight mode.",
    }


def run_scheduler():
    hw = read_latest_jsonl(HARDWARE_FILE)
    decision = schedule_from_hardware(hw)

    record = {
        "timestamp": now(),
        "source_hardware_file": str(HARDWARE_FILE),
        "hardware_record_found": hw is not None,
        **decision,
        "scheduler_law": "Survivability precedes optimization.",
        "arrival_rule": "The first principle is arriving alive.",
        "identity_rule": "I* remains invariant. Schedule changes execution, not identity.",
    }

    write_jsonl(SCHEDULER_FILE, record)
    print_report(record)


def print_report(record):
    print("\n==============================")
    print("EXECUTION SCHEDULER 243")
    print("==============================")
    print("hardware record found:", record["hardware_record_found"])
    print("hardware status:", record["hardware_status"])
    print("execution mode:", record["execution_mode"])
    print("heavy compute allowed:", record["heavy_compute_allowed"])
    print("scheduler action:", record["scheduler_action"])
    print("reason:", record["reason"])

    print("\n--- ALLOWED MODULES ---")
    for module in record["allowed_modules"]:
        print("-", module)

    print("\n--- BLOCKED MODULES ---")
    if not record["blocked_modules"]:
        print("- NONE")
    else:
        for module in record["blocked_modules"]:
            print("-", module)

    print("\nSCHEDULER LAW:")
    print("Survivability precedes optimization.")
    print("The first principle is arriving alive.")
    print("Scheduler changes workload timing.")
    print("Scheduler does not redefine identity.")
    print("I* remains invariant.")


def summarize():
    if not SCHEDULER_FILE.exists():
        print("\nNo scheduler records found.")
        return

    records = []

    with SCHEDULER_FILE.open("r", encoding="utf-8") as f:
        for line in f:
            try:
                records.append(json.loads(line))
            except Exception:
                continue

    counts = {}

    for r in records:
        mode = r.get("execution_mode", "UNKNOWN")
        counts[mode] = counts.get(mode, 0) + 1

    print("\n==============================")
    print("EXECUTION SCHEDULER SUMMARY")
    print("==============================")
    print("records:", len(records))

    for mode in [
        "EXPANSION_MODE",
        "NORMAL_MODE",
        "LIMITED_MODE",
        "LIGHTWEIGHT_MODE",
        "COOLDOWN_MODE",
        "PRESERVE_ONLY_MODE",
    ]:
        print(mode + ":", counts.get(mode, 0))

    print("\n--- RECENT ---")
    for r in records[-5:]:
        print("\nmode:", r.get("execution_mode"))
        print("hardware status:", r.get("hardware_status"))
        print("heavy allowed:", r.get("heavy_compute_allowed"))
        print("action:", r.get("scheduler_action"))
        print("reason:", r.get("reason"))


def demo_manual():
    print("\n==============================")
    print("EXECUTION SCHEDULER DEMO")
    print("==============================")
    print("1. Expansion ready")
    print("2. Normal full execution")
    print("3. Low battery throttle")
    print("4. Hot phone cooldown / halt")
    print("5. Critical memory halt")
    print("6. Unknown hardware")

    choice = input("Select > ").strip()

    scenarios = {
        "1": {
            "status": "FULL_EXECUTION",
            "battery_level": 85,
            "thermal_celsius": 32,
            "memory_available_mb": 3000,
            "hardware_risk": 0.05,
        },
        "2": {
            "status": "FULL_EXECUTION",
            "battery_level": 80,
            "thermal_celsius": 41,
            "memory_available_mb": 3400,
            "hardware_risk": 0.26,
        },
        "3": {
            "status": "THROTTLE",
            "battery_level": 8,
            "thermal_celsius": 34,
            "memory_available_mb": 1500,
            "hardware_risk": 0.25,
        },
        "4": {
            "status": "HALT_COMPUTE",
            "battery_level": 55,
            "thermal_celsius": 46,
            "memory_available_mb": 1200,
            "hardware_risk": 0.42,
        },
        "5": {
            "status": "HALT_COMPUTE",
            "battery_level": 70,
            "thermal_celsius": 35,
            "memory_available_mb": 180,
            "hardware_risk": 0.25,
        },
        "6": None,
    }

    hw = scenarios.get(choice)

    decision = schedule_from_hardware(hw)

    record = {
        "timestamp": now(),
        "source_hardware_file": "demo",
        "hardware_record_found": hw is not None,
        **decision,
        "scheduler_law": "Survivability precedes optimization.",
        "arrival_rule": "The first principle is arriving alive.",
        "identity_rule": "I* remains invariant. Schedule changes execution, not identity.",
    }

    write_jsonl(SCHEDULER_FILE, record)
    print_report(record)


def main():
    while True:
        print("\n==============================")
        print("STANDING STATE EXECUTION SCHEDULER")
        print("==============================")
        print("1. Run scheduler from latest hardware guard")
        print("2. Summary")
        print("3. Demo scenarios")
        print("4. Exit")

        choice = input("Select > ").strip()

        if choice == "1":
            run_scheduler()
        elif choice == "2":
            summarize()
        elif choice == "3":
            demo_manual()
        elif choice == "4":
            print("Execution scheduler closed.")
            break
        else:
            print("Invalid selection.")


if __name__ == "__main__":
    main()
