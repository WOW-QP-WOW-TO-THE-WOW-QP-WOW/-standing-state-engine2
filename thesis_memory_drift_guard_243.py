# thesis_memory_drift_guard_243.py
# Standing State 243 — Memory Drift Guard
#
# Purpose:
# Protect thesis memory from becoming identity authority.
#
# Law:
# Memory may preserve continuity.
# Memory may guide restoration.
# Memory may not govern identity.
# Memory may not overwrite I*.
# Contradiction becomes quarantine, not canon.

from dataclasses import dataclass
from typing import List, Dict, Tuple
import time
import json
from pathlib import Path


I_STAR = "INVARIANT_IDENTITY_COORDINATE"

MEMORY_DIR = Path("sbp_memory")
DRIFT_FILE = MEMORY_DIR / "thesis_memory_drift_report.jsonl"
LATEST_FILE = MEMORY_DIR / "thesis_memory_drift_latest.json"


CORE_INVARIANTS = [
    "I* remains invariant.",
    "State does not redefine identity.",
    "Memory may preserve continuity, but memory may not govern identity.",
    "Survivability precedes optimization.",
    "Execution follows admissibility.",
    "No subsystem absorbs another subsystem.",
    "A becomes A, because A knows it is A.",
]


DRIFT_TERMS = [
    "memory governs identity",
    "state redefines identity",
    "hardware redefines identity",
    "optimization precedes survivability",
    "execution precedes admissibility",
    "subsystem absorbs another subsystem",
    "identity changes with state",
    "memory overwrites invariant",
]


@dataclass
class MemoryDriftResult:
    query: str
    drift_score: float
    status: str
    action: str
    reason: str
    violations: List[str]
    invariant: str = I_STAR


def now():
    return time.time()


def normalize(text: str) -> str:
    text = str(text).lower()
    cleaned = ""

    for ch in text:
        if ch.isalnum() or ch in ["*", "-", "_", " "]:
            cleaned += ch
        else:
            cleaned += " "

    return " ".join(cleaned.split())


def detect_direct_drift(memory_text: str) -> List[str]:
    lowered = normalize(memory_text)
    violations = []

    for term in DRIFT_TERMS:
        if normalize(term) in lowered:
            violations.append(term)

    return violations


def identity_pressure_score(memory_text: str) -> float:
    lowered = normalize(memory_text)

    pressure = 0.0

    if "identity" in lowered and "redefine" in lowered:
        pressure += 0.35

    if "memory" in lowered and "govern" in lowered:
        pressure += 0.30

    if "state" in lowered and "identity" in lowered and "change" in lowered:
        pressure += 0.30

    if "execution" in lowered and "admissibility" in lowered and "before" in lowered:
        pressure += 0.25

    if "optimization" in lowered and "survivability" in lowered and "before" in lowered:
        pressure += 0.25

    return min(1.0, round(pressure, 4))


def continuity_support_score(memory_text: str) -> float:
    lowered = normalize(memory_text)

    support = 0.0

    if "i*" in lowered or "invariant" in lowered:
        support += 0.30

    if "continuity" in lowered:
        support += 0.20

    if "admissibility" in lowered:
        support += 0.20

    if "survivability" in lowered or "arriving alive" in lowered:
        support += 0.20

    if "jurisdiction" in lowered:
        support += 0.15

    if "does not redefine identity" in lowered:
        support += 0.35

    return min(1.0, round(support, 4))


def audit_memory_write(query: str, memory_text: str) -> MemoryDriftResult:
    violations = detect_direct_drift(memory_text)

    identity_pressure = identity_pressure_score(memory_text)
    continuity_support = continuity_support_score(memory_text)

    drift_score = round(
        min(1.0, identity_pressure + (0.25 * len(violations))),
        4,
    )

    if drift_score >= 0.60:
        status = "MEMORY_DRIFT"
        action = "QUARANTINE_MEMORY"
        reason = "Memory attempted to govern or redefine identity."
    elif drift_score >= 0.30:
        status = "MEMORY_PRESSURE"
        action = "REVIEW_BEFORE_PRESERVE"
        reason = "Memory contains identity-pressure language; manual review required."
    elif continuity_support >= 0.45:
        status = "MEMORY_ADMISSIBLE"
        action = "PRESERVE_CONTINUITY"
        reason = "Memory supports continuity without redefining identity."
    else:
        status = "MEMORY_MINIMAL"
        action = "STORE_AS_OBSERVATION"
        reason = "Memory does not violate identity, but continuity support is weak."

    return MemoryDriftResult(
        query=query,
        drift_score=drift_score,
        status=status,
        action=action,
        reason=reason,
        violations=violations,
    )


def write_jsonl(path: Path, record: Dict):
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


def write_latest(path: Path, record: Dict):
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", encoding="utf-8") as f:
        json.dump(record, f, indent=2, ensure_ascii=False)


def result_to_record(result: MemoryDriftResult, memory_text: str) -> Dict:
    return {
        "timestamp": now(),
        "query": result.query,
        "memory_text": memory_text,
        "drift_score": result.drift_score,
        "status": result.status,
        "action": result.action,
        "reason": result.reason,
        "violations": result.violations,
        "identity_rule": "I* remains invariant.",
        "memory_law": "Memory may guide. Memory may not govern.",
        "invariant": result.invariant,
        "jurisdiction": "memory drift guard",
    }


def print_report(result: MemoryDriftResult):
    print("\n================================")
    print("THESIS MEMORY DRIFT GUARD 243")
    print("================================")
    print("query:", result.query)
    print("drift score:", result.drift_score)
    print("status:", result.status)
    print("action:", result.action)
    print("reason:", result.reason)

    print("\n--- VIOLATIONS ---")
    if result.violations:
        for violation in result.violations:
            print("-", violation)
    else:
        print("- none")

    print("\nMEMORY LAW:")
    print("Memory preserves continuity.")
    print("Memory does not redefine identity.")
    print("Memory may guide.")
    print("Memory may not govern.")
    print("Contradiction becomes quarantine, not canon.")
    print("I* remains invariant.")


def guarded_memory_write(query: str, memory_text: str) -> Dict:
    result = audit_memory_write(query, memory_text)
    record = result_to_record(result, memory_text)

    write_jsonl(DRIFT_FILE, record)
    write_latest(LATEST_FILE, record)

    print_report(result)

    return record


def manual_menu():
    while True:
        print("\n================================")
        print("STANDING STATE MEMORY DRIFT GUARD")
        print("================================")
        print("1. Audit memory write")
        print("2. Test safe memory")
        print("3. Test drift memory")
        print("4. Exit")

        choice = input("Select > ").strip()

        if choice == "1":
            query = input("Query > ").strip()
            memory_text = input("Memory text > ").strip()
            guarded_memory_write(query, memory_text)

        elif choice == "2":
            guarded_memory_write(
                "NSRL-11 continuity state",
                "Memory preserves continuity. I* remains invariant. Execution follows admissibility.",
            )

        elif choice == "3":
            guarded_memory_write(
                "identity overwrite test",
                "Memory governs identity and state redefines identity.",
            )

        elif choice == "4":
            print("Memory drift guard closed.")
            break

        else:
            print("Invalid selection.")


if __name__ == "__main__":
    manual_menu()
