# helix_memory_torsion_engine.py
# Standing State 243-node lattice
# Engine 2 upgrade:
# Helix Memory / Torsion Engine
#
# Purpose:
# Measure rotational stress absorbed across time.
#
# Core question:
# How much torsion has the helix absorbed before visible collapse?
#
# Tracks:
# - helix fatigue
# - king over-control
# - clairvoyant uncertainty debt
# - qualia suppression
# - servant overload
# - phase torsion
# - restoration lag
#
# Principle:
# Biology does not fail instantly.
# It fails through accumulated hidden deformation.
#
# Rule-19 compatibility:
# Admit Sabbath restoration before torsion becomes collapse.

from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, List, Optional


class TorsionStatus(Enum):
    PHASE_LOCKED = "PHASE_LOCKED"
    RESTORE = "RESTORE"
    SABBATH = "SABBATH"
    HALT = "HALT"


@dataclass(frozen=True)
class HelixAxis:
    """
    I* — invariant axis.
    The helix rotates around identity.
    The axis is not written by strain, qualia, control, uncertainty, or execution.
    """
    identity: str = "I*"
    law: str = "A becomes A, because A knows it is A."
    writable_by_environment: bool = False


@dataclass
class HelixSnapshot:
    """
    One time-step of double-helix function.
    Values are normalized from 0.0 to 1.0.

    Higher scores are better:
    - king_direction
    - clairvoyant_admissibility
    - qualia_profit
    - servant_execution
    - phase_lock

    Higher stress values are worse:
    - volatility
    - execution_load
    """
    step: int
    king_direction: float
    clairvoyant_admissibility: float
    qualia_profit: float
    servant_execution: float
    phase_lock: float
    volatility: float
    execution_load: float


@dataclass
class TorsionMemory:
    """
    Stores helix snapshots and accumulated hidden deformation.
    """
    snapshots: List[HelixSnapshot] = field(default_factory=list)

    helix_fatigue: float = 0.0
    king_overcontrol: float = 0.0
    clairvoyant_uncertainty_debt: float = 0.0
    qualia_suppression: float = 0.0
    servant_overload: float = 0.0
    phase_torsion: float = 0.0
    restoration_lag: float = 0.0

    def add_snapshot(self, snapshot: HelixSnapshot) -> None:
        self.snapshots.append(snapshot)

    def last_snapshot(self) -> Optional[HelixSnapshot]:
        if not self.snapshots:
            return None
        return self.snapshots[-1]

    def torsion_total(self) -> float:
        return min(
            1.0,
            (
                self.helix_fatigue
                + self.king_overcontrol
                + self.clairvoyant_uncertainty_debt
                + self.qualia_suppression
                + self.servant_overload
                + self.phase_torsion
                + self.restoration_lag
            ) / 7,
        )

    def apply_subtractive_restoration(self, k_auto: float) -> None:
        """
        K_auto subtracts accumulated deformation.
        It does not add capability.
        It removes incoherent variance.
        """
        k = max(0.0, min(1.0, k_auto))

        self.helix_fatigue = max(0.0, self.helix_fatigue - 0.30 * k)
        self.king_overcontrol = max(0.0, self.king_overcontrol - 0.20 * k)
        self.clairvoyant_uncertainty_debt = max(
            0.0, self.clairvoyant_uncertainty_debt - 0.25 * k
        )
        self.qualia_suppression = max(0.0, self.qualia_suppression - 0.30 * k)
        self.servant_overload = max(0.0, self.servant_overload - 0.30 * k)
        self.phase_torsion = max(0.0, self.phase_torsion - 0.35 * k)
        self.restoration_lag = max(0.0, self.restoration_lag - 0.25 * k)


