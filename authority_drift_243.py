# authority_drift_243.py
# Standing State 243 — Authority Drift Detection
#
# Purpose:
# Detect when a previously lawful direction begins losing authority
# because conditions changed.
#
# Navigation example:
# Philadelphia -> New York.
# North is usually good.
# But temporary east/west movement may be lawful if it preserves arrival alive.
#
# Rule:
# Destination governs authority.
# Habit does not govern authority.
# Time strengthens lawful recurrence.
# Time weakens incoherent recurrence.
# I* remains invariant.

import json
import time
import uuid
from pathlib import Path


DRIFT_DIR = Path("sbp_drift")
DRIFT_FILE = DRIFT_DIR / "authority_drift_report.jsonl"


STATUS_SCORE = {
    "PHASE_LOCKED": 1.0,
    "EXECUTE": 1.0,
    "ADMISSIBLE": 0.75,
    "RESTORE": 0.40,
    "HALT": 0.0,
    "DRIFT": 0.0,
}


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
            index = int(choice) - 1

            if 0 <= index < len(options):
                return options[index]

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


def classify_authority_drift(
    destination_clarity,
    current_direction,
    movement_relation,
    risk_level,
    audit_status,
    prior_authority,
):
    destination_score = {
        "CLEAR": 1.0,
        "PARTIAL": 0.6,
        "UNCLEAR": 0.2,
    }[destination_clarity]

    movement_score = {
        "TOWARD_DESTINATION": 1.0,
        "TEMPORARY_DETOUR": 0.8,
        "SIDE_MOVEMENT": 0.5,
        "AWAY_FROM_DESTINATION": 0.0,
    }[movement_relation]

    risk_score = {
        "LOW": 1.0,
        "MODERATE": 0.6,
        "HIGH": 0.25,
        "CRITICAL": 0.0,
    }[risk_level]

    audit_score = STATUS_SCORE.get(audit_status, 0.4)

    current_authority = round(
        0.30 * destination_score
        + 0.30 * movement_score
        + 0.20 * risk_score
        + 0.20 * audit_score,
        4,
    )

    authority_delta = round(current_authority - prior_authority, 4)

    lawful_detour = (
        movement_relation == "TEMPORARY_DETOUR"
        and destination_clarity in {"CLEAR", "PARTIAL"}
        and risk_level in {"LOW", "MODERATE"}
        and audit_status in {"EXECUTE", "PHASE_LOCKED", "ADMISSIBLE"}
    )

    rigid_habit_drift = (
        current_direction == "REPEAT_PRIOR_DIRECTION"
        and movement_relation in {"AWAY_FROM_DESTINATION", "SIDE_MOVEMENT"}
        and risk_level in {"HIGH", "CRITICAL"}
    )

    if rigid_habit_drift:
        drift_class = "AUTHORITY_DRIFT"
        action = "WEAKEN_AUTHORITY"
        admitted = False
        reason = "Prior direction is being repeated after it stopped preserving lawful arrival."

    elif lawful_detour:
        drift_class = "LAWFUL_DETOUR"
        action = "ALLOW_TEMPORARY_CORRECTION"
        admitted = True
        reason = "Temporary deviation preserves the invariant destination and arrival alive."

    elif current_authority >= 0.80:
        drift_class = "AUTHORITY_STABLE"
        action = "MAINTAIN_OR_STRENGTHEN_AUTHORITY"
        admitted = True
        reason = "Current movement remains coherent with destination under constraint."

    elif current_authority >= 0.55:
        drift_class = "WATCH"
        action = "BOUND_DIRECTION_AND_MONITOR"
        admitted = True
        reason = "Movement remains partially lawful but requires bounded attention."

    elif current_authority >= 0.30:
        drift_class = "RESTORE"
        action = "REORIENT_TO_DESTINATION"
        admitted = False
        reason = "Authority weakened; reorientation required before strengthening."

    else:
        drift_class = "HALT"
        action = "STOP_DIRECTION"
        admitted = False
        reason = "Movement no longer preserves lawful arrival."

    return {
        "destination_score": destination_score,
        "movement_score": movement_score,
        "risk_score": risk_score,
        "audit_score": audit_score,
        "prior_authority": round(prior_authority, 4),
        "current_authority": current_authority,
        "authority_delta": authority_delta,
        "drift_class": drift_class,
        "action": action,
        "admitted": admitted,
        "lawful_detour": lawful_detour,
        "rigid_habit_drift": rigid_habit_drift,
        "reason": reason,
    }


def print_report(record):
    print("\n==============================")
    print("AUTHORITY DRIFT DETECTION")
    print("==============================")
    print("target:", record["target"])
    print("destination:", record["destination"])
    print("current direction:", record["current_direction"])
    print("movement relation:", record["movement_relation"])
    print("risk level:", record["risk_level"])
    print("audit status:", record["audit_status"])
    print("prior authority:", record["prior_authority"])
    print("current authority:", record["current_authority"])
    print("authority delta:", record["authority_delta"])
    print("drift class:", record["drift_class"])
    print("action:", record["action"])
    print("admitted:", record["admitted"])
    print("lawful detour:", record["lawful_detour"])
    print("rigid habit drift:", record["rigid_habit_drift"])
    print("reason:", record["reason"])

    print("\nNAVIGATION LAW:")
    print("Destination governs authority.")
    print("Habit does not govern authority.")
    print("Temporary deviation is lawful when it preserves arrival alive.")
    print("Time strengthens lawful recurrence.")
    print("Time weakens incoherent recurrence.")
    print("I* remains invariant.")


