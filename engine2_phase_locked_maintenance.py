# engine2_phase_locked_maintenance.py
# Engine 2 — 243-node phase-locked maintenance specialization
# Thesis: The nervous system is the information-supervisor highway,
# phase-locked to I*, while each subsystem maintains its own jurisdiction.

from dataclasses import dataclass
from enum import Enum
from math import exp
from typing import Dict, List


class NodeStatus(str, Enum):
    EXECUTE = "EXECUTE"
    RESTORE = "RESTORE"
    HALT = "HALT"


class Subsystem(str, Enum):
    NERVOUS = "NERVOUS_INFORMATION_SUPERVISOR"
    IMMUNE = "IMMUNE_ADMISSIBILITY"
    CIRCULATION = "CIRCULATION_DISTRIBUTION"
    METABOLIC = "METABOLIC_CAPACITY"
    ENDOCRINE = "ENDOCRINE_PHASE_MODULATION"
    EXECUTIVE = "EXECUTIVE_GATE"


@dataclass
class NodeState:
    node_id: int
    subsystem: Subsystem

    # Current state
    sigma: float          # stress / load
    boundary: float       # B(t), integrity boundary [0,1]
    capacity: float       # V^c, available capacity
    k_auto: float         # correction strength
    phase_lock: float     # lock to I* [0,1]
    q_field: float        # coherence measurement [0,1]
    latch: bool = False   # persistent breach memory


@dataclass
class NodeDecision:
    node_id: int
    subsystem: Subsystem
    phi: float
    delta: float
    q_field: float
    status: NodeStatus
    action: str


I_STAR = "INVARIANT_IDENTITY_COORDINATE"


def clamp(value: float, low: float = 0.0, high: float = 1.0) -> float:
    return max(low, min(high, value))


def compute_delta(node: NodeState) -> float:
    """
    Δ = distance from invariant identity coordinate.
    Higher phase lock and Q reduce deviation.
    """
    return clamp(1.0 - ((node.phase_lock + node.q_field) / 2.0))


def compute_phi(node: NodeState) -> float:
    """
    Φ(x; I*) = Σ(1 - B(t)) / V^c - K_auto

    If Φ <= 0, node is admissible.
    If Φ > 0, node requires restoration or halt.
    """
    if node.capacity <= 0:
        return float("inf")

    return (node.sigma * (1.0 - node.boundary) / node.capacity) - node.k_auto


def redemption_operator(node: NodeState) -> float:
    """
    R(x) = -α(1 - Q)∇Δ

    Simplified runtime version:
    lower Q and higher Δ trigger stronger restoration pressure.
    """
    alpha = node.k_auto
    delta = compute_delta(node)
    return -alpha * (1.0 - node.q_field) * delta


def subsystem_action(node: NodeState, status: NodeStatus) -> str:
    """
    Jurisdictional specialization:
    each subsystem performs only its own lawful function.
    """

    if status == NodeStatus.HALT:
        return "CONTAIN_BREACH_AND_PREVENT_EXECUTION"

    if node.subsystem == Subsystem.NERVOUS:
        return "ROUTE_INFORMATION_RELATIVE_TO_I_STAR"

    if node.subsystem == Subsystem.IMMUNE:
        return "DETECT_BREACH_AND_RESTORE_ADMISSIBILITY"

    if node.subsystem == Subsystem.CIRCULATION:
        return "DISTRIBUTE_RESOURCES_WITHOUT_JURISDICTION_DRIFT"

    if node.subsystem == Subsystem.METABOLIC:
        return "REGULATE_CAPACITY_AND_REDUCE_VELOCITY_DEBT"

    if node.subsystem == Subsystem.ENDOCRINE:
        return "MODULATE_PRIORITY_AND_PHASE_TIMING"

    if node.subsystem == Subsystem.EXECUTIVE:
        return "AUTHORIZE_EXECUTE_RESTORE_OR_HALT"

    return "NO_ACTION"


def evaluate_node(node: NodeState) -> NodeDecision:
    """
    Full node evaluation:
    Differentiation → Identity → Identification → Projection → Redemption → Gate
    """

    phi = compute_phi(node)
    delta = compute_delta(node)
    redemption = redemption_operator(node)

    if node.latch:
        status = NodeStatus.HALT
    elif phi <= 0 and delta <= 0.25 and node.q_field >= 0.75:
        status = NodeStatus.EXECUTE
    elif phi <= 0.35 and redemption < 0:
        status = NodeStatus.RESTORE
    else:
        status = NodeStatus.HALT

    action = subsystem_action(node, status)

    return NodeDecision(
        node_id=node.node_id,
        subsystem=node.subsystem,
        phi=round(phi, 4),
        delta=round(delta, 4),
        q_field=round(node.q_field, 4),
        status=status,
        action=action,
    )


def generate_243_lattice() -> List[NodeState]:
    """
    Builds 243 differentiated nodes.
    Each node has specialization.
    No node absorbs another subsystem's role.
    """

    subsystems = list(Subsystem)
    lattice = []

    for i in range(243):
        subsystem = subsystems[i % len(subsystems)]

        node = NodeState(
            node_id=i + 1,
            subsystem=subsystem,
            sigma=0.20 + ((i % 9) * 0.05),
            boundary=0.90 - ((i % 5) * 0.03),
            capacity=1.00,
            k_auto=0.25,
            phase_lock=0.88 - ((i % 7) * 0.02),
            q_field=0.86 - ((i % 6) * 0.025),
            latch=False,
        )

        lattice.append(node)

    return lattice


def evaluate_lattice(lattice: List[NodeState]) -> Dict[str, object]:
    decisions = [evaluate_node(node) for node in lattice]

    counts = {
        NodeStatus.EXECUTE.value: 0,
        NodeStatus.RESTORE.value: 0,
        NodeStatus.HALT.value: 0,
    }

    subsystem_counts: Dict[str, Dict[str, int]] = {}

    for decision in decisions:
        counts[decision.status.value] += 1

        key = decision.subsystem.value
        subsystem_counts.setdefault(
            key,
            {
                NodeStatus.EXECUTE.value: 0,
                NodeStatus.RESTORE.value: 0,
                NodeStatus.HALT.value: 0,
            },
        )

        subsystem_counts[key][decision.status.value] += 1

    global_q = sum(d.q_field for d in decisions) / len(decisions)
    global_delta = sum(d.delta for d in decisions) / len(decisions)

    if counts[NodeStatus.HALT.value] > 0:
        global_status = NodeStatus.HALT
    elif counts[NodeStatus.RESTORE.value] > 0:
        global_status = NodeStatus.RESTORE
    else:
        global_status = NodeStatus.EXECUTE

    return {
        "identity_coordinate": I_STAR,
        "global_status": global_status.value,
        "global_q": round(global_q, 4),
        "global_delta": round(global_delta, 4),
        "counts": counts,
        "subsystem_counts": subsystem_counts,
        "sample_decisions": decisions[:12],
    }


if __name__ == "__main__":
    lattice = generate_243_lattice()
    report = evaluate_lattice(lattice)

    print("ENGINE 2 — PHASE-LOCKED MAINTENANCE SPECIALIZATION")
    print("Identity Coordinate:", report["identity_coordinate"])
    print("Global Status:", report["global_status"])
    print("Global Q:", report["global_q"])
    print("Global Delta:", report["global_delta"])
    print("Counts:", report["counts"])
    print()

    print("Subsystem Counts:")
    for subsystem, counts in report["subsystem_counts"].items():
        print(subsystem, counts)

    print()
    print("Sample Node Decisions:")
    for decision in report["sample_decisions"]:
        print(decision)
