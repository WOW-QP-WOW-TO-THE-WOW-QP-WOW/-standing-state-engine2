# m073_runtime_execution_bridge_243.py
# Standing State 243 — M073 Runtime Execution Bridge
#
# Purpose:
# Connect Module 60 Reversibility Family to runtime consequence.
#
# Vision:
# Action enters reality.
# Reality returns fruit.
# Fruit corrects projection.
# Persistent fruit corrects memory.
# Embodied overload routes restoration.
# Runtime consequence updates without rewriting I*.
#
# Runtime Outcomes:
# EXECUTE
# PROJECTION_UPDATE
# MAP_UPDATE
# RESTORE
# HALT
#
# Law:
# Identity preserves.
# Reality corrects.
# Restoration protects.
# Development emerges.
# I* remains invariant.

import json
import time
import argparse
from pathlib import Path


M073_DIR = Path("sbp_m073")
M073_FILE = M073_DIR / "m073_runtime_execution_bridge_report.jsonl"
LATEST_FILE = M073_DIR / "m073_runtime_execution_bridge_latest.json"

REVERSIBILITY_FILE = Path("sbp_bio/reversibility_bio_loop_latest.json")
THESIS_MEMORY_FILE = Path("sbp_memory/m073_projection_update_memory.jsonl")
PERSISTENCE_MEMORY_FILE = Path("sbp_persistence/m073_map_update_persistence.jsonl")
RESTORATION_REQUEST_FILE = Path("sbp_restoration/m073_restoration_request_latest.json")
RUNTIME_SIGNAL_FILE = Path("sbp_runtime/m073_runtime_signal_latest.json")


def now():
    return time.time()


def read_json(path):
    try:
        if path.exists():
            with path.open("r", encoding="utf-8") as f:
                return json.load(f)
    except Exception:
        pass

    return None


def write_json(path, record):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(record, f, indent=2, ensure_ascii=False)


def write_jsonl(path, record):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


def build_projection_update_record(source):
    return {
        "timestamp": now(),
        "memory_type": "PROJECTION_UPDATE",
        "source_module": "m073_runtime_execution_bridge_243.py",
        "projection": source.get("projection", ""),
        "fruit": source.get("fruit", ""),
        "projection_error": source.get("hippocampus", {}).get("projection_error", 0.0),
        "memory_update_pressure": source.get("hippocampus", {}).get("memory_update_pressure", 0.0),
        "reason": "Temporary fruit corrected projection. Long-term map preserved.",
        "memory_law": "Temporary fruit updates projection. Persistent fruit updates map.",
        "identity_rule": "I* remains invariant.",
    }


def build_map_update_record(source):
    return {
        "timestamp": now(),
        "memory_type": "MAP_UPDATE",
        "source_module": "m073_runtime_execution_bridge_243.py",
        "projection": source.get("projection", ""),
        "fruit": source.get("fruit", ""),
        "projection_error": source.get("hippocampus", {}).get("projection_error", 0.0),
        "memory_update_pressure": source.get("hippocampus", {}).get("memory_update_pressure", 0.0),
        "repeated_fruit_count": source.get("repeated_fruit_count", 1),
        "reason": "Persistent fruit corrected long-term memory map.",
        "persistence_law": "Repeated fruit audits memory.",
        "identity_rule": "I* remains invariant.",
    }


def build_restoration_request(source):
    return {
        "timestamp": now(),
        "request_type": "M073_RESTORATION_REQUEST",
        "source_module": "m073_runtime_execution_bridge_243.py",
        "status": "RESTORE",
        "action": "RESTORE_EMBODIED_COHERENCE",
        "heart": source.get("heart", {}),
        "amygdala": source.get("amygdala", {}),
        "hippocampus": source.get("hippocampus", {}),
        "reason": "Embodied load requires restoration before execution.",
        "restoration_law": "Restoration protects embodiment.",
        "identity_rule": "I* remains invariant.",
    }


