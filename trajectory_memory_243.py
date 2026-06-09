# trajectory_memory_243.py
# Standing State 243 — Trajectory Memory Compression
#
# Purpose:
# Learn which correction paths repeatedly preserved lawful arrival.
#
# Rule 19:
# Trajectory memory may guide.
# Trajectory memory may not govern.
# No scar sovereignty.
# No habit sovereignty.
# Arrival alive remains the test.
# I* remains invariant.

import json
import time
from pathlib import Path


FORECAST_FILE = Path("sbp_forecast") / "lawful_arrival_forecast_report.jsonl"
MEMORY_DIR = Path("sbp_trajectory")
MEMORY_FILE = MEMORY_DIR / "trajectory_memory_report.jsonl"


POSITIVE_CLASSES = {
    "LAWFUL_DETOUR",
    "HIGH_SURVIVABILITY",
    "MODERATE_SURVIVABILITY",
}

NEGATIVE_CLASSES = {
    "LOW_SURVIVABILITY",
    "COLLAPSE_TRAJECTORY",
}


def now():
    return time.time()


def load_jsonl(path):
    records = []

    if not path.exists():
        return records

    with path.open("r", encoding="utf-8") as f:
        for line in f:
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError:
                continue

    return records


def write_jsonl(path, record):
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


def trajectory_key(record):
    destination = record.get("destination", "unknown")
    movement = record.get("movement_relation", "unknown")
    pressure = record.get("constraint_pressure", "unknown")
    adaptation = record.get("adaptation_capacity", "unknown")
    habit = record.get("habit_dependency", "unknown")

    return "|".join([
        destination,
        movement,
        pressure,
        adaptation,
        habit,
    ])


def compress_records(records):
    compressed = {}

    for record in records:
        key = trajectory_key(record)

        if key not in compressed:
            compressed[key] = {
                "key": key,
                "destination": record.get("destination", "unknown"),
                "movement_relation": record.get("movement_relation", "unknown"),
                "constraint_pressure": record.get("constraint_pressure", "unknown"),
                "adaptation_capacity": record.get("adaptation_capacity", "unknown"),
                "habit_dependency": record.get("habit_dependency", "unknown"),
                "success_count": 0,
                "failure_count": 0,
                "watch_count": 0,
                "total_count": 0,
                "arrival_score_total": 0.0,
                "drift_risk_total": 0.0,
                "examples": [],
            }

        item = compressed[key]
        forecast_class = record.get("forecast_class", "UNKNOWN")

        item["total_count"] += 1
        item["arrival_score_total"] += float(record.get("arrival_score", 0.0))
        item["drift_risk_total"] += float(record.get("drift_risk", 0.0))

        if forecast_class in POSITIVE_CLASSES:
            item["success_count"] += 1
        elif forecast_class in NEGATIVE_CLASSES:
            item["failure_count"] += 1
        else:
            item["watch_count"] += 1

        if len(item["examples"]) < 3:
            item["examples"].append({
                "target": record.get("target", "unknown"),
                "forecast_class": forecast_class,
                "action": record.get("action", "unknown"),
                "reason": record.get("reason", ""),
            })

    return list(compressed.values())


def classify_pattern(item):
    total = max(1, item["total_count"])
    success_rate = item["success_count"] / total
    failure_rate = item["failure_count"] / total

    avg_arrival = item["arrival_score_total"] / total
    avg_drift = item["drift_risk_total"] / total

    if item["failure_count"] >= 2 and failure_rate >= 0.60:
        memory_class = "COLLAPSE_PATTERN"
        action = "DO_NOT_REINFORCE"
        authority_hint = "AUTHORITY_DECAY"
        reason = "Pattern repeatedly failed to preserve lawful arrival."

    elif item["failure_count"] >= 1 and failure_rate >= 0.40:
        memory_class = "DRIFT_PATTERN"
        action = "REQUIRE_REORIENTATION"
        authority_hint = "AUTHORITY_WEAKENING"
        reason = "Pattern shows recurring drift risk."

    elif item["success_count"] >= 2 and success_rate >= 0.75 and avg_drift <= 0.35:
        memory_class = "REINFORCED_CORRECTION"
        action = "MAY_GUIDE_WITH_PRESENT_AUDIT"
        authority_hint = "AUTHORITY_SUPPORT"
        reason = "Pattern repeatedly preserved lawful arrival under constraint."

    elif item["success_count"] >= 1 and avg_arrival >= 0.60:
        memory_class = "WATCH_PATTERN"
        action = "MAY_INFORM_BOUNDED_FORECAST"
        authority_hint = "AUTHORITY_LIMITED"
        reason = "Pattern has partial success but requires present admissibility."

    else:
        memory_class = "UNFORMED_PATTERN"
        action = "DO_NOT_GENERALIZE"
        authority_hint = "NO_AUTHORITY"
        reason = "Insufficient trajectory evidence."

    return {
        "success_rate": round(success_rate, 4),
        "failure_rate": round(failure_rate, 4),
        "avg_arrival": round(avg_arrival, 4),
        "avg_drift": round(avg_drift, 4),
        "memory_class": memory_class,
        "action": action,
        "authority_hint": authority_hint,
        "reason": reason,
    }


