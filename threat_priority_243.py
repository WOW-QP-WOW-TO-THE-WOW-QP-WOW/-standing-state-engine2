# threat_priority_243.py
# Standing State 243 — Threat Priority Cascade
#
# Purpose:
# Assign temporary subsystem priority based on threat class.
#
# Specialization Law:
# This module does NOT perform immune work.
# This module does NOT perform route work.
# This module does NOT perform digestion work.
# This module does NOT perform memory work.
#
# It only assigns priority weights and cascade signals.
#
# Rule:
# Subsystems remain specialized.
# Priority shifts conditionally.
# Signals cascade lawfully.
# I* remains invariant.

import json
import time
import uuid
from pathlib import Path


PRIORITY_DIR = Path("sbp_priority")
PRIORITY_FILE = PRIORITY_DIR / "threat_priority_report.jsonl"


THREAT_CLASSES = [
    "NORMAL",
    "EXTERNAL_THREAT",
    "INTERNAL_THREAT",
    "RECOVERY",
]


def now():
    return time.time()


def write_jsonl(path, record):
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


def choose(prompt, options):
    while True:
        print("\n" + prompt)

        for i, option in enumerate(options, start=1):
            print(f"{i}. {option}")

        choice = input("Select > ").strip()

        try:
            idx = int(choice) - 1
            if 0 <= idx < len(options):
                return options[idx]
        except Exception:
            pass

        print("Invalid input. Choose a listed number.")


def priority_profile(threat_class):
    if threat_class == "EXTERNAL_THREAT":
        return {
            "nervous_priority": 0.95,
            "route_priority": 0.90,
            "circulation_priority": 0.88,
            "execution_priority": 0.85,
            "respiratory_priority": 0.80,
            "immune_priority": 0.35,
            "repair_priority": 0.25,
            "digestion_priority": 0.20,
            "reproduction_priority": 0.10,
            "memory_priority": 0.30,
            "forecast_priority": 0.70,
            "cascade": [
                "external threat detected",
                "nervous system priority rises",
                "route selection priority rises",
                "circulation support rises",
                "execution support rises",
                "non-urgent systems temporarily down-regulate",
            ],
            "reason": "Immediate external survivability requires fast execution support.",
        }

    if threat_class == "INTERNAL_THREAT":
        return {
            "nervous_priority": 0.65,
            "route_priority": 0.25,
            "circulation_priority": 0.60,
            "execution_priority": 0.30,
            "respiratory_priority": 0.55,
            "immune_priority": 0.95,
            "repair_priority": 0.90,
            "digestion_priority": 0.45,
            "reproduction_priority": 0.15,
            "memory_priority": 0.55,
            "forecast_priority": 0.60,
            "cascade": [
                "internal threat detected",
                "immune priority rises",
                "repair priority rises",
                "restoration priority rises",
                "fast external execution down-regulates",
                "energy reallocates toward internal integrity",
            ],
            "reason": "Internal coherence preservation requires immune and repair priority.",
        }

    if threat_class == "RECOVERY":
        return {
            "nervous_priority": 0.55,
            "route_priority": 0.35,
            "circulation_priority": 0.65,
            "execution_priority": 0.40,
            "respiratory_priority": 0.70,
            "immune_priority": 0.60,
            "repair_priority": 0.85,
            "digestion_priority": 0.80,
            "reproduction_priority": 0.45,
            "memory_priority": 0.75,
            "forecast_priority": 0.50,
            "cascade": [
                "acute threat resolved",
                "repair priority rises",
                "digestion and rebuilding resume",
                "memory integration increases",
                "execution urgency lowers",
                "system recalibrates",
            ],
            "reason": "Recovery state restores reserves and integrates lawful learning.",
        }

    return {
        "nervous_priority": 0.50,
        "route_priority": 0.50,
        "circulation_priority": 0.50,
        "execution_priority": 0.50,
        "respiratory_priority": 0.50,
        "immune_priority": 0.50,
        "repair_priority": 0.50,
        "digestion_priority": 0.50,
        "reproduction_priority": 0.50,
        "memory_priority": 0.50,
        "forecast_priority": 0.50,
        "cascade": [
            "normal state",
            "all systems remain available",
            "no emergency priority override active",
        ],
        "reason": "Normal state maintains balanced subsystem availability.",
    }


def dominant_subsystems(profile):
    priorities = {
        key: value
        for key, value in profile.items()
        if key.endswith("_priority")
    }

    ranked = sorted(
        priorities.items(),
        key=lambda item: item[1],
        reverse=True,
    )

    return ranked[:4]


