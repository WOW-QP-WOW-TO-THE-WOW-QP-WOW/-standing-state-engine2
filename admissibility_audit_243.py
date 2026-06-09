# admissibility_audit_243.py
# Standing State 243 — Rank-0 Admissibility Audit
#
# Purpose:
# Fast-path diagnostic surface before deeper computation.
#
# Rule:
# Nothing gains authority unless it remains coherent under constraint.
#
# Outputs:
# HALT       — trajectory non-admissible
# RESTORE    — correction only
# ADMISSIBLE — may enter deeper audit
# EXECUTE    — may strengthen authority
#
# Core condition:
# Delta > rho under rising tau means collapse trajectory.

import json
import time
import uuid
from pathlib import Path


AUDIT_DIR = Path("sbp_audit")
AUDIT_FILE = AUDIT_DIR / "admissibility_audit_report.jsonl"


SCORES = {
    "HOLDS": 1.0,
    "STRAINED": 0.5,
    "FAILED": 0.0,
    "STABLE": 1.0,
    "COMPOUNDING": 0.5,
    "ACCELERATING": 0.0,
    "SUFFICIENT": 1.0,
    "MARGINAL": 0.5,
    "ZERO": 0.0,
    "FLAT": 1.0,
    "RISING": 0.5,
    "SPIKING": 0.0,
}


def now():
    return time.time()


def write_jsonl(path, record):
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


def choose(prompt, options):
    print("\n" + prompt)

    for i, option in enumerate(options, start=1):
        print(f"{i}. {option}")

    choice = input("Select > ").strip()

    try:
        idx = int(choice) - 1
        return options[idx]
    except Exception:
        return options[-1]


def classify_audit(word_reality, narrative_debt, repair_bandwidth, constraint_torque):
    W = SCORES[word_reality]
    D = SCORES[narrative_debt]
    R = SCORES[repair_bandwidth]
    T = SCORES[constraint_torque]

    audit_strength = round(
        0.30 * W
        + 0.25 * D
        + 0.25 * R
        + 0.20 * T,
        4,
    )

    collapse_condition = (
        narrative_debt in {"COMPOUNDING", "ACCELERATING"}
        and repair_bandwidth == "ZERO"
        and constraint_torque in {"RISING", "SPIKING"}
    )

    severe_depeg = (
        word_reality == "FAILED"
        and narrative_debt == "ACCELERATING"
    )

    if collapse_condition or severe_depeg:
        return {
            "audit_strength": audit_strength,
            "collapse_condition": True,
            "status": "HALT",
            "action": "DO_NOT_EXECUTE",
            "authority_gain": False,
            "reason": "Delta exceeds repair bandwidth under rising constraint torque.",
        }

    if audit_strength < 0.30:
        status = "HALT"
        action = "DO_NOT_EXECUTE"
        authority_gain = False
        reason = "System is below admissibility threshold."

    elif audit_strength < 0.55:
        status = "RESTORE"
        action = "CORRECTION_ONLY"
        authority_gain = False
        reason = "System has partial coherence but requires repair before execution."

    elif audit_strength < 0.80:
        status = "ADMISSIBLE"
        action = "ENTER_DEEPER_AUDIT"
        authority_gain = False
        reason = "System may enter deeper audit but may not yet strengthen authority."

    else:
        status = "EXECUTE"
        action = "ALLOW_AUTHORITY_STRENGTHENING"
        authority_gain = True
        reason = "System remains coherent under constraint."

    return {
        "audit_strength": audit_strength,
        "collapse_condition": False,
        "status": status,
        "action": action,
        "authority_gain": authority_gain,
        "reason": reason,
    }


