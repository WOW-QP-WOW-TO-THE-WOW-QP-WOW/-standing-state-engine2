# wisdom/proverbs_justice_false_witness_gate_243.py
# Standing State 243 — Engine 2
# Proverbs Justice & False Witness Gate
#
# Placement:
# Wealth & Stewardship -> Justice & False Witness -> Judgment / Marketplace
#
# Function:
# Witness must preserve truth before judgment moves.
# Testimony, accusation, judgment, and public claims must remain
# phase-locked to I*, truth, justice, restraint, and lawful evidence.

from dataclasses import dataclass
from enum import Enum


class GateStatus(str, Enum):
    EXECUTE = "EXECUTE"
    RESTORE = "RESTORE"
    HALT = "HALT"


@dataclass
class JusticeFalseWitnessInput:
    identity_coordinate: str
    witness_signal: str
    judgment_context: str

    truth_alignment: float = 1.0
    evidence_integrity: float = 1.0
    justice_alignment: float = 1.0
    restraint_level: float = 1.0
    impartiality_level: float = 1.0
    restoration_value: float = 1.0

    false_witness_pressure: float = 0.0
    accusation_pressure: float = 0.0
    partiality_pressure: float = 0.0
    exaggeration_pressure: float = 0.0
    revenge_pressure: float = 0.0
    crowd_pressure: float = 0.0


@dataclass
class JusticeFalseWitnessResult:
    status: GateStatus
    reason: str
    witness_authorized: bool
    truth_pass: bool
    evidence_pass: bool
    justice_pass: bool
    drift_detected: bool
    compression: str


def clamp(value: float) -> float:
    return max(0.0, min(1.0, value))


