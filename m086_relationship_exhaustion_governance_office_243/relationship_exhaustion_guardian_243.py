"""
Relationship Exhaustion Guardian 243 — M086 Runtime Candidate

Status:
- M085: CANONICAL-ADMISSIBLE
- M086: CONSTRUCT / READY FOR DEPLOYMENT
- Relationship Capacity Inquiry: OPEN
- Exhaustion Governance Office: FUTURE RUNTIME TARGET / CANDIDATE MODULE

Purpose:
Detect and govern the basin between lawful development and fragmentation.

This module does not perform restoration.
This module does not classify fragmentation as growth.
This module does not canonize Relationship Capacity or Relationship Load.
Relationship Capacity (RC) and Relationship Load (RL) remain inquiry variables.

Compression:
Exhaustion is not fragmentation.
Strain is pressure.
Exhaustion is pressure exceeding sustainable relationship capacity.
Reorganization produces possibility.
Identity Verification determines continuity.
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, List, Any


class ExhaustionVerdict(str, Enum):
    COHERENT = "COHERENT"
    STRAIN_MONITOR = "STRAIN_MONITOR"
    EXHAUSTION_REVIEW = "EXHAUSTION_REVIEW"
    PRESERVATION_ROUTE = "PRESERVATION_ROUTE"
    FRAGMENTATION_RISK = "FRAGMENTATION_RISK"
    BLOCK_DEVELOPMENT = "BLOCK_DEVELOPMENT"


class ExhaustionState(str, Enum):
    FUNCTIONING = "FUNCTIONING"
    STRAINED = "STRAINED"
    EXHAUSTED = "EXHAUSTED"
    PRE_FRAGMENTATION = "PRE_FRAGMENTATION"
    RELEASE_ONLY = "RELEASE_ONLY"


@dataclass
class RelationshipExhaustionSignal:
    relationship_load: float = 0.0
    relationship_capacity: float = 1.0
    restoration_available: float = 1.0
    reversibility: float = 1.0
    participation_symmetry: float = 1.0
    developmental_return: float = 1.0
    identity_preservation: float = 1.0
    fragmentation_pressure: float = 0.0
    notes: Dict[str, Any] = field(default_factory=dict)


@dataclass
class RelationshipExhaustionResult:
    module: str
    verdict: ExhaustionVerdict
    state: ExhaustionState
    exhaustion_index: float
    relationship_load: float
    relationship_capacity: float
    message: str
    flags: List[str]
    route: str
    m086_status: str = "CONSTRUCT"
    rc_status: str = "INQUIRY_VARIABLE"

    def as_dict(self) -> Dict[str, Any]:
        return {
            "module": self.module,
            "verdict": self.verdict.value,
            "state": self.state.value,
            "exhaustion_index": round(self.exhaustion_index, 4),
            "relationship_load": round(self.relationship_load, 4),
            "relationship_capacity": round(self.relationship_capacity, 4),
            "message": self.message,
            "flags": self.flags,
            "route": self.route,
            "m086_status": self.m086_status,
            "relationship_capacity_status": self.rc_status,
        }


def clamp01(value: float) -> float:
    return max(0.0, min(1.0, float(value)))


def compute_exhaustion_index(signal: RelationshipExhaustionSignal) -> float:
    """
    Exploratory exhaustion index.

    This formula is a runtime heuristic, not final doctrine.
    """
    load = clamp01(signal.relationship_load)
    capacity = clamp01(signal.relationship_capacity)

    load_over_capacity = clamp01(load - capacity)
    restoration_gap = clamp01(1.0 - signal.restoration_available)
    reversibility_gap = clamp01(1.0 - signal.reversibility)
    asymmetry = clamp01(1.0 - signal.participation_symmetry)
    return_loss = clamp01(1.0 - signal.developmental_return)
    identity_risk = clamp01(1.0 - signal.identity_preservation)
    fragmentation = clamp01(signal.fragmentation_pressure)

    return clamp01(
        (0.24 * load_over_capacity)
        + (0.16 * restoration_gap)
        + (0.16 * reversibility_gap)
        + (0.14 * asymmetry)
        + (0.14 * return_loss)
        + (0.08 * identity_risk)
        + (0.08 * fragmentation)
    )


def relationship_exhaustion_guardian_243(signal: RelationshipExhaustionSignal) -> RelationshipExhaustionResult:
    load = clamp01(signal.relationship_load)
    capacity = clamp01(signal.relationship_capacity)
    exhaustion_index = compute_exhaustion_index(signal)
    flags: List[str] = []

    if load > capacity:
        flags.append("RL_GT_RC")
    if signal.participation_symmetry < 0.70:
        flags.append("PARTICIPATION_ASYMMETRY")
    if signal.developmental_return < 0.70:
        flags.append("DEVELOPMENTAL_RETURN_LOW")
    if signal.restoration_available < 0.60:
        flags.append("RESTORATION_CAPACITY_LOW")
    if signal.reversibility < 0.60:
        flags.append("REVERSIBILITY_LOW")
    if signal.identity_preservation < 0.82:
        flags.append("IDENTITY_PRESERVATION_REVIEW")
    if signal.fragmentation_pressure >= 0.70:
        flags.append("FRAGMENTATION_PRESSURE_HIGH")

    if signal.fragmentation_pressure >= 0.82 or exhaustion_index >= 0.72:
        return RelationshipExhaustionResult(
            module="relationship_exhaustion_guardian_243",
            verdict=ExhaustionVerdict.FRAGMENTATION_RISK,
            state=ExhaustionState.PRE_FRAGMENTATION,
            exhaustion_index=exhaustion_index,
            relationship_load=load,
            relationship_capacity=capacity,
            message="Pre-fragmentation basin detected. Route to preservation/restoration review. Fragmentation remains release-only, never growth.",
            flags=flags + ["FRAGMENTATION_NOT_DEVELOPMENT", "RELEASE_ONLY_IF_FRAGMENTATION_OCCURS"],
            route="SABBATH_BASIN__RESTORATION_FIELDS__REVERSIBILITY_REVIEW",
        )

    if exhaustion_index >= 0.52 or (load > capacity and signal.developmental_return < 0.75):
        return RelationshipExhaustionResult(
            module="relationship_exhaustion_guardian_243",
            verdict=ExhaustionVerdict.PRESERVATION_ROUTE,
            state=ExhaustionState.EXHAUSTED,
            exhaustion_index=exhaustion_index,
            relationship_load=load,
            relationship_capacity=capacity,
            message="Relationship exhaustion detected. Preserve coherence before fragmentation.",
            flags=flags + ["EXHAUSTION_GOVERNANCE_ACTIVE"],
            route="ATTENTION_REVIEW__REST_REVIEW__CAPACITY_PRESERVATION",
        )

    if exhaustion_index >= 0.28 or load >= 0.55:
        return RelationshipExhaustionResult(
            module="relationship_exhaustion_guardian_243",
            verdict=ExhaustionVerdict.STRAIN_MONITOR,
            state=ExhaustionState.STRAINED,
            exhaustion_index=exhaustion_index,
            relationship_load=load,
            relationship_capacity=capacity,
            message="Relationship strain visible. Monitor load/capacity before exhaustion.",
            flags=flags + ["STRAIN_VISIBLE"],
            route="ATTENTION_REST_GUARDIANS",
        )

    return RelationshipExhaustionResult(
        module="relationship_exhaustion_guardian_243",
        verdict=ExhaustionVerdict.COHERENT,
        state=ExhaustionState.FUNCTIONING,
        exhaustion_index=exhaustion_index,
        relationship_load=load,
        relationship_capacity=capacity,
        message="Relationship functioning. No exhaustion governance required.",
        flags=flags,
        route="CONTINUE_DEVELOPMENT",
    )


def dashboard(result: RelationshipExhaustionResult) -> None:
    print("=== RELATIONSHIP EXHAUSTION GUARDIAN 243 ===")
    print(f"module                 : {result.module}")
    print(f"M086 status            : {result.m086_status}")
    print(f"RC/RL status           : {result.rc_status}")
    print(f"verdict                : {result.verdict.value}")
    print(f"state                  : {result.state.value}")
    print(f"relationship load      : {result.relationship_load:.4f}")
    print(f"relationship capacity  : {result.relationship_capacity:.4f}")
    print(f"exhaustion index       : {result.exhaustion_index:.4f}")
    print(f"route                  : {result.route}")
    print(f"message                : {result.message}")
    if result.flags:
        print(f"flags                  : {', '.join(result.flags)}")


if __name__ == "__main__":
    demo = RelationshipExhaustionSignal(
        relationship_load=0.82,
        relationship_capacity=0.46,
        restoration_available=0.48,
        reversibility=0.52,
        participation_symmetry=0.64,
        developmental_return=0.58,
        identity_preservation=0.91,
        fragmentation_pressure=0.66,
    )
    dashboard(relationship_exhaustion_guardian_243(demo))
