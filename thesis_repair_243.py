# lattice/thesis_repair_243.py
# Standing State 243-node lattice
# Thesis Repair:
# converts audit + forecast risks into structural repair guidance.

from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, List


class RepairSeverity(Enum):
    NONE = "NONE"
    LIGHT = "LIGHT"
    TARGETED = "TARGETED"
    STRUCTURAL = "STRUCTURAL"
    HALT = "HALT"


@dataclass
class ThesisRisk:
    domain: str
    risk: float
    recommendation: str


@dataclass
class ThesisRepairPlan:
    severity: RepairSeverity
    thesis_status: str
    primary_risks: List[str]
    repair_actions: List[str]
    canonical_links: List[str]
    publish_guidance: str


CANONICAL_LINKS = {
    "IDENTITY_DRIFT": [
        "Plate XI — Rank-0 Architecture",
        "M002 — Identity as Coordinate",
        "M040 — Identity Invariance Bridge",
    ],
    "COHERENCE_DECAY": [
        "Plate XIII — Coherence Function",
        "M057 — Sabbath of Coherence",
        "P026 — Sabbath of Coherence",
    ],
    "REGISTER_MIXING": [
        "M060 — Lawful Motion Under Invariant Identity",
        "M001 — The Measure Within",
        "M054 / P023 — Geometry of Home",
    ],
    "SYMBOL_OVERLOAD": [
        "P023 — Geometry of Home",
        "Plate XIII — Coherence Function",
        "M051 — The Internal Compass",
    ],
    "GEOMETRY_DRIFT": [
        "P023 — Geometry of Home",
        "Plate X — Admissibility & Execution",
        "Plate XI — Rank-0 Architecture",
    ],
    "CRITICISM_LOAD": [
        "M044 — Admissibility Manifesto",
        "M059 — Deterministic Governance",
        "Plate X — Admissibility & Execution",
    ],
    "CONTAMINATION_RISK": [
        "M027 — Self-Empathy Stability Theorem",
        "M059 — Deterministic Governance",
        "Plate XI — Rank-0 Architecture",
    ],
}


REPAIR_ACTIONS = {
    "IDENTITY_DRIFT": "Clarify that state, mood, biology, perception, and output do not redefine I*.",
    "COHERENCE_DECAY": "Name the governing coherence condition and show how the thesis remains internally stable.",
    "REGISTER_MIXING": "Separate registers explicitly: spiritual meaning, philosophical claim, structural law, and biological analogy.",
    "SYMBOL_OVERLOAD": "Reduce symbolic density. Keep only symbols that directly serve the thesis.",
    "GEOMETRY_DRIFT": "Anchor the geometry: identify center, boundary, direction, and lawful return path.",
    "CRITICISM_LOAD": "Add a scope statement and answer likely objections without overextending the claim.",
    "CONTAMINATION_RISK": "Remove any phrasing where external state, audience reaction, or output appears to rewrite identity.",
}


def severity_from_risks(risks: List[ThesisRisk]) -> RepairSeverity:
    critical = [r for r in risks if r.risk >= 0.85]
    high = [r for r in risks if r.risk >= 0.70]
    rising = [r for r in risks if r.risk >= 0.50]

    if len(critical) >= 2:
        return RepairSeverity.HALT
    if len(critical) == 1 or len(high) >= 3:
        return RepairSeverity.STRUCTURAL
    if len(high) >= 1:
        return RepairSeverity.TARGETED
    if len(rising) >= 1:
        return RepairSeverity.LIGHT
    return RepairSeverity.NONE


def build_repair_plan(
    title: str,
    thesis_status: str,
    risks: List[ThesisRisk],
) -> ThesisRepairPlan:
    severity = severity_from_risks(risks)

    active = [r for r in risks if r.risk >= 0.50]
    if not active:
        primary_risks = []
    else:
        primary_risks = [r.domain for r in sorted(active, key=lambda x: x.risk, reverse=True)]

    repair_actions = []
    canonical_links = []

    for domain in primary_risks:
        action = REPAIR_ACTIONS.get(domain)
        if action and action not in repair_actions:
            repair_actions.append(action)

        for link in CANONICAL_LINKS.get(domain, []):
            if link not in canonical_links:
                canonical_links.append(link)

    if severity == RepairSeverity.NONE:
        repair_actions.append("No structural repair required. Thesis may proceed as written.")
        canonical_links.extend([
            "Plate XI — Rank-0 Architecture",
            "P026 — Sabbath of Coherence",
        ])

    guidance = publish_guidance(severity, thesis_status)

    return ThesisRepairPlan(
        severity=severity,
        thesis_status=thesis_status,
        primary_risks=primary_risks,
        repair_actions=repair_actions,
        canonical_links=canonical_links,
        publish_guidance=guidance,
    )


def publish_guidance(severity: RepairSeverity, thesis_status: str) -> str:
    if thesis_status != "ADMISSIBLE":
        return "Do not publish as canonical. Repair admissibility first."

    if severity == RepairSeverity.HALT:
        return "Halt expansion. Multiple critical risks would fracture the thesis."

    if severity == RepairSeverity.STRUCTURAL:
        return "Publish only after structural revision. The thesis needs rebalancing before expansion."

    if severity == RepairSeverity.TARGETED:
        return "Publish with targeted repair. Add clarifying sections before broad deployment."

    if severity == RepairSeverity.LIGHT:
        return "Publishable with light framing. Add one scope paragraph or register note."

    return "Publishable. No repair required beyond normal editing."


def print_repair_plan(title: str, plan: ThesisRepairPlan) -> None:
    print("\n=== 243 THESIS REPAIR PLAN ===")
    print("title          :", title)
    print("thesis status  :", plan.thesis_status)
    print("severity       :", plan.severity.value)
    print("publish guidance:", plan.publish_guidance)

    print("\n--- PRIMARY RISKS ---")
    if plan.primary_risks:
        for risk in plan.primary_risks:
            print("-", risk)
    else:
        print("- NONE")

    print("\n--- REPAIR ACTIONS ---")
    for action in plan.repair_actions:
        print("-", action)

    print("\n--- CANONICAL LINKS ---")
    for link in plan.canonical_links:
        print("-", link)


def test_thesis_repair() -> None:
    title = "The I Am: Mastering Duality Across Planes of Existence"

    risks = [
        ThesisRisk("REGISTER_MIXING", 0.4877, "STABLE"),
        ThesisRisk("SYMBOL_OVERLOAD", 0.2874, "STABLE"),
        ThesisRisk("GEOMETRY_DRIFT", 0.23, "STABLE"),
        ThesisRisk("CONTAMINATION_RISK", 0.13, "STABLE"),
        ThesisRisk("COHERENCE_DECAY", 0.1207, "STABLE"),
        ThesisRisk("CRITICISM_LOAD", 0.10, "STABLE"),
        ThesisRisk("IDENTITY_DRIFT", 0.0, "STABLE"),
    ]

    plan = build_repair_plan(
        title=title,
        thesis_status="ADMISSIBLE",
        risks=risks,
    )

    print_repair_plan(title, plan)


if __name__ == "__main__":
    test_thesis_repair()
