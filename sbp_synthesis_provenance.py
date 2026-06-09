# sbp_synthesis_provenance.py
# Standing State / SBP — Synthesis Provenance Layer
#
# Purpose:
# Preserve architectural lineage for every new subsystem.
#
# Rule:
# No subsystem appears without lineage.
#
# Memory remembers content.
# Geometry interprets structure.
# Provenance records becoming.

import json
import time
import uuid
from pathlib import Path


PROVENANCE_DIR = Path("sbp_provenance")
PROVENANCE_FILE = PROVENANCE_DIR / "synthesis_provenance.jsonl"


STATUS_ORDER = [
    "OBSERVED",
    "RESTORE",
    "ADMISSIBLE",
    "PHASE_LOCKED",
    "CANONICAL_CANDIDATE",
    "SEALED",
]


def now():
    return time.time()


def write_jsonl(path, record):
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


def read_jsonl(path):
    if not path.exists():
        return []

    records = []

    with path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()

            if not line:
                continue

            try:
                records.append(json.loads(line))
            except json.JSONDecodeError:
                continue

    return records


def input_multiline(prompt):
    print(prompt)
    print("Type END on a new line when finished.")

    lines = []

    while True:
        line = input()

        if line.strip() == "END":
            break

        lines.append(line)

    return "\n".join(lines).strip()


def choose_status():
    print("\nStatus options:")

    for index, status in enumerate(STATUS_ORDER, start=1):
        print(f"{index}. {status}")

    choice = input("Select status number: ").strip()

    try:
        idx = int(choice) - 1
        return STATUS_ORDER[idx]
    except Exception:
        return "OBSERVED"


def create_record():
    print("\n==============================")
    print("SBP SYNTHESIS PROVENANCE ENTRY")
    print("==============================")

    subsystem = input("Subsystem / artifact name: ").strip()
    jurisdiction = input("Jurisdiction / register: ").strip()

    trigger = input_multiline("\nTriggering contradiction or observation:")
    purpose = input_multiline("\nStructural purpose:")
    invariant = input_multiline("\nInvariant preserved:")
    dependencies = input_multiline("\nDependencies / prior systems:")
    evidence = input_multiline("\nEvidence / audit notes:")
    risks = input_multiline("\nOpen risks / residue:")

    status = choose_status()

    record = {
        "provenance_id": str(uuid.uuid4()),
        "timestamp": now(),
        "subsystem": subsystem,
        "jurisdiction": jurisdiction,
        "trigger": trigger,
        "purpose": purpose,
        "invariant": invariant,
        "dependencies": [
            item.strip()
            for item in dependencies.splitlines()
            if item.strip()
        ],
        "evidence": evidence,
        "risks": risks,
        "status": status,
        "identity_rule": "I* remains invariant. State does not redefine identity.",
        "closure_rule": "Same invariant. Different jurisdictions.",
    }

    write_jsonl(PROVENANCE_FILE, record)

    print("\nPROVENANCE RECORDED")
    print("subsystem:", subsystem)
    print("status:", status)
    print("file:", PROVENANCE_FILE)


def summarize_records():
    records = read_jsonl(PROVENANCE_FILE)

    print("\n==============================")
    print("SBP SYNTHESIS PROVENANCE SUMMARY")
    print("==============================")
    print("records:", len(records))

    counts = {}

    for record in records:
        status = record.get("status", "UNKNOWN")
        counts[status] = counts.get(status, 0) + 1

    for status in STATUS_ORDER:
        print(status + ":", counts.get(status, 0))

    print("\n--- RECORDS ---")

    for record in records:
        print("\nSubsystem:", record.get("subsystem", "Untitled"))
        print("Jurisdiction:", record.get("jurisdiction", "unknown"))
        print("Status:", record.get("status", "UNKNOWN"))
        print("Purpose:", record.get("purpose", "")[:180])
        print("Invariant:", record.get("invariant", "")[:180])
        print("Dependencies:", ", ".join(record.get("dependencies", [])) or "none")


