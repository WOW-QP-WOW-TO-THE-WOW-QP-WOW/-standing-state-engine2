# proximity_resolution_gate_243.py
# Standing State 243-node lattice
# Proximity Resolution Gate
#
# Thesis:
# Interpretation must converge as resolution increases
# and decay as resolution decreases.
#
# Law:
# Memory may support interpretation,
# but memory cannot permanently replace live signal.
#
# Compression:
# approach -> evidence confirms memory
# departure -> signal decays, memory supports temporarily, certainty must downgrade

from dataclasses import dataclass
from enum import Enum
from typing import Dict


class ResolutionAction(Enum):
    WAIT_FOR_MORE_RESOLUTION = "WAIT_FOR_MORE_RESOLUTION"
    HOLD_PROVISIONAL_SET = "HOLD_PROVISIONAL_SET"
    UPDATE_CONFIDENCE_FIELD = "UPDATE_CONFIDENCE_FIELD"
    ADMIT_RESOLVED_INTERPRETATION = "ADMIT_RESOLVED_INTERPRETATION"
    MEMORY_SUPPORTED_INTERPRETATION = "MEMORY_SUPPORTED_INTERPRETATION"
    DOWNGRADE_TO_PROVISIONAL = "DOWNGRADE_TO_PROVISIONAL"
    REJECT_PREMATURE_CERTAINTY = "REJECT_PREMATURE_CERTAINTY"
    WITNESS_CONTRADICTION = "WITNESS_CONTRADICTION"


@dataclass
class ResolutionState:
    system_name: str

    signal_clarity: float
    proximity: float
    resolution: float
    contradiction: float
    premature_certainty: float
    memory_match_strength: float
    evidence_growth: float

    # New departure/decay fields
    moving_toward: bool
    memory_age: float          # 0 fresh, 1 stale
    signal_decay: float        # 0 stable, 1 rapidly fading

    hypotheses: Dict[str, float]


@dataclass
class ResolutionDecision:
    system_name: str
    action: str
    reason: str
    leading_hypothesis: str
    confidence: float
    memory_supported: bool
    resolved: bool
    execution_allowed: bool


def clamp(value: float, low: float, high: float) -> float:
    return max(low, min(value, high))


def normalize_hypotheses(hypotheses: Dict[str, float]) -> Dict[str, float]:
    total = sum(max(v, 0.0) for v in hypotheses.values())

    if total <= 0:
        return {k: 0.0 for k in hypotheses}

    return {k: max(v, 0.0) / total for k, v in hypotheses.items()}


def leading_hypothesis(hypotheses: Dict[str, float]) -> tuple[str, float]:
    if not hypotheses:
        return "UNKNOWN", 0.0

    normalized = normalize_hypotheses(hypotheses)
    name = max(normalized, key=normalized.get)
    return name, normalized[name]


def resolution_confidence(state: ResolutionState) -> float:
    """
    Confidence rises with live signal and evidence.
    Confidence falls with contradiction and signal decay.

    Memory helps only temporarily.
    Old memory cannot replace current perception.
    """

    memory_support = state.memory_match_strength * (1.0 - state.memory_age)

    raw = (
        state.signal_clarity * 0.22
        + state.proximity * 0.18
        + state.resolution * 0.22
        + memory_support * 0.18
        + state.evidence_growth * 0.20
        - state.contradiction * 0.30
        - state.signal_decay * 0.20
    )

    return clamp(raw, 0.0, 1.0)


def proximity_resolution_gate(state: ResolutionState) -> ResolutionDecision:
    confidence = resolution_confidence(state)
    lead, lead_score = leading_hypothesis(state.hypotheses)

    memory_supported = (
        state.memory_match_strength >= 0.70
        and state.memory_age < 0.60
    )

    if state.contradiction > 0.50:
        return ResolutionDecision(
            state.system_name,
            ResolutionAction.WITNESS_CONTRADICTION.value,
            "Contradiction remains high. Witness before resolving interpretation.",
            lead,
            confidence,
            memory_supported,
            False,
            False,
        )

    if state.premature_certainty > 0.50 and confidence < 0.80:
        return ResolutionDecision(
            state.system_name,
            ResolutionAction.REJECT_PREMATURE_CERTAINTY.value,
            "Certainty exceeds resolution. Reject premature closure.",
            lead,
            confidence,
            memory_supported,
            False,
            False,
        )

    # Object moving away: certainty must decay unless live signal remains strong.
    if not state.moving_toward:
        if confidence >= 0.75 and memory_supported and state.signal_decay < 0.50:
            return ResolutionDecision(
                state.system_name,
                ResolutionAction.MEMORY_SUPPORTED_INTERPRETATION.value,
                "Signal is receding. Memory supports interpretation temporarily, but certainty must remain bounded.",
                lead,
                confidence,
                True,
                False,
                False,
            )

        if confidence >= 0.45:
            return ResolutionDecision(
                state.system_name,
                ResolutionAction.DOWNGRADE_TO_PROVISIONAL.value,
                "Resolution is decreasing. Downgrade from certainty to provisional interpretation.",
                lead,
                confidence,
                memory_supported,
                False,
                False,
            )

        return ResolutionDecision(
            state.system_name,
            ResolutionAction.WAIT_FOR_MORE_RESOLUTION.value,
            "Signal has faded below reliable interpretation. Memory cannot replace current signal.",
            lead,
            confidence,
            memory_supported,
            False,
            False,
        )

    # Object moving toward: allow convergence as resolution improves.
    if state.signal_clarity < 0.45 or state.resolution < 0.45:
        return ResolutionDecision(
            state.system_name,
            ResolutionAction.WAIT_FOR_MORE_RESOLUTION.value,
            "Signal too distant or unresolved. Continue observation.",
            lead,
            confidence,
            memory_supported,
            False,
            False,
        )

    if confidence < 0.65 or lead_score < 0.55:
        return ResolutionDecision(
            state.system_name,
            ResolutionAction.HOLD_PROVISIONAL_SET.value,
            "Multiple hypotheses remain admissible. Hold provisional set.",
            lead,
            confidence,
            memory_supported,
            False,
            False,
        )

    if confidence < 0.85:
        return ResolutionDecision(
            state.system_name,
            ResolutionAction.UPDATE_CONFIDENCE_FIELD.value,
            "Resolution improving. Update confidence without final closure.",
            lead,
            confidence,
            memory_supported,
            False,
            False,
        )

    return ResolutionDecision(
        state.system_name,
        ResolutionAction.ADMIT_RESOLVED_INTERPRETATION.value,
        "Resolution, signal clarity, proximity, and evidence growth support final interpretation.",
        lead,
        confidence,
        memory_supported,
        True,
        True,
    )


