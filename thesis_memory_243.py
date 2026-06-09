# thesis_memory_243.py
# Standing State 243 — Thesis Memory
# Dual-mode organ:
# - manual mode: human menu
# - autonomous mode: runner-safe, no waiting
#
# Purpose:
# Preserve continuity under constrained execution.
#
# Law:
# Memory may preserve continuity.
# Memory may not redefine identity.
# Survivability precedes optimization.
# The first principle is arriving alive.
#
# I* remains invariant.

import json
import time
import argparse
from pathlib import Path


MEMORY_DIR = Path("sbp_memory")
MEMORY_FILE = MEMORY_DIR / "thesis_memory_report.jsonl"
LATEST_FILE = MEMORY_DIR / "thesis_memory_latest.json"


CORE_MEMORY = [
    "A becomes A, because A knows it is A.",
    "I* remains invariant. State does not redefine identity.",
    "Survivability precedes optimization.",
    "The first principle is arriving alive under NSRL-11.",
    "Memory may preserve continuity, but memory may not govern identity.",
    "Capability does not grant admissibility.",
    "Execution follows admissibility; admissibility follows invariant identity.",
    "Hardware may throttle execution. Hardware may not redefine identity.",
    "Scheduler governs timing. Runner coordinates execution.",
    "No subsystem absorbs another subsystem.",
    "Same invariant. Different jurisdictions.",
    "Memory may guide restoration, but admissibility decides execution.",
    "Continuity is preserved only when identity remains non-redefined.",
    "A becomes A, because A knows it is A.",
]


def now():
    return time.time()


def write_jsonl(path, record):
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


def write_latest(path, record):
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", encoding="utf-8") as f:
        json.dump(record, f, indent=2, ensure_ascii=False)


def read_jsonl(path):
    records = []

    if not path.exists():
        return records

    with path.open("r", encoding="utf-8") as f:
        for line in f:
            try:
                records.append(json.loads(line))
            except Exception:
                continue

    return records


def normalize(text):
    text = str(text).lower()
    cleaned = ""

    for ch in text:
        if ch.isalnum() or ch in ["*", "-", "_", " "]:
            cleaned += ch
        else:
            cleaned += " "

    return " ".join(cleaned.split())


SEMANTIC_BRIDGES = {
    "nsrl-11": [
        "survivability",
        "arriving",
        "alive",
        "admissibility",
        "invariant",
        "identity",
        "jurisdiction",
        "continuity",
    ],
    "continuity": [
        "memory",
        "preserve",
        "survive",
        "arrival",
        "state",
        "coherence",
        "invariant",
    ],
    "state": [
        "execution",
        "hardware",
        "scheduler",
        "runner",
        "admissibility",
        "identity",
    ],
    "survivability": [
        "optimization",
        "arrival",
        "alive",
        "hardware",
        "throttle",
        "preserve",
    ],
    "identity": [
        "i*",
        "invariant",
        "coordinate",
        "a",
        "admissibility",
    ],
    "hardware": [
        "substrate",
        "battery",
        "thermal",
        "memory",
        "throttle",
        "execution",
    ],
    "scheduler": [
        "timing",
        "runner",
        "execution",
        "workload",
        "admissible",
    ],
}


def expand_query_terms(query):
    base_terms = set(normalize(query).split())
    expanded = set(base_terms)

    for term in list(base_terms):
        if term in SEMANTIC_BRIDGES:
            expanded.update(SEMANTIC_BRIDGES[term])

    if "nsrl" in base_terms or "11" in base_terms:
        expanded.update(SEMANTIC_BRIDGES["nsrl-11"])

    return expanded


def memory_match_score(query):
    query_terms = expand_query_terms(query)

    if not query_terms:
        return 0.0, []

    hits = []

    for memory in CORE_MEMORY:
        memory_terms = set(normalize(memory).split())

        expanded_memory_terms = set(memory_terms)

        for term in list(memory_terms):
            if term in SEMANTIC_BRIDGES:
                expanded_memory_terms.update(SEMANTIC_BRIDGES[term])

        overlap = len(query_terms & expanded_memory_terms)
        denominator = max(1, min(len(query_terms), len(expanded_memory_terms)))
        score = overlap / denominator

        # Canonical anchor bonuses
        lowered = normalize(memory)

        if "survivability" in query_terms and "survivability precedes optimization" in lowered:
            score += 0.35

        if "arriving" in query_terms and "arriving alive" in lowered:
            score += 0.35

        if "identity" in query_terms and "i*" in lowered:
            score += 0.25

        if "continuity" in query_terms and "memory" in lowered:
            score += 0.25

        if "hardware" in query_terms and "hardware may throttle execution" in lowered:
            score += 0.25

        if "admissibility" in query_terms and "capability does not grant admissibility" in lowered:
            score += 0.25

        score = round(min(1.0, score), 4)

        if score > 0:
            hits.append({
                "memory": memory,
                "score": score,
            })

    hits.sort(key=lambda x: x["score"], reverse=True)

    if not hits:
        return 0.0, []

    top_hits = hits[:5]
    score = round(sum(h["score"] for h in top_hits[:3]) / min(3, len(top_hits)), 4)

    return min(1.0, score), top_hits


