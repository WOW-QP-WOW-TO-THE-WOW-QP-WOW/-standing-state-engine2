# habit_plasticity_243.py
# Standing State 243 — Habit Plasticity Engine
#
# Purpose:
# Detect when a previously successful habit should stop dominating execution.
#
# Rule 19:
# Habit memory may guide.
# Habit memory may not govern.
# No scar sovereignty.
# No habit sovereignty.
# Present admissibility remains required.
# I* remains invariant.

import json
import time
from pathlib import Path


TRAJECTORY_MEMORY_FILE = Path("sbp_trajectory") / "trajectory_memory_report.jsonl"
FORECAST_FILE = Path("sbp_forecast") / "lawful_arrival_forecast_report.jsonl"
OUTPUT_DIR = Path("sbp_habit")
OUTPUT_FILE = OUTPUT_DIR / "habit_plasticity_report.jsonl"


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


def recent_forecast_context():
    records = load_jsonl(FORECAST_FILE)

    if not records:
        return None

    return records[-1]


def score_value(value, mapping, default=0.0):
    return mapping.get(value, default)


def classify_habit_plasticity(
    habit_name,
    prior_success_rate,
    prior_authority,
    present_arrival_score,
    present_drift_risk,
    present_constraint,
    present_adaptation,
    present_forecast_class,
    habit_dependency,
):
    constraint_score = score_value(
        present_constraint,
        {
            "LOW": 1.0,
            "MODERATE": 0.7,
            "HIGH": 0.35,
            "CRITICAL": 0.0,
        },
    )

    adaptation_score = score_value(
        present_adaptation,
        {
            "FLEXIBLE": 1.0,
            "BOUNDED": 0.7,
            "RIGID": 0.25,
            "NONE": 0.0,
        },
    )

    forecast_score = score_value(
        present_forecast_class,
        {
            "HIGH_SURVIVABILITY": 1.0,
            "LAWFUL_DETOUR": 0.9,
            "MODERATE_SURVIVABILITY": 0.7,
            "LOW_SURVIVABILITY": 0.35,
            "COLLAPSE_TRAJECTORY": 0.0,
        },
    )

    dependency_risk = score_value(
        habit_dependency,
        {
            "LOW": 0.0,
            "MODERATE": 0.25,
            "HIGH": 0.65,
            "ABSOLUTE": 1.0,
        },
    )

    present_coherence = round(
        0.30 * present_arrival_score
        + 0.25 * (1.0 - present_drift_risk)
        + 0.15 * constraint_score
        + 0.15 * adaptation_score
        + 0.15 * forecast_score,
        4,
    )

    habit_pressure = round(
        0.45 * prior_authority
        + 0.35 * prior_success_rate
        + 0.20 * dependency_risk,
        4,
    )

    plasticity_gap = round(
        habit_pressure - present_coherence,
        4,
    )

    release_required = (
        plasticity_gap >= 0.35
        and present_drift_risk >= 0.60
    )

    collapse_override = (
        present_forecast_class == "COLLAPSE_TRAJECTORY"
        or present_arrival_score <= 0.30
    )

    lawful_update = (
        present_forecast_class in {
            "LAWFUL_DETOUR",
            "HIGH_SURVIVABILITY",
            "MODERATE_SURVIVABILITY",
        }
        and present_drift_risk <= 0.35
        and present_coherence >= 0.65
    )

    if collapse_override and habit_pressure >= 0.50:
        plasticity_class = "HABIT_RELEASE_REQUIRED"
        action = "RELEASE_HABIT_AUTHORITY"
        authority_effect = "AUTHORITY_DECAY"
        admitted = False
        reason = "Prior habit authority conflicts with present lawful arrival."

    elif release_required:
        plasticity_class = "HABIT_RELEASE_REQUIRED"
        action = "RELEASE_HABIT_AUTHORITY"
        authority_effect = "AUTHORITY_DECAY"
        admitted = False
        reason = "Habit pressure exceeds present coherence under drift risk."

    elif lawful_update:
        plasticity_class = "HABIT_ADAPTED"
        action = "UPDATE_HABIT_WITH_PRESENT_ADMISSIBILITY"
        authority_effect = "AUTHORITY_RECALIBRATION"
        admitted = True
        reason = "Habit can adapt because present movement preserves lawful arrival."

    elif present_coherence >= 0.55:
        plasticity_class = "HABIT_WATCH"
        action = "BOUND_HABIT_AND_MONITOR"
        authority_effect = "AUTHORITY_LIMITED"
        admitted = True
        reason = "Habit remains partially useful but may not govern execution."

    else:
        plasticity_class = "HABIT_UNSTABLE"
        action = "REORIENT_BEFORE_REUSE"
        authority_effect = "AUTHORITY_WEAKENING"
        admitted = False
        reason = "Habit lacks sufficient present coherence."

    return {
        "constraint_score": round(constraint_score, 4),
        "adaptation_score": round(adaptation_score, 4),
        "forecast_score": round(forecast_score, 4),
        "dependency_risk": round(dependency_risk, 4),
        "present_coherence": present_coherence,
        "habit_pressure": habit_pressure,
        "plasticity_gap": plasticity_gap,
        "release_required": release_required,
        "collapse_override": collapse_override,
        "lawful_update": lawful_update,
        "plasticity_class": plasticity_class,
        "action": action,
        "authority_effect": authority_effect,
        "admitted": admitted,
        "reason": reason,
    }