def print_decision(decision: ResolutionDecision) -> None:
    print("\n=== PROXIMITY RESOLUTION GATE ===")
    print(f"system               : {decision.system_name}")
    print(f"action               : {decision.action}")
    print(f"reason               : {decision.reason}")
    print(f"leading hypothesis   : {decision.leading_hypothesis}")
    print(f"confidence           : {decision.confidence}")
    print(f"memory supported     : {decision.memory_supported}")
    print(f"resolved             : {decision.resolved}")
    print(f"execution allowed    : {decision.execution_allowed}")


if __name__ == "__main__":
    tests = [
        ResolutionState(
            system_name="APPROACHING_FAR_ROUND_OBJECT",
            signal_clarity=0.35,
            proximity=0.20,
            resolution=0.30,
            contradiction=0.10,
            premature_certainty=0.10,
            memory_match_strength=0.40,
            evidence_growth=0.20,
            moving_toward=True,
            memory_age=0.20,
            signal_decay=0.10,
            hypotheses={"APPLE": 0.25, "BALL": 0.30, "BALLOON": 0.25, "UNKNOWN": 0.20},
        ),
        ResolutionState(
            system_name="APPROACHING_CLOSE_APPLE",
            signal_clarity=0.92,
            proximity=0.90,
            resolution=0.94,
            contradiction=0.02,
            premature_certainty=0.05,
            memory_match_strength=0.95,
            evidence_growth=0.90,
            moving_toward=True,
            memory_age=0.05,
            signal_decay=0.05,
            hypotheses={"APPLE": 0.96, "BALL": 0.02, "BALLOON": 0.01, "UNKNOWN": 0.01},
        ),
        ResolutionState(
            system_name="LEAVING_APPLE_MEMORY_FRESH",
            signal_clarity=0.70,
            proximity=0.55,
            resolution=0.60,
            contradiction=0.05,
            premature_certainty=0.10,
            memory_match_strength=0.92,
            evidence_growth=0.35,
            moving_toward=False,
            memory_age=0.20,
            signal_decay=0.35,
            hypotheses={"APPLE": 0.82, "BALL": 0.10, "BALLOON": 0.05, "UNKNOWN": 0.03},
        ),
        ResolutionState(
            system_name="LEAVING_APPLE_MEMORY_DECAYING",
            signal_clarity=0.45,
            proximity=0.30,
            resolution=0.38,
            contradiction=0.10,
            premature_certainty=0.10,
            memory_match_strength=0.85,
            evidence_growth=0.10,
            moving_toward=False,
            memory_age=0.55,
            signal_decay=0.65,
            hypotheses={"APPLE": 0.55, "BALL": 0.25, "BALLOON": 0.15, "UNKNOWN": 0.05},
        ),
        ResolutionState(
            system_name="LEAVING_SIGNAL_LOST",
            signal_clarity=0.20,
            proximity=0.10,
            resolution=0.15,
            contradiction=0.10,
            premature_certainty=0.10,
            memory_match_strength=0.70,
            evidence_growth=0.00,
            moving_toward=False,
            memory_age=0.90,
            signal_decay=0.90,
            hypotheses={"APPLE": 0.35, "BALL": 0.30, "BALLOON": 0.25, "UNKNOWN": 0.10},
        ),
        ResolutionState(
            system_name="PREMATURE_APPLE_CERTAINTY",
            signal_clarity=0.45,
            proximity=0.30,
            resolution=0.40,
            contradiction=0.10,
            premature_certainty=0.90,
            memory_match_strength=0.40,
            evidence_growth=0.30,
            moving_toward=True,
            memory_age=0.20,
            signal_decay=0.10,
            hypotheses={"APPLE": 0.60, "BALL": 0.20, "BALLOON": 0.15, "UNKNOWN": 0.05},
        ),
    ]

    for test in tests:
        print_decision(proximity_resolution_gate(test))
