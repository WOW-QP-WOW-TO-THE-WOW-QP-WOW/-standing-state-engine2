# state_transition_243.py
# Standing State 243 — State Transition Organ
# Dual-mode:
# - manual mode: menu
# - autonomous mode: runner-safe
#
# Purpose:
# Select lawful execution state from hardware, scheduler, and memory signals.
#
# Law:
# State changes execution.
# State does not redefine identity.
# Survivability precedes optimization.
# The first principle is arriving alive.

import json
import time
import argparse
from pathlib import Path


STATE_DIR = Path("sbp_state")
STATE_FILE = STATE_DIR / "state_transition_report.jsonl"
LATEST_FILE = STATE_DIR / "state_transition_latest.json"

HARDWARE_FILE = Path("sbp_hardware/hardware_guard_latest.json")
SCHEDULER_FILE = Path("sbp_scheduler/execution_scheduler_latest.json")
MEMORY_FILE = Path("sbp_memory/thesis_memory_latest.json")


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


def determine_state():
    hardware = read_json(HARDWARE_FILE)
    scheduler = read_json(SCHEDULER_FILE)
    memory = read_json(MEMORY_FILE)

    hardware_status = "UNKNOWN"
    scheduler_mode = "UNKNOWN"
    memory_status = "UNKNOWN"

    if hardware:
        hardware_status = hardware.get("status", "UNKNOWN")

    if scheduler:
        scheduler_mode = scheduler.get("execution_mode", "UNKNOWN")

    if memory:
        memory_status = memory.get("status", "UNKNOWN")

    selected_state = "BASELINE_STATE"
    action = "MAINTAIN"
    admissible = True
    reason = "Baseline coordination remains sufficient."

    if hardware_status in ["HALT_COMPUTE", "REST_PHONE"]:
        selected_state = "PRESERVE_ONLY_STATE"
        action = "SAVE_STATE_AND_STOP"
        admissible = False
        reason = "Hardware substrate requires preservation before further execution."

    elif scheduler_mode == "PRESERVE_ONLY_MODE":
        selected_state = "PRESERVE_ONLY_STATE"
        action = "PRESERVE_CONTINUITY"
        admissible = False
        reason = "Scheduler selected preservation mode."

    elif hardware_status in ["THROTTLE", "LIMITED_EXECUTION"]:
        selected_state = "LIGHTWEIGHT_STATE"
        action = "LIMIT_TO_CONTINUITY_MODULES"
        admissible = True
        reason = "Hardware pressure present. Continue only with lightweight continuity modules."

    elif scheduler_mode == "LIGHTWEIGHT_MODE":
        selected_state = "LIGHTWEIGHT_STATE"
        action = "LIMIT_TO_CONTINUITY_MODULES"
        admissible = True
        reason = "Scheduler selected lightweight mode."

    elif memory_status == "MEMORY_MINIMAL":
        selected_state = "ORIENT_FIRST_STATE"
        action = "PRESERVE_CORE_AXIOMS"
        admissible = True
        reason = "Memory continuity is minimal. Orient before expansion."

    elif scheduler_mode == "EXPANSION_MODE" and hardware_status == "FULL_EXECUTION":
        selected_state = "EXPANSION_STATE"
        action = "ALLOW_HEAVY_COMPUTE"
        admissible = True
        reason = "Substrate and scheduler permit expansion."

    elif scheduler_mode == "NORMAL_MODE" or hardware_status == "FULL_EXECUTION":
        selected_state = "NORMAL_STATE"
        action = "ALLOW_NORMAL_EXECUTION"
        admissible = True
        reason = "System can continue normal execution."

    record = {
        "timestamp": now(),
        "selected_state": selected_state,
        "admissible": admissible,
        "action": action,
        "reason": reason,
        "hardware_status": hardware_status,
        "scheduler_mode": scheduler_mode,
        "memory_status": memory_status,
        "state_law": "State changes execution. State does not redefine identity.",
        "arrival_rule": "The first principle is arriving alive.",
        "identity_rule": "I* remains invariant.",
        "jurisdiction": "state transition",
        "organ_mode": "AUTO_OR_MANUAL",
    }

    write_jsonl(STATE_FILE, record)
    write_json(LATEST_FILE, record)

    return record


def print_report(record):
    print("\n==============================")
    print("STATE TRANSITION 243")
    print("==============================")
    print("selected state:", record["selected_state"])
    print("admissible:", record["admissible"])
    print("action:", record["action"])
    print("reason:", record["reason"])

    print("\n--- INPUT SIGNALS ---")
    print("hardware status:", record["hardware_status"])
    print("scheduler mode:", record["scheduler_mode"])
    print("memory status:", record["memory_status"])

    print("\nSTATE LAW:")
    print("State changes execution.")
    print("State does not redefine identity.")
    print("Survivability precedes optimization.")
    print("The first principle is arriving alive.")
    print("I* remains invariant.")


def summarize():
    if not STATE_FILE.exists():
        print("\nNo state transition records found.")
        return

    records = []
    with STATE_FILE.open("r", encoding="utf-8") as f:
        for line in f:
            try:
                records.append(json.loads(line))
            except Exception:
                continue

    print("\n==============================")
    print("STATE TRANSITION SUMMARY")
    print("==============================")
    print("records:", len(records))

    counts = {}
    for record in records:
        state = record.get("selected_state", "UNKNOWN")
        counts[state] = counts.get(state, 0) + 1

    for state in [
        "BASELINE_STATE",
        "NORMAL_STATE",
        "EXPANSION_STATE",
        "LIGHTWEIGHT_STATE",
        "PRESERVE_ONLY_STATE",
        "ORIENT_FIRST_STATE",
    ]:
        print(state + ":", counts.get(state, 0))

    print("\n--- RECENT ---")
    for record in records[-5:]:
        print("\nstate:", record.get("selected_state"))
        print("action:", record.get("action"))
        print("admissible:", record.get("admissible"))
        print("reason:", record.get("reason"))


def manual_menu():
    while True:
        print("\n==============================")
        print("STANDING STATE TRANSITION")
        print("==============================")
        print("1. Run state transition")
        print("2. Summary")
        print("3. Exit")

        choice = input("Select > ").strip()

        if choice == "1":
            record = determine_state()
            print_report(record)
        elif choice == "2":
            summarize()
        elif choice == "3":
            print("State transition closed.")
            break
        else:
            print("Invalid selection.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--auto", action="store_true")
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args()

    if args.auto:
        record = determine_state()
        if args.quiet:
            print(record["selected_state"])
        else:
            print_report(record)
        return

    manual_menu()


if __name__ == "__main__":
    main()
