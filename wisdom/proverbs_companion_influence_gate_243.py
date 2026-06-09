# wisdom/proverbs_companion_influence_gate_243.py
# Standing State 243 — Engine 2
# Proverbs Companion & Influence Gate
#
# Placement:
# Desire Governance -> Companion & Influence -> Marketplace
#
# Function:
# Companionship shapes state, not identity.
# Association is lawful only when influence remains phase-locked to I*,
# wisdom, correction, integrity, and coherent direction.

from dataclasses import dataclass
from enum import Enum


class GateStatus(str, Enum):
    EXECUTE = "EXECUTE"
    RESTORE = "RESTORE"
    HALT = "HALT"


@dataclass
class CompanionInfluenceInput:
    identity_coordinate: str
    companion_signal: str
    relationship_context: str

    wisdom_alignment: float = 1.0
    integrity_alignment: float = 1.0
    correction_receptivity: float = 1.0
    mutual_restoration_value: float = 1.0
    lawful_direction_alignment: float = 1.0
    boundary_integrity: float = 1.0

    peer_pressure: float = 0.0
    flattery_pressure: float = 0.0
    corruption_pressure: float = 0.0
    dependency_pressure: float = 0.0
    validation_capture: float = 0.0
    drift_amplification: float = 0.0


@dataclass
class CompanionInfluenceResult:
    status: GateStatus
    reason: str
    companionship_authorized: bool
    wisdom_pass: bool
    integrity_pass: bool
    boundary_pass: bool
    drift_detected: bool
    compression: str


def clamp(value: float) -> float:
    return max(0.0, min(1.0, value))


