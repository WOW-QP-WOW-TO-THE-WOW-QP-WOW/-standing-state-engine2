# lawful_arrival_forecast_243.py
# Standing State 243 — Lawful Arrival Forecast
#
# Purpose:
# Forecast whether a trajectory still preserves lawful arrival
# before authority drift becomes failure.
#
# Rule:
# Destination governs authority.
# Habit does not govern authority.
# Correction is lawful when it preserves arrival alive.
# I* remains invariant.

import json
import time
import uuid
from pathlib import Path


FORECAST_DIR = Path("sbp_forecast")
FORECAST_FILE = FORECAST_DIR / "lawful_arrival_forecast_report.jsonl"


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


def score_map(value, mapping):
    return mapping.get(value, 0.0)


def classify_forecast(
    destination_clarity,
    movement_relation,
    constraint_pressure,
    adaptation_capacity,
    survivability,
    habit_dependency,
):
    destination_score = score_map(
        destination_clarity,
        {
            "CLEAR": 1.0,
            "PARTIAL": 0.6,
            "UNCLEAR": 0.2,
        },
    )

    movement_score = score_map(
        movement_relation,
        {
            "TOWARD_DESTINATION": 1.0,
            "TEMPORARY_DETOUR": 0.85,
            "SIDE_MOVEMENT": 0.45,
            "AWAY_FROM_DESTINATION": 0.0,
        },
    )

    pressure_score = score_map(
        constraint_pressure,
        {
            "LOW": 1.0,
            "MODERATE": 0.7,
            "HIGH": 0.35,
            "CRITICAL": 0.0,
        },
    )

    adaptation_score = score_map(
        adaptation_capacity,
        {
            "FLEXIBLE": 1.0,
            "BOUNDED": 0.7,
            "RIGID": 0.2,
            "NONE": 0.0,
        },
    )

    survivability_score = score_map(
        survivability,
        {
            "HIGH": 1.0,
            "MODERATE": 0.65,
            "LOW": 0.25,
            "COLLAPSE": 0.0,
        },
    )

    habit_risk = score_map(
        habit_dependency,
        {
            "LOW": 0.0,
            "MODERATE": 0.25,
            "HIGH": 0.6,
            "ABSOLUTE": 1.0,
        },
    )

    arrival_score = round(
        0.25 * destination_score
        + 0.22 * movement_score
        + 0.18 * pressure_score
        + 0.18 * adaptation_score
        + 0.17 * survivability_score,
        4,
    )

    drift_risk = round(
        min(
            1.0,
            0.40 * habit_risk
            + 0.25 * (1.0 - movement_score)
            + 0.20 * (1.0 - adaptation_score)
            + 0.15 * (1.0 - survivability_score),
        ),
        4,
    )

    lawful_detour = (
        movement_relation == "TEMPORARY_DETOUR"
        and destination_clarity in {"CLEAR", "PARTIAL"}
        and adaptation_capacity in {"FLEXIBLE", "BOUNDED"}
        and survivability in {"HIGH", "MODERATE"}
    )

    collapse_trajectory = (
        movement_relation == "AWAY_FROM_DESTINATION"
        or survivability == "COLLAPSE"
        or adaptation_capacity == "NONE"
    ) and constraint_pressure in {"HIGH", "CRITICAL"}

    rigid_habit_warning = (
        habit_dependency in {"HIGH", "ABSOLUTE"}
        and adaptation_capacity in {"RIGID", "NONE"}
        and movement_relation != "TOWARD_DESTINATION"
    )

    if collapse_trajectory:
        forecast_class = "COLLAPSE_TRAJECTORY"
        action = "HALT_AND_REORIENT"
        authority_forecast = "AUTHORITY_COLLAPSE_LIKELY"
        admitted = False
        reason = "Trajectory no longer preserves lawful arrival under constraint."

    elif lawful_detour:
        forecast_class = "LAWFUL_DETOUR"
        action = "ALLOW_CORRECTION"
        authority_forecast = "AUTHORITY_STABLE_OR_STRENGTHENING"
        admitted = True
        reason = "Temporary correction preserves destination and arrival alive."

    elif arrival_score >= 0.80 and drift_risk <= 0.25:
        forecast_class = "HIGH_SURVIVABILITY"
        action = "EXECUTE"
        authority_forecast = "AUTHORITY_STRENGTHENING"
        admitted = True
        reason = "Trajectory preserves lawful arrival with strong survivability."

    elif arrival_score >= 0.60 and drift_risk <= 0.45:
        forecast_class = "MODERATE_SURVIVABILITY"
        action = "BOUND_AND_MONITOR"
        authority_forecast = "AUTHORITY_STABLE"
        admitted = True
        reason = "Trajectory remains admissible but requires bounded monitoring."

    elif arrival_score >= 0.40:
        forecast_class = "LOW_SURVIVABILITY"
        action = "RESTORE_ROUTE"
        authority_forecast = "AUTHORITY_WEAKENING"
        admitted = False
        reason = "Trajectory shows weakening arrival preservation; reorientation required."

    else:
        forecast_class = "COLLAPSE_TRAJECTORY"
        action = "HALT_AND_REORIENT"
        authority_forecast = "AUTHORITY_COLLAPSE_LIKELY"
        admitted = False
        reason = "Trajectory lacks sufficient destination preservation."

    if rigid_habit_warning and forecast_class not in {"COLLAPSE_TRAJECTORY"}:
        reason = reason + " Rigid habit dependency detected."
        authority_forecast = "AUTHORITY_WEAKENING"

        if forecast_class == "HIGH_SURVIVABILITY":
            forecast_class = "MODERATE_SURVIVABILITY"
            action = "BOUND_AND_MONITOR"

    return {
        "destination_score": destination_score,
        "movement_score": movement_score,
        "constraint_score": pressure_score,
        "adaptation_score": adaptation_score,
        "survivability_score": survivability_score,
        "habit_risk": habit_risk,
        "arrival_score": arrival_score,
        "drift_risk": drift_risk,
        "lawful_detour": lawful_detour,
        "collapse_trajectory": collapse_trajectory,
        "rigid_habit_warning": rigid_habit_warning,
        "forecast_class": forecast_class,
        "action": action,
        "authority_forecast": authority_forecast,
        "admitted": admitted,
        "reason": reason,
    }