def seed_weekend_synthesis():
    seed_records = [
        {
            "subsystem": "Memory Governance",
            "jurisdiction": "memory",
            "trigger": "Scar memory and immune-defense logic risked becoming defensive overload or autoimmune bottleneck.",
            "purpose": "Compress memory behavior into lawful restoration: memory remembers, identity remains, present coherence decides.",
            "invariant": "I* remains invariant. Memory may warn but may not rule.",
            "dependencies": [
                "K_auto compression",
                "scar memory",
                "marketplace re-entry",
                "M035",
                "M040",
            ],
            "evidence": "K_auto layer produced RESTORE / WATCH / MARKET_REENTRY decisions without allowing scar sovereignty.",
            "risks": "Must avoid converting memory warning into system-wide fear or over-defense.",
            "status": "ADMISSIBLE",
        },
        {
            "subsystem": "Medium Read-Only Integration",
            "jurisdiction": "corpus ingestion",
            "trigger": "Full essay audits required access to Medium text without giving authorship or publishing authority.",
            "purpose": "Allow Medium essays to feed the SBP corpus under read-only access.",
            "invariant": "External platforms may provide information but may not author identity or execution.",
            "dependencies": [
                "sbp_medium_reader.py",
                "read-only jurisdiction",
                "corpus audit",
            ],
            "evidence": "Three Medium essays were ingested into local SBP corpus text files while authorship authority remained false.",
            "risks": "Parser may ingest footer or non-thesis content; extraction quality must improve.",
            "status": "ADMISSIBLE",
        },
        {
            "subsystem": "Five-Gate Convergence Interpreter",
            "jurisdiction": "geometry interpretation",
            "trigger": "Coherent wheat thesis received RESTORE because memory phase lock depended too strongly on exact Standing State vocabulary.",
            "purpose": "Detect lawful convergence topology across different registers and jurisdictions.",
            "invariant": "Same invariant. Different jurisdictions.",
            "dependencies": [
                "M054 Geometry of Home",
                "Five Gates of Convergence",
                "thesis_five_gate_interpreter_243.py",
            ],
            "evidence": "Wheat thesis returned GATE_LOCKED with Gate III Admissibility and Gate V Resolution support.",
            "risks": "May over-score essays with broad gate vocabulary; future refinement should detect trajectory semantics.",
            "status": "PHASE_LOCKED",
        },
        {
            "subsystem": "Master Auditor",
            "jurisdiction": "audit integration",
            "trigger": "Memory phase lock alone produced false RESTORE outcomes for lawful theses expressed in different registers.",
            "purpose": "Combine Memory Phase Lock and Geometry Gate Lock into one thesis admissibility evaluator.",
            "invariant": "Memory may support the thesis. Geometry may reveal the thesis. I* remains the only identity coordinate.",
            "dependencies": [
                "thesis_phase_lock_243.py",
                "Memory Phase Lock",
                "Five-Gate Geometry Lock",
            ],
            "evidence": "Updated phase lock returned PHASE_LOCKED for wheat thesis through lawful geometry despite weaker direct memory-lock vocabulary.",
            "risks": "Requires provenance and source-document tracking before canonical claims.",
            "status": "PHASE_LOCKED",
        },
        {
            "subsystem": "Weekend Synthesis Artifact — Geometry of Home",
            "jurisdiction": "visual synthesis",
            "trigger": "Multiple weekend subsystems converged into one visual architecture of return.",
            "purpose": "Render memory, geometry, identity, and audit interpretation as one convergence topology.",
            "invariant": "A becomes A, because A knows it is A.",
            "dependencies": [
                "Memory Governance",
                "Medium Read-Only Integration",
                "Five-Gate Convergence Interpreter",
                "Master Auditor",
                "K_auto compression",
            ],
            "evidence": "External audit found identity-coordinate fidelity and multi-jurisdiction convergence at high confidence, with naming confidence tiered.",
            "risks": "Not canonical plate admission; subsystem names require source documents for high-confidence sealing.",
            "status": "ADMISSIBLE",
        },
    ]

    existing = read_jsonl(PROVENANCE_FILE)
    existing_names = {r.get("subsystem") for r in existing}

    added = 0

    for item in seed_records:
        if item["subsystem"] in existing_names:
            continue

        record = {
            "provenance_id": str(uuid.uuid4()),
            "timestamp": now(),
            **item,
            "identity_rule": "I* remains invariant. State does not redefine identity.",
            "closure_rule": "Same invariant. Different jurisdictions.",
        }

        write_jsonl(PROVENANCE_FILE, record)
        added += 1

    print("\nSEED COMPLETE")
    print("added:", added)
    print("file:", PROVENANCE_FILE)


def main():
    PROVENANCE_DIR.mkdir(exist_ok=True)

    while True:
        print("\n==============================")
        print("SBP SYNTHESIS PROVENANCE LAYER")
        print("==============================")
        print("1. Add provenance record")
        print("2. Summary")
        print("3. Seed weekend synthesis records")
        print("4. Exit")

        choice = input("Select > ").strip()

        if choice == "1":
            create_record()
        elif choice == "2":
            summarize_records()
        elif choice == "3":
            seed_weekend_synthesis()
        elif choice == "4":
            print("Provenance layer closed.")
            break
        else:
            print("Invalid selection.")


if __name__ == "__main__":
    main()
