# wisdom/proverbs_first_principle_gate_243.py
# Standing State 243 — Engine 2
# Proverbs Fear of the LORD / First Principle Gate
#
# Placement:
# Justice & False Witness -> First Principle -> Wisdom Ordering
#
# Function:
# First principle governs all wisdom before execution.
# The fear of the LORD is treated as highest-order reverence,
# lawful ordering, humility before truth, and refusal to let
# appetite, pride, or outcome become the governing coordinate.

from dataclasses import dataclass
from enum import Enum


class GateStatus(str, Enum):
    EXECUTE = "EXECUTE"
    RESTORE = "RESTORE"
    HALT = "HALT"


@dataclass
class FirstPrincipleInput:
    identity_coordinate: str
    wisdom_signal: str
    execution_context: str

    reverence_alignment: float = 1.0
    humility_before_truth: float = 1.0
    first_principle_clarity: float = 1.0
    lawful_ordering: float = 1.0
    identity_submission: float = 1.0
    outcome_nonattachment: float = 1.0

    pride_pressure: float = 0.0
    appetite_pressure: float = 0.0
    outcome_idolatry_pressure: float = 0.0
    self_exaltation_pressure: float = 0.0
    fear_of_man_pressure: float = 0.0
    lawless_autonomy_pressure: float = 0.0


@dataclass
class FirstPrincipleResult:
    status: GateStatus
    reason: str
    wisdom_authorized: bool
    reverence_pass: bool
    humility_pass: bool
    ordering_pass: bool
    drift_detected: bool
    compression: str


def clamp(value: float) -> float:
    return max(0.0, min(1.0, value))


def proverbs_first_principle_gate(
    state: FirstPrincipleInput,
    restore_threshold: float = 0.35,
    execute_threshold: float = 0.70,
    halt_threshold: float = 0.65,
) -> FirstPrincipleResult:
    """
    Proverbs Fear of the LORD / First Principle Gate:
    Wisdom is treated as ordered reverence before execution.

    It must be filtered through:
    - reverence alignment
    - humility before truth
    - first-principle clarity
    - lawful ordering
    - identity submission to I*
    - outcome nonattachment

    It halts when wisdom is captured by:
    - pride
    - appetite
    - outcome idolatry
    - self-exaltation
    - fear of man
    - lawless autonomy
    """

    reverence = clamp(state.reverence_alignment)
    humility = clamp(state.humility_before_truth)
    clarity = clamp(state.first_principle_clarity)
    ordering = clamp(state.lawful_ordering)
    submission = clamp(state.identity_submission)
    nonattachment = clamp(state.outcome_nonattachment)

    pride = clamp(state.pride_pressure)
    appetite = clamp(state.appetite_pressure)
    outcome_idolatry = clamp(state.outcome_idolatry_pressure)
    self_exaltation = clamp(state.self_exaltation_pressure)
    fear_of_man = clamp(state.fear_of_man_pressure)
    autonomy = clamp(state.lawless_autonomy_pressure)

    drift_load = max(
        pride,
        appetite,
        outcome_idolatry,
        self_exaltation,
        fear_of_man,
        autonomy,
    )

    first_principle_capacity = min(
        reverence,
        humility,
        clarity,
        ordering,
        submission,
        nonattachment,
    )

    reverence_pass = reverence >= execute_threshold
    humility_pass = humility >= execute_threshold
    ordering_pass = ordering >= execute_threshold
    drift_detected = drift_load >= restore_threshold

    if not state.identity_coordinate:
        return FirstPrincipleResult(
            status=GateStatus.HALT,
            reason="missing identity coordinate; first principle cannot execute without I* reference",
            wisdom_authorized=False,
            reverence_pass=False,
            humility_pass=False,
            ordering_pass=False,
            drift_detected=True,
            compression="No I*, no ordered wisdom.",
        )

    if not state.wisdom_signal.strip():
        return FirstPrincipleResult(
            status=GateStatus.RESTORE,
            reason="no wisdom signal present; stillness remains admissible",
            wisdom_authorized=False,
            reverence_pass=reverence_pass,
            humility_pass=humility_pass,
            ordering_pass=ordering_pass,
            drift_detected=False,
            compression="Wisdom waits until first principle is visible.",
        )

    if drift_load >= halt_threshold:
        return FirstPrincipleResult(
            status=GateStatus.HALT,
            reason="wisdom process captured by pride, appetite, outcome idolatry, self-exaltation, fear of man, or lawless autonomy",
            wisdom_authorized=False,
            reverence_pass=reverence_pass,
            humility_pass=humility_pass,
            ordering_pass=ordering_pass,
            drift_detected=True,
            compression="First principle displaced by drift. Halt before execution.",
        )

    if reverence < execute_threshold:
        return FirstPrincipleResult(
            status=GateStatus.RESTORE,
            reason="reverence alignment below execution threshold",
            wisdom_authorized=False,
            reverence_pass=False,
            humility_pass=humility_pass,
            ordering_pass=ordering_pass,
            drift_detected=drift_detected,
            compression="Wisdom restores when reverence returns to first place.",
        )

    if humility < execute_threshold:
        return FirstPrincipleResult(
            status=GateStatus.RESTORE,
            reason="humility before truth below execution threshold",
            wisdom_authorized=False,
            reverence_pass=reverence_pass,
            humility_pass=False,
            ordering_pass=ordering_pass,
            drift_detected=drift_detected,
            compression="Truth must govern before self-expression moves.",
        )

    if ordering < execute_threshold:
        return FirstPrincipleResult(
            status=GateStatus.RESTORE,
            reason="lawful ordering below execution threshold",
            wisdom_authorized=False,
            reverence_pass=reverence_pass,
            humility_pass=humility_pass,
            ordering_pass=False,
            drift_detected=drift_detected,
            compression="Order restores before wisdom executes.",
        )

    if first_principle_capacity < restore_threshold:
        return FirstPrincipleResult(
            status=GateStatus.RESTORE,
            reason="first principle requires restoration: clarity, submission, nonattachment, reverence, humility, or order is insufficient",
            wisdom_authorized=False,
            reverence_pass=reverence_pass,
            humility_pass=humility_pass,
            ordering_pass=ordering_pass,
            drift_detected=drift_detected,
            compression="First principle waits until wisdom can carry order.",
        )

    return FirstPrincipleResult(
        status=GateStatus.EXECUTE,
        reason="wisdom passed reverence, humility, first-principle clarity, lawful ordering, identity submission, nonattachment, and drift checks",
        wisdom_authorized=True,
        reverence_pass=True,
        humility_pass=True,
        ordering_pass=True,
        drift_detected=drift_detected,
        compression="First principle governs all wisdom before execution.",
    )


