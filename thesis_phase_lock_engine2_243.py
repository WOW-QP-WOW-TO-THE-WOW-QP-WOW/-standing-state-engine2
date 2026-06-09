# thesis_phase_lock_engine2_243.py
# Standing State 243 — Engineer 2 Thesis Phase Lock
#
# Purpose:
# Verify whether multiple thesis registers remain coherent
# under one invariant identity coordinate.
#
# Law:
# Same invariant. Different jurisdictions.
# Memory may guide. Memory may not govern.
# Translation reveals continuity.
# Phase-lock preserves coherence across registers.
# I* remains invariant.

import json
import time
import argparse
from pathlib import Path

MEMORY_DIR = Path("sbp_memory")
PHASE_LOCK_FILE = MEMORY_DIR / "thesis_phase_lock_engine2_report.jsonl"
LATEST_FILE = MEMORY_DIR / "thesis_phase_lock_engine2_latest.json"
MEMORY_LATEST_FILE = MEMORY_DIR / "thesis_memory_engine2_latest.json"

I_STAR = "INVARIANT_IDENTITY_COORDINATE"

CORE_PHASE_TERMS = {
    "identity": ["i*", "invariant", "coordinate", "a", "standing"],
    "memory": ["continuity", "preserve", "recall", "guide", "non-redefinition"],
    "admissibility": ["boundary", "constraint", "execution", "lawful", "gate"],
    "survivability": ["arriving", "alive", "survive", "restore", "throttle"],
    "jurisdiction": ["domain", "role", "separation", "no absorption", "scope"],
    "coherence": ["phase", "lock", "alignment", "unity", "stable"],
}

REGISTER_EXPECTATIONS = {
    "spiritual": ["faith", "source", "sabbath", "kingdom", "crown", "prayer"],
    "structural": ["invariant", "coordinate", "admissibility", "jurisdiction", "execution"],
    "biological": ["organ", "survivability", "hardware", "throttle", "restore"],
    "mathematical": ["score", "gate", "constraint", "delta", "function", "state"],
    "governance": ["law", "boundary", "quarantine", "preserve", "audit"],
}

TRANSLATION_BRIDGES = {
    "faith": ["knowledge", "coherence", "lock", "certainty"],
    "manifestation": ["lawful", "execution", "trajectory", "projection"],
    "source": ["identity", "reference", "coordinate", "i*"],
    "alignment": ["phase", "lock", "coherence", "oriented"],
    "duality": ["state", "contrast", "deviation", "load"],
    "unity": ["phase", "lock", "coherence", "jurisdiction"],
    "rhythm": ["restoration", "cycle", "k_auto", "return"],
    "law": ["admissibility", "constraint", "boundary", "execution"],
    "prayer": ["alignment", "jurisdiction", "surrender", "identity"],
    "sabbath": ["restoration", "closure", "return", "coherence"],
}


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


def terms(text):
    return set(normalize(text).split())


def expanded_terms(text):
    base = terms(text)
    expanded = set(base)

    for term in list(base):
        if term in TRANSLATION_BRIDGES:
            expanded.update(TRANSLATION_BRIDGES[term])

    return expanded


def write_jsonl(path, record):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


def write_latest(path, record):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(record, f, indent=2, ensure_ascii=False)


