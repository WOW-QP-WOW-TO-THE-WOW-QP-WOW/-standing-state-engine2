# wisdom/proverbs_diligence_sloth_gate_243.py
# Standing State 243 — Engine 2
# Proverbs Diligence & Sloth Gate
#
# Placement:
# Marketplace Integrity -> Diligence & Sloth -> Execution / Harvest
#
# Function:
# Diligence compounds structure; sloth leaks time.
# Work rhythm, timing, stewardship, and harvest expectation
# must remain phase-locked to I*, lawful desire, and sustainable capacity.

from dataclasses import dataclass
from enum import Enum


class GateStatus(str, Enum):
    EXECUTE = "EXECUTE"
    RESTORE = "RESTORE"
    HALT = "HALT"


@dataclass
class DiligenceSlothInput:
    identity_coordinate: str
    work_action: str
    harvest_context: str

    diligence_level: float = 1.0
    stewardship_alignment: float = 1.0
    timing_alignment: float = 1.0
    sustainable_capacity: float = 1.0
    follow_through_level: float = 1.0
    harvest_patience: float = 1.0

    sloth_pressure: float = 0.0
    delay_drift: float = 0.0
    passive_avoidance: float = 0.0
    excuse_pressure: float = 0.0
    overwork_pressure: float = 0.0
    harvest_impatience: float = 0.0


@dataclass
class DiligenceSlothResult:
    status: GateStatus
    reason: str
    work_authorized: bool
    diligence_pass: bool
    stewardship_pass: bool
    capacity_pass: bool
    drift_detected: bool
    compression: str


def clamp(value: float) -> float:
    return max(0.0, min(1.0, value))


