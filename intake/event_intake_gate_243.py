# intake/event_intake_gate_243.py
# Standing State 243 — Engine 2
# Event Intake Gate
#
# Function:
# Convert real-world events into lawful interpretation and restoration routing.
#
# Compression:
# Events enter interpretation only after identity remains untouched.

from dataclasses import dataclass
from enum import Enum


class GateStatus(str, Enum):
    EXECUTE = "EXECUTE"
    RESTORE = "RESTORE"
    HALT = "HALT"


@dataclass
class EventIntakeInput:
    identity_coordinate: str
    event_signal: str
    event_context: str

    identity_stability: float = 1.0
    perception_admissibility: float = 1.0
    interpretation_clarity: float = 1.0
    jurisdiction_alignment: float = 1.0
    restoration_capacity: float = 1.0
    response_readiness: float = 1.0

    shock_pressure: float = 0.0
    fear_pressure: float = 0.0
    anger_pressure: float = 0.0
    narrative_pressure: float = 0.0
    blame_pressure: float = 0.0
    urgency_pressure: float = 0.0


@dataclass
class EventIntakeResult:
    status: GateStatus
    reason: str
    event_admitted: bool
    response_authorized: bool
    recommended_path: str
    drift_detected: bool
    compression: str


def clamp(value: float) -> float:
    return max(0.0, min(1.0, value))


def event_intake_gate(
    state: EventIntakeInput,
    restore_threshold: float = 0.35,
    execute_threshold: float = 0.70,
    halt_threshold: float = 0.65,
) -> EventIntakeResult:
    """
    Event Intake Gate:
    Events are treated as incoming force.

    They must be filtered through:
    - identity stability
    - perception admissibility
    - interpretation clarity
    - jurisdiction alignment
    - restoration capacity
    - response readiness

    It halts when event processing is captured by:
    - shock
    - fear
    - anger
    - narrative pressure
    - blame
    - urgency
    """

    identity = clamp(state.identity_stability)
    perception = clamp(state.perception_admissibility)
    interpretation = clamp(state.interpretation_clarity)
    jurisdiction = clamp(state.jurisdiction_alignment)
    restoration = clamp(state.restoration_capacity)
    readiness = clamp(state.response_readiness)

    shock = clamp(state.shock_pressure)
    fear = clamp(state.fear_pressure)
    anger = clamp(state.anger_pressure)
    narrative = clamp(state.narrative_pressure)
    blame = clamp(state.blame_pressure)
    urgency = clamp(state.urgency_pressure)

    drift_load = max(shock, fear, anger, narrative, blame, urgency)
    event_capacity = min(identity, perception, interpretation, jurisdiction, restoration, readiness)

    if not state.identity_coordinate:
        return EventIntakeResult(
            status=GateStatus.HALT,
            reason="missing identity coordinate; event cannot be processed without I* reference",
            event_admitted=False,
            response_authorized=False,
            recommended_path="HALT -> I* Phase Lock Guardian",
            drift_detected=True,
            compression="No I*, no lawful event interpretation.",
        )

    if not state.event_signal.strip():
        return EventIntakeResult(
            status=GateStatus.RESTORE,
            reason="no event signal present",
            event_admitted=False,
            response_authorized=False,
            recommended_path="RESTORE -> wait for addressable event signal",
            drift_detected=False,
            compression="Event intake waits until signal becomes addressable.",
        )

    if identity < execute_threshold:
        return EventIntakeResult(
            status=GateStatus.HALT,
            reason="identity stability below execution threshold",
            event_admitted=False,
            response_authorized=False,
            recommended_path="HALT -> I* Phase Lock Guardian / Self-Witness",
            drift_detected=drift_load >= restore_threshold,
            compression="Event cannot enter interpretation while identity is unstable.",
        )

    if drift_load >= halt_threshold:
        return EventIntakeResult(
            status=GateStatus.HALT,
            reason="event processing captured by shock, fear, anger, narrative pressure, blame, or urgency",
            event_admitted=False,
            response_authorized=False,
            recommended_path="HALT -> Self-Witness / Sabbath Restoration / Anger & Conflict",
            drift_detected=True,
            compression="Event captured by drift. Halt before interpretation hardens.",
        )

    if perception < execute_threshold:
        return EventIntakeResult(
            status=GateStatus.RESTORE,
            reason="perception admissibility below execution threshold",
            event_admitted=False,
            response_authorized=False,
            recommended_path="RESTORE -> Perception Admissibility Gate",
            drift_detected=drift_load >= restore_threshold,
            compression="Perception restores before event meaning is assigned.",
        )

    if interpretation < execute_threshold:
        return EventIntakeResult(
            status=GateStatus.RESTORE,
            reason="interpretation clarity below execution threshold",
            event_admitted=True,
            response_authorized=False,
            recommended_path="RESTORE -> Interpretation Gate / Counsel & Teachability",
            drift_detected=drift_load >= restore_threshold,
            compression="Event admitted; meaning waits for lawful interpretation.",
        )

    if jurisdiction < execute_threshold:
        return EventIntakeResult(
            status=GateStatus.RESTORE,
            reason="jurisdiction alignment below execution threshold",
            event_admitted=True,
            response_authorized=False,
            recommended_path="RESTORE -> Jurisdiction Boundary Gate",
            drift_detected=drift_load >= restore_threshold,
            compression="Event cannot rewrite identity or cross jurisdiction.",
        )

    if event_capacity < restore_threshold:
        return EventIntakeResult(
            status=GateStatus.RESTORE,
            reason="event capacity below restoration threshold",
            event_admitted=True,
            response_authorized=False,
            recommended_path="RESTORE -> Event review stack",
            drift_detected=drift_load >= restore_threshold,
            compression="Event waits until restoration can carry response.",
        )

    return EventIntakeResult(
        status=GateStatus.EXECUTE,
        reason="event passed identity stability, perception, interpretation, jurisdiction, restoration, readiness, and drift checks",
        event_admitted=True,
        response_authorized=True,
        recommended_path="EXECUTE -> lawful response / 243 Runtime",
        drift_detected=drift_load >= restore_threshold,
        compression="Events enter interpretation only after identity remains untouched.",
    )


def module_status():
    return {
        "module": "intake/event_intake_gate_243.py",
        "status": "PASS",
        "family": "Intake / Event",
        "placement": "Real-world Event -> Event Intake -> Interpretation / Restoration Routing",
        "description": "Routes real-world events through identity stability, perception admissibility, interpretation clarity, jurisdiction alignment, restoration capacity, response readiness, and drift detection.",
        "compression": "Events enter interpretation only after identity remains untouched.",
    }


if __name__ == "__main__":
    sample = EventIntakeInput(
        identity_coordinate="I*",
        event_signal="unexpected external event",
        event_context="respond without identity drift",
        identity_stability=0.95,
        perception_admissibility=0.90,
        interpretation_clarity=0.85,
        jurisdiction_alignment=0.95,
        restoration_capacity=0.85,
        response_readiness=0.90,
        shock_pressure=0.05,
        fear_pressure=0.05,
        anger_pressure=0.05,
        narrative_pressure=0.05,
        blame_pressure=0.00,
        urgency_pressure=0.05,
    )

    result = event_intake_gate(sample)

    print("=== EVENT INTAKE GATE ===")
    print("status              :", result.status.value)
    print("reason              :", result.reason)
    print("event admitted      :", result.event_admitted)
    print("response authorized :", result.response_authorized)
    print("recommended path    :", result.recommended_path)
    print("drift detected      :", result.drift_detected)
    print("compression         :", result.compression)