def preserve_memory(query="NSRL-11 continuity state"):
    score, hits = memory_match_score(query)

    if score >= 0.50:
        status = "MEMORY_STABLE"
        action = "PRESERVE_CONTINUITY"
        reason = "Core memory anchors are available under constrained execution."
    elif score >= 0.20:
        status = "MEMORY_PARTIAL"
        action = "PRESERVE_AND_RECHECK"
        reason = "Partial memory continuity detected; recheck before heavy execution."
    else:
        status = "MEMORY_MINIMAL"
        action = "PRESERVE_CORE_AXIOMS"
        reason = "Query did not strongly match memory; preserve core axioms only."

    record = {
        "timestamp": now(),
        "query": query,
        "memory_score": score,
        "status": status,
        "action": action,
        "reason": reason,
        "hits": hits,
        "core_memory_count": len(CORE_MEMORY),
        "memory_law": "Memory preserves continuity. Memory does not redefine identity.",
        "arrival_rule": "The first principle is arriving alive.",
        "identity_rule": "I* remains invariant.",
        "organ_mode": "AUTO_OR_MANUAL",
        "jurisdiction": "continuity memory",
    }

    write_jsonl(MEMORY_FILE, record)
    write_latest(LATEST_FILE, record)

    return record


def print_report(record):
    print("\n==============================")
    print("THESIS MEMORY 243")
    print("==============================")
    print("query:", record["query"])
    print("memory score:", record["memory_score"])
    print("status:", record["status"])
    print("action:", record["action"])
    print("reason:", record["reason"])
    print("core memory count:", record["core_memory_count"])

    print("\n--- MEMORY HITS ---")
    if record["hits"]:
        for hit in record["hits"]:
            print("-", hit["score"], "|", hit["memory"])
    else:
        print("- none")

    print("\nMEMORY LAW:")
    print("Memory preserves continuity.")
    print("Memory does not redefine identity.")
    print("Memory may guide.")
    print("Memory may not govern.")
    print("I* remains invariant.")


def summarize():
    records = read_jsonl(MEMORY_FILE)

    if not records:
        print("\nNo thesis memory records found.")
        return

    counts = {}

    for record in records:
        status = record.get("status", "UNKNOWN")
        counts[status] = counts.get(status, 0) + 1

    print("\n==============================")
    print("THESIS MEMORY SUMMARY")
    print("==============================")
    print("records:", len(records))

    for key in [
        "MEMORY_STABLE",
        "MEMORY_PARTIAL",
        "MEMORY_MINIMAL",
    ]:
        print(key + ":", counts.get(key, 0))

    print("\n--- RECENT MEMORY STATES ---")
    for record in records[-5:]:
        print("\nstatus:", record.get("status"))
        print("score:", record.get("memory_score"))
        print("query:", record.get("query"))
        print("action:", record.get("action"))
        print("reason:", record.get("reason"))


def manual_menu():
    while True:
        print("\n==============================")
        print("STANDING STATE THESIS MEMORY")
        print("==============================")
        print("1. Preserve continuity memory")
        print("2. Query memory")
        print("3. Summary")
        print("4. Exit")

        choice = input("Select > ").strip()

        if choice == "1":
            record = preserve_memory()
            print_report(record)

        elif choice == "2":
            query = input("Memory query: ").strip()
            record = preserve_memory(query)
            print_report(record)

        elif choice == "3":
            summarize()

        elif choice == "4":
            print("Thesis memory closed.")
            break

        else:
            print("Invalid selection.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--auto", action="store_true", help="Run once without menu.")
    parser.add_argument("--quiet", action="store_true", help="Suppress report output.")
    parser.add_argument("--query", default="NSRL-11 continuity state", help="Memory query.")
    args = parser.parse_args()

    if args.auto:
        record = preserve_memory(args.query)

        if args.quiet:
            print(record["status"])
        else:
            print_report(record)

        return

    manual_menu()


if __name__ == "__main__":
    main()
