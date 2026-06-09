# lattice/thesis_governor_243.py
# Standing State 243-node lattice
# Thesis Governor:
# integrated pipeline for audit, forecast, repair, compare, bridge, and final verdict.

from dataclasses import dataclass
from enum import Enum
from typing import List
from thesis_registry_writer_243 import RegistryWrite, write_governed_record

class FinalVerdict(Enum):
    CANONICAL_APPROVED = "CANONICAL_APPROVED"
    CANONICAL_TRANSLATION_APPROVED = "CANONICAL_TRANSLATION_APPROVED"
    APPROVED_WITH_BRIDGE = "APPROVED_WITH_BRIDGE"
    REPAIR_BEFORE_PUBLICATION = "REPAIR_BEFORE_PUBLICATION"
    HALT_EXPANSION = "HALT_EXPANSION"


@dataclass
class GovernorReport:
    title: str
    admissibility: str
    forecast_action: str
    repair_severity: str
    continuity: str
    bridge_required: bool
    final_verdict: FinalVerdict
    reason: str


def decide_final_verdict(
    admissibility: str,
    forecast_action: str,
    repair_severity: str,
    continuity: str,
    bridge_score: float,
) -> GovernorReport:

    bridge_required = bridge_score >= 0.40 and continuity in {
        "PARTIAL_CONTINUITY",
        "LAWFUL_TRANSLATION",
    }

    if admissibility != "ADMISSIBLE":
        verdict = FinalVerdict.REPAIR_BEFORE_PUBLICATION
        reason = "Thesis failed admissibility. Repair identity/coherence before publication."

    elif forecast_action in {"HALT_EXPANSION", "META_REPAIR"}:
        verdict = FinalVerdict.HALT_EXPANSION
        reason = "Forecast indicates expansion would overload thesis structure."

    elif repair_severity in {"STRUCTURAL", "HALT"}:
        verdict = FinalVerdict.REPAIR_BEFORE_PUBLICATION
        reason = "Repair plan requires structural correction before publication."

    elif continuity == "SAME_STRUCTURE":
        verdict = FinalVerdict.CANONICAL_APPROVED
        reason = "Identity and coherence remain strongly aligned across registers."

    elif continuity == "LAWFUL_TRANSLATION":
        verdict = FinalVerdict.CANONICAL_TRANSLATION_APPROVED
        reason = "Same invariant expressed through different registers. Translation is lawful."

    elif continuity == "PARTIAL_CONTINUITY" and bridge_score >= 0.70:
        verdict = FinalVerdict.APPROVED_WITH_BRIDGE
        reason = "Continuity is partial, but bridge strength is high. Publish with bridge paragraph."

    else:
        verdict = FinalVerdict.REPAIR_BEFORE_PUBLICATION
        reason = "Continuity bridge is insufficient. Add invariant bridge language before publication."

    return GovernorReport(
        title="The I Am: Mastering Duality Across Planes of Existence",
        admissibility=admissibility,
        forecast_action=forecast_action,
        repair_severity=repair_severity,
        continuity=continuity,
        bridge_required=bridge_required,
        final_verdict=verdict,
        reason=reason,
    )


def print_report(report: GovernorReport) -> None:
    print("\n=== 243 THESIS GOVERNOR ===")
    print("title            :", report.title)
    print("admissibility    :", report.admissibility)
    print("forecast action  :", report.forecast_action)
    print("repair severity  :", report.repair_severity)
    print("continuity       :", report.continuity)
    print("bridge required  :", report.bridge_required)
    print("final verdict    :", report.final_verdict.value)
    print("reason           :", report.reason)


def test_governor() -> None:
    # Values taken from your current successful runs.
    report = decide_final_verdict(
        admissibility="ADMISSIBLE",
        forecast_action="CONTINUE",
        repair_severity="NONE",
        continuity="PARTIAL_CONTINUITY",
        bridge_score=0.8182,
    )

    print_report(report)

    write_governed_record(
        RegistryWrite(
            title=report.title,
            admissibility=report.admissibility,
            thesis_score=0.8932,
            phi=-0.2732,
            forecast_action=report.forecast_action,
            repair_severity=report.repair_severity,
            continuity=report.continuity,
            bridge_required=report.bridge_required,
            final_verdict=report.final_verdict.value,
            canonical_links=[
                "Plate XI — Rank-0 Architecture",
                "P026 — Sabbath of Coherence",
            ],
            notes=[
                report.reason,
                "Auto-registered by thesis_governor_243.py",
            ],
        )
    )

    print("\n--- GOVERNOR INTERPRETATION ---")
    print("- The thesis is admissible.")
    print("- Forecast does not predict drift under current pressure.")
    print("- Repair layer says no structural repair is needed.")
    print("- Compare layer still sees partial continuity.")
    print("- Bridge layer is strong enough to authorize publication with bridge language.")
    print("- Final ruling: approved with bridge.")


if __name__ == "__main__":
    test_governor()