def proverbs_companion_influence_gate(
    state: CompanionInfluenceInput,
    restore_threshold: float = 0.35,
    execute_threshold: float = 0.70,
    halt_threshold: float = 0.65,
) -> CompanionInfluenceResult:
    """
    Proverbs Companion & Influence Gate:
    Companionship is treated as environmental force.

    It must be filtered through:
    - wisdom alignment
    - integrity alignment
    - correction receptivity
    - mutual restoration value
    - lawful direction
    - boundary integrity

    It halts when association is captured by:
    - peer pressure
    - flattery
    - corruption
    - dependency
    - validation capture
    - drift amplification
    """

    wisdom = clamp(state.wisdom_alignment)
    integrity = clamp(state.integrity_alignment)
    correction = clamp(state.correction_receptivity)
    restoration = clamp(state.mutual_restoration_value)
    direction = clamp(state.lawful_direction_alignment)
    boundary = clamp(state.boundary_integrity)

    peer = clamp(state.peer_pressure)
    flattery = clamp(state.flattery_pressure)
    corruption = clamp(state.corruption_pressure)
    dependency = clamp(state.dependency_pressure)
    validation = clamp(state.validation_capture)
    drift = clamp(state.drift_amplification)

    drift_load = max(
        peer,
        flattery,
        corruption,
        dependency,
        validation,
        drift,
    )

    companion_capacity = min(
        wisdom,
        integrity,
        correction,
        restoration,
        direction,
        boundary,
    )

    wisdom_pass = wisdom >= execute_threshold
    integrity_pass = integrity >= execute_threshold
    boundary_pass = boundary >= restore_threshold
    drift_detected = drift_load >= restore_threshold

    if not state.identity_coordinate:
        return CompanionInfluenceResult(
            status=GateStatus.HALT,
            reason="missing identity coordinate; companionship cannot execute without I* reference",
            companionship_authorized=False,
            wisdom_pass=False,
            integrity_pass=False,
            boundary_pass=False,
            drift_detected=True,
            compression="No I*, no lawful association.",
        )

    if not state.companion_signal.strip():
        return CompanionInfluenceResult(
            status=GateStatus.RESTORE,
            reason="no companion signal present; solitude remains admissible",
            companionship_authorized=False,
            wisdom_pass=wisdom_pass,
            integrity_pass=integrity_pass,
            boundary_pass=boundary_pass,
            drift_detected=False,
            compression="Solitude remains lawful when association has no assigned service.",
        )

    if drift_load >= halt_threshold:
        return CompanionInfluenceResult(
            status=GateStatus.HALT,
            reason="association captured by peer pressure, flattery, corruption, dependency, validation, or drift amplification",
            companionship_authorized=False,
            wisdom_pass=wisdom_pass,
            integrity_pass=integrity_pass,
            boundary_pass=boundary_pass,
            drift_detected=True,
            compression="Influence captured by drift. Halt before association shapes state.",
        )

    if integrity < execute_threshold:
        return CompanionInfluenceResult(
            status=GateStatus.HALT,
            reason="integrity alignment below execution threshold",
            companionship_authorized=False,
            wisdom_pass=wisdom_pass,
            integrity_pass=False,
            boundary_pass=boundary_pass,
            drift_detected=drift_detected,
            compression="Association cannot bypass integrity.",
        )

    if direction < execute_threshold:
        return CompanionInfluenceResult(
            status=GateStatus.HALT,
            reason="lawful direction alignment below execution threshold",
            companionship_authorized=False,
            wisdom_pass=wisdom_pass,
            integrity_pass=integrity_pass,
            boundary_pass=boundary_pass,
            drift_detected=drift_detected,
            compression="Association must not redirect away from lawful motion.",
        )

    if companion_capacity < restore_threshold:
        return CompanionInfluenceResult(
            status=GateStatus.RESTORE,
            reason="association requires restoration: wisdom, correction, restoration value, direction, or boundary integrity is insufficient",
            companionship_authorized=False,
            wisdom_pass=wisdom_pass,
            integrity_pass=integrity_pass,
            boundary_pass=boundary_pass,
            drift_detected=drift_detected,
            compression="Companionship waits until wisdom can carry influence.",
        )

    return CompanionInfluenceResult(
        status=GateStatus.EXECUTE,
        reason="companionship passed wisdom, integrity, correction, restoration, lawful direction, boundary, and drift checks",
        companionship_authorized=True,
        wisdom_pass=wisdom_pass,
        integrity_pass=True,
        boundary_pass=boundary_pass,
        drift_detected=drift_detected,
        compression="Companionship shapes state, not identity.",
    )


def module_status():
    return {
        "module": "wisdom/proverbs_companion_influence_gate_243.py",
        "status": "PASS",
        "family": "Wisdom / Companion & Influence",
        "placement": "Desire Governance -> Companion & Influence -> Marketplace",
        "description": "Filters association through wisdom, integrity, correction, mutual restoration, lawful direction, boundary integrity, and drift detection before influence shapes state.",
        "compression": "Companionship shapes state, not identity.",
    }


if __name__ == "__main__":
    sample = CompanionInfluenceInput(
        identity_coordinate="I*",
        companion_signal="lawful association",
        relationship_context="mutual correction and coherent direction",
        wisdom_alignment=0.90,
        integrity_alignment=0.95,
        correction_receptivity=0.85,
        mutual_restoration_value=0.90,
        lawful_direction_alignment=0.95,
        boundary_integrity=0.90,
        peer_pressure=0.05,
        flattery_pressure=0.05,
        corruption_pressure=0.00,
        dependency_pressure=0.05,
        validation_capture=0.05,
        drift_amplification=0.05,
    )

    result = proverbs_companion_influence_gate(sample)

    print("=== PROVERBS COMPANION & INFLUENCE GATE ===")
    print("status                       :", result.status.value)
    print("reason                       :", result.reason)
    print("companionship authorized     :", result.companionship_authorized)
    print("wisdom pass                  :", result.wisdom_pass)
    print("integrity pass               :", result.integrity_pass)
    print("boundary pass                :", result.boundary_pass)
    print("drift detected               :", result.drift_detected)
    print("compression                  :", result.compression)
