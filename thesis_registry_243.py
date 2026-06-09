# lattice/thesis_registry_243.py
# Standing State 243-node lattice
# Thesis Registry:
# stores governed thesis audit records as a local JSON registry.

from dataclasses import dataclass, asdict
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Any
import json


BASE = Path(__file__).resolve().parent
REGISTRY_PATH = BASE / "thesis_registry_243.json"


@dataclass
class ThesisRegistryRecord:
    title: str
    date: str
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


def add_record(record: ThesisRegistryRecord) -> None:
    records = load_registry()
    records.append(asdict(record))
    save_registry(records)


def print_registry() -> None:
    records = load_registry()

    print("\n=== 243 THESIS REGISTRY ===")
    print("path :", REGISTRY_PATH)

    if not records:
        print("No records found.")
        return

    for i, r in enumerate(records, start=1):
        print("\n--- RECORD", i, "---")
        print("title          :", r.get("title"))
        print("date           :", r.get("date"))
        print("admissibility  :", r.get("admissibility"))
        print("A_thesis       :", r.get("thesis_score"))
        print("PHI            :", r.get("phi"))
        print("forecast       :", r.get("forecast_action"))
        print("repair         :", r.get("repair_severity"))
        print("continuity     :", r.get("continuity"))
        print("bridge required:", r.get("bridge_required"))
        print("final verdict  :", r.get("final_verdict"))

        print("canonical links:")
        for link in r.get("canonical_links", []):
            print(" -", link)

        print("notes:")
        for note in r.get("notes", []):
            print(" -", note)


def test_registry() -> None:
    record = ThesisRegistryRecord(
        title="The I Am: Mastering Duality Across Planes of Existence",
        date=datetime.now().isoformat(timespec="seconds"),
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
            "Thesis is admissible.",
            "Forecast remains stable.",
            "No structural repair required.",
            "Bridge paragraph required due to register translation.",
        ],
    )

    add_record(record)
    print_registry()


if __name__ == "__main__":
    test_registry()
