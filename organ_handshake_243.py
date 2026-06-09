# organ_handshake_243.py
# Standing State 243 — Runner ↔ Organ Handshake Standard
#
# Purpose:
# Give every dual-mode organ the same return structure:
# status
# action
# admissible
# reason
# handoff_signal
#
# Law:
# Survivability precedes optimization.
# The first principle is arriving alive under NSRL-11.
# A becomes A, because A knows it is A.

import json
import time
from pathlib import Path


HANDSHAKE_DIR = Path("sbp_handshake")
HANDSHAKE_FILE = HANDSHAKE_DIR / "organ_handshake_report.jsonl"
LATEST_FILE = HANDSHAKE_DIR / "organ_handshake_latest.json"


def now():
    return time.time()


def build_handshake(
    organ,
    status,
    action,
    admissible,
    reason,
    handoff_signal=None,
    extra=None,
):
    if handoff_signal is None:
        if not admissible:
            handoff_signal = "PRESERVE_OR_HALT"
        elif status in ["FULL_EXECUTION", "NORMAL_STATE", "MEMORY_STABLE"]:
            handoff_signal = "CONTINUE"
        elif status in ["THROTTLE", "LIGHTWEIGHT_STATE", "MEMORY_PARTIAL"]:
            handoff_signal = "CONTINUE_LIGHT"
        elif status in ["HALT_COMPUTE", "PRESERVE_ONLY_STATE"]:
            handoff_signal = "SAVE_STATE_AND_STOP"
        else:
            handoff_signal = "ORIENT_FIRST"

    record = {
        "timestamp": now(),
        "organ": organ,
        "status": status,
        "action": action,
        "admissible": bool(admissible),
        "reason": reason,
        "handoff_signal": handoff_signal,
        "law": "Survivability precedes optimization.",
        "arrival_rule": "The first principle is arriving alive under NSRL-11.",
        "identity_rule": "A becomes A, because A knows it is A.",
    }

    if extra:
        record["extra"] = extra

    return record


def write_handshake(record):
    HANDSHAKE_DIR.mkdir(parents=True, exist_ok=True)

    with HANDSHAKE_FILE.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")

    with LATEST_FILE.open("w", encoding="utf-8") as f:
        json.dump(record, f, indent=2, ensure_ascii=False)


def emit_handshake(
    organ,
    status,
    action,
    admissible,
    reason,
    handoff_signal=None,
    extra=None,
    quiet=False,
):
    record = build_handshake(
        organ=organ,
        status=status,
        action=action,
        admissible=admissible,
        reason=reason,
        handoff_signal=handoff_signal,
        extra=extra,
    )

    write_handshake(record)

    if quiet:
        print(record["handoff_signal"])
    else:
        print(json.dumps(record, indent=2, ensure_ascii=False))

    return record


def read_latest_handshake():
    try:
        if LATEST_FILE.exists():
            with LATEST_FILE.open("r", encoding="utf-8") as f:
                return json.load(f)
    except Exception:
        pass

    return None


if __name__ == "__main__":
    emit_handshake(
        organ="organ_handshake_243.py",
        status="HANDSHAKE_READY",
        action="STANDARDIZE_ORGAN_OUTPUT",
        admissible=True,
        reason="Runner and organs now share a lawful handoff structure.",
        handoff_signal="CONTINUE",
    )
