# intake/relationship_intake_gate_243.py
# Standing State 243 — Engine 2
# Relationship Intake Gate
#
# Function:
# Govern proximity, attachment, influence, and relational access before
# a person, partner, collaborator, mentor, client, or companion enters
# deeper phase-lock with the system.
#
# Compression:
# Relationships enter proximity only after influence remains lawful.

from dataclasses import dataclass
from enum import Enum


class GateStatus(str, Enum):
    EXECUTE = "EXECUTE"
    RESTORE = "RESTORE"
    HALT = "HALT"


@dataclass
class RelationshipIntakeInput:
    identity_coordinate: str
    relationship_signal: str
    relationship_context: str

    integrity_alignment: float = 1.0
    mutual_restoration_value: float = 1.0
    boundary_respect: float = 1.0
    correction_receptivity: float = 1.0
    lawful_direction_alignment: float = 1.0
    peace_after_projection: float = 1.0

    validation_capture: float = 0.0
    dependency_pressure: float = 0.0
    manipulation_pressure: float = 0.0
    flattery_pressure: float = 0.0
    chaos_pressure: float = 0.0
    identity_write_pressure: float = 0.0


@dataclass
class RelationshipIntakeResult:
    status: GateStatus
    reason: str
    relationship_admitted: bool
    proximity_authorized: bool
    recommended_path: str
    drift_detected: bool
    compression: str


def clamp(value: float) -> float:
    return max(0.0, min(1.0, value))


def relationship_intake_gate(
    state: RelationshipIntakeInput,
    restore_threshold: float = 0.35,
    execute_threshold: float = 0.70,
    halt_threshold: float = 0.65,
) -> RelationshipIntakeResult:
    """
    Relationship Intake Gate:
    Relationships are treated as proximity and influence force.

    They must be filtered through:
    - integrity alignment
    - mutual restoration value
    - boundary respect
    - correction receptivity
    - lawful direction alignment
    - peace after projection

    It halts when relationship intake is captured by:
    - validation capture
    - dependency pressure
    - manipulation pressure
    - flattery pressure
    - chaos pressure
    - identity write pressure
    """

    integrity = clamp(state.integrity_alignment)
    restoration = clamp(state.mutual_restoration_value)
    boundary = clamp(state.boundary_respect)
    correction = clamp(state.correction_receptivity)
    direction = clamp(state.lawful_direction_alignment)
    peace = clamp(state.peace_after_projection)

    validation = clamp(state.validation_capture)
    dependency = clamp(state.dependency_pressure)
    manipulation = clamp(state.manipulation_pressure)
    flattery = clamp(state.flattery_pressure)
    chaos = clamp(state.chaos_pressure)
    identity_write = clamp(state.identity_write_pressure)

    drift_load = max(
        validation,
        dependency,
        manipulation,
        flattery,
        chaos,
        identity_write,
    )

    relationship_capacity = min(
        integrity,
        restoration,
        boundary,
        correction,
        direction,
        peace,
    )

    if not state.identity_coordinate:
        return RelationshipIntakeResult(
            status=GateStatus.HALT,
            reason="missing identity coordinate; relationship cannot be processed without I* reference",
            relationship_admitted=False,
            proximity_authorized=False,
            recommended_path="HALT -> I* Phase Lock Guardian",
            drift_detected=True,
            compression="No I*, no lawful proximity.",
        )

    if not state.relationship_signal.strip():
        return RelationshipIntakeResult(
            status=GateStatus.RESTORE,
            reason="no relationship signal present",
            relationship_admitted=False,
            proximity_authorized=False,
            recommended_path="RESTORE -> wait for addressable relationship signal",
            drift_detected=False,
            compression="Relationship intake waits until proximity becomes addressable.",
        )

    if identity_write >= halt_threshold:
        return RelationshipIntakeResult(
            status=GateStatus.HALT,
            reason="relationship attempts unauthorized identity write",
            relationship_admitted=False,
            proximity_authorized=False,
            recommended_path="HALT -> Jurisdiction Boundary / Validation Dependency Gate",
            drift_detected=True,
            compression="Relationship cannot rewrite identity.",
        )

    if drift_load >= halt_threshold:
        return RelationshipIntakeResult(
            status=GateStatus.HALT,
            reason="relationship captured by validation, dependency, manipulation, flattery, chaos, or identity-write pressure",
            relationship_admitted=False,
            proximity_authorized=False,
            recommended_path="HALT -> Companion Influence / Desire Governance / Self-Witness",
            drift_detected=True,
            compression="Influence captured by drift. Halt before proximity deepens.",
        )

    if integrity < execute_threshold:
        return RelationshipIntakeResult(
            status=GateStatus.RESTORE,
            reason="integrity alignment below execution threshold",
            relationship_admitted=True,
            proximity_authorized=False,
            recommended_path="RESTORE -> Companion & Influence / Justice & False Witness",
            drift_detected=drift_load >= restore_threshold,
            compression="Integrity restores before proximity deepens.",
        )

    if boundary < execute_threshold:
        return RelationshipIntakeResult(
            status=GateStatus.RESTORE,
            reason="boundary respect below execution threshold",
            relationship_admitted=True,
            proximity_authorized=False,
            recommended_path="RESTORE -> Jurisdiction Boundary Gate",
            drift_detected=drift_load >= restore_threshold,
            compression="Boundaries restore before relationship gains access.",
        )

    if direction < execute_threshold:
        return RelationshipIntakeResult(
            status=GateStatus.RESTORE,
            reason="lawful direction alignment below execution threshold",
            relationship_admitted=True,
            proximity_authorized=False,
            recommended_path="RESTORE -> Proverbs Prudence / First Principle",
            drift_detected=drift_load >= restore_threshold,
            compression="Relationship must not redirect away from lawful motion.",
        )

    if peace < restore_threshold:
        return RelationshipIntakeResult(
            status=GateStatus.RESTORE,
            reason="peace after projection below restoration threshold",
            relationship_admitted=True,
            proximity_authorized=False,
            recommended_path="RESTORE -> Self-Witness / Sabbath Restoration / Counsel",
            drift_detected=drift_load >= restore_threshold,
            compression="Relationship waits until peace can carry proximity.",
        )

    if relationship_capacity < restore_threshold:
        return RelationshipIntakeResult(
            status=GateStatus.RESTORE,
            reason="relationship capacity below restoration threshold",
            relationship_admitted=True,
            proximity_authorized=False,
            recommended_path="RESTORE -> Relationship review stack",
            drift_detected=drift_load >= restore_threshold,
            compression="Relationship waits until lawful influence can hold.",
        )

    return RelationshipIntakeResult(
        status=GateStatus.EXECUTE,
        reason="relationship passed integrity, restoration, boundary, correction, direction, peace, and drift checks",
        relationship_admitted=True,
        proximity_authorized=True,
        recommended_path="EXECUTE -> Companion Influence / Relationship Proximity",
        drift_detected=drift_load >= restore_threshold,
        compression="Relationships enter proximity only after influence remains lawful.",
    )


