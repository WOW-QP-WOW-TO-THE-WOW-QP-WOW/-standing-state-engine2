# adaptive_route_243.py
# Standing State 243 — Adaptive Route Selection
#
# Specialized function:
# Select the most admissible present route.
#
# This module does NOT perform immune work.
# This module does NOT perform memory compression.
# This module does NOT perform habit plasticity.
# This module only reads their outputs and selects a route.
#
# Rule:
# Route may change.
# Destination may not.
# Memory may advise.
# Present admissibility decides.
# I* remains invariant.

import json
import time
import uuid
from pathlib import Path


FORECAST_FILE = Path("sbp_forecast") / "lawful_arrival_forecast_report.jsonl"
TRAJECTORY_FILE = Path("sbp_trajectory") / "trajectory_memory_report.jsonl"
HABIT_FILE = Path("sbp_habit") / "habit_plasticity_report.jsonl"

ROUTE_DIR = Path("sbp_route")
ROUTE_FILE = ROUTE_DIR / "adaptive_route_report.jsonl"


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


def numeric_input(prompt, default=0.0):
    raw = input(prompt).strip()

    if raw == "":
        return default

    try:
        return float(raw)
    except Exception:
        print("Invalid number. Using default:", default)
        return default


def latest_record(path):
    records = load_jsonl(path)

    if not records:
        return None

    return records[-1]


def route_score(
    route_name,
    destination_alignment,
    arrival_score,
    drift_risk,
    constraint_fit,
    adaptation_fit,
    memory_support,
    habit_release_needed,
):
    destination_weight = {
        "HIGH": 1.0,
        "MODERATE": 0.65,
        "LOW": 0.25,
        "NONE": 0.0,
    }[destination_alignment]

    constraint_weight = {
        "GOOD": 1.0,
        "USABLE": 0.65,
        "WEAK": 0.25,
        "FAILED": 0.0,
    }[constraint_fit]

    adaptation_weight = {
        "FLEXIBLE": 1.0,
        "BOUNDED": 0.7,
        "RIGID": 0.25,
        "NONE": 0.0,
    }[adaptation_fit]

    memory_weight = {
        "STRONG_SUPPORT": 1.0,
        "LIMITED_SUPPORT": 0.55,
        "WARNING": 0.2,
        "NONE": 0.0,
    }[memory_support]

    habit_penalty = {
        "NO": 0.0,
        "YES": 0.25,
    }[habit_release_needed]

    score = round(
        0.30 * destination_weight
        + 0.25 * arrival_score
        + 0.20 * (1.0 - drift_risk)
        + 0.10 * constraint_weight
        + 0.10 * adaptation_weight
        + 0.05 * memory_weight
        - habit_penalty,
        4,
    )

    if score < 0:
        score = 0.0

    if destination_alignment == "NONE":
        route_class = "REJECT_ROUTE"
        action = "DO_NOT_SELECT"
        reason = "Route does not preserve destination."

    elif drift_risk >= 0.80:
        route_class = "REJECT_ROUTE"
        action = "DO_NOT_SELECT"
        reason = "Route carries excessive drift risk."

    elif score >= 0.80:
        route_class = "SELECT_ROUTE"
        action = "SELECT_FOR_EXECUTION"
        reason = "Route presently preserves lawful arrival."

    elif score >= 0.60:
        route_class = "BOUND_AND_MONITOR"
        action = "SELECT_WITH_BOUNDS"
        reason = "Route is admissible but requires monitoring."

    elif score >= 0.40:
        route_class = "RESTORE_BEFORE_ROUTE"
        action = "REORIENT_BEFORE_SELECTION"
        reason = "Route requires restoration before execution."

    else:
        route_class = "REJECT_ROUTE"
        action = "DO_NOT_SELECT"
        reason = "Route lacks sufficient present admissibility."

    return {
        "route_name": route_name,
        "score": score,
        "route_class": route_class,
        "action": action,
        "reason": reason,
        "destination_alignment": destination_alignment,
        "arrival_score": arrival_score,
        "drift_risk": drift_risk,
        "constraint_fit": constraint_fit,
        "adaptation_fit": adaptation_fit,
        "memory_support": memory_support,
        "habit_release_needed": habit_release_needed,
    }


