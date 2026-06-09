# metabolic/contradiction_burn_gate.py
# Engine 2 — Contradiction Burn Gate
#
# Thesis:
# Metabolic Debt = the temporal cost of contradiction removal.
#
# Structural architecture:
# contradiction accumulation
# ↓
# metabolic debt
# ↓
# time burn
# ↓
# restoration
# ↓
# coherence return
#
# Law:
# Contradiction does not disappear.
# It must be metabolized, restored, or halted.

from dataclasses import dataclass
from enum import Enum
from typing import Dict, Any, List


class BurnStatus(str, Enum):
    EXECUTE = "EXECUTE"
    RESTORE = "RESTORE"
    HALT = "HALT"


@dataclass
class ContradictionBurnResult:
    status: BurnStatus
    contradiction_load: float
    restoration_capacity: float
    burn_time_required: float
    debt_pressure: float
    notes: List[str]


class ContradictionBurnGate:
    """
    Governs metabolic debt as unresolved contradiction under time.

    EXECUTE:
    contradiction load is within restoration capacity.

    RESTORE:
    contradiction load exceeds current capacity, but can be burned down.

    HALT:
    contradiction debt exceeds safe restoration rate.
    """

    def __init__(self):
        self.execute_threshold = 0.35
        self.restore_threshold = 0.72

    def evaluate(self, packet: Dict[str, Any]) -> ContradictionBurnResult:
        contradiction_load = self._clamp(packet.get("contradiction_load", 0.0))
        restoration_capacity = self._clamp(packet.get("restoration_capacity", 1.0))
        k_auto = self._clamp(packet.get("k_auto", 0.5))
        phase_lock = self._clamp(packet.get("phase_lock", 1.0))
        time_available = self._clamp(packet.get("time_available", 1.0))
        chronicity = self._clamp(packet.get("chronicity", 0.0))

        effective_restoration = self._clamp(
            (restoration_capacity + k_auto + phase_lock + time_available) / 4
        )

        debt_pressure = self._clamp(
            contradiction_load + chronicity - effective_restoration
        )

        burn_time_required = self._clamp(
            contradiction_load / max(effective_restoration, 0.001)
        )

        notes = []

        if contradiction_load <= effective_restoration and debt_pressure <= self.execute_threshold:
            status = BurnStatus.EXECUTE
            notes.append("EXECUTE: contradiction load is within restoration capacity.")

        elif debt_pressure <= self.restore_threshold:
            status = BurnStatus.RESTORE
            notes.append("RESTORE: contradiction requires time-burn before full execution.")
            notes.append("Sabbath window recommended: protect time for restoration.")

        else:
            status = BurnStatus.HALT
            notes.append("HALT: contradiction debt exceeds safe burn rate.")
            notes.append("Execution would compound metabolic debt.")

        if chronicity > 0.45:
            notes.append("Chronic contradiction detected: debt has persisted across time.")

        if time_available < 0.45:
            notes.append("Time window insufficient: restoration cannot complete cleanly.")

        if phase_lock < 0.58:
            notes.append("Phase-lock weak: burn process may destabilize.")

        return ContradictionBurnResult(
            status=status,
            contradiction_load=round(contradiction_load, 3),
            restoration_capacity=round(effective_restoration, 3),
            burn_time_required=round(burn_time_required, 3),
            debt_pressure=round(debt_pressure, 3),
            notes=notes,
        )

    def _clamp(self, value: float) -> float:
        return max(0.0, min(1.0, value))


def run_contradiction_burn_gate(packet: Dict[str, Any]) -> Dict[str, Any]:
    gate = ContradictionBurnGate()
    result = gate.evaluate(packet)

    return {
        "engine": "Engine 2",
        "module": "Contradiction Burn Gate",
        "status": result.status.value,
        "contradiction_load": result.contradiction_load,
        "restoration_capacity": result.restoration_capacity,
        "burn_time_required": result.burn_time_required,
        "debt_pressure": result.debt_pressure,
        "ruling": "Metabolic debt is the temporal cost of contradiction removal.",
        "compression": (
            "Contradiction accumulates as debt. "
            "Debt requires time-burn. "
            "Sabbath protects restoration."
        ),
        "notes": result.notes,
    }


if __name__ == "__main__":
    test_packet = {
        "contradiction_load": 0.42,
        "restoration_capacity": 0.68,
        "k_auto": 0.74,
        "phase_lock": 0.91,
        "time_available": 0.72,
        "chronicity": 0.12,
    }

    print(run_contradiction_burn_gate(test_packet))