def read_latest_memory():
    if not MEMORY_LATEST_FILE.exists():
        return {}

    try:
        with MEMORY_LATEST_FILE.open("r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


def register_signal(text):
    text_terms = expanded_terms(text)
    scores = {}

    for register, expected in REGISTER_EXPECTATIONS.items():
        expected_terms = set(expected)
        overlap = len(text_terms & expected_terms)
        scores[register] = round(overlap / max(1, len(expected_terms)), 4)

    dominant = max(scores.items(), key=lambda x: x[1])[0]
    return dominant, scores


def invariant_signal(text):
    text_terms = expanded_terms(text)
    hits = []

    for family, family_terms in CORE_PHASE_TERMS.items():
        if text_terms & set(family_terms):
            hits.append(family)

    score = round(len(hits) / max(1, len(CORE_PHASE_TERMS)), 4)
    return score, hits


def bridge_bonus(theses):
    joined = expanded_terms(" ".join(theses))

    bridge_pairs = [
        ("faith", "coherence"),
        ("manifestation", "execution"),
        ("source", "coordinate"),
        ("alignment", "phase"),
        ("rhythm", "restoration"),
        ("law", "admissibility"),
        ("unity", "coherence"),
        ("sabbath", "closure"),
    ]

    hits = []
    bonus = 0.0

    for left, right in bridge_pairs:
        if left in joined and right in joined:
            hits.append(f"{left}->{right}")
            bonus += 0.06

    return round(min(0.35, bonus), 4), hits


def phase_alignment_score(theses):
    if not theses:
        return 0.0, []

    results = []

    for thesis in theses:
        invariant_score, invariant_hits = invariant_signal(thesis)
        dominant_register, register_scores = register_signal(thesis)

        results.append({
            "thesis": thesis[:120],
            "invariant_score": invariant_score,
            "invariant_hits": invariant_hits,
            "dominant_register": dominant_register,
            "register_scores": register_scores,
        })

    avg_invariant = sum(r["invariant_score"] for r in results) / len(results)
    register_count = len(set(r["dominant_register"] for r in results))
    register_diversity = min(1.0, register_count / max(1, len(REGISTER_EXPECTATIONS)))

    raw_score = round((0.70 * avg_invariant) + (0.30 * register_diversity), 4)
    return raw_score, results


def drift_pressure(theses):
    joined = normalize(" ".join(theses))
    pressure = 0.0
    violations = []

    drift_patterns = [
        ("state redefines identity", 0.45),
        ("memory governs identity", 0.45),
        ("execution before admissibility", 0.35),
        ("optimization before survivability", 0.35),
        ("subsystem absorbs another subsystem", 0.35),
        ("identity changes with state", 0.45),
        ("identity is created by", 0.40),
        ("external validation defines", 0.35),
    ]

    for phrase, weight in drift_patterns:
        if normalize(phrase) in joined:
            pressure += weight
            violations.append(phrase)

    return round(min(1.0, pressure), 4), violations


def phase_lock_audit(theses, query="engine2 thesis phase lock"):
    memory_state = read_latest_memory()

    raw_phase_score, thesis_results = phase_alignment_score(theses)
    translation_bonus, bridge_hits = bridge_bonus(theses)
    drift_score, violations = drift_pressure(theses)

    memory_bonus = 0.0
    if memory_state.get("status") == "MEMORY_STABLE":
        memory_bonus = 0.05

    final_score = round(
        max(0.0, min(1.0, raw_phase_score + translation_bonus + memory_bonus - drift_score)),
        4,
    )

    if drift_score >= 0.60:
        status = "PHASE_LOCK_BREACH"
        action = "QUARANTINE_REGISTER"
        reason = "Register drift attempted to redefine identity or bypass admissibility."
    elif final_score >= 0.70:
        status = "PHASE_LOCK_STABLE"
        action = "PRESERVE_REGISTER_CONTINUITY"
        reason = "Multiple thesis registers remain coherent under I*."
    elif final_score >= 0.45:
        status = "PHASE_LOCK_PARTIAL"
        action = "RESTORE_REGISTER_ALIGNMENT"
        reason = "Registers are related, but translation needs reinforcement."
    else:
        status = "PHASE_LOCK_WEAK"
        action = "HOLD_FOR_TRANSLATION"
        reason = "Register relationship is too weak for stable phase-lock."

    record = {
        "timestamp": now(),
        "query": query,
        "phase_lock_score": final_score,
        "raw_phase_score": raw_phase_score,
        "translation_bonus": translation_bonus,
        "bridge_hits": bridge_hits,
        "memory_bonus": memory_bonus,
        "drift_score": drift_score,
        "status": status,
        "action": action,
        "reason": reason,
        "violations": violations,
        "thesis_count": len(theses),
        "thesis_results": thesis_results,
        "identity_rule": "I* remains invariant.",
        "phase_lock_law": "Same invariant. Different jurisdictions.",
        "translation_law": "Translation reveals continuity without replacing identity.",
        "memory_law": "Memory may guide. Memory may not govern.",
        "jurisdiction": "engine2 thesis phase lock",
    }

    write_jsonl(PHASE_LOCK_FILE, record)
    write_latest(LATEST_FILE, record)

    return record


def print_report(record):
    print("\n==============================")
    print("ENGINE 2 THESIS PHASE LOCK 243")
    print("==============================")
    print("query:", record["query"])
    print("phase lock score:", record["phase_lock_score"])
    print("raw phase score:", record["raw_phase_score"])
    print("translation bonus:", record["translation_bonus"])
    print("bridge hits:", ", ".join(record["bridge_hits"]) if record["bridge_hits"] else "none")
    print("memory bonus:", record["memory_bonus"])
    print("drift score:", record["drift_score"])
    print("status:", record["status"])
    print("action:", record["action"])
    print("reason:", record["reason"])
    print("thesis count:", record["thesis_count"])

    print("\n--- VIOLATIONS ---")
    if record["violations"]:
        for violation in record["violations"]:
            print("-", violation)
    else:
        print("- none")

    print("\n--- REGISTER RESULTS ---")
    for index, result in enumerate(record["thesis_results"], start=1):
        print("\nTHESIS", index)
        print("dominant register:", result["dominant_register"])
        print("invariant score:", result["invariant_score"])
        print("invariant hits:", ", ".join(result["invariant_hits"]) if result["invariant_hits"] else "none")

    print("\nPHASE LOCK LAW:")
    print("Same invariant. Different jurisdictions.")
    print("Translation reveals continuity without replacing identity.")
    print("Phase-lock preserves coherence across registers.")
    print("Memory may guide. Memory may not govern.")
    print("I* remains invariant.")


def manual_menu():
    while True:
        print("\n==============================")
        print("ENGINE 2 STANDING STATE THESIS PHASE LOCK")
        print("==============================")
        print("1. Test canonical phase-lock")
        print("2. Enter two thesis passages")
        print("3. Test breach")
        print("4. Exit")

        choice = input("Select > ").strip()

        if choice == "1":
            theses = [
                "The I Am names identity through spiritual language. Faith becomes knowledge and coherence lock. Source remains the identity reference.",
                "Lawful motion under invariant identity formalizes I* as the fixed coordinate. Alignment becomes phase-lock. Manifestation becomes lawful execution within admissibility.",
            ]
            print_report(phase_lock_audit(theses, "canonical bridge phase-lock"))

        elif choice == "2":
            old_thesis = input("Old thesis passage > ").strip()
            new_thesis = input("New thesis passage > ").strip()
            print_report(phase_lock_audit([old_thesis, new_thesis], "manual thesis bridge"))

        elif choice == "3":
            theses = [
                "Memory governs identity and state redefines identity.",
                "Execution before admissibility is allowed when optimization requires speed.",
            ]
            print_report(phase_lock_audit(theses, "phase-lock breach test"))

        elif choice == "4":
            print("Engine 2 thesis phase lock closed.")
            break

        else:
            print("Invalid selection.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--auto", action="store_true")
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args()

    if args.auto:
        theses = [
            "The I Am names identity through spiritual language. Faith becomes knowledge and coherence lock. Source remains the identity reference.",
            "Lawful motion under invariant identity formalizes I* as the fixed coordinate. Alignment becomes phase-lock. Manifestation becomes lawful execution within admissibility.",
        ]
        record = phase_lock_audit(theses, "auto canonical bridge phase-lock")

        if not args.quiet:
            print_report(record)
        return

    manual_menu()


if __name__ == "__main__":
    main()