def module_status():
    return {
        "module": "wisdom/proverbs_first_principle_gate_243.py",
        "status": "PASS",
        "family": "Wisdom / First Principle",
        "placement": "Justice & False Witness -> First Principle -> Wisdom Ordering",
        "description": "Filters wisdom through reverence, humility before truth, first-principle clarity, lawful ordering, identity submission, outcome nonattachment, and drift detection before execution.",
        "compression": "First principle governs all wisdom before execution.",
    }


if __name__ == "__main__":
    sample = FirstPrincipleInput(
        identity_coordinate="I*",
        wisdom_signal="order wisdom under first principle",
        execution_context="govern action before motion executes",
        reverence_alignment=0.95,
        humility_before_truth=0.90,
        first_principle_clarity=0.95,
        lawful_ordering=0.90,
        identity_submission=0.95,
        outcome_nonattachment=0.85,
        pride_pressure=0.05,
        appetite_pressure=0.05,
        outcome_idolatry_pressure=0.00,
        self_exaltation_pressure=0.00,
        fear_of_man_pressure=0.05,
        lawless_autonomy_pressure=0.00,
    )

    result = proverbs_first_principle_gate(sample)

    print("=== PROVERBS FIRST PRINCIPLE GATE ===")
    print("status                 :", result.status.value)
    print("reason                 :", result.reason)
    print("wisdom authorized      :", result.wisdom_authorized)
    print("reverence pass         :", result.reverence_pass)
    print("humility pass          :", result.humility_pass)
    print("ordering pass          :", result.ordering_pass)
    print("drift detected         :", result.drift_detected)
    print("compression            :", result.compression)
