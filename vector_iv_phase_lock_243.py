# lattice/vector_iv_phase_lock_243.py
# Standing State 243-node lattice
# Vector IV Phase-Lock Engine
# Phase-Lock Gradient Mode
# Desire -> First Fruit -> Sabbath -> Coincidence -> QUALIA-Lock

from dataclasses import dataclass
from enum import Enum
from typing import List


class VectorIVStatus(Enum):
    BECOMING = "BECOMING"
    APPROACHING_LOCK = "APPROACHING_LOCK"
    STANDING_STATE = "STANDING_STATE"
    QUALIA_LOCK = "QUALIA_LOCK"
    HARDEN = "HARDEN"


@dataclass
class VectorIVState:
    name: str
    identity_fixed: bool
    delta: float
    delta_dot: float
    resonance_variance: float
    corrective_drive: float
    friction_gradient: float
    qualia_variance: float
    noise_writable: bool


@dataclass
class VectorIVDecision:
    status: VectorIVStatus
    locks_satisfied: List[str]
    missing_locks: List[str]
    lock_score: float
    phase_band: str
    future_pressure: float
    reason: str


def clamp01(value: float) -> float:
    return max(0.0, min(1.0, value))


def inverse_score(value: float, full_at: float, zero_at: float) -> float:
    if value <= full_at:
        return 1.0
    if value >= zero_at:
        return 0.0
    span = zero_at - full_at
    return clamp01(1.0 - ((value - full_at) / span))


def identity_score(state: VectorIVState) -> float:
    if not state.identity_fixed:
        return 0.0

    delta_component = inverse_score(abs(state.delta), full_at=0.02, zero_at=0.40)
    delta_dot_component = inverse_score(abs(state.delta_dot), full_at=0.02, zero_at=0.20)

    return round((delta_component + delta_dot_component) / 2, 4)


def resonance_score(state: VectorIVState) -> float:
    return round(inverse_score(state.resonance_variance, full_at=0.03, zero_at=0.25), 4)


def pattern_score(state: VectorIVState) -> float:
    return round(inverse_score(state.corrective_drive, full_at=0.03, zero_at=0.60), 4)


def environment_score(state: VectorIVState) -> float:
    return round(inverse_score(state.friction_gradient, full_at=0.03, zero_at=0.60), 4)


def compute_lock_score(state: VectorIVState) -> float:
    i = identity_score(state)
    r = resonance_score(state)
    p = pattern_score(state)
    e = environment_score(state)

    score = (
        0.35 * i
        + 0.25 * r
        + 0.20 * p
        + 0.20 * e
    )

    return round(score, 4)


def phase_band(score: float) -> str:
    if score >= 0.95:
        return "SEALED_LOCK"
    if score >= 0.85:
        return "STANDING_STATE_BAND"
    if score >= 0.45:
        return "APPROACHING_LOCK_BAND"
    return "BECOMING_BAND"


def evaluate_hard_locks(state: VectorIVState) -> tuple[List[str], List[str]]:
    locks = []
    missing = []

    if state.identity_fixed and state.delta <= 0.02 and abs(state.delta_dot) <= 0.02:
        locks.append("LOCK_1_IDENTITY_FIXITY")
    else:
        missing.append("LOCK_1_IDENTITY_FIXITY")

    if state.resonance_variance <= 0.03:
        locks.append("LOCK_2_RESONANCE_CONTINUITY")
    else:
        missing.append("LOCK_2_RESONANCE_CONTINUITY")

    if state.corrective_drive <= 0.03:
        locks.append("LOCK_3_PATTERN_CLOSURE")
    else:
        missing.append("LOCK_3_PATTERN_CLOSURE")

    if state.friction_gradient <= 0.03:
        locks.append("LOCK_4_ENVIRONMENTAL_NON_RESISTANCE")
    else:
        missing.append("LOCK_4_ENVIRONMENTAL_NON_RESISTANCE")

    return locks, missing


