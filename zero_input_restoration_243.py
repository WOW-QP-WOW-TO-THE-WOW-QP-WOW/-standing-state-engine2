# zero_input_restoration_243.py
# Standing State 243-node lattice
# Zero-Input Restoration Engine
#
# Thesis:
# When unauthorized forcing stops, the system returns toward identity.
#
# Runtime compression:
# forcing -> instability
# zero input -> restoration
#
# u(t) = 0 is not passivity.
# It is lawful removal of unauthorized persistence.

from dataclasses import dataclass
from enum import Enum


class RestorationAction(Enum):
    ZERO_INPUT_RESTORE = "ZERO_INPUT_RESTORE"
    CONTINUE_STABLE_REST = "CONTINUE_STABLE_REST"
    HALT_FORCING = "HALT_FORCING"
    WITNESS_FORCING_CONTRADICTION = "WITNESS_FORCING_CONTRADICTION"
    RESTORE_CAPACITY = "RESTORE_CAPACITY"


@dataclass
class RestorationState:
    system_name: str

    identity_lock: float
    forcing_input: float          # u(t): unauthorized persistence / forcing
    regulatory_capacity: float    # kappa
    max_capacity: float           # kappa_max
    prediction_load: float        # P
    contradiction: float
    phase_lock: float


@dataclass
class RestorationDecision:
    system_name: str
    action: str
    reason: str
    forcing_allowed: bool
    restoration_active: bool
    execution_allowed: bool


def zero_input_restoration_gate(state: RestorationState) -> RestorationDecision:
    """
    Zero-input restoration gate.

    If forcing persists, halt it.
    If contradiction exists, witness it.
    If capacity is depleted, restore before execution.
    If input is zero and identity lock is stable, rest continues.
    """

    if state.contradiction > 0:
        return RestorationDecision(
            system_name=state.system_name,
            action=RestorationAction.WITNESS_FORCING_CONTRADICTION.value,
            reason="Contradiction detected. Witness before restoration or execution.",
            forcing_allowed=False,
            restoration_active=False,
            execution_allowed=False,
        )

    if state.forcing_input > 0:
        return RestorationDecision(
            system_name=state.system_name,
            action=RestorationAction.HALT_FORCING.value,
            reason="Unauthorized forcing detected. Set u(t)=0 before lawful motion.",
            forcing_allowed=False,
            restoration_active=True,
            execution_allowed=False,
        )

    if state.identity_lock < 0.90 or state.phase_lock < 0.90:
        return RestorationDecision(
            system_name=state.system_name,
            action=RestorationAction.ZERO_INPUT_RESTORE.value,
            reason="Forcing stopped. Restore lock through zero-input convergence.",
            forcing_allowed=False,
            restoration_active=True,
            execution_allowed=False,
        )

    if state.regulatory_capacity < state.max_capacity * 0.80:
        return RestorationDecision(
            system_name=state.system_name,
            action=RestorationAction.RESTORE_CAPACITY.value,
            reason="Capacity below lawful operating range. Continue zero-input restoration.",
            forcing_allowed=False,
            restoration_active=True,
            execution_allowed=False,
        )

    if state.prediction_load > 0.50:
        return RestorationDecision(
            system_name=state.system_name,
            action=RestorationAction.ZERO_INPUT_RESTORE.value,
            reason="Prediction load remains elevated. Continue unloading before execution.",
            forcing_allowed=False,
            restoration_active=True,
            execution_allowed=False,
        )

    return RestorationDecision(
        system_name=state.system_name,
        action=RestorationAction.CONTINUE_STABLE_REST.value,
        reason="Zero-input state stable. Identity lock, phase-lock, and capacity are admissible.",
        forcing_allowed=False,
        restoration_active=False,
        execution_allowed=True,
    )


def print_decision(decision: RestorationDecision) -> None:
    print("\n=== ZERO-INPUT RESTORATION ENGINE ===")
    print(f"system              : {decision.system_name}")
    print(f"action              : {decision.action}")
    print(f"reason              : {decision.reason}")
    print(f"forcing allowed     : {decision.forcing_allowed}")
    print(f"restoration active  : {decision.restoration_active}")
    print(f"execution allowed   : {decision.execution_allowed}")


if __name__ == "__main__":
    tests = [
        RestorationState(
            system_name="FORCING_ACTIVE",
            identity_lock=0.96,
            forcing_input=0.70,
            regulatory_capacity=0.85,
            max_capacity=1.00,
            prediction_load=0.60,
            contradiction=0.0,
            phase_lock=0.94,
        ),
        RestorationState(
            system_name="ZERO_INPUT_RESTORE_LOCK",
            identity_lock=0.82,
            forcing_input=0.0,
            regulatory_capacity=0.75,
            max_capacity=1.00,
            prediction_load=0.40,
            contradiction=0.0,
            phase_lock=0.88,
        ),
        RestorationState(
            system_name="CAPACITY_RESTORE",
            identity_lock=0.96,
            forcing_input=0.0,
            regulatory_capacity=0.60,
            max_capacity=1.00,
            prediction_load=0.30,
            contradiction=0.0,
            phase_lock=0.94,
        ),
        RestorationState(
            system_name="CONTRADICTION_PRESENT",
            identity_lock=0.96,
            forcing_input=0.0,
            regulatory_capacity=0.90,
            max_capacity=1.00,
            prediction_load=0.20,
            contradiction=1.0,
            phase_lock=0.94,
        ),
        RestorationState(
            system_name="STABLE_REST",
            identity_lock=0.97,
            forcing_input=0.0,
            regulatory_capacity=0.92,
            max_capacity=1.00,
            prediction_load=0.20,
            contradiction=0.0,
            phase_lock=0.95,
        ),
    ]

    for test in tests:
        print_decision(zero_input_restoration_gate(test))
