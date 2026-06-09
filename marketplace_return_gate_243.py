# marketplace_return_gate_243.py
# Standing State 243-node lattice
# Marketplace Return Gate
#
# Thesis:
# The bull may return to the marketplace only when force is bounded by law.
#
# Meaning:
# Power is not rejected.
# Power is admitted only after identity, membrane, jurisdiction,
# breath, mass, reset, and Z-landing are preserved.
#
# Execution order:
# Identity -> Membrane -> Servant Gates -> Z Landing -> Marketplace

from dataclasses import dataclass
from enum import Enum


class MarketAction(Enum):
    ENTER_MARKETPLACE = "ENTER_MARKETPLACE"
    HOLD_AT_MEMBRANE = "HOLD_AT_MEMBRANE"
    RESTORE_IDENTITY_LOCK = "RESTORE_IDENTITY_LOCK"
    REJECT_UNBOUNDED_FORCE = "REJECT_UNBOUNDED_FORCE"
    THROTTLE_MARKET_ENTRY = "THROTTLE_MARKET_ENTRY"
    NULL_EXECUTION = "NULL_EXECUTION"
    WITNESS_MARKET_CONTRADICTION = "WITNESS_MARKET_CONTRADICTION"


@dataclass
class MarketState:
    system_name: str

    identity_lock: float
    membrane_integrity: float
    radial_mass_bound: float
    temporal_breath_pace: float
    jurisdiction_frame_lock: float
    reset_mesh_alignment: float
    z_landing: bool

    force_pressure: float
    market_volatility: float
    contradiction: float
    sacrifice_required: bool


@dataclass
class MarketDecision:
    system_name: str
    action: str
    reason: str
    marketplace_admitted: bool
    execution_allowed: bool
    null_execution: bool


def marketplace_return_gate(state: MarketState) -> MarketDecision:
    """
    Governs whether power may return to marketplace execution.

    The bull is admitted only when:
    - identity is locked,
    - membrane is intact,
    - force is bounded,
    - timing is paced,
    - jurisdiction is locked,
    - mesh is aligned,
    - Z landing is achieved.
    """

    if state.contradiction > 0:
        return MarketDecision(
            state.system_name,
            MarketAction.WITNESS_MARKET_CONTRADICTION.value,
            "Contradiction detected. Witness before marketplace return.",
            False,
            False,
            False,
        )

    if state.sacrifice_required:
        return MarketDecision(
            state.system_name,
            MarketAction.REJECT_UNBOUNDED_FORCE.value,
            "Marketplace entry requires sacrifice. Force is inadmissible.",
            False,
            False,
            False,
        )

    if state.identity_lock < 0.90:
        return MarketDecision(
            state.system_name,
            MarketAction.RESTORE_IDENTITY_LOCK.value,
            "Identity lock below threshold. Bull cannot enter without Rank-0 seal.",
            False,
            False,
            False,
        )

    if state.membrane_integrity < 0.90:
        return MarketDecision(
            state.system_name,
            MarketAction.HOLD_AT_MEMBRANE.value,
            "Membrane integrity below threshold. Hold force at boundary.",
            False,
            False,
            False,
        )

    if state.radial_mass_bound < 0.90:
        return MarketDecision(
            state.system_name,
            MarketAction.REJECT_UNBOUNDED_FORCE.value,
            "Radial mass gate failed. Magnitude attempts gain beyond lawful bound.",
            False,
            False,
            False,
        )

    if state.temporal_breath_pace < 0.90:
        return MarketDecision(
            state.system_name,
            MarketAction.THROTTLE_MARKET_ENTRY.value,
            "Temporal breath gate failed. Market entry is rushing.",
            False,
            False,
            False,
        )

    if state.jurisdiction_frame_lock < 0.90:
        return MarketDecision(
            state.system_name,
            MarketAction.HOLD_AT_MEMBRANE.value,
            "Jurisdictional frame not locked. Prevent role contamination.",
            False,
            False,
            False,
        )

    if state.reset_mesh_alignment < 0.90:
        return MarketDecision(
            state.system_name,
            MarketAction.NULL_EXECUTION.value,
            "Reset mesh failed. Lattice alignment not restored.",
            False,
            False,
            True,
        )

    if not state.z_landing:
        return MarketDecision(
            state.system_name,
            MarketAction.NULL_EXECUTION.value,
            "Non-landing on Z. Null execution. No fallback, no smoothing.",
            False,
            False,
            True,
        )

    if state.force_pressure > 0.85 or state.market_volatility > 0.85:
        return MarketDecision(
            state.system_name,
            MarketAction.THROTTLE_MARKET_ENTRY.value,
            "Force or volatility near boundary. Throttle before marketplace entry.",
            False,
            True,
            False,
        )

    return MarketDecision(
        state.system_name,
        MarketAction.ENTER_MARKETPLACE.value,
        "Identity sealed, membrane intact, servant gates passed, and Z landing achieved. Bull may return.",
        True,
        True,
        False,
    )