def print_report(record):
    print("\n==============================")
    print("LAWFUL ARRIVAL FORECAST")
    print("==============================")
    print("target:", record["target"])
    print("destination:", record["destination"])
    print("destination clarity:", record["destination_clarity"])
    print("movement relation:", record["movement_relation"])
    print("constraint pressure:", record["constraint_pressure"])
    print("adaptation capacity:", record["adaptation_capacity"])
    print("survivability:", record["survivability"])
    print("habit dependency:", record["habit_dependency"])
    print("arrival score:", record["arrival_score"])
    print("drift risk:", record["drift_risk"])
    print("forecast class:", record["forecast_class"])
    print("authority forecast:", record["authority_forecast"])
    print("action:", record["action"])
    print("admitted:", record["admitted"])
    print("lawful detour:", record["lawful_detour"])
    print("collapse trajectory:", record["collapse_trajectory"])
    print("rigid habit warning:", record["rigid_habit_warning"])
    print("reason:", record["reason"])

    print("\nARRIVAL LAW:")
    print("Destination governs authority.")
    print("Habit does not govern authority.")
    print("Correction is lawful when it preserves arrival alive.")
    print("Forecast precedes failure.")
    print("I* remains invariant.")


def run_forecast():
    print("\n==============================")
    print("STANDING STATE LAWFUL ARRIVAL FORECAST")
    print("==============================")

    target = input("Target / thesis / route / subsystem: ").strip()
    destination = input("Invariant destination / identity coordinate: ").strip()

    destination_clarity = choose(
        "Destination clarity",
        ["CLEAR", "PARTIAL", "UNCLEAR"],
    )

    movement_relation = choose(
        "Movement relation to destination",
        [
            "TOWARD_DESTINATION",
            "TEMPORARY_DETOUR",
            "SIDE_MOVEMENT",
            "AWAY_FROM_DESTINATION",
        ],
    )

    constraint_pressure = choose(
        "Constraint pressure",
        ["LOW", "MODERATE", "HIGH", "CRITICAL"],
    )

    adaptation_capacity = choose(
        "Adaptation capacity",
        ["FLEXIBLE", "BOUNDED", "RIGID", "NONE"],
    )

    survivability = choose(
        "Arrival survivability",
        ["HIGH", "MODERATE", "LOW", "COLLAPSE"],
    )

    habit_dependency = choose(
        "Habit dependency",
        ["LOW", "MODERATE", "HIGH", "ABSOLUTE"],
    )

    result = classify_forecast(
        destination_clarity,
        movement_relation,
        constraint_pressure,
        adaptation_capacity,
        survivability,
        habit_dependency,
    )

    record = {
        "forecast_id": str(uuid.uuid4()),
        "timestamp": now(),
        "target": target,
        "destination": destination,
        "destination_clarity": destination_clarity,
        "movement_relation": movement_relation,
        "constraint_pressure": constraint_pressure,
        "adaptation_capacity": adaptation_capacity,
        "survivability": survivability,
        "habit_dependency": habit_dependency,
        **result,
        "identity_rule": "I* remains invariant. State trajectory may adapt.",
        "arrival_rule": "The first principle is arriving alive.",
    }

    write_jsonl(FORECAST_FILE, record)
    print_report(record)


