# lattice/thesis_registry_writer_243.py
# Standing State 243-node lattice
# Registry Writer:
# helper module for automatic governed thesis registry commits.

from dataclasses import dataclass, asdict
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Any
import json


BASE = Path(__file__).resolve().parent
REGISTRY_PATH = BASE / "thesis_registry_243.json"


@dataclass
class RegistryWrite:
    title: str
    admissibility: str
    thesis_score: float
    phi: float
    forecast_action: str
    repair_severity: str
    continuity: str
    bridge_required: bool
    final_verdict: str
    canonical_links: List[str]
    notes: List[str]


def load_registry() -> List[Dict[str, Any]]:
    if not REGISTRY_PATH.exists():
        return []

    try:
        with open(REGISTRY_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []


def save_registry(records: List[Dict[str, Any]]) -> None:
    with open(REGISTRY_PATH, "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2)


def write_governed_record(record: RegistryWrite) -> None:
    records = load_registry()

    payload = asdict(record)
    payload["date"] = datetime.now().isoformat(timespec="seconds")

    records.append(payload)
    save_registry(records)

    print("\n=== REGISTRY WRITE COMPLETE ===")
    print("path          :", REGISTRY_PATH)
    print("title         :", record.title)
    print("final verdict :", record.final_verdict)


def test_writer() -> None:
    record = RegistryWrite(
        title="The I Am: Mastering Duality Across Planes of Existence",
        admissibility="ADMISSIBLE",
        thesis_score=0.8932,
        phi=-0.2732,
        forecast_action="CONTINUE",
        repair_severity="NONE",
        continuity="PARTIAL_CONTINUITY",
        bridge_required=True,
        final_verdict="APPROVED_WITH_BRIDGE",
        canonical_links=[
            "Plate XI — Rank-0 Architecture",
            "P026 — Sabbath of Coherence",
        ],
        notes=[
            "Automatic registry writer test.",
            "Approved with bridge.",
        ],
    )

    write_governed_record(record)


if __name__ == "__main__":
    test_writer()