def print_decision(decision: MarketDecision) -> None:
    print("\n=== MARKETPLACE RETURN GATE ===")
    print(f"system                 : {decision.system_name}")
    print(f"action                 : {decision.action}")
    print(f"reason                 : {decision.reason}")
    print(f"marketplace admitted   : {decision.marketplace_admitted}")
    print(f"execution allowed      : {decision.execution_allowed}")
    print(f"null execution         : {decision.null_execution}")


if __name__ == "__main__":
    tests = [
        MarketState(
            system_name="BOUND_BULL_RETURN",
            identity_lock=0.97,
            membrane_integrity=0.96,
            radial_mass_bound=0.95,
            temporal_breath_pace=0.94,
            jurisdiction_frame_lock=0.96,
            reset_mesh_alignment=0.95,
            z_landing=True,
            force_pressure=0.60,
            market_volatility=0.55,
            contradiction=0.0,
            sacrifice_required=False,
        ),
        MarketState(
            system_name="UNBOUNDED_BULL",
            identity_lock=0.97,
            membrane_integrity=0.96,
            radial_mass_bound=0.40,
            temporal_breath_pace=0.94,
            jurisdiction_frame_lock=0.96,
            reset_mesh_alignment=0.95,
            z_landing=True,
            force_pressure=0.95,
            market_volatility=0.60,
            contradiction=0.0,
            sacrifice_required=False,
        ),
        MarketState(
            system_name="RUSHED_MARKET_ENTRY",
            identity_lock=0.97,
            membrane_integrity=0.96,
            radial_mass_bound=0.95,
            temporal_breath_pace=0.55,
            jurisdiction_frame_lock=0.96,
            reset_mesh_alignment=0.95,
            z_landing=True,
            force_pressure=0.60,
            market_volatility=0.55,
            contradiction=0.0,
            sacrifice_required=False,
        ),
        MarketState(
            system_name="NO_Z_LANDING",
            identity_lock=0.97,
            membrane_integrity=0.96,
            radial_mass_bound=0.95,
            temporal_breath_pace=0.94,
            jurisdiction_frame_lock=0.96,
            reset_mesh_alignment=0.95,
            z_landing=False,
            force_pressure=0.60,
            market_volatility=0.55,
            contradiction=0.0,
            sacrifice_required=False,
        ),
        MarketState(
            system_name="MARKET_CONTRADICTION",
            identity_lock=0.97,
            membrane_integrity=0.96,
            radial_mass_bound=0.95,
            temporal_breath_pace=0.94,
            jurisdiction_frame_lock=0.96,
            reset_mesh_alignment=0.95,
            z_landing=True,
            force_pressure=0.60,
            market_volatility=0.55,
            contradiction=1.0,
            sacrifice_required=False,
        ),
    ]

    for test in tests:
        print_decision(marketplace_return_gate(test))
