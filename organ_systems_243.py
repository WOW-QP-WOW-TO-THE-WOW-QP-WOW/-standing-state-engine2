# lattice/organ_systems_243.py
# Standing State 243-node lattice
# Specialized phase-locked organ-system layer

from dataclasses import dataclass
from enum import Enum
from typing import Dict, List


class OrganSystem(Enum):
    NERVOUS = "NERVOUS"              # routing / priority / arbitration
    ENDOCRINE = "ENDOCRINE"          # global modulation
    IMMUNE = "IMMUNE"                # anomaly / incoherence defense
    CIRCULATORY = "CIRCULATORY"      # transport / routing flow
    LYMPHATIC = "LYMPHATIC"          # cleanup / quarantine
    MUSCULOSKELETAL = "MUSCULOSKELETAL"  # execution
    RESPIRATORY = "RESPIRATORY"      # input / output exchange
    DIGESTIVE = "DIGESTIVE"          # raw input -> structured meaning
    INTEGUMENTARY = "INTEGUMENTARY"  # membrane / boundary
    EXCRETORY = "EXCRETORY"          # waste release / subtraction
    REGENERATIVE = "REGENERATIVE"    # lawful novelty / repair growth


class OrganDecision(Enum):
    ROUTE = "ROUTE"
    MODULATE = "MODULATE"
    DEFEND = "DEFEND"
    TRANSPORT = "TRANSPORT"
    CLEANUP = "CLEANUP"
    EXECUTE = "EXECUTE"
    EXCHANGE = "EXCHANGE"
    DIGEST = "DIGEST"
    FILTER = "FILTER"
    RELEASE = "RELEASE"
    REGENERATE = "REGENERATE"
    RESTORE = "RESTORE"
    HARDEN = "HARDEN"
    HALT = "HALT"


@dataclass
class OrganNode:
    node_id: int
    organ: OrganSystem
    phase_lock: float
    coherence: float
    sigma: float
    boundary: float
    capacity: float
    k_auto: float
    trust: float = 1.0
    latch: bool = False


@dataclass
class OrganResult:
    node_id: int
    organ: OrganSystem
    phi: float
    phase_lock: float
    coherence: float
    decision: OrganDecision
    reason: str


PHASE_MIN = 0.70
COHERENCE_MIN = 0.60
HARDEN_PHI = 0.20
HALT_PHI = 0.75


def phi(node: OrganNode) -> float:
    """
    Φ = Σ(1 - B) / Vc - K_auto
    """
    if node.capacity <= 0:
        return 999.0
    return (node.sigma * (1.0 - node.boundary) / node.capacity) - node.k_auto


def base_decision(node: OrganNode) -> OrganDecision:
    p = phi(node)

    if node.latch:
        return OrganDecision.HALT

    if p >= HALT_PHI:
        return OrganDecision.HALT

    if p >= HARDEN_PHI:
        return OrganDecision.HARDEN

    if node.phase_lock < PHASE_MIN:
        return OrganDecision.RESTORE

    if node.coherence < COHERENCE_MIN:
        return OrganDecision.RESTORE

    return organ_default_decision(node.organ)


def organ_default_decision(organ: OrganSystem) -> OrganDecision:
    defaults = {
        OrganSystem.NERVOUS: OrganDecision.ROUTE,
        OrganSystem.ENDOCRINE: OrganDecision.MODULATE,
        OrganSystem.IMMUNE: OrganDecision.DEFEND,
        OrganSystem.CIRCULATORY: OrganDecision.TRANSPORT,
        OrganSystem.LYMPHATIC: OrganDecision.CLEANUP,
        OrganSystem.MUSCULOSKELETAL: OrganDecision.EXECUTE,
        OrganSystem.RESPIRATORY: OrganDecision.EXCHANGE,
        OrganSystem.DIGESTIVE: OrganDecision.DIGEST,
        OrganSystem.INTEGUMENTARY: OrganDecision.FILTER,
        OrganSystem.EXCRETORY: OrganDecision.RELEASE,
        OrganSystem.REGENERATIVE: OrganDecision.REGENERATE,
    }
    return defaults[organ]


def reason_for(node: OrganNode, decision: OrganDecision) -> str:
    p = phi(node)

    if decision == OrganDecision.HALT:
        return "HALT: breach exceeds restoration envelope or latch is active."

    if decision == OrganDecision.HARDEN:
        return "HARDEN: boundary stress rising; protect before collapse."

    if decision == OrganDecision.RESTORE:
        return "RESTORE: phase-lock or coherence below admissible operating range."

    return f"{decision.value}: {node.organ.value} node operating within phase-locked jurisdiction."


