# standing_state_243.py
# Standing State 243 — Engine 2 Runtime
# Identity -> Phase-Lock -> Structure -> Reality
#
# Purpose:
# Live runtime governor for Engine 2.
# Calls:
# 1. I* Phase-Lock Guardian
# 2. Archetypal Governor Stack
# 3. Node-level EXECUTE / RESTORE / HALT

from dataclasses import dataclass
from enum import Enum
from typing import Dict, Any, List

try:
    from i_star_phase_lock_guardian import engine2_phase_lock_check
except ImportError:
    engine2_phase_lock_check = None

try:
    from archetypal_governor_stack import run_archetypal_governor_stack
except ImportError:
    run_archetypal_governor_stack = None


class RuntimeStatus(str, Enum):
    EXECUTE = "EXECUTE"
    RESTORE = "RESTORE"
    HALT = "HALT"


@dataclass
class NodeState:
    node_id: int
    sigma: float
    boundary: float
    capacity: float
    k_auto: float
    phase_lock: float
    qualia_signal: float
    latch: bool = False


@dataclass
class RuntimeResult:
    node_id: int
    status: RuntimeStatus
    phi: float
    phase_lock: float
    notes: List[str]


def clamp(value: float) -> float:
    return max(0.0, min(1.0, value))


def compute_phi(node: NodeState) -> float:
    """
    Φ(x; I*) = Σ(1 - B) / Vc - K_auto

    If Φ <= 0: EXECUTE
    If Φ > 0: RESTORE or HALT
    """
    safe_capacity = max(node.capacity, 0.001)
    return (node.sigma * (1.0 - node.boundary) / safe_capacity) - node.k_auto


def evaluate_node(node: NodeState) -> RuntimeResult:
    phi = compute_phi(node)
    notes = []

    if node.latch:
        return RuntimeResult(
            node_id=node.node_id,
            status=RuntimeStatus.HALT,
            phi=round(phi, 3),
            phase_lock=round(node.phase_lock, 3),
            notes=["HALT: breach latch active."],
        )

    if node.phase_lock < 0.58:
        return RuntimeResult(
            node_id=node.node_id,
            status=RuntimeStatus.HALT,
            phi=round(phi, 3),
            phase_lock=round(node.phase_lock, 3),
            notes=["HALT: phase-lock below admissible threshold."],
        )

    if phi <= 0 and node.phase_lock >= 0.82:
        notes.append("EXECUTE: admissibility passed and phase-lock stable.")
        status = RuntimeStatus.EXECUTE

    elif phi <= 0 and node.phase_lock >= 0.58:
        notes.append("RESTORE: admissibility near pass, phase-lock requires strengthening.")
        status = RuntimeStatus.RESTORE

    elif phi > 0 and phi <= 0.35:
        notes.append("RESTORE: Φ positive yet recoverable through K_auto correction.")
        status = RuntimeStatus.RESTORE

    else:
        notes.append("HALT: Φ exceeds restoration range.")
        status = RuntimeStatus.HALT

    return RuntimeResult(
        node_id=node.node_id,
        status=status,
        phi=round(phi, 3),
        phase_lock=round(node.phase_lock, 3),
        notes=notes,
    )


def build_runtime_packet(node: NodeState) -> Dict[str, Any]:
    return {
        "boundary_integrity": clamp(node.boundary),
        "jurisdiction_clear": 0.90,
        "identity_lock": clamp(node.phase_lock),
        "i_star_constant": 1.0,
        "identity_contamination": clamp(1.0 - node.qualia_signal) * 0.12,
        "trajectory_clarity": clamp((node.phase_lock + node.boundary) / 2),
        "prediction_stability": clamp(1.0 - node.sigma),
        "signal_noise": clamp(1.0 - node.qualia_signal) * 0.18,
        "expression_clarity": clamp(node.qualia_signal),
        "output_alignment": clamp((node.phase_lock + node.qualia_signal) / 2),
        "unnecessary_motion": clamp(node.sigma) * 0.08,
    }


def run_engine2_runtime(node: NodeState, manuscript_text: str = "") -> Dict[str, Any]:
    """
    Full Engine 2 runtime sequence:

    Input
    -> I* Phase-Lock Guardian
    -> Archetypal Governor Stack
    -> Node-level Φ evaluation
    -> EXECUTE / RESTORE / HALT
    """

    output: Dict[str, Any] = {
        "engine": "Standing State 243 — Engine 2",
        "identity_path": "Identity -> Phase-Lock -> Structure -> Reality",
        "node_id": node.node_id,
    }

    if engine2_phase_lock_check is not None:
        phase_guard = engine2_phase_lock_check(manuscript_text)
        output["i_star_phase_lock_guardian"] = phase_guard

        if phase_guard["status"] == "HALT":
            output["status"] = "HALT"
            output["reason"] = "I* Phase-Lock Guardian halted runtime."
            return output
    else:
        output["i_star_phase_lock_guardian"] = "SKIPPED: module not found"

    if run_archetypal_governor_stack is not None:
        governor_packet = build_runtime_packet(node)
        governor_result = run_archetypal_governor_stack(governor_packet)
        output["archetypal_governor_stack"] = governor_result

        if governor_result["status"] == "HALT":
            output["status"] = "HALT"
            output["reason"] = "Archetypal Governor Stack halted runtime."
            return output
    else:
        output["archetypal_governor_stack"] = "SKIPPED: module not found"

    node_result = evaluate_node(node)

    output["runtime_result"] = {
        "node_id": node_result.node_id,
        "status": node_result.status.value,
        "phi": node_result.phi,
        "phase_lock": node_result.phase_lock,
        "notes": node_result.notes,
    }

    output["status"] = node_result.status.value
    output["compression"] = (
        "I* holds. Phase-lock governs. Archetypal lawforms filter. "
        "Runtime executes only after admissibility."
    )

    return output


def print_result(result: Dict[str, Any]) -> None:
    print("\n=== STANDING STATE 243 — ENGINE 2 RUNTIME ===")
    print(f"engine        : {result.get('engine')}")
    print(f"identity path : {result.get('identity_path')}")
    print(f"node id       : {result.get('node_id')}")
    print(f"status        : {result.get('status')}")

    print("\n--- I* PHASE LOCK GUARDIAN ---")
    print(result.get("i_star_phase_lock_guardian"))

    print("\n--- ARCHETYPAL GOVERNOR STACK ---")
    print(result.get("archetypal_governor_stack"))

    print("\n--- NODE RUNTIME RESULT ---")
    print(result.get("runtime_result"))

    print("\n--- COMPRESSION ---")
    print(result.get("compression", result.get("reason")))


if __name__ == "__main__":
    test_node = NodeState(
        node_id=1,
        sigma=0.22,
        boundary=0.88,
        capacity=1.0,
        k_auto=0.62,
        phase_lock=0.91,
        qualia_signal=0.86,
        latch=False,
    )

    test_text = """
    Proverbs governance signal:
    A becomes A, because A knows it is A.
    Wisdom guards identity before motion.
    The Living Soul remains in the Sabbath of Knowing.
    The Four Planes align through coherence, virtue, and restoration.
    """

    result = run_engine2_runtime(test_node, test_text)
    print_result(result)
