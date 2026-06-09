# lattice/rank0_membrane.py
# StandingState 243-node lattice
# Rank-0 membrane + Double Helix Square-Lock + volatility boundary

from dataclasses import dataclass
from enum import Enum


class Decision(str, Enum):
    EXECUTE = "EXECUTE"
    RESTORE = "RESTORE"
    HARDEN = "HARDEN"
    HALT = "HALT"


@dataclass
class MembraneNode:
    node_id: int

    # K_auto / admissibility
    sigma: float
    boundary: float
    capacity: float
    k_auto: float

    # Phase + recursive persistence
    phase_lock: float
    memory_depth: int
    required_depth: int

    # Square-lock sovereignty
    i_self: float
    i_world: float
    h_ref: float

    # Volatility boundary
    variance_u: float
    variance_limit: float

    # Breach memory
    topology_breach: bool = False
    latch: bool = False


@dataclass
class MembraneDecision:
    node_id: int
    phi: float
    coherence: float
    decision: Decision
    reason: str


def compute_phi(node: MembraneNode) -> float:
    if node.capacity <= 0:
        return float("inf")
    return (node.sigma * (1 - node.boundary)) / node.capacity - node.k_auto


def compute_square_lock_coherence(node: MembraneNode) -> float:
    if node.h_ref <= 0:
        return float("-inf")
    return (node.i_self - node.i_world) / node.h_ref


def recursive_persistence_passes(node: MembraneNode) -> bool:
    return node.memory_depth >= node.required_depth


def square_lock_passes(node: MembraneNode) -> bool:
    return node.i_self > node.i_world


def volatility_boundary_passes(node: MembraneNode) -> bool:
    return node.variance_u <= node.variance_limit


def rank0_membrane_decide(node: MembraneNode) -> MembraneDecision:
    phi = compute_phi(node)
    coherence = compute_square_lock_coherence(node)

    if node.latch:
        return MembraneDecision(
            node.node_id,
            phi,
            coherence,
            Decision.HALT,
            "Safety latch active: prior breach persists."
        )

    if node.topology_breach:
        return MembraneDecision(
            node.node_id,
            phi,
            coherence,
            Decision.HALT,
            "Topology breach: unauthorized jurisdictional rewrite."
        )

    if not recursive_persistence_passes(node):
        return MembraneDecision(
            node.node_id,
            phi,
            coherence,
            Decision.RESTORE,
            "Helix persistence failure: memory depth below required threshold."
        )

    if not square_lock_passes(node):
        return MembraneDecision(
            node.node_id,
            phi,
            coherence,
            Decision.RESTORE,
            "Square-lock breach: world forcing exceeds identity signal."
        )

    if not volatility_boundary_passes(node):
        return MembraneDecision(
            node.node_id,
            phi,
            coherence,
            Decision.HARDEN,
            "Volatility boundary exceeded: HARDEN before collapse."
        )

    if phi > 0.25:
        return MembraneDecision(
            node.node_id,
            phi,
            coherence,
            Decision.HALT,
            "Φ breach exceeds restoration envelope."
        )

    if phi > 0:
        return MembraneDecision(
            node.node_id,
            phi,
            coherence,
            Decision.RESTORE,
            "Repairable drift: route through K_auto restoration."
        )

    if node.phase_lock < 0.80:
        return MembraneDecision(
            node.node_id,
            phi,
            coherence,
            Decision.RESTORE,
            "Phase-lock below execution threshold."
        )

    return MembraneDecision(
        node.node_id,
        phi,
        coherence,
        Decision.EXECUTE,
        "Rank-0 permits execution: Φ <= 0, phase-lock stable, square-lock intact."
    )


def evaluate_membrane(nodes):
    return [rank0_membrane_decide(node) for node in nodes]


def membrane_summary(decisions):
    return {
        "execute": sum(d.decision == Decision.EXECUTE for d in decisions),
        "restore": sum(d.decision == Decision.RESTORE for d in decisions),
        "harden": sum(d.decision == Decision.HARDEN for d in decisions),
        "halt": sum(d.decision == Decision.HALT for d in decisions),
        "total": len(decisions),
    }


if __name__ == "__main__":
    nodes = [
        MembraneNode(
            node_id=1,
            sigma=0.20,
            boundary=0.95,
            capacity=1.0,
            k_auto=0.10,
            phase_lock=0.95,
            memory_depth=5,
            required_depth=3,
            i_self=1.0,
            i_world=0.30,
            h_ref=1.0,
            variance_u=0.10,
            variance_limit=0.50,
        ),
        MembraneNode(
            node_id=2,
            sigma=0.60,
            boundary=0.60,
            capacity=1.0,
            k_auto=0.10,
            phase_lock=0.70,
            memory_depth=2,
            required_depth=3,
            i_self=0.70,
            i_world=0.50,
            h_ref=1.0,
            variance_u=0.20,
            variance_limit=0.50,
        ),
        MembraneNode(
            node_id=3,
            sigma=0.50,
            boundary=0.70,
            capacity=1.0,
            k_auto=0.10,
            phase_lock=0.90,
            memory_depth=5,
            required_depth=3,
            i_self=1.0,
            i_world=0.40,
            h_ref=1.0,
            variance_u=0.90,
            variance_limit=0.50,
        ),
        MembraneNode(
            node_id=4,
            sigma=1.50,
            boundary=0.20,
            capacity=1.0,
            k_auto=0.10,
            phase_lock=0.40,
            memory_depth=5,
            required_depth=3,
            i_self=0.20,
            i_world=1.0,
            h_ref=1.0,
            variance_u=1.20,
            variance_limit=0.50,
            topology_breach=True,
        ),
    ]

    decisions = evaluate_membrane(nodes)

    for d in decisions:
        print(d)

    print(membrane_summary(decisions))
