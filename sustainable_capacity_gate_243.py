# sustainable_capacity_gate_243.py
# Standing State 243-node lattice
# Sustainable Capacity Gate
#
# Thesis:
# Happiness is structural integrity under sustainable load.
#
# Runtime law:
# kappa <= 1
#
# Core principle:
# One-time survival is not lawful architecture.
# Execution is admissible only if identity can remain intact under repetition.

from dataclasses import dataclass
from enum import Enum


class CapacityAction(Enum):
    CONTINUE_SUSTAINABLE_EXECUTION = "CONTINUE_SUSTAINABLE_EXECUTION"
    THROTTLE_LOAD = "THROTTLE_LOAD"
    REDUCE_LOAD = "REDUCE_LOAD"
    EXIT_STRUCTURE = "EXIT_STRUCTURE"
    RESTORE_TO_STANDING_STATE = "RESTORE_TO_STANDING_STATE"
    HALT_IDENTITY_DRIFT = "HALT_IDENTITY_DRIFT"
    HALT_SELF_LIQUIDATION = "HALT_SELF_LIQUIDATION"
    WITNESS_STRUCTURAL_OVERLOAD = "WITNESS_STRUCTURAL_OVERLOAD"


@dataclass
class CapacityState:
    system_name: str

    identity_continuity: float       # am I still myself in this?
    current_load: float              # present demand
    sustainable_capacity: float      # what can be held without deformation
    strain_direction: float          # negative = easing, positive = accumulating
    repetition_risk: float           # collapse risk if repeated
    fruit_not_fuel: bool             # result is fruit, not fuel
    self_liquidation: bool           # system is being spent to sustain result
    contradiction: float             # unresolved overload conflict


@dataclass
class CapacityDecision:
    system_name: str
    action: str
    reason: str
    kappa: float
    execution_allowed: bool
    structural_change_required: bool


def clamp(value: float, low: float, high: float) -> float:
    return max(low, min(value, high))


def compute_kappa(state: CapacityState) -> float:
    """
    kappa = load / sustainable capacity

    kappa <= 1 means the structure holds.
    kappa > 1 means deformation begins.
    """

    if state.sustainable_capacity <= 0:
        return 999.0

    return state.current_load / state.sustainable_capacity


def sustainable_capacity_gate(state: CapacityState) -> CapacityDecision:
    """
    Standing-State capacity audit.

    Evaluates whether a structure can continue
    without bending identity, compounding strain,
    or converting fruit into fuel.
    """

    kappa = compute_kappa(state)

    if state.identity_continuity < 0.90:
        return CapacityDecision(
            system_name=state.system_name,
            action=CapacityAction.HALT_IDENTITY_DRIFT.value,
            reason="Identity continuity below threshold. State must not redefine identity.",
            kappa=kappa,
            execution_allowed=False,
            structural_change_required=True,
        )

    if state.self_liquidation:
        return CapacityDecision(
            system_name=state.system_name,
            action=CapacityAction.HALT_SELF_LIQUIDATION.value,
            reason="Outcome is being sustained by spending the system. Fruit cannot become fuel.",
            kappa=kappa,
            execution_allowed=False,
            structural_change_required=True,
        )

    if not state.fruit_not_fuel:
        return CapacityDecision(
            system_name=state.system_name,
            action=CapacityAction.RESTORE_TO_STANDING_STATE.value,
            reason="Result is being used as fuel. Restore root integrity before execution.",
            kappa=kappa,
            execution_allowed=False,
            structural_change_required=True,
        )

    if state.contradiction > 0:
        return CapacityDecision(
            system_name=state.system_name,
            action=CapacityAction.WITNESS_STRUCTURAL_OVERLOAD.value,
            reason="Contradiction detected inside the structure. Witness before continuing.",
            kappa=kappa,
            execution_allowed=False,
            structural_change_required=True,
        )

    if kappa > 1.25:
        return CapacityDecision(
            system_name=state.system_name,
            action=CapacityAction.EXIT_STRUCTURE.value,
            reason="Load exceeds sustainable capacity beyond recovery margin. Exit structure.",
            kappa=kappa,
            execution_allowed=False,
            structural_change_required=True,
        )

    if kappa > 1.0:
        return CapacityDecision(
            system_name=state.system_name,
            action=CapacityAction.REDUCE_LOAD.value,
            reason="kappa > 1. Structure is deforming. Reduce load before execution.",
            kappa=kappa,
            execution_allowed=False,
            structural_change_required=True,
        )

    if state.repetition_risk > 0.70:
        return CapacityDecision(
            system_name=state.system_name,
            action=CapacityAction.RESTORE_TO_STANDING_STATE.value,
            reason="One-time execution may pass, but repeated execution predicts collapse.",
            kappa=kappa,
            execution_allowed=False,
            structural_change_required=True,
        )

    if state.strain_direction > 0.60:
        return CapacityDecision(
            system_name=state.system_name,
            action=CapacityAction.RESTORE_TO_STANDING_STATE.value,
            reason="Strain is accumulating. Restore before it becomes structural.",
            kappa=kappa,
            execution_allowed=False,
            structural_change_required=True,
        )

    if kappa > 0.75:
        return CapacityDecision(
            system_name=state.system_name,
            action=CapacityAction.THROTTLE_LOAD.value,
            reason="Load is within capacity but nearing curvature boundary. Throttle.",
            kappa=kappa,
            execution_allowed=True,
            structural_change_required=False,
        )

    return CapacityDecision(
        system_name=state.system_name,
        action=CapacityAction.CONTINUE_SUSTAINABLE_EXECUTION.value,
        reason="Identity intact, load sustainable, and result remains fruit, not fuel.",
        kappa=kappa,
        execution_allowed=True,
        structural_change_required=False,
    )


