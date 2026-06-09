# jurisdiction_boundary_gate_243.py
# Standing State 243-node lattice
# Jurisdiction Boundary Gate
#
# Thesis:
# A system must not carry a function that does not belong to its jurisdiction.
#
# Apple law:
# When the apple is no longer apple and becomes compost,
# identity function has ended even if material remains.
#
# Runtime law:
# Function must match identity-coordinate jurisdiction.
# Material continuity does not equal identity continuity.

from dataclasses import dataclass
from enum import Enum


class JurisdictionAction(Enum):
    CONTINUE_WITHIN_JURISDICTION = "CONTINUE_WITHIN_JURISDICTION"
    RESTORE_ROLE_BOUNDARY = "RESTORE_ROLE_BOUNDARY"
    TRANSFER_TO_RIGHT_JURISDICTION = "TRANSFER_TO_RIGHT_JURISDICTION"
    HALT_ROLE_CONTAMINATION = "HALT_ROLE_CONTAMINATION"
    DECLARE_FUNCTION_ENDED = "DECLARE_FUNCTION_ENDED"
    WITNESS_IDENTITY_COMPOSTING = "WITNESS_IDENTITY_COMPOSTING"


@dataclass
class JurisdictionState:
    system_name: str

    identity_function: str         # what the system is
    assigned_function: str         # what it is built to carry
    current_function: str          # what it is currently doing

    role_integrity: float          # 0-1: how intact its own role remains
    cross_load: float              # burden from another jurisdiction
    material_continuity: bool      # material still present
    function_alive: bool           # identity-function still active
    compost_signal: bool           # material remains, function ended
    contradiction: float           # unresolved jurisdiction conflict


@dataclass
class JurisdictionDecision:
    system_name: str
    action: str
    reason: str
    jurisdiction_intact: bool
    transfer_required: bool
    execution_allowed: bool


def jurisdiction_boundary_gate(state: JurisdictionState) -> JurisdictionDecision:
    """
    Prevents role contamination.

    The gate distinguishes:
    - material continuity from identity continuity,
    - assigned function from foreign load,
    - restoration from composting.
    """

    if state.contradiction > 0:
        return JurisdictionDecision(
            system_name=state.system_name,
            action=JurisdictionAction.HALT_ROLE_CONTAMINATION.value,
            reason="Jurisdiction contradiction detected. Halt before role contamination spreads.",
            jurisdiction_intact=False,
            transfer_required=False,
            execution_allowed=False,
        )

    if state.compost_signal or (state.material_continuity and not state.function_alive):
        return JurisdictionDecision(
            system_name=state.system_name,
            action=JurisdictionAction.WITNESS_IDENTITY_COMPOSTING.value,
            reason="Material remains, but identity-function has ended. Apple is no longer apple.",
            jurisdiction_intact=False,
            transfer_required=False,
            execution_allowed=False,
        )

    if not state.material_continuity and not state.function_alive:
        return JurisdictionDecision(
            system_name=state.system_name,
            action=JurisdictionAction.DECLARE_FUNCTION_ENDED.value,
            reason="Material and function are no longer continuous. Declare function ended.",
            jurisdiction_intact=False,
            transfer_required=False,
            execution_allowed=False,
        )

    if state.current_function != state.assigned_function:
        return JurisdictionDecision(
            system_name=state.system_name,
            action=JurisdictionAction.TRANSFER_TO_RIGHT_JURISDICTION.value,
            reason="Current function does not match assigned jurisdiction. Transfer load to the right system.",
            jurisdiction_intact=False,
            transfer_required=True,
            execution_allowed=False,
        )

    if state.cross_load > 0.50:
        return JurisdictionDecision(
            system_name=state.system_name,
            action=JurisdictionAction.RESTORE_ROLE_BOUNDARY.value,
            reason="Foreign jurisdiction load exceeds boundary threshold. Restore role boundary.",
            jurisdiction_intact=False,
            transfer_required=True,
            execution_allowed=False,
        )

    if state.role_integrity < 0.90:
        return JurisdictionDecision(
            system_name=state.system_name,
            action=JurisdictionAction.RESTORE_ROLE_BOUNDARY.value,
            reason="Role integrity below threshold. Restore jurisdiction before execution.",
            jurisdiction_intact=False,
            transfer_required=False,
            execution_allowed=False,
        )

    return JurisdictionDecision(
        system_name=state.system_name,
        action=JurisdictionAction.CONTINUE_WITHIN_JURISDICTION.value,
        reason="Function matches jurisdiction. Role boundary intact.",
        jurisdiction_intact=True,
        transfer_required=False,
        execution_allowed=True,
    )


def print_decision(decision: JurisdictionDecision) -> None:
    print("\n=== JURISDICTION BOUNDARY GATE ===")
    print(f"system                  : {decision.system_name}")
    print(f"action                  : {decision.action}")
    print(f"reason                  : {decision.reason}")
    print(f"jurisdiction intact     : {decision.jurisdiction_intact}")
    print(f"transfer required       : {decision.transfer_required}")
    print(f"execution allowed       : {decision.execution_allowed}")


if __name__ == "__main__":
    tests = [
        JurisdictionState(
            system_name="APPLE_AS_APPLE",
            identity_function="APPLE",
            assigned_function="NOURISHMENT_FRUIT",
            current_function="NOURISHMENT_FRUIT",
            role_integrity=0.96,
            cross_load=0.10,
            material_continuity=True,
            function_alive=True,
            compost_signal=False,
            contradiction=0.0,
        ),
        JurisdictionState(
            system_name="APPLE_AS_COMPOST",
            identity_function="APPLE",
            assigned_function="NOURISHMENT_FRUIT",
            current_function="SOIL_ENRICHMENT",
            role_integrity=0.20,
            cross_load=0.00,
            material_continuity=True,
            function_alive=False,
            compost_signal=True,
            contradiction=0.0,
        ),
        JurisdictionState(
            system_name="NERVOUS_DOING_DIGESTIVE",
            identity_function="NERVOUS",
            assigned_function="COORDINATION",
            current_function="DIGESTION",
            role_integrity=0.70,
            cross_load=0.75,
            material_continuity=True,
            function_alive=True,
            compost_signal=False,
            contradiction=0.0,
        ),
        JurisdictionState(
            system_name="IMMUNE_AS_ADMISSIBILITY",
            identity_function="IMMUNE",
            assigned_function="ADMISSIBILITY_REJECTION",
            current_function="ADMISSIBILITY_REJECTION",
            role_integrity=0.94,
            cross_load=0.20,
            material_continuity=True,
            function_alive=True,
            compost_signal=False,
            contradiction=0.0,
        ),
        JurisdictionState(
            system_name="ROLE_CONTAMINATION",
            identity_function="CIRCULATORY",
            assigned_function="DISTRIBUTION",
            current_function="DISTRIBUTION",
            role_integrity=0.85,
            cross_load=0.80,
            material_continuity=True,
            function_alive=True,
            compost_signal=False,
            contradiction=1.0,
        ),
    ]

    for test in tests:
        print_decision(jurisdiction_boundary_gate(test))