def evaluate_organ_node(node: OrganNode) -> OrganResult:
    decision = base_decision(node)

    return OrganResult(
        node_id=node.node_id,
        organ=node.organ,
        phi=round(phi(node), 4),
        phase_lock=round(node.phase_lock, 4),
        coherence=round(node.coherence, 4),
        decision=decision,
        reason=reason_for(node, decision),
    )


def build_243_organ_nodes() -> List[OrganNode]:
    """
    243 nodes distributed across 11 specialized organ systems.
    11 systems x 22 nodes = 242, plus 1 CENTER nervous identity-routing node.
    """
    organs = list(OrganSystem)
    nodes: List[OrganNode] = []

    # Node 0 = center coordination node
    nodes.append(
        OrganNode(
            node_id=0,
            organ=OrganSystem.NERVOUS,
            phase_lock=0.98,
            coherence=0.98,
            sigma=0.10,
            boundary=0.98,
            capacity=1.0,
            k_auto=0.12,
        )
    )

    node_id = 1
    for organ in organs:
        for _ in range(22):
            nodes.append(
                OrganNode(
                    node_id=node_id,
                    organ=organ,
                    phase_lock=0.95,
                    coherence=0.92,
                    sigma=0.20,
                    boundary=0.95,
                    capacity=1.0,
                    k_auto=0.10,
                )
            )
            node_id += 1

    return nodes[:243]


def evaluate_organ_lattice(nodes: List[OrganNode]) -> List[OrganResult]:
    return [evaluate_organ_node(node) for node in nodes]


def organ_summary(results: List[OrganResult]) -> Dict:
    summary: Dict[str, Dict] = {}

    for result in results:
        organ = result.organ.value
        decision = result.decision.value

        if organ not in summary:
            summary[organ] = {
                "nodes": 0,
                "route": 0,
                "modulate": 0,
                "defend": 0,
                "transport": 0,
                "cleanup": 0,
                "execute": 0,
                "exchange": 0,
                "digest": 0,
                "filter": 0,
                "release": 0,
                "regenerate": 0,
                "restore": 0,
                "harden": 0,
                "halt": 0,
            }

        summary[organ]["nodes"] += 1
        summary[organ][decision.lower()] += 1

    return summary


def print_organ_summary(summary: Dict) -> None:
    print("\n=== 243 ORGAN SYSTEM SUMMARY ===")
    for organ, data in summary.items():
        print(f"\n{organ}")
        print(f"  nodes      : {data['nodes']}")
        print(f"  route      : {data['route']}")
        print(f"  modulate   : {data['modulate']}")
        print(f"  defend     : {data['defend']}")
        print(f"  transport  : {data['transport']}")
        print(f"  cleanup    : {data['cleanup']}")
        print(f"  execute    : {data['execute']}")
        print(f"  exchange   : {data['exchange']}")
        print(f"  digest     : {data['digest']}")
        print(f"  filter     : {data['filter']}")
        print(f"  release    : {data['release']}")
        print(f"  regenerate : {data['regenerate']}")
        print(f"  restore    : {data['restore']}")
        print(f"  harden     : {data['harden']}")
        print(f"  halt       : {data['halt']}")


def test_organ_systems() -> None:
    nodes = build_243_organ_nodes()

    print("\n=== ORGAN BASELINE TEST ===")
    results = evaluate_organ_lattice(nodes)
    print_organ_summary(organ_summary(results))

    print("\n=== ORGAN RESTORE TEST ===")
    nodes[10].phase_lock = 0.45
    nodes[10].coherence = 0.50
    results = evaluate_organ_lattice(nodes)
    print_organ_summary(organ_summary(results))

    print("\n=== ORGAN HARDEN TEST ===")
    nodes[40].sigma = 1.20
    nodes[40].boundary = 0.40
    results = evaluate_organ_lattice(nodes)
    print_organ_summary(organ_summary(results))

    print("\n=== ORGAN HALT TEST ===")
    nodes[80].sigma = 2.00
    nodes[80].boundary = 0.10
    nodes[80].phase_lock = 0.20
    results = evaluate_organ_lattice(nodes)
    print_organ_summary(organ_summary(results))


if __name__ == "__main__":
    test_organ_systems()