def print_decision(decision: CapacityDecision) -> None:
    print("\n=== SUSTAINABLE CAPACITY GATE ===")
    print(f"system                       : {decision.system_name}")
    print(f"action                       : {decision.action}")
    print(f"reason                       : {decision.reason}")
    print(f"kappa                        : {decision.kappa}")
    print(f"execution allowed            : {decision.execution_allowed}")
    print(f"structural change required   : {decision.structural_change_required}")


if __name__ == "__main__":
    tests = [
        CapacityState(
            system_name="COHERENT_RELATIONSHIP",
            identity_continuity=0.97,
            current_load=0.40,
            sustainable_capacity=0.90,
            strain_direction=0.10,
            repetition_risk=0.15,
            fruit_not_fuel=True,
            self_liquidation=False,
            contradiction=0.0,
        ),
        CapacityState(
            system_name="HIGH_DEMAND_ROLE",
            identity_continuity=0.96,
            current_load=0.80,
            sustainable_capacity=0.95,
            strain_direction=0.30,
            repetition_risk=0.35,
            fruit_not_fuel=True,
            self_liquidation=False,
            contradiction=0.0,
        ),
        CapacityState(
            system_name="OVER_CAPACITY_STRUCTURE",
            identity_continuity=0.95,
            current_load=1.20,
            sustainable_capacity=0.90,
            strain_direction=0.75,
            repetition_risk=0.80,
            fruit_not_fuel=True,
            self_liquidation=False,
            contradiction=0.0,
        ),
        CapacityState(
            system_name="SELF_SACRIFICE_LOOP",
            identity_continuity=0.94,
            current_load=0.50,
            sustainable_capacity=0.90,
            strain_direction=0.40,
            repetition_risk=0.60,
            fruit_not_fuel=False,
            self_liquidation=True,
            contradiction=0.0,
        ),
        CapacityState(
            system_name="IDENTITY_DRIFT_ROLE",
            identity_continuity=0.70,
            current_load=0.40,
            sustainable_capacity=0.90,
            strain_direction=0.20,
            repetition_risk=0.30,
            fruit_not_fuel=True,
            self_liquidation=False,
            contradiction=0.0,
        ),
        CapacityState(
            system_name="CONTRADICTION_STRUCTURE",
            identity_continuity=0.96,
            current_load=0.50,
            sustainable_capacity=0.90,
            strain_direction=0.20,
            repetition_risk=0.30,
            fruit_not_fuel=True,
            self_liquidation=False,
            contradiction=1.0,
        ),
    ]

    for test in tests:
        print_decision(sustainable_capacity_gate(test))
