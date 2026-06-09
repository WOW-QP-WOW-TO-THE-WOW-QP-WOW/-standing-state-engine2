# wisdom/proverbs_correction_rebuke_gate_243.py
# Standing State 243 — Engine 2
# Proverbs Correction & Rebuke Gate
#
# Placement:
# Speech Governance -> Correction & Rebuke -> Refinement / Restoration
#
# Function:
# Correction must restore before contradiction compounds.
# Rebuke is lawful only when truth, timing, humility, and restoration intent
# remain phase-locked to I*.

from dataclasses import dataclass
from enum import Enum


class GateStatus(str, Enum):
    EXECUTE = "EXECUTE"
    RESTORE = "RESTORE"
    HALT = "HALT"


@dataclass
class CorrectionRebukeInput:
    identity_coordinate: str
    correction_content: str
    restoration_intent: str

    truth_alignment: float = 1.0
    timing_alignment: float = 1.0
    humility_level: float = 1.0
    teachability_level: float = 1.0
    restoration_value: float = 1.0
    relational_capacity: float = 1.0

    pride_pressure: float = 0.0
    shame_pressure: float = 0.0
    contempt_pressure: float = 0.0
    retaliation_pressure: float = 0.0
    control_pressure: float = 0.0
    public_exposure_pressure: float = 0.0


@dataclass
class CorrectionRebukeResult:
    status: GateStatus
    reason: str
    correction_authorized: bool
    truth_pass: bool
    humility_pass: bool
    teachability_pass: bool
    drift_detected: bool
    compression: str


def clamp(value: float) -> float:
    return max(0.0, min(1.0, value))


def proverbs_correction_rebuke_gate(
    state: CorrectionRebukeInput,
    restore_threshold: float = 0.35,
    execute_threshold: float = 0.70,
    halt_threshold: float = 0.65,
) -> CorrectionRebukeResult:
    """
    Proverbs Correction & Rebuke Gate:
    Correction is treated as restoration force, not punishment.

    It must be filtered through:
    - truth
    - timing
    - humility
    - teachability
    - restoration value
    - relational capacity

    It halts when correction is captured by:
    - pride
    - shame
    - contempt
    - retaliation
    - control
    - public exposure pressure
    """

    truth = clamp(state.truth_alignment)
    timing = clamp(state.timing_alignment)
    humility = clamp(state.humility_level)
    teachability = clamp(state.teachability_level)
    restoration = clamp(state.restoration_value)
    relational = clamp(state.relational_capacity)

    pride = clamp(state.pride_pressure)
    shame = clamp(state.shame_pressure)
    contempt = clamp(state.contempt_pressure)
    retaliation = clamp(state.retaliation_pressure)
    control = clamp(state.control_pressure)
    exposure = clamp(state.public_exposure_pressure)

    drift_load = max(pride, shame, contempt, retaliation, control, exposure)

    correction_capacity = min(
        truth,
        timing,
        humility,
        teachability,
        restoration,
        relational,
    )

    truth_pass = truth >= execute_threshold
    humility_pass = humility >= restore_threshold
    teachability_pass = teachability >= restore_threshold
    drift_detected = drift_load >= restore_threshold

    if not state.identity_coordinate:
        return CorrectionRebukeResult(
            status=GateStatus.HALT,
            reason="missing identity coordinate; correction cannot execute without I* reference",
            correction_authorized=False,
            truth_pass=False,
            humility_pass=False,
            teachability_pass=False,
            drift_detected=True,
            compression="No I*, no lawful correction.",
        )

    if not state.correction_content.strip():
        return CorrectionRebukeResult(
            status=GateStatus.RESTORE,
            reason="no correction content present; silence remains admissible",
            correction_authorized=False,
            truth_pass=truth_pass,
            humility_pass=humility_pass,
            teachability_pass=teachability_pass,
            drift_detected=False,
            compression="Correction waits until restoration has content.",
        )

    if drift_load >= halt_threshold:
        return CorrectionRebukeResult(
            status=GateStatus.HALT,
            reason="correction captured by pride, shame, contempt, retaliation, control, or exposure pressure",
            correction_authorized=False,
            truth_pass=truth_pass,
            humility_pass=humility_pass,
            teachability_pass=teachability_pass,
            drift_detected=True,
            compression="Rebuke captured by drift. Halt before harm.",
        )

    if truth < execute_threshold:
        return CorrectionRebukeResult(
            status=GateStatus.HALT,
            reason="truth alignment below correction threshold",
            correction_authorized=False,
            truth_pass=False,
            humility_pass=humility_pass,
            teachability_pass=teachability_pass,
            drift_detected=drift_detected,
            compression="False correction cannot restore coherence.",
        )

    if restoration < execute_threshold:
        return CorrectionRebukeResult(
            status=GateStatus.RESTORE,
            reason="restoration value below execution threshold",
            correction_authorized=False,
            truth_pass=truth_pass,
            humility_pass=humility_pass,
            teachability_pass=teachability_pass,
            drift_detected=drift_detected,
            compression="Correction must restore, not merely expose.",
        )

    if correction_capacity < restore_threshold:
        return CorrectionRebukeResult(
            status=GateStatus.RESTORE,
            reason="correction requires restoration: timing, humility, teachability, or relational capacity is insufficient",
            correction_authorized=False,
            truth_pass=truth_pass,
            humility_pass=humility_pass,
            teachability_pass=teachability_pass,
            drift_detected=drift_detected,
            compression="Correction waits until wisdom can carry it.",
        )

    return CorrectionRebukeResult(
        status=GateStatus.EXECUTE,
        reason="correction passed truth, timing, humility, teachability, restoration, and drift checks",
        correction_authorized=True,
        truth_pass=True,
        humility_pass=humility_pass,
        teachability_pass=teachability_pass,
        drift_detected=drift_detected,
        compression="Correction restores before contradiction compounds.",
    )


def module_status():
    return {
        "module": "wisdom/proverbs_correction_rebuke_gate_243.py",
        "status": "PASS",
        "family": "Wisdom / Correction & Rebuke",
        "placement": "Speech Governance -> Correction & Rebuke -> Restoration",
        "description": "Filters correction through truth, timing, humility, teachability, restoration intent, and drift detection before rebuke executes.",
        "compression": "Correction restores before contradiction compounds.",
    }


if __name__ == "__main__":
    sample = CorrectionRebukeInput(
        identity_coordinate="I*",
        correction_content="Correct the contradiction with truth and humility.",
        restoration_intent="restore coherence before contradiction compounds",
        truth_alignment=0.95,
        timing_alignment=0.85,
        humility_level=0.90,
        teachability_level=0.80,
        restoration_value=0.90,
        relational_capacity=0.75,
        pride_pressure=0.05,
        shame_pressure=0.05,
        contempt_pressure=0.00,
        retaliation_pressure=0.00,
        control_pressure=0.05,
        public_exposure_pressure=0.00,
    )

    result = proverbs_correction_rebuke_gate(sample)

    print("=== PROVERBS CORRECTION & REBUKE GATE ===")
    print("status                  :", result.status.value)
    print("reason                  :", result.reason)
    print("correction authorized   :", result.correction_authorized)
    print("truth pass              :", result.truth_pass)
    print("humility pass           :", result.humility_pass)
    print("teachability pass       :", result.teachability_pass)
    print("drift detected          :", result.drift_detected)
    print("compression             :", result.compression)
