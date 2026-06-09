# interpretation_gate_243.py
# Standing State 243-node lattice
# Interpretation Gate
#
# Thesis:
# Signal is not meaning.
# Meaning must be decoded through lawful inference.
#
# Sun analogy:
# We do not touch the sun directly.
# We observe signal, weigh evidence, remove contradiction,
# and form provisional interpretation.

from dataclasses import dataclass
from enum import Enum


class InterpretationAction(Enum):
    ADMIT_INTERPRETATION = "ADMIT_INTERPRETATION"
    PROVISIONAL_INTERPRETATION = "PROVISIONAL_INTERPRETATION"
    WAIT_FOR_MORE_SIGNAL = "WAIT_FOR_MORE_SIGNAL"
    REJECT_PROJECTION = "REJECT_PROJECTION"
    WITNESS_CONTRADICTION = "WITNESS_CONTRADICTION"
    HALT_FALSE_CERTAINTY = "HALT_FALSE_CERTAINTY"


@dataclass
class InterpretationState:
    system_name: str

    perception_admissible: bool
    signal_clarity: float
    evidence_weight: float
    cross_check_score: float
    mathematical_support: float
    scientific_support: float
    projection_risk: float
    false_certainty: float
    contradiction: float


@dataclass
class InterpretationDecision:
    system_name: str
    action: str
    reason: str
    interpretation_admissible: bool
    confidence: float
    execution_allowed: bool


def clamp(value: float, low: float, high: float) -> float:
    return max(low, min(value, high))


def interpretation_confidence(state: InterpretationState) -> float:
    confidence = (
        state.signal_clarity * 0.20
        + state.evidence_weight * 0.20
        + state.cross_check_score * 0.20
        + state.mathematical_support * 0.20
        + state.scientific_support * 0.20
    )
    return clamp(confidence, 0.0, 1.0)


def interpretation_gate(state: InterpretationState) -> InterpretationDecision:
    """
    Converts admissible perception into lawful interpretation.

    Perception alone does not grant meaning.
    Interpretation requires evidence, cross-checking,
    mathematical support, scientific support, and low projection.
    """

    confidence = interpretation_confidence(state)

    if not state.perception_admissible:
        return InterpretationDecision(
            system_name=state.system_name,
            action=InterpretationAction.WAIT_FOR_MORE_SIGNAL.value,
            reason="Perception is not yet admissible. Do not interpret unstable signal.",
            interpretation_admissible=False,
            confidence=confidence,
            execution_allowed=False,
        )

    if state.contradiction > 0:
        return InterpretationDecision(
            system_name=state.system_name,
            action=InterpretationAction.WITNESS_CONTRADICTION.value,
            reason="Contradiction remains in interpretation field. Witness before meaning assignment.",
            interpretation_admissible=False,
            confidence=confidence,
            execution_allowed=False,
        )

    if state.false_certainty > 0.50:
        return InterpretationDecision(
            system_name=state.system_name,
            action=InterpretationAction.HALT_FALSE_CERTAINTY.value,
            reason="Certainty exceeds evidence. Halt premature conclusion.",
            interpretation_admissible=False,
            confidence=confidence,
            execution_allowed=False,
        )

    if state.projection_risk > 0.50:
        return InterpretationDecision(
            system_name=state.system_name,
            action=InterpretationAction.REJECT_PROJECTION.value,
            reason="Projection risk detected. Interpretation is importing story into signal.",
            interpretation_admissible=False,
            confidence=confidence,
            execution_allowed=False,
        )

    if confidence < 0.55:
        return InterpretationDecision(
            system_name=state.system_name,
            action=InterpretationAction.WAIT_FOR_MORE_SIGNAL.value,
            reason="Evidence insufficient. Continue observation before assigning meaning.",
            interpretation_admissible=False,
            confidence=confidence,
            execution_allowed=False,
        )

    if confidence < 0.80:
        return InterpretationDecision(
            system_name=state.system_name,
            action=InterpretationAction.PROVISIONAL_INTERPRETATION.value,
            reason="Interpretation is plausible but not final. Hold as provisional.",
            interpretation_admissible=True,
            confidence=confidence,
            execution_allowed=False,
        )

    return InterpretationDecision(
        system_name=state.system_name,
        action=InterpretationAction.ADMIT_INTERPRETATION.value,
        reason="Signal, evidence, cross-checks, mathematics, and scientific support align.",
        interpretation_admissible=True,
        confidence=confidence,
        execution_allowed=True,
    )


def print_decision(decision: InterpretationDecision) -> None:
    print("\n=== INTERPRETATION GATE ===")
    print(f"system                       : {decision.system_name}")
    print(f"action                       : {decision.action}")
    print(f"reason                       : {decision.reason}")
    print(f"interpretation admissible    : {decision.interpretation_admissible}")
    print(f"confidence                   : {decision.confidence}")
    print(f"execution allowed            : {decision.execution_allowed}")


if __name__ == "__main__":
    tests = [
        InterpretationState(
            system_name="SUN_SPECTRUM_LAWFUL_INFERENCE",
            perception_admissible=True,
            signal_clarity=0.92,
            evidence_weight=0.90,
            cross_check_score=0.88,
            mathematical_support=0.91,
            scientific_support=0.93,
            projection_risk=0.05,
            false_certainty=0.05,
            contradiction=0.0,
        ),
        InterpretationState(
            system_name="LOW_EVIDENCE_SIGNAL",
            perception_admissible=True,
            signal_clarity=0.50,
            evidence_weight=0.40,
            cross_check_score=0.35,
            mathematical_support=0.30,
            scientific_support=0.35,
            projection_risk=0.10,
            false_certainty=0.10,
            contradiction=0.0,
        ),
        InterpretationState(
            system_name="PLAUSIBLE_BUT_PROVISIONAL",
            perception_admissible=True,
            signal_clarity=0.70,
            evidence_weight=0.68,
            cross_check_score=0.65,
            mathematical_support=0.72,
            scientific_support=0.70,
            projection_risk=0.10,
            false_certainty=0.10,
            contradiction=0.0,
        ),
        InterpretationState(
            system_name="PROJECTION_IN_SIGNAL",
            perception_admissible=True,
            signal_clarity=0.85,
            evidence_weight=0.80,
            cross_check_score=0.80,
            mathematical_support=0.80,
            scientific_support=0.80,
            projection_risk=0.90,
            false_certainty=0.10,
            contradiction=0.0,
        ),
        InterpretationState(
            system_name="FALSE_CERTAINTY",
            perception_admissible=True,
            signal_clarity=0.65,
            evidence_weight=0.50,
            cross_check_score=0.45,
            mathematical_support=0.40,
            scientific_support=0.42,
            projection_risk=0.10,
            false_certainty=0.90,
            contradiction=0.0,
        ),
        InterpretationState(
            system_name="PERCEPTION_NOT_ADMISSIBLE",
            perception_admissible=False,
            signal_clarity=0.90,
            evidence_weight=0.90,
            cross_check_score=0.90,
            mathematical_support=0.90,
            scientific_support=0.90,
            projection_risk=0.10,
            false_certainty=0.10,
            contradiction=0.0,
        ),
    ]

    for test in tests:
        print_decision(interpretation_gate(test))