def proverbs_diligence_sloth_gate(
    state: DiligenceSlothInput,
    restore_threshold: float = 0.35,
    execute_threshold: float = 0.70,
    halt_threshold: float = 0.65,
) -> DiligenceSlothResult:
    """
    Proverbs Diligence & Sloth Gate:
    Work is treated as time-stewardship and harvest preparation.

    It must be filtered through:
    - diligence
    - stewardship
    - timing
    - sustainable capacity
    - follow-through
    - harvest patience

    It halts when work is captured by:
    - sloth
    - delay drift
    - passive avoidance
    - excuses
    - overwork distortion
    - harvest impatience
    """

    diligence = clamp(state.diligence_level)
    stewardship = clamp(state.stewardship_alignment)
    timing = clamp(state.timing_alignment)
    capacity = clamp(state.sustainable_capacity)
    follow_through = clamp(state.follow_through_level)
    patience = clamp(state.harvest_patience)

    sloth = clamp(state.sloth_pressure)
    delay = clamp(state.delay_drift)
    avoidance = clamp(state.passive_avoidance)
    excuse = clamp(state.excuse_pressure)
    overwork = clamp(state.overwork_pressure)
    impatience = clamp(state.harvest_impatience)

    drift_load = max(
        sloth,
        delay,
        avoidance,
        excuse,
        overwork,
        impatience,
    )

    diligence_capacity = min(
        diligence,
        stewardship,
        timing,
        capacity,
        follow_through,
        patience,
    )

    diligence_pass = diligence >= execute_threshold
    stewardship_pass = stewardship >= execute_threshold
    capacity_pass = capacity >= restore_threshold
    drift_detected = drift_load >= restore_threshold

    if not state.identity_coordinate:
        return DiligenceSlothResult(
            status=GateStatus.HALT,
            reason="missing identity coordinate; work cannot execute without I* reference",
            work_authorized=False,
            diligence_pass=False,
            stewardship_pass=False,
            capacity_pass=False,
            drift_detected=True,
            compression="No I*, no lawful work.",
        )

    if not state.work_action.strip():
        return DiligenceSlothResult(
            status=GateStatus.RESTORE,
            reason="no work action present; planning or stillness remains admissible",
            work_authorized=False,
            diligence_pass=diligence_pass,
            stewardship_pass=stewardship_pass,
            capacity_pass=capacity_pass,
            drift_detected=False,
            compression="Work waits until action has lawful form.",
        )

    if drift_load >= halt_threshold:
        return DiligenceSlothResult(
            status=GateStatus.HALT,
            reason="work captured by sloth, delay drift, passive avoidance, excuses, overwork, or harvest impatience",
            work_authorized=False,
            diligence_pass=diligence_pass,
            stewardship_pass=stewardship_pass,
            capacity_pass=capacity_pass,
            drift_detected=True,
            compression="Work captured by drift. Halt before time leaks or capacity burns.",
        )

    if diligence < execute_threshold:
        return DiligenceSlothResult(
            status=GateStatus.RESTORE,
            reason="diligence below execution threshold",
            work_authorized=False,
            diligence_pass=False,
            stewardship_pass=stewardship_pass,
            capacity_pass=capacity_pass,
            drift_detected=drift_detected,
            compression="Diligence must restore before harvest can compound.",
        )

    if stewardship < execute_threshold:
        return DiligenceSlothResult(
            status=GateStatus.RESTORE,
            reason="stewardship alignment below execution threshold",
            work_authorized=False,
            diligence_pass=diligence_pass,
            stewardship_pass=False,
            capacity_pass=capacity_pass,
            drift_detected=drift_detected,
            compression="Work without stewardship leaks structure.",
        )

    if capacity < restore_threshold:
        return DiligenceSlothResult(
            status=GateStatus.RESTORE,
            reason="sustainable capacity below restoration threshold",
            work_authorized=False,
            diligence_pass=diligence_pass,
            stewardship_pass=stewardship_pass,
            capacity_pass=False,
            drift_detected=drift_detected,
            compression="Restore capacity before work becomes burnout.",
        )

    if diligence_capacity < restore_threshold:
        return DiligenceSlothResult(
            status=GateStatus.RESTORE,
            reason="work requires restoration: timing, follow-through, patience, capacity, or stewardship is insufficient",
            work_authorized=False,
            diligence_pass=diligence_pass,
            stewardship_pass=stewardship_pass,
            capacity_pass=capacity_pass,
            drift_detected=drift_detected,
            compression="Work waits until discipline can carry it.",
        )

    return DiligenceSlothResult(
        status=GateStatus.EXECUTE,
        reason="work passed diligence, stewardship, timing, sustainable capacity, follow-through, patience, and drift checks",
        work_authorized=True,
        diligence_pass=True,
        stewardship_pass=True,
        capacity_pass=True,
        drift_detected=drift_detected,
        compression="Diligence compounds structure; sloth leaks time.",
    )


def module_status():
    return {
        "module": "wisdom/proverbs_diligence_sloth_gate_243.py",
        "status": "PASS",
        "family": "Wisdom / Diligence & Sloth",
        "placement": "Marketplace Integrity -> Diligence & Sloth -> Execution / Harvest",
        "description": "Filters work through diligence, stewardship, timing, sustainable capacity, follow-through, harvest patience, and drift detection before execution.",
        "compression": "Diligence compounds structure; sloth leaks time.",
    }


if __name__ == "__main__":
    sample = DiligenceSlothInput(
        identity_coordinate="I*",
        work_action="execute steady lawful work",
        harvest_context="patient compounding through disciplined stewardship",
        diligence_level=0.90,
        stewardship_alignment=0.95,
        timing_alignment=0.85,
        sustainable_capacity=0.85,
        follow_through_level=0.90,
        harvest_patience=0.85,
        sloth_pressure=0.05,
        delay_drift=0.05,
        passive_avoidance=0.00,
        excuse_pressure=0.05,
        overwork_pressure=0.05,
        harvest_impatience=0.05,
    )

    result = proverbs_diligence_sloth_gate(sample)

    print("=== PROVERBS DILIGENCE & SLOTH GATE ===")
    print("status                 :", result.status.value)
    print("reason                 :", result.reason)
    print("work authorized        :", result.work_authorized)
    print("diligence pass         :", result.diligence_pass)
    print("stewardship pass       :", result.stewardship_pass)
    print("capacity pass          :", result.capacity_pass)
    print("drift detected         :", result.drift_detected)
    print("compression            :", result.compression)