def run_navigation_demo():
    print("\n==============================")
    print("NAVIGATION FORECAST DEMO")
    print("==============================")
    print("Scenario: Philadelphia -> New York")
    print("Invariant destination: arrive alive in New York")
    print("Condition: temporary east/west detour preserves lawful arrival")

    result = classify_forecast(
        destination_clarity="CLEAR",
        movement_relation="TEMPORARY_DETOUR",
        constraint_pressure="MODERATE",
        adaptation_capacity="FLEXIBLE",
        survivability="HIGH",
        habit_dependency="LOW",
    )

    record = {
        "forecast_id": str(uuid.uuid4()),
        "timestamp": now(),
        "target": "Philadelphia to New York route",
        "destination": "Arrive alive in New York",
        "destination_clarity": "CLEAR",
        "movement_relation": "TEMPORARY_DETOUR",
        "constraint_pressure": "MODERATE",
        "adaptation_capacity": "FLEXIBLE",
        "survivability": "HIGH",
        "habit_dependency": "LOW",
        **result,
        "identity_rule": "Destination remains invariant while trajectory adapts.",
        "arrival_rule": "The first principle is arriving alive.",
    }

    write_jsonl(FORECAST_FILE, record)
    print_report(record)


def summarize():
    if not FORECAST_FILE.exists():
        print("\nNo lawful arrival forecast records found.")
        return

    records = []

    with FORECAST_FILE.open("r", encoding="utf-8") as f:
        for line in f:
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError:
                continue

    counts = {}

    for record in records:
        key = record.get("forecast_class", "UNKNOWN")
        counts[key] = counts.get(key, 0) + 1

    print("\n==============================")
    print("LAWFUL ARRIVAL FORECAST SUMMARY")
    print("==============================")
    print("records:", len(records))

    for key in [
        "HIGH_SURVIVABILITY",
        "MODERATE_SURVIVABILITY",
        "LAWFUL_DETOUR",
        "LOW_SURVIVABILITY",
        "COLLAPSE_TRAJECTORY",
    ]:
        print(key + ":", counts.get(key, 0))

    print("\n--- RECENT RECORDS ---")
    for record in records[-10:]:
        print("\ntarget:", record.get("target"))
        print("destination:", record.get("destination"))
        print("forecast:", record.get("forecast_class"))
        print("arrival score:", record.get("arrival_score"))
        print("drift risk:", record.get("drift_risk"))
        print("action:", record.get("action"))
        print("authority:", record.get("authority_forecast"))
        print("reason:", record.get("reason"))


def main():
    while True:
        print("\n==============================")
        print("STANDING STATE LAWFUL ARRIVAL FORECAST")
        print("==============================")
        print("1. Run lawful arrival forecast")
        print("2. Summary")
        print("3. Navigation demo")
        print("4. Exit")

        choice = input("Select > ").strip()

        if choice == "1":
            run_forecast()
        elif choice == "2":
            summarize()
        elif choice == "3":
            run_navigation_demo()
        elif choice == "4":
            print("Lawful arrival forecast closed.")
            break
        else:
            print("Invalid selection.")


if __name__ == "__main__":
    main()