def print_report(record):
    print("\n==============================")
    print("STANDING STATE ADMISSIBILITY AUDIT")
    print("==============================")
    print("target:", record["target"])
    print("word reality:", record["word_reality"])
    print("narrative debt:", record["narrative_debt"])
    print("repair bandwidth:", record["repair_bandwidth"])
    print("constraint torque:", record["constraint_torque"])
    print("audit strength:", record["audit_strength"])
    print("collapse condition:", record["collapse_condition"])
    print("status:", record["status"])
    print("action:", record["action"])
    print("authority gain:", record["authority_gain"])
    print("reason:", record["reason"])

    print("\nFINAL DETERMINATION:")
    if record["status"] == "EXECUTE":
        print("This system is admissible under the Standing State because its representations remain coherent under constraint.")
    elif record["status"] == "ADMISSIBLE":
        print("This system is admissible for deeper audit but not yet authorized for authority strengthening.")
    elif record["status"] == "RESTORE":
        print("This system requires restoration before execution.")
    else:
        print("This system is not admissible under the Standing State because its representations do not remain coherent under constraint.")

    print("\nRANK-0 LAW:")
    print("Nothing gains authority unless it remains coherent under constraint.")
    print("Time may strengthen lawful recurrence.")
    print("Time may not author identity.")
    print("I* remains invariant.")


def run_audit():
    print("\n==============================")
    print("RANK-0 ADMISSIBILITY AUDIT")
    print("==============================")

    target = input("Target system / thesis / artifact: ").strip()

    word_reality = choose(
        "Word–Reality Symmetry (W = R)",
        ["HOLDS", "STRAINED", "FAILED"],
    )

    narrative_debt = choose(
        "Narrative Debt Delta",
        ["STABLE", "COMPOUNDING", "ACCELERATING"],
    )

    repair_bandwidth = choose(
        "Repair Bandwidth rho",
        ["SUFFICIENT", "MARGINAL", "ZERO"],
    )

    constraint_torque = choose(
        "Constraint Torque tau",
        ["FLAT", "RISING", "SPIKING"],
    )

    result = classify_audit(
        word_reality,
        narrative_debt,
        repair_bandwidth,
        constraint_torque,
    )

    record = {
        "audit_id": str(uuid.uuid4()),
        "timestamp": now(),
        "target": target,
        "word_reality": word_reality,
        "narrative_debt": narrative_debt,
        "repair_bandwidth": repair_bandwidth,
        "constraint_torque": constraint_torque,
        **result,
        "identity_rule": "I* remains invariant. State does not redefine identity.",
        "closure_rule": "A becomes A, because A knows it is A.",
    }

    write_jsonl(AUDIT_FILE, record)
    print_report(record)


def summarize():
    if not AUDIT_FILE.exists():
        print("\nNo audit records found.")
        return

    records = []

    with AUDIT_FILE.open("r", encoding="utf-8") as f:
        for line in f:
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError:
                continue

    counts = {}

    for record in records:
        status = record.get("status", "UNKNOWN")
        counts[status] = counts.get(status, 0) + 1

    print("\n==============================")
    print("ADMISSIBILITY AUDIT SUMMARY")
    print("==============================")
    print("records:", len(records))
    print("EXECUTE:", counts.get("EXECUTE", 0))
    print("ADMISSIBLE:", counts.get("ADMISSIBLE", 0))
    print("RESTORE:", counts.get("RESTORE", 0))
    print("HALT:", counts.get("HALT", 0))

    print("\n--- RECENT RECORDS ---")
    for record in records[-10:]:
        print("\ntarget:", record.get("target"))
        print("status:", record.get("status"))
        print("strength:", record.get("audit_strength"))
        print("action:", record.get("action"))
        print("reason:", record.get("reason"))


def main():
    while True:
        print("\n==============================")
        print("STANDING STATE RANK-0 AUDIT")
        print("==============================")
        print("1. Run admissibility audit")
        print("2. Summary")
        print("3. Exit")

        choice = input("Select > ").strip()

        if choice == "1":
            run_audit()
        elif choice == "2":
            summarize()
        elif choice == "3":
            print("Rank-0 audit closed.")
            break
        else:
            print("Invalid selection.")


if __name__ == "__main__":
    main()
