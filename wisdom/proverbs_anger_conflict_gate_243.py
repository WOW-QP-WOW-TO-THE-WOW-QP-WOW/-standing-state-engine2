# wisdom/proverbs_anger_conflict_gate_243.py
# Standing State 243 — Engine 2
# Proverbs Anger & Conflict Gate
#
# Placement:
# Counsel & Teachability -> Anger & Conflict -> Lawful Correction / Peace
#
# Function:
# Anger must restore justice without burning the vessel.
# Conflict is lawful only when restraint, timing, justice,
# peacemaking, restoration intent, and I* alignment remain intact.

from dataclasses import dataclass
from enum import Enum


class GateStatus(str, Enum):
    EXECUTE = "EXECUTE"
    RESTORE = "RESTORE"
    HALT = "HALT"


@dataclass
class AngerConflictInput:
    identity_coordinate: str
    anger_signal: str
    conflict_context: str

    restraint_level: float = 1.0
    timing_alignment: float = 1.0
    justice_alignment: float = 1.0
    peacemaking_capacity: float = 1.0
    restoration_intent: float = 1.0
    lawful_correction_value: float = 1.0

    vengeance_pressure: float = 0.0
    escalation_pressure: float = 0.0
    contempt_pressure: float = 0.0
    humiliation_pressure: float = 0.0
    reactive_speech_pressure: float = 0.0
    force_pressure: float = 0.0


@dataclass
class AngerConflictResult:
    status: GateStatus
    reason: str
    conflict_authorized: bool
    restraint_pass: bool
    justice_pass: bool
    peacemaking_pass: bool
    drift_detected: bool
    compression: str


def clamp(value: float) -> float:
    return max(0.0, min(1.0, value))