def infer_memory_support():
    trajectory = latest_record(TRAJECTORY_FILE)

    if not trajectory:
        return "NONE"

    memory_class = trajectory.get("memory_class", "UNFORMED_PATTERN")

    if memory_class == "REINFORCED_CORRECTION":
        return "STRONG_SUPPORT"

    if memory_class == "WATCH_PATTERN":
        return "LIMITED_SUPPORT"

    if memory_class in {"DRIFT_PATTERN", "COLLAPSE_PATTERN"}:
        return "WARNING"

    return "NONE"


def infer_habit_release():
    habit = latest_record(HABIT_FILE)

    if not habit:
        return "NO"

    if habit.get("plasticity_class") == "HABIT_RELEASE_REQUIRED":
        return "YES"

    return "NO"


def infer_latest_forecast_route():
    forecast = latest_record(FORECAST_FILE)

    if not forecast:
        return None

    forecast_class = forecast.get("forecast_class", "")

    destination_alignment = "HIGH"
    arrival_score = float(forecast.get("arrival_score", 0.0))
    drift_risk = float(forecast.get("drift_risk", 1.0))

    constraint_fit = {
        "LOW": "GOOD",
        "MODERATE": "USABLE",
        "HIGH": "WEAK",
        "CRITICAL": "FAILED",
    }.get(forecast.get("constraint_pressure", "HIGH"), "WEAK")

    adaptation_fit = forecast.get("adaptation_capacity", "BOUNDED")

    if forecast_class == "COLLAPSE_TRAJECTORY":
        destination_alignment = "LOW"

    if forecast.get("movement_relation") == "AWAY_FROM_DESTINATION":
        destination_alignment = "NONE"

    return {
        "route_name": forecast.get("target", "latest forecast route"),
        "destination": forecast.get("destination", "unknown"),
        "destination_alignment": destination_alignment,
        "arrival_score": arrival_score,
        "drift_risk": drift_risk,
        "constraint_fit": constraint_fit,
        "adaptation_fit": adaptation_fit,
        "memory_support": infer_memory_support(),
        "habit_release_needed": infer_habit_release(),
    }


def run_from_latest():
    candidate = infer_latest_forecast_route()

    if not candidate:
        print("\nNo lawful arrival forecast found.")
        return

    result = route_score(
        **{k: v for k, v in candidate.items() if k != "destination"}
    )

    record = {
        "route_id": str(uuid.uuid4()),
        "timestamp": now(),
        "mode": "LATEST_FORECAST",
        "destination": candidate["destination"],
        **result,
        "specialization_rule": (
            "Adaptive route selects only. "
            "Other subsystems retain their own jurisdiction."
        ),
        "identity_rule": "I* remains invariant. Route may adapt.",
        "arrival_rule": "The first principle is arriving alive.",
    }

    write_jsonl(ROUTE_FILE, record)
    print_report(record)


def run_manual():
    print("\n==============================")
    print("ADAPTIVE ROUTE SELECTION")
    print("==============================")

    route_name = input("Route candidate name: ").strip()
    destination = input("Invariant destination / identity coordinate: ").strip()

    destination_alignment = choose(
        "Destination alignment",
        ["HIGH", "MODERATE", "LOW", "NONE"],
    )

    arrival_score = numeric_input(
        "Arrival score 0.0–1.0: ",
        default=0.5,
    )

    drift_risk = numeric_input(
        "Drift risk 0.0–1.0: ",
        default=0.5,
    )

    constraint_fit = choose(
        "Constraint fit",
        ["GOOD", "USABLE", "WEAK", "FAILED"],
    )

    adaptation_fit = choose(
        "Adaptation fit",
        ["FLEXIBLE", "BOUNDED", "RIGID", "NONE"],
    )

    memory_support = choose(
        "Trajectory memory support",
        ["STRONG_SUPPORT", "LIMITED_SUPPORT", "WARNING", "NONE"],
    )

    habit_release_needed = choose(
        "Habit release needed",
        ["NO", "YES"],
    )

    result = route_score(
        route_name=route_name,
        destination_alignment=destination_alignment,
        arrival_score=arrival_score,
        drift_risk=drift_risk,
        constraint_fit=constraint_fit,
        adaptation_fit=adaptation_fit,
        memory_support=memory_support,
        habit_release_needed=habit_release_needed,
    )

    record = {
        "route_id": str(uuid.uuid4()),
        "timestamp": now(),
        "mode": "MANUAL",
        "destination": destination,
        **result,
        "specialization_rule": "Adaptive route selects only. Other subsystems retain their own jurisdiction.",
        "identity_rule": "I* remains invariant. Route may adapt.",
        "arrival_rule": "The first principle is arriving alive.",
    }

    write_jsonl(ROUTE_FILE, record)
    print_report(record)


