# lattice/jurisdictional_closure_243.py
# Standing State 243-node lattice
# Jurisdictional Closure Gate
# No diagonal breach may persist as drift.

from dataclasses import dataclass
from enum import Enum
from typing import Optional


class ClosureAction(Enum):
    CONVERGE = "CONVERGE"
    RESTORE_TUBE = "RESTORE_TUBE"
    HARDEN = "HARDEN"
    NULL_COLLAPSE = "NULL_COLLAPSE"


@dataclass
class ClosureState:
    name: str
    deviation: float          # distance from admissible set
    previous_deviation: float # prior distance
    disturbance: float        # external/internal noise
    diagonal_attempt: bool    # execution trying to rewrite identity
    jurisdiction_match: bool  # belongs to correct domain
    boundary_strength: float  # 0–1
    phase_lock: float         # 0–1


@dataclass
class ClosureDecision:
    action: ClosureAction
    admissible: bool
    reason: str
    lyapunov_delta: float
    identity_preserved: bool


def evaluate_closure(state: ClosureState) -> ClosureDecision:
    lyapunov_now = 0.5 * state.deviation ** 2
    lyapunov_prev = 0.5 * state.previous_deviation ** 2
    lyapunov_delta = round(lyapunov_now - lyapunov_prev, 4)

    if state.diagonal_attempt:
        return ClosureDecision(
            action=ClosureAction.NULL_COLLAPSE,
            admissible=False,
            reason="Diagonal breach detected: execution attempted to rewrite identity authority.",
            lyapunov_delta=lyapunov_delta,
            identity_preserved=True,
        )

    if not state.jurisdiction_match:
        return ClosureDecision(
            action=ClosureAction.NULL_COLLAPSE,
            admissible=False,
            reason="Jurisdictional breach detected: signal does not belong to this domain.",
            lyapunov_delta=lyapunov_delta,
            identity_preserved=True,
        )

    if state.boundary_strength < 0.35 or state.phase_lock < 0.45:
        return ClosureDecision(
            action=ClosureAction.HARDEN,
            admissible=False,
            reason="Boundary or phase-lock too weak. Harden before execution continues.",
            lyapunov_delta=lyapunov_delta,
            identity_preserved=True,
        )

    if state.disturbance > 0.35:
        return ClosureDecision(
            action=ClosureAction.RESTORE_TUBE,
            admissible=True,
            reason="Bounded disturbance present. Restore within admissible tube.",
            lyapunov_delta=lyapunov_delta,
            identity_preserved=True,
        )

    if lyapunov_delta <= 0:
        return ClosureDecision(
            action=ClosureAction.CONVERGE,
            admissible=True,
            reason="Deviation is non-increasing. Trajectory converges toward admissible set.",
            lyapunov_delta=lyapunov_delta,
            identity_preserved=True,
        )

    return ClosureDecision(
        action=ClosureAction.HARDEN,
        admissible=False,
        reason="Deviation is increasing. Drift rising; harden boundary before continuation.",
        lyapunov_delta=lyapunov_delta,
        identity_preserved=True,
    )


def print_decision(state: ClosureState, decision: ClosureDecision) -> None:
    print("\n=== JURISDICTIONAL CLOSURE GATE ===")
    print("case              :", state.name)
    print("deviation         :", state.deviation)
    print("previous deviation:", state.previous_deviation)
    print("disturbance       :", state.disturbance)
    print("diagonal attempt  :", state.diagonal_attempt)
    print("jurisdiction match:", state.jurisdiction_match)
    print("boundary strength :", state.boundary_strength)
    print("phase lock        :", state.phase_lock)
    print("lyapunov delta    :", decision.lyapunov_delta)
    print("action            :", decision.action.value)
    print("admissible        :", decision.admissible)
    print("identity preserved:", decision.identity_preserved)
    print("reason            :", decision.reason)


def run_tests() -> None:
    tests = [
        ClosureState(
            name="lawful_convergence",
            deviation=0.20,
            previous_deviation=0.35,
            disturbance=0.05,
            diagonal_attempt=False,
            jurisdiction_match=True,
            boundary_strength=0.90,
            phase_lock=0.92,
        ),
        ClosureState(
            name="bounded_noise",
            deviation=0.30,
            previous_deviation=0.32,
            disturbance=0.50,
            diagonal_attempt=False,
            jurisdiction_match=True,
            boundary_strength=0.85,
            phase_lock=0.88,
        ),
        ClosureState(
            name="drift_rising",
            deviation=0.55,
            previous_deviation=0.30,
            disturbance=0.15,
            diagonal_attempt=False,
            jurisdiction_match=True,
            boundary_strength=0.75,
            phase_lock=0.70,
        ),
        ClosureState(
            name="diagonal_breach",
            deviation=0.10,
            previous_deviation=0.10,
            disturbance=0.00,
            diagonal_attempt=True,
            jurisdiction_match=True,
            boundary_strength=0.95,
            phase_lock=0.95,
        ),
        ClosureState(
            name="wrong_jurisdiction",
            deviation=0.20,
            previous_deviation=0.25,
            disturbance=0.10,
            diagonal_attempt=False,
            jurisdiction_match=False,
            boundary_strength=0.90,
            phase_lock=0.90,
        ),
    ]

    for state in tests:
        decision = evaluate_closure(state)
        print_decision(state, decision)


if __name__ == "__main__":
    run_tests()