def print_report(record):
    print("\n==============================")
    print("THREAT PRIORITY CASCADE")
    print("==============================")
    print("threat class:", record["threat_class"])
    print("reason:", record["reason"])

    print("\n--- PRIORITY WEIGHTS ---")
    for key, value in record["priorities"].items():
        print(key + ":", value)

    print("\n--- DOMINANT SUBSYSTEMS ---")
    for name, value in record["dominant_subsystems"]:
        print(name + ":", value)

    print("\n--- CASCADE ---")
    for step in record["cascade"]:
        print("-", step)

    print("\nSPECIALIZATION LAW:")
    print("This layer assigns priority only.")
    print("Immune work remains immune work.")
    print("Route work remains route work.")
    print("Memory work remains memory work.")
    print("Digestive work remains digestive work.")
    print("No subsystem absorbs another subsystem.")
    print("I* remains invariant.")


def run_priority():
    print("\n==============================")
    print("STANDING STATE THREAT PRIORITY")
    print("==============================")

    threat_class = choose(
        "Threat class",
        THREAT_CLASSES,
    )

    profile = priority_profile(threat_class)

    priorities = {
        key: value
        for key, value in profile.items()
        if key.endswith("_priority")
    }

    record = {
        "priority_id": str(uuid.uuid4()),
        "timestamp": now(),
        "threat_class": threat_class,
        "priorities": priorities,
        "dominant_subsystems": dominant_subsystems(profile),
        "cascade": profile["cascade"],
        "reason": profile["reason"],
        "specialization_rule": "Priority changes; subsystem jobs do not change.",
        "identity_rule": "I* remains invariant. State priority may shift.",
    }

    write_jsonl(PRIORITY_FILE, record)
    print_report(record)


def run_external_demo():
    profile = priority_profile("EXTERNAL_THREAT")

    priorities = {
        key: value
        for key, value in profile.items()
        if key.endswith("_priority")
    }

    record = {
        "priority_id": str(uuid.uuid4()),
        "timestamp": now(),
        "threat_class": "EXTERNAL_THREAT",
        "scenario": "tiger / immediate external danger",
        "priorities": priorities,
        "dominant_subsystems": dominant_subsystems(profile),
        "cascade": profile["cascade"],
        "reason": profile["reason"],
        "specialization_rule": "Priority changes; subsystem jobs do not change.",
        "identity_rule": "I* remains invariant. State priority may shift.",
    }

    write_jsonl(PRIORITY_FILE, record)
    print_report(record)


def run_internal_demo():
    profile = priority_profile("INTERNAL_THREAT")

    priorities = {
        key: value
        for key, value in profile.items()
        if key.endswith("_priority")
    }

    record = {
        "priority_id": str(uuid.uuid4()),
        "timestamp": now(),
        "threat_class": "INTERNAL_THREAT",
        "scenario": "virus / bacteria / internal load",
        "priorities": priorities,
        "dominant_subsystems": dominant_subsystems(profile),
        "cascade": profile["cascade"],
        "reason": profile["reason"],
        "specialization_rule": "Priority changes; subsystem jobs do not change.",
        "identity_rule": "I* remains invariant. State priority may shift.",
    }

    write_jsonl(PRIORITY_FILE, record)
    print_report(record)


def summarize():
    if not PRIORITY_FILE.exists():
        print("\nNo threat priority records found.")
        return

    records = []

    with PRIORITY_FILE.open("r", encoding="utf-8") as f:
        for line in f:
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError:
                continue

    counts = {}

    for record in records:
        cls = record.get("threat_class", "UNKNOWN")
        counts[cls] = counts.get(cls, 0) + 1

    print("\n==============================")
    print("THREAT PRIORITY SUMMARY")
    print("==============================")
    print("records:", len(records))

    for key in THREAT_CLASSES:
        print(key + ":", counts.get(key, 0))

    print("\n--- RECENT PRIORITY STATES ---")
    for record in records[-10:]:
        print("\nthreat:", record.get("threat_class"))
        print("dominant:", record.get("dominant_subsystems"))
        print("reason:", record.get("reason"))


def main():
    while True:
        print("\n==============================")
        print("STANDING STATE THREAT PRIORITY")
        print("==============================")
        print("1. Run priority assignment")
        print("2. External threat demo")
        print("3. Internal threat demo")
        print("4. Summary")
        print("5. Exit")

        choice = input("Select > ").strip()

        if choice == "1":
            run_priority()
        elif choice == "2":
            run_external_demo()
        elif choice == "3":
            run_internal_demo()
        elif choice == "4":
            summarize()
        elif choice == "5":
            print("Threat priority layer closed.")
            break
        else:
            print("Invalid selection.")


if __name__ == "__main__":
    main()