def run_demo():
    print("\n==============================")
    print("ADAPTIVE ROUTE DEMO")
    print("==============================")
    print("Scenario: Philadelphia -> New York")
    print("Candidate: temporary east/west correction")
    print("Destination: arrive alive in New York")

    result = route_score(
        route_name="Temporary east/west correction",
        destination_alignment="HIGH",
        arrival_score=0.913,
        drift_risk=0.0375,
        constraint_fit="USABLE",
        adaptation_fit="FLEXIBLE",
        memory_support="LIMITED_SUPPORT",
        habit_release_needed="NO",
    )

    record = {
        "route_id": str(uuid.uuid4()),
        "timestamp": now(),
        "mode": "DEMO",
        "destination": "Arrive alive in New York",
        **result,
        "specialization_rule": "Adaptive route selects only. Other subsystems retain their own jurisdiction.",
        "identity_rule": "I* remains invariant. Route may adapt.",
        "arrival_rule": "The first principle is arriving alive.",
    }

    write_jsonl(ROUTE_FILE, record)
    print_report(record)


def print_report(record):
    print("\n==============================")
    print("ADAPTIVE ROUTE SELECTION REPORT")
    print("==============================")
    print("route:", record.get("route_name"))
    print("destination:", record.get("destination"))
    print("score:", record.get("score"))
    print("route class:", record.get("route_class"))
    print("action:", record.get("action"))
    print("destination alignment:", record.get("destination_alignment"))
    print("arrival score:", record.get("arrival_score"))
    print("drift risk:", record.get("drift_risk"))
    print("constraint fit:", record.get("constraint_fit"))
    print("adaptation fit:", record.get("adaptation_fit"))
    print("memory support:", record.get("memory_support"))
    print("habit release needed:", record.get("habit_release_needed"))
    print("reason:", record.get("reason"))

    print("\nSPECIALIZATION LAW:")
    print("Adaptive route selects only.")
    print("Immune work remains immune work.")
    print("Memory work remains memory work.")
    print("Habit work remains habit work.")
    print("Route may change.")
    print("Destination may not.")
    print("I* remains invariant.")


def summarize():
    records = load_jsonl(ROUTE_FILE)

    if not records:
        print("\nNo adaptive route records found.")
        return

    counts = {}

    for record in records:
        cls = record.get("route_class", "UNKNOWN")
        counts[cls] = counts.get(cls, 0) + 1

    print("\n==============================")
    print("ADAPTIVE ROUTE SUMMARY")
    print("==============================")
    print("records:", len(records))

    for key in [
        "SELECT_ROUTE",
        "BOUND_AND_MONITOR",
        "RESTORE_BEFORE_ROUTE",
        "REJECT_ROUTE",
    ]:
        print(key + ":", counts.get(key, 0))

    print("\n--- RECENT ROUTE RECORDS ---")
    for record in records[-10:]:
        print("\nroute:", record.get("route_name"))
        print("class:", record.get("route_class"))
        print("score:", record.get("score"))
        print("action:", record.get("action"))
        print("reason:", record.get("reason"))


def main():
    while True:
        print("\n==============================")
        print("STANDING STATE ADAPTIVE ROUTE")
        print("==============================")
        print("1. Run manual route selection")
        print("2. Use latest forecast")
        print("3. Demo lawful correction route")
        print("4. Summary")
        print("5. Exit")

        choice = input("Select > ").strip()

        if choice == "1":
            run_manual()
        elif choice == "2":
            run_from_latest()
        elif choice == "3":
            run_demo()
        elif choice == "4":
            summarize()
        elif choice == "5":
            print("Adaptive route selection closed.")
            break
        else:
            print("Invalid selection.")


if __name__ == "__main__":
    main()