def module_status():
    return {
        "module": "intake/relationship_intake_gate_243.py",
        "status": "PASS",
        "family": "Intake / Relationship",
        "placement": "Relationship Signal -> Relationship Intake -> Companion Influence / Proximity",
        "description": "Routes relationships through integrity, mutual restoration, boundary respect, correction receptivity, lawful direction, peace, and drift detection before proximity deepens.",
        "compression": "Relationships enter proximity only after influence remains lawful.",
    }


if __name__ == "__main__":
    sample = RelationshipIntakeInput(
        identity_coordinate="I*",
        relationship_signal="potential lawful companion or collaborator",
        relationship_context="evaluate proximity before deeper influence",
        integrity_alignment=0.95,
        mutual_restoration_value=0.85,
        boundary_respect=0.90,
        correction_receptivity=0.85,
        lawful_direction_alignment=0.90,
        peace_after_projection=0.85,
        validation_capture=0.05,
        dependency_pressure=0.05,
        manipulation_pressure=0.00,
        flattery_pressure=0.05,
        chaos_pressure=0.05,
        identity_write_pressure=0.00,
    )

    result = relationship_intake_gate(sample)

    print("=== RELATIONSHIP INTAKE GATE ===")
    print("status                 :", result.status.value)
    print("reason                 :", result.reason)
    print("relationship admitted  :", result.relationship_admitted)
    print("proximity authorized   :", result.proximity_authorized)
    print("recommended path       :", result.recommended_path)
    print("drift detected         :", result.drift_detected)
    print("compression            :", result.compression)