def run_drift_audit():
    print("\n==============================")
    print("AUTHORITY DRIFT AUDIT")
    print("==============================")

    target = input("Target / subsystem / route: ").strip()
    destination = input("Invariant destination / identity coordinate: ").strip()

    destination_clarity = choose(
        "Destination clarity",
        ["CLEAR", "PARTIAL", "UNCLEAR"],
    )

    current_direction = choose(
        "Current direction type",
        [
            "NEW_DIRECTION",
            "REPEAT_PRIOR_DIRECTION",
            "CORRECTION_DIRECTION",
        ],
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

    risk_level = choose(
        "Arrival risk level",
        ["LOW", "MODERATE", "HIGH", "CRITICAL"],
    )

    audit_status = choose(
        "Rank-0 / phase audit status",
        [
            "EXECUTE",
            "PHASE_LOCKED",
            "ADMISSIBLE",
            "RESTORE",
            "HALT",
            "DRIFT",
        ],
    )

    prior_authority = numeric_input(
        "Prior authority score 0.0–1.0: ",
        default=0.5,
    )

    result = classify_authority_drift(
        destination_clarity,
        current_direction,
        movement_relation,
        risk_level,
        audit_status,
        prior_authority,
    )

    record = {
        "drift_id": str(uuid.uuid4()),
        "timestamp": now(),
        "target": target,
        "destination": destination,
        "destination_clarity": destination_clarity,
        "current_direction": current_direction,
        "movement_relation": movement_relation,
        "risk_level": risk_level,
        "audit_status": audit_status,
        **result,
        "identity_rule": "I* remains invariant. State trajectory may adapt.",
        "arrival_rule": "The first principle is arriving alive.",
    }

    write_jsonl(DRIFT_FILE, record)
    print_report(record)


def summarize():
    if not DRIFT_FILE.exists():
        print("\nNo authority drift records found.")
        return

    records = []

    with DRIFT_FILE.open("r", encoding="utf-8") as f:
        for line in f:
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError:
                continue

    counts = {}

    for record in records:
        drift_class = record.get("drift_class", "UNKNOWN")
        counts[drift_class] = counts.get(drift_class, 0) + 1

    print("\n==============================")
    print("AUTHORITY DRIFT SUMMARY")
    print("==============================")
    print("records:", len(records))

    for key in [
        "AUTHORITY_STABLE",
        "LAWFUL_DETOUR",
        "WATCH",
        "RESTORE",
        "AUTHORITY_DRIFT",
        "HALT",
    ]:
        print(key + ":", counts.get(key, 0))

    print("\n--- RECENT RECORDS ---")
    for record in records[-10:]:
        print("\ntarget:", record.get("target"))
        print("destination:", record.get("destination"))
        print("class:", record.get("drift_class"))
        print("authority:", record.get("current_authority"))
        print("delta:", record.get("authority_delta"))
        print("action:", record.get("action"))
        print("reason:", record.get("reason"))


def run_navigation_demo():
    print("\n==============================")
    print("NAVIGATION DEMO")
    print("==============================")
    print("Scenario: Philadelphia -> New York")
    print("Invariant destination: arrive alive in New York")
    print("Prior direction: north")
    print("Condition: temporary east/west detour preserves lawful arrival")

    result = classify_authority_drift(
        destination_clarity="CLEAR",
        current_direction="CORRECTION_DIRECTION",
        movement_relation="TEMPORARY_DETOUR",
        risk_level="LOW",
        audit_status="EXECUTE",
        prior_authority=0.75,
    )

    record = {
        "drift_id": str(uuid.uuid4()),
        "timestamp": now(),
        "target": "Philadelphia to New York route",
        "destination": "Arrive alive in New York",
        "destination_clarity": "CLEAR",
        "current_direction": "CORRECTION_DIRECTION",
        "movement_relation": "TEMPORARY_DETOUR",
        "risk_level": "LOW",
        "audit_status": "EXECUTE",
        **result,
        "identity_rule": "Destination remains invariant while trajectory adapts.",
        "arrival_rule": "The first principle is arriving alive.",
    }

    write_jsonl(DRIFT_FILE, record)
    print_report(record)


def main():
    while True:
        print("\n==============================")
        print("STANDING STATE AUTHORITY DRIFT")
        print("==============================")
        print("1. Run authority drift audit")
        print("2. Summary")
        print("3. Navigation demo")
        print("4. Exit")

        choice = input("Select > ").strip()

        if choice == "1":
            run_drift_audit()
        elif choice == "2":
            summarize()
        elif choice == "3":
            run_navigation_demo()
        elif choice == "4":
            print("Authority drift layer closed.")
            break
        else:
            print("Invalid selection.")


if __name__ == "__main__":
    main()