def run_manual():
    print("\n==============================")
    print("HABIT PLASTICITY AUDIT")
    print("==============================")

    habit_name = input("Habit / route / pattern name: ").strip()

    prior_success_rate = numeric_input(
        "Prior success rate 0.0–1.0: ",
        default=0.5,
    )

    prior_authority = numeric_input(
        "Prior authority 0.0–1.0: ",
        default=0.5,
    )

    present_arrival_score = numeric_input(
        "Present arrival score 0.0–1.0: ",
        default=0.5,
    )

    present_drift_risk = numeric_input(
        "Present drift risk 0.0–1.0: ",
        default=0.5,
    )

    present_constraint = choose(
        "Present constraint pressure",
        ["LOW", "MODERATE", "HIGH", "CRITICAL"],
    )

    present_adaptation = choose(
        "Present adaptation capacity",
        ["FLEXIBLE", "BOUNDED", "RIGID", "NONE"],
    )

    present_forecast_class = choose(
        "Present forecast class",
        [
            "HIGH_SURVIVABILITY",
            "LAWFUL_DETOUR",
            "MODERATE_SURVIVABILITY",
            "LOW_SURVIVABILITY",
            "COLLAPSE_TRAJECTORY",
        ],
    )

    habit_dependency = choose(
        "Habit dependency",
        ["LOW", "MODERATE", "HIGH", "ABSOLUTE"],
    )

    result = classify_habit_plasticity(
        habit_name,
        prior_success_rate,
        prior_authority,
        present_arrival_score,
        present_drift_risk,
        present_constraint,
        present_adaptation,
        present_forecast_class,
        habit_dependency,
    )

    record = {
        "timestamp": now(),
        "habit_name": habit_name,
        "prior_success_rate": prior_success_rate,
        "prior_authority": prior_authority,
        "present_arrival_score": present_arrival_score,
        "present_drift_risk": present_drift_risk,
        "present_constraint": present_constraint,
        "present_adaptation": present_adaptation,
        "present_forecast_class": present_forecast_class,
        "habit_dependency": habit_dependency,
        **result,
        "rule_19": "Habit may guide but may not govern.",
        "identity_rule": "I* remains invariant. State trajectory may adapt.",
        "arrival_rule": "The first principle is arriving alive.",
    }

    write_jsonl(OUTPUT_FILE, record)
    print_report(record)


def run_from_latest_forecast():
    latest = recent_forecast_context()

    if not latest:
        print("\nNo lawful arrival forecast record found.")
        return

    print("\nUsing latest lawful arrival forecast:")
    print("target:", latest.get("target"))
    print("forecast:", latest.get("forecast_class"))
    print("arrival score:", latest.get("arrival_score"))
    print("drift risk:", latest.get("drift_risk"))

    habit_name = input("\nHabit / route / pattern name: ").strip()

    prior_success_rate = numeric_input(
        "Prior success rate 0.0–1.0: ",
        default=0.5,
    )

    prior_authority = numeric_input(
        "Prior authority 0.0–1.0: ",
        default=0.5,
    )

    habit_dependency = choose(
        "Habit dependency",
        ["LOW", "MODERATE", "HIGH", "ABSOLUTE"],
    )

    result = classify_habit_plasticity(
        habit_name=habit_name,
        prior_success_rate=prior_success_rate,
        prior_authority=prior_authority,
        present_arrival_score=float(latest.get("arrival_score", 0.5)),
        present_drift_risk=float(latest.get("drift_risk", 0.5)),
        present_constraint=latest.get("constraint_pressure", "MODERATE"),
        present_adaptation=latest.get("adaptation_capacity", "BOUNDED"),
        present_forecast_class=latest.get("forecast_class", "LOW_SURVIVABILITY"),
        habit_dependency=habit_dependency,
    )

    record = {
        "timestamp": now(),
        "habit_name": habit_name,
        "source_forecast_target": latest.get("target"),
        "prior_success_rate": prior_success_rate,
        "prior_authority": prior_authority,
        "present_arrival_score": float(latest.get("arrival_score", 0.5)),
        "present_drift_risk": float(latest.get("drift_risk", 0.5)),
        "present_constraint": latest.get("constraint_pressure", "MODERATE"),
        "present_adaptation": latest.get("adaptation_capacity", "BOUNDED"),
        "present_forecast_class": latest.get("forecast_class", "LOW_SURVIVABILITY"),
        "habit_dependency": habit_dependency,
        **result,
        "rule_19": "Habit may guide but may not govern.",
        "identity_rule": "I* remains invariant. State trajectory may adapt.",
        "arrival_rule": "The first principle is arriving alive.",
    }

    write_jsonl(OUTPUT_FILE, record)
    print_report(record)


