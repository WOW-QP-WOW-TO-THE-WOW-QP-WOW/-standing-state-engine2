# wisdom/proverbs_speech_governance_gate_243.py
# Standing State 243 — Engine 2
# Proverbs Speech Governance Gate
#
# Placement:
# Proverbs Self-Witness -> Servant/Sage -> Speech Governance -> Marketplace
#
# Function:
# Speech must pass wisdom before release.
# The mouth becomes marketplace force only after self-witness,
# restraint, truth, timing, and lawful intent pass admissibility.

from dataclasses import dataclass
from enum import Enum


class GateStatus(str, Enum):
    EXECUTE = "EXECUTE"
    RESTORE = "RESTORE"
    HALT = "HALT"


@dataclass
class SpeechGovernanceInput:
    identity_coordinate: str
    intended_speech: str
    lawful_intent: str

    truth_alignment: float = 1.0
    restraint_level: float = 1.0
    timing_alignment: float = 1.0
    necessity_level: float = 1.0
    peace_preservation: float = 1.0
    correction_value: float = 0.0

    gossip_pressure: float = 0.0
    slander_pressure: float = 0.0
    anger_pressure: float = 0.0
    vanity_pressure: float = 0.0
    conflict_amplification: float = 0.0
    validation_hunger: float = 0.0


@dataclass
class SpeechGovernanceResult:
    status: GateStatus
    reason: str
    speech_authorized: bool
    truth_pass: bool
    restraint_pass: bool
    timing_pass: bool
    drift_detected: bool
    compression: str


def clamp(value: float) -> float:
    return max(0.0, min(1.0, value))


def proverbs_speech_governance_gate(
    state: SpeechGovernanceInput,
    restore_threshold: float = 0.35,
    execute_threshold: float = 0.70,
    halt_threshold: float = 0.65,
) -> SpeechGovernanceResult:
    """
    Proverbs Speech Governance Gate:
    Speech is treated as marketplace force.

    It must be filtered through:
    - truth
    - restraint
    - timing
    - necessity
    - peace
    - lawful correction

    It halts when speech is captured by:
    - gossip
    - slander
    - anger
    - vanity
    - conflict amplification
    - validation hunger
    """

    truth = clamp(state.truth_alignment)
    restraint = clamp(state.restraint_level)
    timing = clamp(state.timing_alignment)
    necessity = clamp(state.necessity_level)
    peace = clamp(state.peace_preservation)
    correction = clamp(state.correction_value)

    gossip = clamp(state.gossip_pressure)
    slander = clamp(state.slander_pressure)
    anger = clamp(state.anger_pressure)
    vanity = clamp(state.vanity_pressure)
    conflict = clamp(state.conflict_amplification)
    validation = clamp(state.validation_hunger)

    drift_load = max(gossip, slander, anger, vanity, conflict, validation)

    wisdom_capacity = min(
        truth,
        restraint,
        timing,
        max(necessity, correction),
        max(peace, correction),
    )

    truth_pass = truth >= execute_threshold
    restraint_pass = restraint >= restore_threshold
    timing_pass = timing >= restore_threshold
    drift_detected = drift_load >= restore_threshold

    if not state.identity_coordinate:
        return SpeechGovernanceResult(
            status=GateStatus.HALT,
            reason="missing identity coordinate; speech cannot execute without I* reference",
            speech_authorized=False,
            truth_pass=False,
            restraint_pass=False,
            timing_pass=False,
            drift_detected=True,
            compression="No I*, no lawful speech.",
        )

    if not state.intended_speech.strip():
        return SpeechGovernanceResult(
            status=GateStatus.RESTORE,
            reason="no speech content present; silence remains admissible",
            speech_authorized=False,
            truth_pass=truth_pass,
            restraint_pass=restraint_pass,
            timing_pass=timing_pass,
            drift_detected=False,
            compression="Silence is lawful when speech has no assigned service.",
        )

    if drift_load >= halt_threshold:
        return SpeechGovernanceResult(
            status=GateStatus.HALT,
            reason="speech captured by gossip, slander, anger, vanity, conflict, or validation hunger",
            speech_authorized=False,
            truth_pass=truth_pass,
            restraint_pass=restraint_pass,
            timing_pass=timing_pass,
            drift_detected=True,
            compression="Mouth captured by drift. Halt before release.",
        )

    if truth < execute_threshold:
        return SpeechGovernanceResult(
            status=GateStatus.HALT,
            reason="truth alignment below execution threshold",
            speech_authorized=False,
            truth_pass=False,
            restraint_pass=restraint_pass,
            timing_pass=timing_pass,
            drift_detected=drift_detected,
            compression="Unverified speech cannot enter the marketplace.",
        )

    if wisdom_capacity < restore_threshold:
        return SpeechGovernanceResult(
            status=GateStatus.RESTORE,
            reason="speech requires restoration: restraint, timing, necessity, peace, or correction value is insufficient",
            speech_authorized=False,
            truth_pass=truth_pass,
            restraint_pass=restraint_pass,
            timing_pass=timing_pass,
            drift_detected=drift_detected,
            compression="Speech waits until wisdom can carry it.",
        )

    return SpeechGovernanceResult(
        status=GateStatus.EXECUTE,
        reason="speech passed truth, restraint, timing, necessity/correction, and drift checks",
        speech_authorized=True,
        truth_pass=True,
        restraint_pass=restraint_pass,
        timing_pass=timing_pass,
        drift_detected=drift_detected,
        compression="Speech passed wisdom before release.",
    )


def module_status():
    return {
        "module": "wisdom/proverbs_speech_governance_gate_243.py",
        "status": "PASS",
        "family": "Wisdom / Speech Governance",
        "placement": "Servant/Sage -> Speech Governance -> Marketplace",
        "description": "Filters speech through truth, restraint, timing, necessity, correction, and drift detection before marketplace release.",
        "compression": "Speech must pass wisdom before release.",
    }


if __name__ == "__main__":
    sample = SpeechGovernanceInput(
        identity_coordinate="I*",
        intended_speech="Speak truth with restraint and lawful correction.",
        lawful_intent="restore coherence",
        truth_alignment=0.95,
        restraint_level=0.90,
        timing_alignment=0.85,
        necessity_level=0.80,
        peace_preservation=0.75,
        correction_value=0.70,
        gossip_pressure=0.00,
        slander_pressure=0.00,
        anger_pressure=0.10,
        vanity_pressure=0.05,
        conflict_amplification=0.10,
        validation_hunger=0.05,
    )

    result = proverbs_speech_governance_gate(sample)

    print("=== PROVERBS SPEECH GOVERNANCE GATE ===")
    print("status              :", result.status.value)
    print("reason              :", result.reason)
    print("speech authorized   :", result.speech_authorized)
    print("truth pass          :", result.truth_pass)
    print("restraint pass      :", result.restraint_pass)
    print("timing pass         :", result.timing_pass)
    print("drift detected      :", result.drift_detected)
    print("compression         :", result.compression)
