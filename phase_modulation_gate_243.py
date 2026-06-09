# phase_modulation_gate_243.py
# Standing State 243-node lattice
# Phase Modulation Gate / Identity Switchboard
#
# Biological restraint:
# signal -> delay -> transport -> response
#
# Phase-lock elevation:
# identity coordinate -> switchboard verification -> lawful connection -> weighted update
#
# Core principle:
# The gate does not create identity.
# It verifies lawful connection to the correct identity coordinate.

from dataclasses import dataclass
from enum import Enum


class ModulationAction(Enum):
    APPLY_WEIGHTED_UPDATE = "APPLY_WEIGHTED_UPDATE"
    AMPLITUDE_CLAMP = "AMPLITUDE_CLAMP"
    PROJECTION_RESET = "PROJECTION_RESET"
    RESTORE_IDENTITY_LOCK = "RESTORE_IDENTITY_LOCK"
    WITNESS_CONTRADICTION = "WITNESS_CONTRADICTION"
    HALT_OVERSHOOT = "HALT_OVERSHOOT"
    REJECT_WRONG_COORDINATE = "REJECT_WRONG_COORDINATE"


@dataclass
class ModulationState:
    system_name: str

    identity_coordinate: str      # true coordinate / lawful address
    requested_coordinate: str     # attempted connection address

    identity_lock: float
    phase_lock: float
    coherence: float
    contradiction: float
    update_pressure: float
    amplitude_limit: float
    projection_drift: float
    rhythm_stability: float


@dataclass
class ModulationDecision:
    system_name: str
    action: str
    reason: str
    lawful_connection: bool
    modulation_weight: float
    update_allowed: bool


def clamp(value: float, low: float, high: float) -> float:
    return max(low, min(value, high))


def phase_modulation_gate(state: ModulationState) -> ModulationDecision:
    """
    Phase-lock endocrine elevation.

    The gate functions as an identity switchboard:
    - verifies the correct coordinate,
    - rejects wrong-address updates,
    - witnesses contradiction,
    - clamps overshoot,
    - permits lawful weighted modulation.
    """

    if state.requested_coordinate != state.identity_coordinate:
        return ModulationDecision(
            system_name=state.system_name,
            action=ModulationAction.REJECT_WRONG_COORDINATE.value,
            reason="Wrong coordinate. No lawful connection to identity.",
            lawful_connection=False,
            modulation_weight=0.0,
            update_allowed=False,
        )

    if state.contradiction > 0:
        return ModulationDecision(
            system_name=state.system_name,
            action=ModulationAction.WITNESS_CONTRADICTION.value,
            reason="Correct coordinate reached, yet contradiction remains. Witness before modulation.",
            lawful_connection=True,
            modulation_weight=0.0,
            update_allowed=False,
        )

    if state.identity_lock < 0.90:
        return ModulationDecision(
            system_name=state.system_name,
            action=ModulationAction.RESTORE_IDENTITY_LOCK.value,
            reason="Coordinate is correct, though identity lock is below threshold.",
            lawful_connection=True,
            modulation_weight=0.0,
            update_allowed=False,
        )

    if state.projection_drift > 0.35:
        return ModulationDecision(
            system_name=state.system_name,
            action=ModulationAction.PROJECTION_RESET.value,
            reason="Projection drift exceeds admissible basin. Reset toward identity coordinate.",
            lawful_connection=True,
            modulation_weight=0.0,
            update_allowed=False,
        )

    if state.update_pressure > state.amplitude_limit * 1.50:
        return ModulationDecision(
            system_name=state.system_name,
            action=ModulationAction.HALT_OVERSHOOT.value,
            reason="Update pressure exceeds safe modulation range. Halt overshoot.",
            lawful_connection=True,
            modulation_weight=0.0,
            update_allowed=False,
        )

    if state.update_pressure > state.amplitude_limit:
        return ModulationDecision(
            system_name=state.system_name,
            action=ModulationAction.AMPLITUDE_CLAMP.value,
            reason="Correct coordinate verified. Update pressure clamped before modulation.",
            lawful_connection=True,
            modulation_weight=state.amplitude_limit,
            update_allowed=True,
        )

    modulation_weight = (
        state.identity_lock
        * state.phase_lock
        * state.coherence
        * state.rhythm_stability
    )

    modulation_weight = clamp(modulation_weight, 0.0, state.amplitude_limit)

    return ModulationDecision(
        system_name=state.system_name,
        action=ModulationAction.APPLY_WEIGHTED_UPDATE.value,
        reason="Lawful identity connection verified. Weighted update permitted.",
        lawful_connection=True,
        modulation_weight=modulation_weight,
        update_allowed=True,
    )


def print_decision(decision: ModulationDecision) -> None:
    print("\n=== PHASE MODULATION GATE / IDENTITY SWITCHBOARD ===")
    print(f"system              : {decision.system_name}")
    print(f"action              : {decision.action}")
    print(f"reason              : {decision.reason}")
    print(f"lawful connection   : {decision.lawful_connection}")
    print(f"modulation weight   : {decision.modulation_weight}")
    print(f"update allowed      : {decision.update_allowed}")


if __name__ == "__main__":
    TRUE_COORDINATE = "I_STAR"

    tests = [
        ModulationState(
            system_name="RIGHT_COORDINATE_STABLE",
            identity_coordinate=TRUE_COORDINATE,
            requested_coordinate="I_STAR",
            identity_lock=0.96,
            phase_lock=0.94,
            coherence=0.92,
            contradiction=0.0,
            update_pressure=0.30,
            amplitude_limit=0.80,
            projection_drift=0.10,
            rhythm_stability=0.95,
        ),
        ModulationState(
            system_name="WRONG_COORDINATE",
            identity_coordinate=TRUE_COORDINATE,
            requested_coordinate="FALSE_ADDRESS",
            identity_lock=0.96,
            phase_lock=0.94,
            coherence=0.92,
            contradiction=0.0,
            update_pressure=0.30,
            amplitude_limit=0.80,
            projection_drift=0.10,
            rhythm_stability=0.95,
        ),
        ModulationState(
            system_name="RIGHT_COORDINATE_CLAMP",
            identity_coordinate=TRUE_COORDINATE,
            requested_coordinate="I_STAR",
            identity_lock=0.96,
            phase_lock=0.94,
            coherence=0.92,
            contradiction=0.0,
            update_pressure=0.95,
            amplitude_limit=0.70,
            projection_drift=0.10,
            rhythm_stability=0.95,
        ),
        ModulationState(
            system_name="RIGHT_COORDINATE_RESET",
            identity_coordinate=TRUE_COORDINATE,
            requested_coordinate="I_STAR",
            identity_lock=0.96,
            phase_lock=0.94,
            coherence=0.92,
            contradiction=0.0,
            update_pressure=0.30,
            amplitude_limit=0.80,
            projection_drift=0.50,
            rhythm_stability=0.95,
        ),
        ModulationState(
            system_name="RIGHT_COORDINATE_CONTRADICTION",
            identity_coordinate=TRUE_COORDINATE,
            requested_coordinate="I_STAR",
            identity_lock=0.96,
            phase_lock=0.94,
            coherence=0.92,
            contradiction=1.0,
            update_pressure=0.30,
            amplitude_limit=0.80,
            projection_drift=0.10,
            rhythm_stability=0.95,
        ),
    ]

    for test in tests:
        print_decision(phase_modulation_gate(test))
