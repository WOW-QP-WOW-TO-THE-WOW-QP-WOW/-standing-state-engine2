# thesis_memory_engine2_243.py
# Standing State 243 — Engineer 2 Thesis Memory
# Memory preserves continuity.
# Memory may guide.
# Memory may not govern.
# I* remains invariant.

import json
import time
import argparse
from pathlib import Path

MEMORY_DIR = Path("sbp_memory")
MEMORY_FILE = MEMORY_DIR / "thesis_memory_engine2_report.jsonl"
LATEST_FILE = MEMORY_DIR / "thesis_memory_engine2_latest.json"

I_STAR = "INVARIANT_IDENTITY_COORDINATE"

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
    "Faith becomes knowledge when coherence locks.",
    "Manifestation becomes lawful execution within an admissible trajectory.",
    "Alignment becomes phase-lock under I*.",
    "Rhythm becomes restoration cycle through K_auto.",
    "Law becomes admissibility constraint.",
]

SEMANTIC_BRIDGES = {
    "faith": ["knowledge", "coherence", "lock", "certainty"],
    "manifestation": ["execution", "lawful", "trajectory", "projection"],
    "source": ["coordinate", "identity", "reference", "i*"],
    "alignment": ["phase-lock", "coherence", "oriented", "i*"],
    "rhythm": ["restoration", "cycle", "k_auto", "return"],
    "law": ["admissibility", "constraint", "boundary", "execution"],
    "unity": ["phase-lock", "coherence", "jurisdiction"],
    "memory": ["continuity", "preserve", "guide", "non-governance"],
    "identity": ["i*", "invariant", "coordinate", "a"],
    "nsrl-11": ["survivability", "arriving", "alive", "admissibility"],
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


def expand_terms(text):
    base = set(normalize(text).split())
    expanded = set(base)

    for term in list(base):
        if term in SEMANTIC_BRIDGES:
            expanded.update(SEMANTIC_BRIDGES[term])

    if "nsrl" in base or "11" in base:
        expanded.update(SEMANTIC_BRIDGES["nsrl-11"])

    return expanded


def write_jsonl(path, record):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


def write_latest(path, record):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(record, f, indent=2, ensure_ascii=False)


def memory_match_score(query):
    query_terms = expand_terms(query)
    hits = []

    for memory in CORE_MEMORY:
        memory_terms = expand_terms(memory)
        overlap = len(query_terms & memory_terms)
        denominator = max(1, min(len(query_terms), len(memory_terms)))
        score = overlap / denominator

        lowered = normalize(memory)

        if "survivability" in query_terms and "survivability precedes optimization" in lowered:
            score += 0.35
        if "arriving" in query_terms and "arriving alive" in lowered:
            score += 0.35
        if "identity" in query_terms and "i*" in lowered:
            score += 0.25
        if "continuity" in query_terms and "memory" in lowered:
            score += 0.25
        if "admissibility" in query_terms and "execution follows admissibility" in lowered:
            score += 0.25
        if "faith" in query_terms and "faith becomes knowledge" in lowered:
            score += 0.25
        if "manifestation" in query_terms and "lawful execution" in lowered:
            score += 0.25
        if "alignment" in query_terms and "phase-lock" in lowered:
            score += 0.25

        score = round(min(1.0, score), 4)

        if score > 0:
            hits.append({"memory": memory, "score": score})

    hits.sort(key=lambda x: x["score"], reverse=True)

    if not hits:
        return 0.0, []

    top_hits = hits[:5]
    score = round(sum(h["score"] for h in top_hits[:3]) / min(3, len(top_hits)), 4)
    return score, top_hits


def preserve_memory(query="NSRL-11 continuity state"):
    score, hits = memory_match_score(query)

    if score >= 0.50:
        status = "MEMORY_STABLE"
        action = "PRESERVE_CONTINUITY"
        reason = "Core memory anchors are available under constrained execution."
    elif score >= 0.20:
        status = "MEMORY_PARTIAL"
        action = "RESTORE_CONTEXT"
        reason = "Memory anchors exist, but continuity requires reinforcement."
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
        "identity_rule": "I* remains invariant.",
        "memory_law": "Memory preserves continuity. Memory may guide. Memory may not govern.",
        "jurisdiction": "engine2 thesis memory",
    }

    write_jsonl(MEMORY_FILE, record)
    write_latest(LATEST_FILE, record)

    return record


def print_report(record):
    print("\n==============================")
    print("ENGINE 2 THESIS MEMORY 243")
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


def manual_menu():
    while True:
        print("\n==============================")
        print("ENGINE 2 STANDING STATE THESIS MEMORY")
        print("==============================")
        print("1. Preserve continuity memory")
        print("2. Query memory")
        print("3. Test translation memory")
        print("4. Exit")

        choice = input("Select > ").strip()

        if choice == "1":
            print_report(preserve_memory())

        elif choice == "2":
            query = input("Memory query > ").strip()
            print_report(preserve_memory(query))

        elif choice == "3":
            query = "faith manifestation alignment law"
            print_report(preserve_memory(query))

        elif choice == "4":
            print("Engine 2 thesis memory closed.")
            break

        else:
            print("Invalid selection.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--auto", action="store_true")
    parser.add_argument("--query", default="NSRL-11 continuity state")
    args = parser.parse_args()

    if args.auto:
        print_report(preserve_memory(args.query))
    else:
        manual_menu()


if __name__ == "__main__":
    main()