def run_demo():
    print("\n==============================")
    print("HABIT PLASTICITY DEMO")
    print("==============================")
    print("Scenario: North worked before, but current conditions require correction.")

    result = classify_habit_plasticity(
        habit_name="Old north-only rule",
        prior_success_rate=0.95,
        prior_authority=0.90,
        present_arrival_score=0.25,
        present_drift_risk=1.0,
        present_constraint="CRITICAL",
        present_adaptation="NONE",
        present_forecast_class="COLLAPSE_TRAJECTORY",
        habit_dependency="ABSOLUTE",
    )

    record = {
        "timestamp": now(),
        "habit_name": "Old north-only rule",
        "prior_success_rate": 0.95,
        "prior_authority": 0.90,
        "present_arrival_score": 0.25,
        "present_drift_risk": 1.0,
        "present_constraint": "CRITICAL",
        "present_adaptation": "NONE",
        "present_forecast_class": "COLLAPSE_TRAJECTORY",
        "habit_dependency": "ABSOLUTE",
        **result,
        "rule_19": "Habit may guide but may not govern.",
        "identity_rule": "I* remains invariant. State trajectory may adapt.",
        "arrival_rule": "The first principle is arriving alive.",
    }

    write_jsonl(OUTPUT_FILE, record)
    print_report(record)


def print_report(record):
    print("\n==============================")
    print("HABIT PLASTICITY REPORT")
    print("==============================")
    print("habit:", record.get("habit_name"))
    print("prior success:", record.get("prior_success_rate"))
    print("prior authority:", record.get("prior_authority"))
    print("present arrival:", record.get("present_arrival_score"))
    print("present drift risk:", record.get("present_drift_risk"))
    print("present constraint:", record.get("present_constraint"))
    print("present adaptation:", record.get("present_adaptation"))
    print("present forecast:", record.get("present_forecast_class"))
    print("habit dependency:", record.get("habit_dependency"))
    print("present coherence:", record.get("present_coherence"))
    print("habit pressure:", record.get("habit_pressure"))
    print("plasticity gap:", record.get("plasticity_gap"))
    print("plasticity class:", record.get("plasticity_class"))
    print("action:", record.get("action"))
    print("authority effect:", record.get("authority_effect"))
    print("admitted:", record.get("admitted"))
    print("reason:", record.get("reason"))

    print("\nRULE 19:")
    print("Habit memory may guide.")
    print("Habit memory may not govern.")
    print("No scar sovereignty.")
    print("No habit sovereignty.")
    print("Present admissibility remains required.")
    print("I* remains invariant.")


def summarize():
    records = load_jsonl(OUTPUT_FILE)

    if not records:
        print("\nNo habit plasticity records found.")
        return

    counts = {}

    for record in records:
        cls = record.get("plasticity_class", "UNKNOWN")
        counts[cls] = counts.get(cls, 0) + 1

    print("\n==============================")
    print("HABIT PLASTICITY SUMMARY")
    print("==============================")
    print("records:", len(records))

    for key in [
        "HABIT_ADAPTED",
        "HABIT_WATCH",
        "HABIT_UNSTABLE",
        "HABIT_RELEASE_REQUIRED",
    ]:
        print(key + ":", counts.get(key, 0))

    print("\n--- RECENT HABIT RECORDS ---")
    for record in records[-10:]:
        print("\nhabit:", record.get("habit_name"))
        print("class:", record.get("plasticity_class"))
        print("action:", record.get("action"))
        print("effect:", record.get("authority_effect"))
        print("reason:", record.get("reason"))


def main():
    while True:
        print("\n==============================")
        print("STANDING STATE HABIT PLASTICITY")
        print("==============================")
        print("1. Run manual habit audit")
        print("2. Use latest lawful arrival forecast")
        print("3. Demo old habit release")
        print("4. Summary")
        print("5. Exit")

        choice = input("Select > ").strip()

        if choice == "1":
            run_manual()
        elif choice == "2":
            run_from_latest_forecast()
        elif choice == "3":
            run_demo()
        elif choice == "4":
            summarize()
        elif choice == "5":
            print("Habit plasticity closed.")
            break
        else:
            print("Invalid selection.")


if __name__ == "__main__":
    main()
