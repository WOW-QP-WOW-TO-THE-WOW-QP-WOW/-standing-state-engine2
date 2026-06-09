# k_auto_governance.py
# StandingState 243-node lattice
# K_auto restoration + admissibility halt gate

from dataclasses import dataclass
from enum import Enum
from typing import List


class NodeStatus(Enum):
    EXECUTE = "EXECUTE"
    RESTORE = "RESTORE"
    HALT = "HALT"


@dataclass
class NodeState:
    node_id: int
    sigma: float          # Σ = integrated stress/load
    boundary: float       # B(t) = boundary integrity, 0–1
    capacity: float       # V^c = system capacity
    k_auto: float         # K_auto = restoration baseline
    phase_lock: float     # 0–1 coherence lock strength
    latch: bool = False   # persistent breach memory


@dataclass
class NodeDecision:
    node_id: int
    phi: float
    status: NodeStatus
    reason: str


def compute_phi(node: NodeState) -> float:
    """
    Φ(x) = Σ(1 - B(t)) / V^c - K_auto
    Φ <= 0: admissible
    Φ > 0: restore or halt
    """
    if node.capacity <= 0:
        return float("inf")

    return (node.sigma * (1 - node.boundary)) / node.capacity - node.k_auto


def evaluate_node(
    node: NodeState,
    phase_threshold: float = 0.80,
    restore_margin: float = 0.25,
) -> NodeDecision:

    phi = compute_phi(node)

    # Prior breach remains active until explicitly cleared by repair protocol
    if node.latch:
        return NodeDecision(
            node.node_id,
            phi,
            NodeStatus.HALT,
            "Safety latch active: prior breach persists."
        )

    # Clean execution condition
    if phi <= 0 and node.phase_lock >= phase_threshold:
        return NodeDecision(
            node.node_id,
            phi,
            NodeStatus.EXECUTE,
            "Φ <= 0 and phase-lock stable."
        )

    # Restoration zone: incoherent, not yet catastrophic
    if phi <= restore_margin:
        return NodeDecision(
            node.node_id,
            phi,
            NodeStatus.RESTORE,
            "Φ drift detected: route through K_auto restoration."
        )

    # Hard halt
    return NodeDecision(
        node.node_id,
        phi,
        NodeStatus.HALT,
        "Φ breach exceeds restoration margin."
    )


def evaluate_lattice(nodes: List[NodeState]) -> List[NodeDecision]:
    return [evaluate_node(node) for node in nodes]


def lattice_summary(decisions: List[NodeDecision]) -> dict:
    return {
        "execute": sum(d.status == NodeStatus.EXECUTE for d in decisions),
        "restore": sum(d.status == NodeStatus.RESTORE for d in decisions),
        "halt": sum(d.status == NodeStatus.HALT for d in decisions),
        "total": len(decisions),
    }


# -----------------------------
# SIMPLE TEST
# -----------------------------
if __name__ == "__main__":
    nodes = [
        NodeState(1, sigma=0.30, boundary=0.90, capacity=1.0, k_auto=0.10, phase_lock=0.95),
        NodeState(2, sigma=0.80, boundary=0.60, capacity=1.0, k_auto=0.10, phase_lock=0.70),
        NodeState(3, sigma=1.50, boundary=0.20, capacity=1.0, k_auto=0.10, phase_lock=0.40),
    ]

    decisions = evaluate_lattice(nodes)

    for d in decisions:
        print(d)

    print(lattice_summary(decisions))