def proverbs_justice_false_witness_gate(
    state: JusticeFalseWitnessInput,
    restore_threshold: float = 0.35,
    execute_threshold: float = 0.70,
    halt_threshold: float = 0.65,
) -> JusticeFalseWitnessResult:
    """
    Proverbs Justice & False Witness Gate:
    Witness is treated as judgment-shaping force.

    It must be filtered through:
    - truth alignment
    - evidence integrity
    - justice alignment
    - restraint
    - impartiality
    - restoration value

    It halts when witness is captured by:
    - false witness
    - accusation pressure
    - partiality
    - exaggeration
    - revenge
    - crowd pressure
    """

    truth = clamp(state.truth_alignment)
    evidence = clamp(state.evidence_integrity)
    justice = clamp(state.justice_alignment)
    restraint = clamp(state.restraint_level)
    impartiality = clamp(state.impartiality_level)
    restoration = clamp(state.restoration_value)

    false_witness = clamp(state.false_witness_pressure)
    accusation = clamp(state.accusation_pressure)
    partiality = clamp(state.partiality_pressure)
    exaggeration = clamp(state.exaggeration_pressure)
    revenge = clamp(state.revenge_pressure)
    crowd = clamp(state.crowd_pressure)

    drift_load = max(
        false_witness,
        accusation,
        partiality,
        exaggeration,
        revenge,
        crowd,
    )

    witness_capacity = min(
        truth,
        evidence,
        justice,
        restraint,
        impartiality,
        restoration,
    )

    truth_pass = truth >= execute_threshold
    evidence_pass = evidence >= execute_threshold
    justice_pass = justice >= execute_threshold
    drift_detected = drift_load >= restore_threshold

    if not state.identity_coordinate:
        return JusticeFalseWitnessResult(
            status=GateStatus.HALT,
            reason="missing identity coordinate; witness cannot execute without I* reference",
            witness_authorized=False,
            truth_pass=False,
            evidence_pass=False,
            justice_pass=False,
            drift_detected=True,
            compression="No I*, no lawful witness.",
        )

    if not state.witness_signal.strip():
        return JusticeFalseWitnessResult(
            status=GateStatus.RESTORE,
            reason="no witness signal present; silence remains admissible",
            witness_authorized=False,
            truth_pass=truth_pass,
            evidence_pass=evidence_pass,
            justice_pass=justice_pass,
            drift_detected=False,
            compression="Silence remains lawful when witness has no truth to carry.",
        )

    if drift_load >= halt_threshold:
        return JusticeFalseWitnessResult(
            status=GateStatus.HALT,
            reason="witness captured by false witness, accusation pressure, partiality, exaggeration, revenge, or crowd pressure",
            witness_authorized=False,
            truth_pass=truth_pass,
            evidence_pass=evidence_pass,
            justice_pass=justice_pass,
            drift_detected=True,
            compression="Witness captured by drift. Halt before judgment moves.",
        )

    if truth < execute_threshold:
        return JusticeFalseWitnessResult(
            status=GateStatus.HALT,
            reason="truth alignment below witness threshold",
            witness_authorized=False,
            truth_pass=False,
            evidence_pass=evidence_pass,
            justice_pass=justice_pass,
            drift_detected=drift_detected,
            compression="False witness cannot carry judgment.",
        )

    if evidence < execute_threshold:
        return JusticeFalseWitnessResult(
            status=GateStatus.RESTORE,
            reason="evidence integrity below execution threshold",
            witness_authorized=False,
            truth_pass=truth_pass,
            evidence_pass=False,
            justice_pass=justice_pass,
            drift_detected=drift_detected,
            compression="Evidence must stabilize before witness moves.",
        )

    if justice < execute_threshold:
        return JusticeFalseWitnessResult(
            status=GateStatus.HALT,
            reason="justice alignment below execution threshold",
            witness_authorized=False,
            truth_pass=truth_pass,
            evidence_pass=evidence_pass,
            justice_pass=False,
            drift_detected=drift_detected,
            compression="Witness without justice cannot execute.",
        )

    if witness_capacity < restore_threshold:
        return JusticeFalseWitnessResult(
            status=GateStatus.RESTORE,
            reason="witness requires restoration: restraint, impartiality, restoration, evidence, truth, or justice is insufficient",
            witness_authorized=False,
            truth_pass=truth_pass,
            evidence_pass=evidence_pass,
            justice_pass=justice_pass,
            drift_detected=drift_detected,
            compression="Witness waits until truth can carry judgment.",
        )

    return JusticeFalseWitnessResult(
        status=GateStatus.EXECUTE,
        reason="witness passed truth, evidence, justice, restraint, impartiality, restoration, and drift checks",
        witness_authorized=True,
        truth_pass=True,
        evidence_pass=True,
        justice_pass=True,
        drift_detected=drift_detected,
        compression="Witness must preserve truth before judgment moves.",
    )


def module_status():
    return {
        "module": "wisdom/proverbs_justice_false_witness_gate_243.py",
        "status": "PASS",
        "family": "Wisdom / Justice & False Witness",
        "placement": "Wealth & Stewardship -> Justice & False Witness -> Judgment / Marketplace",
        "description": "Filters witness, accusation, and judgment through truth, evidence, justice, restraint, impartiality, restoration value, and drift detection before judgment moves.",
        "compression": "Witness must preserve truth before judgment moves.",
    }


if __name__ == "__main__":
    sample = JusticeFalseWitnessInput(
        identity_coordinate="I*",
        witness_signal="truthful testimony under restraint",
        judgment_context="protect justice before public judgment moves",
        truth_alignment=0.95,
        evidence_integrity=0.90,
        justice_alignment=0.95,
        restraint_level=0.85,
        impartiality_level=0.90,
        restoration_value=0.80,
        false_witness_pressure=0.00,
        accusation_pressure=0.05,
        partiality_pressure=0.00,
        exaggeration_pressure=0.05,
        revenge_pressure=0.00,
        crowd_pressure=0.05,
    )

    result = proverbs_justice_false_witness_gate(sample)

    print("=== PROVERBS JUSTICE & FALSE WITNESS GATE ===")
    print("status                 :", result.status.value)
    print("reason                 :", result.reason)
    print("witness authorized     :", result.witness_authorized)
    print("truth pass             :", result.truth_pass)
    print("evidence pass          :", result.evidence_pass)
    print("justice pass           :", result.justice_pass)
    print("drift detected         :", result.drift_detected)
    print("compression            :", result.compression)