def build_memory():
    records = load_jsonl(FORECAST_FILE)

    if not records:
        print("\nNo lawful arrival forecast records found.")
        return []

    compressed = compress_records(records)
    output = []

    for item in compressed:
        classification = classify_pattern(item)

        memory_record = {
            "timestamp": now(),
            **item,
            **classification,
            "rule_19": "Trajectory memory may guide but may not govern.",
            "arrival_rule": "The first principle is arriving alive.",
            "identity_rule": "I* remains invariant. State trajectory may adapt.",
        }

        output.append(memory_record)
        write_jsonl(MEMORY_FILE, memory_record)

    output.sort(
        key=lambda x: (
            x["memory_class"],
            -x["success_count"],
            x["failure_count"],
        )
    )

    return output


def print_memory(records):
    print("\n==============================")
    print("TRAJECTORY MEMORY COMPRESSION")
    print("==============================")
    print("records:", len(records))

    for item in records:
        print("\n---")
        print("destination:", item["destination"])
        print("movement:", item["movement_relation"])
        print("constraint:", item["constraint_pressure"])
        print("adaptation:", item["adaptation_capacity"])
        print("habit:", item["habit_dependency"])
        print("total:", item["total_count"])
        print("success:", item["success_count"])
        print("failure:", item["failure_count"])
        print("watch:", item["watch_count"])
        print("success rate:", item["success_rate"])
        print("failure rate:", item["failure_rate"])
        print("avg arrival:", item["avg_arrival"])
        print("avg drift:", item["avg_drift"])
        print("memory class:", item["memory_class"])
        print("action:", item["action"])
        print("authority hint:", item["authority_hint"])
        print("reason:", item["reason"])

        print("examples:")
        for example in item["examples"]:
            print("-", example["target"], "|", example["forecast_class"], "|", example["action"])

    print("\nRULE 19:")
    print("Trajectory memory may guide.")
    print("Trajectory memory may not govern.")
    print("No scar sovereignty.")
    print("No habit sovereignty.")
    print("Present admissibility remains required.")
    print("I* remains invariant.")


def summarize_existing():
    records = load_jsonl(MEMORY_FILE)

    if not records:
        print("\nNo trajectory memory records found.")
        return

    counts = {}

    for record in records:
        cls = record.get("memory_class", "UNKNOWN")
        counts[cls] = counts.get(cls, 0) + 1

    print("\n==============================")
    print("TRAJECTORY MEMORY SUMMARY")
    print("==============================")
    print("records:", len(records))

    for key in [
        "REINFORCED_CORRECTION",
        "WATCH_PATTERN",
        "DRIFT_PATTERN",
        "COLLAPSE_PATTERN",
        "UNFORMED_PATTERN",
    ]:
        print(key + ":", counts.get(key, 0))

    print("\n--- RECENT MEMORY ---")
    for record in records[-10:]:
        print("\ndestination:", record.get("destination"))
        print("movement:", record.get("movement_relation"))
        print("class:", record.get("memory_class"))
        print("success:", record.get("success_count"))
        print("failure:", record.get("failure_count"))
        print("action:", record.get("action"))
        print("reason:", record.get("reason"))


def main():
    while True:
        print("\n==============================")
        print("STANDING STATE TRAJECTORY MEMORY")
        print("==============================")
        print("1. Build trajectory memory")
        print("2. Summary")
        print("3. Exit")

        choice = input("Select > ").strip()

        if choice == "1":
            records = build_memory()
            print_memory(records)
        elif choice == "2":
            summarize_existing()
        elif choice == "3":
            print("Trajectory memory closed.")
            break
        else:
            print("Invalid selection.")


if __name__ == "__main__":
    main()