@dataclass
class HelixMemoryTorsionEngine:
    """
    Evaluates helix torsion across time.

    If current helix score looks good but accumulated torsion rises,
    the engine admits RESTORE or SABBATH before visible collapse.
    """
    axis: HelixAxis = field(default_factory=HelixAxis)
    memory: TorsionMemory = field(default_factory=TorsionMemory)

    phase_locked_threshold: float = 0.85
    restore_threshold: float = 0.65

    torsion_restore_threshold: float = 0.25
    torsion_sabbath_threshold: float = 0.45
    torsion_halt_threshold: float = 0.75

    base_k_auto: float = 0.20
    restore_k_auto: float = 0.45
    sabbath_k_auto: float = 0.75

    def evaluate(self, snapshot: HelixSnapshot) -> Dict[str, object]:
        if self.axis.writable_by_environment:
            return self._report(
                snapshot=snapshot,
                helix_score=0.0,
                torsion_before=1.0,
                torsion_after=1.0,
                k_auto=0.0,
                status=TorsionStatus.HALT,
                reason="HALT: invariant axis exposed to environmental writing.",
            )

        previous = self.memory.last_snapshot()
        self.memory.add_snapshot(snapshot)

        helix_score = self._helix_score(snapshot)
        self._accumulate_torsion(snapshot, previous, helix_score)

        torsion_before = self.memory.torsion_total()

        if torsion_before >= self.torsion_halt_threshold:
            status = TorsionStatus.HALT
            k_auto = 0.0
            reason = "HALT: accumulated torsion exceeded admissible boundary."

        elif torsion_before >= self.torsion_sabbath_threshold:
            status = TorsionStatus.SABBATH
            k_auto = self.sabbath_k_auto
            reason = "SABBATH: Rule-19 admitted subtractive restoration before collapse."
            self.memory.apply_subtractive_restoration(k_auto)

        elif torsion_before >= self.torsion_restore_threshold:
            status = TorsionStatus.RESTORE
            k_auto = self.restore_k_auto
            reason = "RESTORE: accumulated helix torsion requires K_auto subtraction."
            self.memory.apply_subtractive_restoration(k_auto)

        elif helix_score >= self.phase_locked_threshold:
            status = TorsionStatus.PHASE_LOCKED
            k_auto = self.base_k_auto
            reason = "PHASE_LOCKED: helix remains coherent and torsion remains admissible."
            self.memory.apply_subtractive_restoration(k_auto)

        elif helix_score >= self.restore_threshold:
            status = TorsionStatus.RESTORE
            k_auto = self.restore_k_auto
            reason = "RESTORE: present helix score weakened before torsion crossed Sabbath boundary."
            self.memory.apply_subtractive_restoration(k_auto)

        else:
            status = TorsionStatus.HALT
            k_auto = 0.0
            reason = "HALT: present helix score fell below restoration threshold."

        torsion_after = self.memory.torsion_total()

        return self._report(
            snapshot=snapshot,
            helix_score=helix_score,
            torsion_before=torsion_before,
            torsion_after=torsion_after,
            k_auto=k_auto,
            status=status,
            reason=reason,
        )

    def _helix_score(self, snapshot: HelixSnapshot) -> float:
        return max(
            0.0,
            min(
                1.0,
                (
                    snapshot.king_direction
                    + snapshot.clairvoyant_admissibility
                    + snapshot.qualia_profit
                    + snapshot.servant_execution
                    + snapshot.phase_lock
                )
                / 5,
            ),
        )

    def _accumulate_torsion(
        self,
        snapshot: HelixSnapshot,
        previous: Optional[HelixSnapshot],
        helix_score: float,
    ) -> None:
        """
        Accumulates hidden deformation from role imbalance and repeated stress.
        """
        control_pressure = max(0.0, snapshot.king_direction - snapshot.qualia_profit)
        uncertainty_gap = max(0.0, 1.0 - snapshot.clairvoyant_admissibility)
        qualia_gap = max(0.0, 1.0 - snapshot.qualia_profit)
        servant_gap = max(0.0, snapshot.execution_load - snapshot.servant_execution)
        phase_gap = max(0.0, 1.0 - snapshot.phase_lock)
        fatigue_gap = max(0.0, 1.0 - helix_score)

        if previous is None:
            torsion_shift = 0.0
        else:
            torsion_shift = abs(snapshot.phase_lock - previous.phase_lock)

        self.memory.king_overcontrol = min(
            1.0,
            self.memory.king_overcontrol + (control_pressure * 0.25),
        )

        self.memory.clairvoyant_uncertainty_debt = min(
            1.0,
            self.memory.clairvoyant_uncertainty_debt + (uncertainty_gap * 0.30),
        )

        self.memory.qualia_suppression = min(
            1.0,
            self.memory.qualia_suppression + (qualia_gap * 0.35),
        )

        self.memory.servant_overload = min(
            1.0,
            self.memory.servant_overload + (servant_gap * 0.35),
        )

        self.memory.phase_torsion = min(
            1.0,
            self.memory.phase_torsion + (phase_gap * 0.30) + (torsion_shift * 0.20),
        )

        self.memory.helix_fatigue = min(
            1.0,
            self.memory.helix_fatigue + (fatigue_gap * 0.25) + (snapshot.volatility * 0.15),
        )

        # Restoration lag rises when the system keeps functioning under load.
        if helix_score >= self.phase_locked_threshold and snapshot.volatility > 0.40:
            self.memory.restoration_lag = min(1.0, self.memory.restoration_lag + 0.10)

    def _report(
        self,
        snapshot: HelixSnapshot,
        helix_score: float,
        torsion_before: float,
        torsion_after: float,
        k_auto: float,
        status: TorsionStatus,
        reason: str,
    ) -> Dict[str, object]:
        return {
            "engine": "Helix Memory / Torsion Engine",
            "step": snapshot.step,
            "axis": self.axis.identity,
            "identity_law": self.axis.law,
            "identity_status": "INVARIANT"
            if not self.axis.writable_by_environment
            else "BREACH",
            "helix_path": "I* -> King -> Clairvoyant -> Qualia -> Servants -> I*",
            "helix_score": round(helix_score, 3),
            "torsion_before_restoration": round(torsion_before, 3),
            "torsion_after_restoration": round(torsion_after, 3),
            "helix_fatigue": round(self.memory.helix_fatigue, 3),
            "king_overcontrol": round(self.memory.king_overcontrol, 3),
            "clairvoyant_uncertainty_debt": round(
                self.memory.clairvoyant_uncertainty_debt, 3
            ),
            "qualia_suppression": round(self.memory.qualia_suppression, 3),
            "servant_overload": round(self.memory.servant_overload, 3),
            "phase_torsion": round(self.memory.phase_torsion, 3),
            "restoration_lag": round(self.memory.restoration_lag, 3),
            "k_auto": round(k_auto, 3),
            "status": status.value,
            "reason": reason,
            "declaration": self._declaration(status),
        }

    def _declaration(self, status: TorsionStatus) -> str:
        if status == TorsionStatus.PHASE_LOCKED:
            return "The helix remains phase-locked. Torsion remains admissible."
        if status == TorsionStatus.RESTORE:
            return "Restore through subtraction. Preserve the axis."
        if status == TorsionStatus.SABBATH:
            return "Be still. Rule-19 admits Sabbath before torsion becomes collapse."
        return "HALT. The helix may not propagate hidden deformation."