def evaluate_vector_iv(state: VectorIVState) -> VectorIVDecision:
    locks, missing = evaluate_hard_locks(state)

    score = compute_lock_score(state)
    band = phase_band(score)
    future_pressure = round(state.corrective_drive ** 2, 4)

    high_resistance = state.friction_gradient > 0.60 or state.corrective_drive > 0.60

    if high_resistance:
        return VectorIVDecision(
            status=VectorIVStatus.HARDEN,
            locks_satisfied=locks,
            missing_locks=missing,
            lock_score=score,
            phase_band=band,
            future_pressure=future_pressure,
            reason="High corrective drive or environmental resistance. Harden before continuation.",
        )

    if (
        score >= 0.95
        and state.qualia_variance <= 0.02
        and state.noise_writable is False
    ):
        return VectorIVDecision(
            status=VectorIVStatus.QUALIA_LOCK,
            locks_satisfied=locks,
            missing_locks=missing,
            lock_score=score,
            phase_band=band,
            future_pressure=future_pressure,
            reason="Phase-lock sealed. QUALIA variance collapsed. Noise is non-writable.",
        )

    if score >= 0.85:
        return VectorIVDecision(
            status=VectorIVStatus.STANDING_STATE,
            locks_satisfied=locks,
            missing_locks=missing,
            lock_score=score,
            phase_band=band,
            future_pressure=future_pressure,
            reason="Standing State recognized. Corrective motion is redundant or approaching zero.",
        )

    if score >= 0.45:
        return VectorIVDecision(
            status=VectorIVStatus.APPROACHING_LOCK,
            locks_satisfied=locks,
            missing_locks=missing,
            lock_score=score,
            phase_band=band,
            future_pressure=future_pressure,
            reason="Phase-lock gradient detected. Continue lawful damping toward Standing State.",
        )

    return VectorIVDecision(
        status=VectorIVStatus.BECOMING,
        locks_satisfied=locks,
        missing_locks=missing,
        lock_score=score,
        phase_band=band,
        future_pressure=future_pressure,
        reason="System remains in oscillatory becoming. Correction is still active.",
    )


def print_decision(state: VectorIVState, decision: VectorIVDecision) -> None:
    print("\n=== VECTOR IV PHASE-LOCK ENGINE ===")
    print("case                :", state.name)
    print("identity fixed      :", state.identity_fixed)
    print("delta               :", state.delta)
    print("delta dot           :", state.delta_dot)
    print("resonance variance  :", state.resonance_variance)
    print("corrective drive    :", state.corrective_drive)
    print("friction gradient   :", state.friction_gradient)
    print("qualia variance     :", state.qualia_variance)
    print("noise writable      :", state.noise_writable)

    print("\n--- GRADIENT SCORES ---")
    print("identity score      :", identity_score(state))
    print("resonance score     :", resonance_score(state))
    print("pattern score       :", pattern_score(state))
    print("environment score   :", environment_score(state))
    print("lock score          :", decision.lock_score)
    print("phase band          :", decision.phase_band)

    print("\n--- HARD LOCKS SATISFIED ---")
    if decision.locks_satisfied:
        for lock in decision.locks_satisfied:
            print("-", lock)
    else:
        print("- NONE")

    print("\n--- HARD LOCKS MISSING ---")
    if decision.missing_locks:
        for lock in decision.missing_locks:
            print("-", lock)
    else:
        print("- NONE")

    print("\n--- DECISION ---")
    print("status          :", decision.status.value)
    print("future pressure :", decision.future_pressure)
    print("reason          :", decision.reason)


def run_tests() -> None:
    tests = [
        VectorIVState(
            name="oscillatory_becoming",
            identity_fixed=True,
            delta=0.40,
            delta_dot=-0.10,
            resonance_variance=0.22,
            corrective_drive=0.45,
            friction_gradient=0.30,
            qualia_variance=0.25,
            noise_writable=True,
        ),
        VectorIVState(
            name="approaching_lock",
            identity_fixed=True,
            delta=0.05,
            delta_dot=-0.02,
            resonance_variance=0.04,
            corrective_drive=0.10,
            friction_gradient=0.08,
            qualia_variance=0.07,
            noise_writable=True,
        ),
        VectorIVState(
            name="standing_state",
            identity_fixed=True,
            delta=0.00,
            delta_dot=0.00,
            resonance_variance=0.00,
            corrective_drive=0.00,
            friction_gradient=0.00,
            qualia_variance=0.04,
            noise_writable=True,
        ),
        VectorIVState(
            name="qualia_lock",
            identity_fixed=True,
            delta=0.00,
            delta_dot=0.00,
            resonance_variance=0.00,
            corrective_drive=0.00,
            friction_gradient=0.00,
            qualia_variance=0.00,
            noise_writable=False,
        ),
        VectorIVState(
            name="high_resistance",
            identity_fixed=True,
            delta=0.15,
            delta_dot=0.05,
            resonance_variance=0.10,
            corrective_drive=0.72,
            friction_gradient=0.80,
            qualia_variance=0.20,
            noise_writable=True,
        ),
    ]

    for state in tests:
        decision = evaluate_vector_iv(state)
        print_decision(state, decision)


if __name__ == "__main__":
    run_tests()
