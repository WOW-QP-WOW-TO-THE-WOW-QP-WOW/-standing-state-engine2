# phase_lock_synchronizer_243.py
# Standing State 243-node lattice
# Phase-Lock Synchronizer
#
# Purpose:
# Remove transport-hierarchy dependence by synchronizing nodes
# directly to the identity coordinate I*.
#
# Transition:
# 243-N Biology Mirror -> 243-N Phase-Lock
#
# Core law:
# Do not move coherence through the system.
# Lock each node directly to the invariant reference.

from dataclasses import dataclass
from enum import Enum
from typing import List


class SyncAction(Enum):
    SYNCHRONIZE = "SYNCHRONIZE"
    RESTORE_LOCK = "RESTORE_LOCK"
    HALT_DRIFT = "HALT_DRIFT"
    WITNESS_MISALIGNMENT = "WITNESS_MISALIGNMENT"


@dataclass
class PhaseNode:
    node_id: int
    system_name: str

    identity_lock: float          # 0.0 - 1.0 direct lock to I*
    local_drift: float            # deviation from identity coordinate
    transport_dependency: float   # old biology-style routing dependence
    coherence: float              # local coherence strength
    contradiction: float          # unresolved conflict

    active: bool = True


@dataclass
class SyncDecision:
    node_id: int
    system_name: str
    action: str
    reason: str
    transport_removed: bool
    synchronized: bool


def synchronize_node(node: PhaseNode) -> SyncDecision:
    """
    Phase-lock synchronization rule.

    The node does not wait for transport hierarchy.
    It verifies direct admissibility to I*.
    """

    if not node.active:
        return SyncDecision(
            node.node_id,
            node.system_name,
            SyncAction.HALT_DRIFT.value,
            "Node inactive. Halt drift before synchronization.",
            transport_removed=False,
            synchronized=False,
        )

    if node.contradiction > 0:
        return SyncDecision(
            node.node_id,
            node.system_name,
            SyncAction.WITNESS_MISALIGNMENT.value,
            "Contradiction detected. Witness and resolve before lock.",
            transport_removed=False,
            synchronized=False,
        )

    if node.identity_lock < 0.90:
        return SyncDecision(
            node.node_id,
            node.system_name,
            SyncAction.RESTORE_LOCK.value,
            "Identity lock below phase threshold. Restore direct lock to I*.",
            transport_removed=False,
            synchronized=False,
        )

    if node.local_drift > 0.25:
        return SyncDecision(
            node.node_id,
            node.system_name,
            SyncAction.RESTORE_LOCK.value,
            "Local drift exceeds admissible basin. Restore before execution.",
            transport_removed=False,
            synchronized=False,
        )

    if node.coherence < 0.85:
        return SyncDecision(
            node.node_id,
            node.system_name,
            SyncAction.RESTORE_LOCK.value,
            "Coherence below synchronizing threshold.",
            transport_removed=False,
            synchronized=False,
        )

    return SyncDecision(
        node.node_id,
        node.system_name,
        SyncAction.SYNCHRONIZE.value,
        "Node phase-locked directly to I*. Transport hierarchy compressed.",
        transport_removed=node.transport_dependency > 0,
        synchronized=True,
    )


def synchronize_lattice(nodes: List[PhaseNode]) -> List[SyncDecision]:
    """
    Synchronize all nodes by direct identity reference.
    No sequential biological transport path is required.
    """

    return [synchronize_node(node) for node in nodes]


def print_sync_decisions(decisions: List[SyncDecision]) -> None:
    print("\n=== PHASE-LOCK SYNCHRONIZER ===")

    for d in decisions:
        print(f"\nnode              : {d.node_id}")
        print(f"system            : {d.system_name}")
        print(f"action            : {d.action}")
        print(f"reason            : {d.reason}")
        print(f"transport removed : {d.transport_removed}")
        print(f"synchronized      : {d.synchronized}")


if __name__ == "__main__":
    test_nodes = [
        PhaseNode(
            node_id=1,
            system_name="NERVOUS",
            identity_lock=0.96,
            local_drift=0.10,
            transport_dependency=0.80,
            coherence=0.92,
            contradiction=0.0,
        ),
        PhaseNode(
            node_id=2,
            system_name="CIRCULATORY",
            identity_lock=0.95,
            local_drift=0.08,
            transport_dependency=0.90,
            coherence=0.91,
            contradiction=0.0,
        ),
        PhaseNode(
            node_id=3,
            system_name="ENDOCRINE",
            identity_lock=0.88,
            local_drift=0.12,
            transport_dependency=0.95,
            coherence=0.89,
            contradiction=0.0,
        ),
        PhaseNode(
            node_id=4,
            system_name="IMMUNE",
            identity_lock=0.94,
            local_drift=0.18,
            transport_dependency=0.60,
            coherence=0.90,
            contradiction=1.0,
        ),
    ]

    results = synchronize_lattice(test_nodes)
    print_sync_decisions(results)