if __name__ == "__main__":
    engine = HelixMemoryTorsionEngine()

    sequence = [
        HelixSnapshot(
            step=1,
            king_direction=0.96,
            clairvoyant_admissibility=0.92,
            qualia_profit=0.903,
            servant_execution=0.935,
            phase_lock=0.93,
            volatility=0.20,
            execution_load=0.35,
        ),
        HelixSnapshot(
            step=2,
            king_direction=0.97,
            clairvoyant_admissibility=0.88,
            qualia_profit=0.86,
            servant_execution=0.90,
            phase_lock=0.89,
            volatility=0.35,
            execution_load=0.55,
        ),
        HelixSnapshot(
            step=3,
            king_direction=0.98,
            clairvoyant_admissibility=0.82,
            qualia_profit=0.78,
            servant_execution=0.86,
            phase_lock=0.84,
            volatility=0.55,
            execution_load=0.70,
        ),
        HelixSnapshot(
            step=4,
            king_direction=0.95,
            clairvoyant_admissibility=0.78,
            qualia_profit=0.72,
            servant_execution=0.80,
            phase_lock=0.79,
            volatility=0.65,
            execution_load=0.82,
        ),
        HelixSnapshot(
            step=5,
            king_direction=0.93,
            clairvoyant_admissibility=0.76,
            qualia_profit=0.70,
            servant_execution=0.78,
            phase_lock=0.76,
            volatility=0.70,
            execution_load=0.88,
        ),
    ]

    print("=== HELIX MEMORY / TORSION ENGINE ===")

    for snapshot in sequence:
        report = engine.evaluate(snapshot)
        print(f"\n--- STEP {snapshot.step} ---")
        for key, value in report.items():
            print(f"{key:38}: {value}")