def proverbs_anger_conflict_gate(
    state: AngerConflictInput,
    restore_threshold: float = 0.35,
    execute_threshold: float = 0.70,
    halt_threshold: float = 0.65,
) -> AngerConflictResult:
    """
    Proverbs Anger & Conflict Gate:
    Anger is treated as high-energy correction force.

    It must be filtered through:
    - restraint
    - timing
    - justice
    - peacemaking
    - restoration intent
    - lawful correction value

    It halts when anger is captured by:
    - vengeance
    - escalation
    - contempt
    - humiliation
    - reactive speech
    - uncontrolled force
    """

    restraint = clamp(state.restraint_level)
    timing = clamp(state.timing_alignment)
    justice = clamp(state.justice_alignment)
    peace = clamp(state.peacemaking_capacity)
    restoration = clamp(state.restoration_intent)
    correction = clamp(state.lawful_correction_value)

    vengeance = clamp(state.vengeance_pressure)
    escalation = clamp(state.escalation_pressure)
    contempt = clamp(state.contempt_pressure)
    humiliation = clamp(state.humiliation_pressure)
    reactive_speech = clamp(state.reactive_speech_pressure)
    force = clamp(state.force_pressure)

    drift_load = max(
        vengeance,
        escalation,
        contempt,
        humiliation,
        reactive_speech,
        force,
    )

    anger_capacity = min(
        restraint,
        timing,
        justice,
        peace,
        restoration,
        correction,
    )

    restraint_pass = restraint >= execute_threshold
    justice_pass = justice >= execute_threshold
    peacemaking_pass = peace >= restore_threshold
    drift_detected = drift_load >= restore_threshold

    if not state.identity_coordinate:
        return AngerConflictResult(
            status=GateStatus.HALT,
            reason="missing identity coordinate; anger cannot execute without I* reference",
            conflict_authorized=False,
            restraint_pass=False,
            justice_pass=False,
            peacemaking_pass=False,
            drift_detected=True,
            compression="No I*, no lawful conflict.",
        )

    if not state.anger_signal.strip():
        return AngerConflictResult(
            status=GateStatus.RESTORE,
            reason="no anger signal present; peace remains admissible",
            conflict_authorized=False,
            restraint_pass=restraint_pass,
            justice_pass=justice_pass,
            peacemaking_pass=peacemaking_pass,
            drift_detected=False,
            compression="Peace remains lawful when anger has no assigned correction.",
        )

    if drift_load >= halt_threshold:
        return AngerConflictResult(
            status=GateStatus.HALT,
            reason="anger captured by vengeance, escalation, contempt, humiliation, reactive speech, or uncontrolled force",
            conflict_authorized=False,
            restraint_pass=restraint_pass,
            justice_pass=justice_pass,
            peacemaking_pass=peacemaking_pass,
            drift_detected=True,
            compression="Anger captured by drift. Halt before the vessel burns.",
        )

    if restraint < execute_threshold:
        return AngerConflictResult(
            status=GateStatus.RESTORE,
            reason="restraint below execution threshold",
            conflict_authorized=False,
            restraint_pass=False,
            justice_pass=justice_pass,
            peacemaking_pass=peacemaking_pass,
            drift_detected=drift_detected,
            compression="Anger waits until restraint can carry force.",
        )

    if justice < execute_threshold:
        return AngerConflictResult(
            status=GateStatus.HALT,
            reason="justice alignment below execution threshold",
            conflict_authorized=False,
            restraint_pass=restraint_pass,
            justice_pass=False,
            peacemaking_pass=peacemaking_pass,
            drift_detected=drift_detected,
            compression="Anger without justice cannot execute.",
        )

    if restoration < execute_threshold:
        return AngerConflictResult(
            status=GateStatus.RESTORE,
            reason="restoration intent below execution threshold",
            conflict_authorized=False,
            restraint_pass=restraint_pass,
            justice_pass=justice_pass,
            peacemaking_pass=peacemaking_pass,
            drift_detected=drift_detected,
            compression="Conflict must restore, not merely discharge.",
        )

    if anger_capacity < restore_threshold:
        return AngerConflictResult(
            status=GateStatus.RESTORE,
            reason="anger requires restoration: timing, peace, correction value, restraint, or justice is insufficient",
            conflict_authorized=False,
            restraint_pass=restraint_pass,
            justice_pass=justice_pass,
            peacemaking_pass=peacemaking_pass,
            drift_detected=drift_detected,
            compression="Conflict waits until wisdom can carry fire.",
        )

    return AngerConflictResult(
        status=GateStatus.EXECUTE,
        reason="anger passed restraint, timing, justice, peacemaking, restoration, correction value, and drift checks",
        conflict_authorized=True,
        restraint_pass=True,
        justice_pass=True,
        peacemaking_pass=peacemaking_pass,
        drift_detected=drift_detected,
        compression="Anger must restore justice without burning the vessel.",
    )


def module_status():
    return {
        "module": "wisdom/proverbs_anger_conflict_gate_243.py",
        "status": "PASS",
        "family": "Wisdom / Anger & Conflict",
        "placement": "Counsel & Teachability -> Anger & Conflict -> Lawful Correction / Peace",
        "description": "Filters anger through restraint, timing, justice, peacemaking, restoration intent, lawful correction, escalation prevention, and drift detection before conflict executes.",
        "compression": "Anger must restore justice without burning the vessel.",
    }


if __name__ == "__main__":
    sample = AngerConflictInput(
        identity_coordinate="I*",
        anger_signal="lawful anger toward correction",
        conflict_context="restore justice without escalation",
        restraint_level=0.90,
        timing_alignment=0.85,
        justice_alignment=0.95,
        peacemaking_capacity=0.80,
        restoration_intent=0.90,
        lawful_correction_value=0.85,
        vengeance_pressure=0.00,
        escalation_pressure=0.05,
        contempt_pressure=0.00,
        humiliation_pressure=0.00,
        reactive_speech_pressure=0.05,
        force_pressure=0.05,
    )

    result = proverbs_anger_conflict_gate(sample)

    print("=== PROVERBS ANGER & CONFLICT GATE ===")
    print("status                 :", result.status.value)
    print("reason                 :", result.reason)
    print("conflict authorized    :", result.conflict_authorized)
    print("restraint pass         :", result.restraint_pass)
    print("justice pass           :", result.justice_pass)
    print("peacemaking pass       :", result.peacemaking_pass)
    print("drift detected         :", result.drift_detected)
    print("compression            :", result.compression)
