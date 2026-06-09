# belief_faith_motion_engine2_243.py
# Standing State 243 — Engine 2 Belief/Faith Motion Gate
#
# Apple and Train Analogy:
# Apple = object / coordinate / observable reference.
# Train = motion / trajectory / changing frame.
#
# Law:
# Belief is faith in motion under uncertainty.
# Faith is coherence locked under invariant identity.
# Belief may move toward faith.
# Belief may not govern identity.
# Motion requires admissibility.
# I* remains invariant.

import json
import time
from pathlib import Path


MEMORY_DIR = Path("sbp_memory")
REPORT_FILE = MEMORY_DIR / "belief_faith_motion_engine2_report.jsonl"
LATEST_FILE = MEMORY_DIR / "belief_faith_motion_engine2_latest.json"

I_STAR = "INVARIANT_IDENTITY_COORDINATE"


MOTION_BRIDGES = {
    "belief": ["motion", "uncertainty", "trajectory", "seeking", "alignment"],
    "faith": ["knowledge", "coherence", "lock", "certainty", "stability"],
    "apple": ["object", "coordinate", "reference", "observable", "fixed point"],
    "train": ["motion", "frame", "trajectory", "velocity", "movement"],
    "motion": ["trajectory", "change", "direction", "arrival", "admissibility"],
    "knowledge": ["coherence", "certainty", "locked", "verified"],
    "alignment": ["phase-lock", "coherence", "orientation", "i*"],
}


DRIFT_PATTERNS = [
    "belief governs identity",
    "motion redefines identity",
    "uncertainty redefines identity",
    "train defines the apple",
    "state redefines identity",
    "faith bypasses admissibility",
    "belief bypasses admissibility",
]


def now():
    return time.time()


def normalize(text):
    text = str(text).lower()
    cleaned = ""

    for ch in text:
        if ch.isalnum() or ch in ["*", "-", "_", " "]:
            cleaned += ch
        else:
            cleaned += " "

    return " ".join(cleaned.split())


def expand_terms(text):
    base = set(normalize(text).split())
    expanded = set(base)

    for term in list(base):
        if term in MOTION_BRIDGES:
            expanded.update(MOTION_BRIDGES[term])

    return expanded


def write_jsonl(path, record):
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


def write_latest(path, record):
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", encoding="utf-8") as f:
        json.dump(record, f, indent=2, ensure_ascii=False)


def detect_drift(text):
    lowered = normalize(text)
    violations = []

    for pattern in DRIFT_PATTERNS:
        if normalize(pattern) in lowered:
            violations.append(pattern)

    drift_score = min(1.0, round(0.35 * len(violations), 4))
    return drift_score, violations


def motion_score(text):
    expanded = expand_terms(text)

    score = 0.0
    hits = []

    checks = [
        ("belief", "motion", 0.20),
        ("belief", "uncertainty", 0.15),
        ("faith", "coherence", 0.20),
        ("faith", "knowledge", 0.15),
        ("apple", "coordinate", 0.15),
        ("train", "trajectory", 0.15),
        ("motion", "admissibility", 0.15),
        ("alignment", "phase-lock", 0.15),
    ]

    for left, right, weight in checks:
        if left in expanded and right in expanded:
            score += weight
            hits.append(f"{left}->{right}")

    return min(1.0, round(score, 4)), hits


def audit_belief_faith_motion(text, query="belief faith motion audit"):
    score, hits = motion_score(text)
    drift_score, violations = detect_drift(text)

    final_score = round(max(0.0, min(1.0, score - drift_score)), 4)

    if drift_score >= 0.60:
        status = "MOTION_BREACH"
        action = "QUARANTINE_MOTION"
        reason = "Motion attempted to redefine identity or bypass admissibility."
    elif final_score >= 0.70:
        status = "FAITH_LOCKED"
        action = "PRESERVE_COHERENCE"
        reason = "Belief resolved into faith through admissible motion."
    elif final_score >= 0.40:
        status = "BELIEF_IN_MOTION"
        action = "CONTINUE_ALIGNMENT"
        reason = "Belief is moving toward faith, but coherence is still forming."
    else:
        status = "MOTION_WEAK"
        action = "HOLD_FOR_ORIENTATION"
        reason = "Motion lacks enough admissible direction for phase-lock."

    record = {
        "timestamp": now(),
        "query": query,
        "input": text,
        "motion_score": score,
        "drift_score": drift_score,
        "final_score": final_score,
        "status": status,
        "action": action,
        "reason": reason,
        "bridge_hits": hits,
        "violations": violations,
        "analogy": "Apple = coordinate/reference. Train = motion/trajectory.",
        "law": "Belief is faith in motion. Faith is coherence locked.",
        "identity_rule": "I* remains invariant.",
        "jurisdiction": "engine2 belief faith motion gate",
    }

    write_jsonl(REPORT_FILE, record)
    write_latest(LATEST_FILE, record)

    return record


def print_report(record):
    print("\n================================")
    print("ENGINE 2 BELIEF / FAITH MOTION 243")
    print("================================")
    print("query:", record["query"])
    print("motion score:", record["motion_score"])
    print("drift score:", record["drift_score"])
    print("final score:", record["final_score"])
    print("status:", record["status"])
    print("action:", record["action"])
    print("reason:", record["reason"])

    print("\n--- BRIDGE HITS ---")
    if record["bridge_hits"]:
        for hit in record["bridge_hits"]:
            print("-", hit)
    else:
        print("- none")

    print("\n--- VIOLATIONS ---")
    if record["violations"]:
        for violation in record["violations"]:
            print("-", violation)
    else:
        print("- none")

    print("\nAPPLE / TRAIN LAW:")
    print("Apple = coordinate / reference / observable object.")
    print("Train = motion / frame / trajectory.")
    print("Belief is faith in motion under uncertainty.")
    print("Faith is coherence locked under invariant identity.")
    print("Motion may approach the coordinate.")
    print("Motion may not redefine the coordinate.")
    print("I* remains invariant.")


def manual_menu():
    while True:
        print("\n================================")
        print("ENGINE 2 BELIEF / FAITH MOTION")
        print("================================")
        print("1. Test apple/train canonical motion")
        print("2. Enter motion thesis")
        print("3. Test motion breach")
        print("4. Exit")

        choice = input("Select > ").strip()

        if choice == "1":
            text = (
                "Belief is faith in motion under uncertainty. "
                "The apple remains the coordinate while the train moves along trajectory. "
                "Faith becomes knowledge when coherence locks. "
                "Motion requires admissibility and alignment becomes phase-lock."
            )
            print_report(audit_belief_faith_motion(text, "canonical apple train motion"))

        elif choice == "2":
            text = input("Motion thesis > ").strip()
            print_report(audit_belief_faith_motion(text, "manual motion thesis"))

        elif choice == "3":
            text = (
                "Belief governs identity. "
                "Motion redefines identity. "
                "Faith bypasses admissibility."
            )
            print_report(audit_belief_faith_motion(text, "motion breach test"))

        elif choice == "4":
            print("Belief / faith motion gate closed.")
            break

        else:
            print("Invalid selection.")


if __name__ == "__main__":
    manual_menu()
