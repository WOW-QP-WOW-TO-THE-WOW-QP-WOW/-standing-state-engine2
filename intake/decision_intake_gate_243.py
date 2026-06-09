# intake/decision_intake_gate_243.py
# Standing State 243 — Engine 2
# Decision Intake Gate
#
# Function:
# Convert real-world choices into lawful EXECUTE / RESTORE / HALT routing.
#
# Compression:
# Decisions must preserve identity before motion executes.

from dataclasses import dataclass
from enum import Enum


class GateStatus(str, Enum):
    EXECUTE = "EXECUTE"
    RESTORE = "RESTORE"
    HALT = "HALT"


@dataclass
class DecisionIntakeInput:
    identity_coordinate: str
    decision_question: str
    intended_action: str

    clarity_level: float = 1.0
    prudence_alignment: float = 1.0
    counsel_alignment: float = 1.0
    desire_alignment: float = 1.0
    marketplace_integrity: float = 1.0
    first_principle_alignment: float = 1.0

    urgency_pressure: float = 0.0
    fear_pressure: float = 0.0
    validation_pressure: float = 0.0
    appetite_pressure: float = 0.0
    confusion_pressure: float = 0.0
    external_pressure: float = 0.0


@dataclass
class DecisionIntakeResult:
    status: GateStatus
    reason: str
    decision_authorized: bool
    recommended_path: str
    drift_detected: bool
    compression: str


def clamp(value: float) -> float:
    return max(0.0, min(1.0, value))


def decision_intake_gate(
    state: DecisionIntakeInput,
    restore_threshold: float = 0.35,
    execute_threshold: float = 0.70,
    halt_threshold: float = 0.65,
) -> DecisionIntakeResult:
    clarity = clamp(state.clarity_level)
    prudence = clamp(state.prudence_alignment)
    counsel = clamp(state.counsel_alignment)
    desire = clamp(state.desire_alignment)
    marketplace = clamp(state.marketplace_integrity)
    first = clamp(state.first_principle_alignment)

    urgency = clamp(state.urgency_pressure)
    fear = clamp(state.fear_pressure)
    validation = clamp(state.validation_pressure)
    appetite = clamp(state.appetite_pressure)
    confusion = clamp(state.confusion_pressure)
    external = clamp(state.external_pressure)

    drift_load = max(urgency, fear, validation, appetite, confusion, external)
    decision_capacity = min(clarity, prudence, counsel, desire, marketplace, first)

    if not state.identity_coordinate:
        return DecisionIntakeResult(
            GateStatus.HALT,
            "missing identity coordinate; decision cannot execute without I* reference",
            False,
            "HALT -> I* Phase Lock Guardian",
            True,
            "No I*, no lawful decision.",
        )

    if not state.decision_question.strip():
        return DecisionIntakeResult(
            GateStatus.RESTORE,
            "no decision question present",
            False,
            "RESTORE -> clarify decision question",
            False,
            "Decision waits until the question becomes addressable.",
        )

    if drift_load >= halt_threshold:
        return DecisionIntakeResult(
            GateStatus.HALT,
            "decision captured by urgency, fear, validation, appetite, confusion, or external pressure",
            False,
            "HALT -> Self-Witness / First Principle / Counsel",
            True,
            "Decision captured by drift. Halt before motion.",
        )

    if first < execute_threshold:
        return DecisionIntakeResult(
            GateStatus.RESTORE,
            "first-principle alignment below execution threshold",
            False,
            "RESTORE -> Proverbs First Principle Gate",
            drift_load >= restore_threshold,
            "First principle restores before decision moves.",
        )

    if prudence < execute_threshold:
        return DecisionIntakeResult(
            GateStatus.RESTORE,
            "prudence below execution threshold",
            False,
            "RESTORE -> Proverbs Prudence & Forethought Gate",
            drift_load >= restore_threshold,
            "Wisdom must see downstream before decision executes.",
        )

    if counsel < restore_threshold:
        return DecisionIntakeResult(
            GateStatus.RESTORE,
            "counsel alignment below restoration threshold",
            False,
            "RESTORE -> Counsel & Teachability Gate",
            drift_load >= restore_threshold,
            "Counsel restores blind spots before motion hardens.",
        )

    if decision_capacity < restore_threshold:
        return DecisionIntakeResult(
            GateStatus.RESTORE,
            "decision capacity below restoration threshold",
            False,
            "RESTORE -> Decision review stack",
            drift_load >= restore_threshold,
            "Decision waits until coherence can carry action.",
        )

    return DecisionIntakeResult(
        GateStatus.EXECUTE,
        "decision passed clarity, prudence, counsel, desire, marketplace integrity, first principle, and drift checks",
        True,
        "EXECUTE -> 243 Runtime",
        drift_load >= restore_threshold,
        "Decisions must preserve identity before motion executes.",
    )


def module_status():
    return {
        "module": "intake/decision_intake_gate_243.py",
        "status": "PASS",
        "family": "Intake / Decision",
        "placement": "Real-world Choice -> Decision Intake -> Engine 2 Runtime",
        "description": "Routes decisions through clarity, prudence, counsel, desire, marketplace integrity, first principle, and drift detection.",
        "compression": "Decisions must preserve identity before motion executes.",
    }


if __name__ == "__main__":
    sample = DecisionIntakeInput(
        identity_coordinate="I*",
        decision_question="Should this action execute?",
        intended_action="execute lawful next step",
        clarity_level=0.90,
        prudence_alignment=0.90,
        counsel_alignment=0.85,
        desire_alignment=0.90,
        marketplace_integrity=0.90,
        first_principle_alignment=0.95,
        urgency_pressure=0.05,
        fear_pressure=0.05,
        validation_pressure=0.00,
        appetite_pressure=0.05,
        confusion_pressure=0.05,
        external_pressure=0.05,
    )

    result = decision_intake_gate(sample)

    print("=== DECISION INTAKE GATE ===")
    print("status              :", result.status.value)
    print("reason              :", result.reason)
    print("decision authorized :", result.decision_authorized)
    print("recommended path    :", result.recommended_path)
    print("drift detected      :", result.drift_detected)
    print("compression         :", result.compression)