def determine_runtime_signal(source):
    if not source:
        return {
            "status": "HALT",
            "runtime_action": "WAIT_FOR_REVERSIBILITY_SOURCE",
            "execution_allowed": False,
            "development_state": "SUSPENDED",
            "reason": "No reversibility bio loop source found.",
        }

    status = source.get("status", "UNKNOWN")

    if status == "EXECUTE":
        return {
            "status": "EXECUTE",
            "runtime_action": "ALLOW_RUNTIME_EXECUTION",
            "execution_allowed": True,
            "development_state": "DEVELOPING",
            "reason": "Projection, memory, and embodiment remain admissible.",
        }

    if status == "PROJECTION_UPDATE":
        return {
            "status": "PROJECTION_UPDATE",
            "runtime_action": "WRITE_PROJECTION_UPDATE_AND_PAUSE_EXECUTION",
            "execution_allowed": False,
            "development_state": "WISDOM",
            "reason": "Fruit requires short-term projection correction.",
        }

    if status == "MAP_UPDATE":
        return {
            "status": "MAP_UPDATE",
            "runtime_action": "WRITE_MAP_UPDATE_AND_PAUSE_EXECUTION",
            "execution_allowed": False,
            "development_state": "UNDERSTANDING",
            "reason": "Persistent fruit requires long-term map correction.",
        }

    if status == "RESTORE":
        return {
            "status": "RESTORE",
            "runtime_action": "REQUEST_RESTORATION_BEFORE_EXECUTION",
            "execution_allowed": False,
            "development_state": "RESTORATION",
            "reason": "Embodied coherence requires restoration before execution.",
        }

    if status == "HALT":
        return {
            "status": "HALT",
            "runtime_action": "HALT_RUNTIME_PENDING_IDENTITY_OR_ADMISSIBILITY_REPAIR",
            "execution_allowed": False,
            "development_state": "SUSPENDED",
            "reason": "Reversibility source returned HALT.",
        }

    return {
        "status": "HALT",
        "runtime_action": "HALT_UNKNOWN_REVERSIBILITY_STATUS",
        "execution_allowed": False,
        "development_state": "SUSPENDED",
        "reason": f"Unknown M073 status: {status}",
    }


def run_bridge():
    source = read_json(REVERSIBILITY_FILE)
    signal = determine_runtime_signal(source)

    writes = []

    if source and signal["status"] == "PROJECTION_UPDATE":
        record = build_projection_update_record(source)
        write_jsonl(THESIS_MEMORY_FILE, record)
        writes.append("THESIS_MEMORY_PROJECTION_UPDATE")

    if source and signal["status"] == "MAP_UPDATE":
        record = build_map_update_record(source)
        write_jsonl(PERSISTENCE_MEMORY_FILE, record)
        writes.append("PERSISTENCE_MEMORY_MAP_UPDATE")

    if source and signal["status"] == "RESTORE":
        record = build_restoration_request(source)
        write_json(RESTORATION_REQUEST_FILE, record)
        writes.append("RESTORATION_REQUEST")

    runtime_signal = {
        "timestamp": now(),
        "module": "m073_runtime_execution_bridge_243.py",
        "source_found": source is not None,
        "source_status": source.get("status", "UNKNOWN") if source else "MISSING",
        **signal,
        "writes": writes,
        "correction_ladder": [
            "EXECUTE",
            "PROJECTION_UPDATE",
            "MAP_UPDATE",
            "RESTORE",
            "HALT",
        ],
        "preservation_chain": "Identity -> Memory -> Projection -> Action",
        "correction_chain": "Reality -> Fruit -> Projection Update -> Memory Update -> Development",
        "m073_law": "Identity preserves. Reality corrects. Restoration protects. Development emerges.",
        "reversibility_law": "Projection goes out. Fruit comes back. Reality closes the loop.",
        "identity_rule": "I* remains invariant.",
        "jurisdiction": "M073 runtime execution bridge",
    }

    write_json(RUNTIME_SIGNAL_FILE, runtime_signal)
    write_json(LATEST_FILE, runtime_signal)
    write_jsonl(M073_FILE, runtime_signal)

    return runtime_signal


def print_report(record):
    print("\n==============================")
    print("M073 RUNTIME EXECUTION BRIDGE")
    print("==============================")
    print("source found       :", record["source_found"])
    print("source status      :", record["source_status"])
    print("runtime status     :", record["status"])
    print("runtime action     :", record["runtime_action"])
    print("execution allowed  :", record["execution_allowed"])
    print("development state  :", record["development_state"])
    print("reason             :", record["reason"])

    print("\n--- WRITES ---")
    if record["writes"]:
        for item in record["writes"]:
            print("-", item)
    else:
        print("- NONE")

    print("\n--- CORRECTION LADDER ---")
    for item in record["correction_ladder"]:
        print("-", item)

    print("\nLAW:")
    print(record["m073_law"])
    print(record["reversibility_law"])
    print(record["identity_rule"])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--auto", action="store_true")
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args()

    record = run_bridge()

    if args.quiet:
        print(record["status"])
    else:
        print_report(record)


if __name__ == "__main__":
    main()
