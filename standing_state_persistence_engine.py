# standing_state_persistence_engine.py
# Standing State 243-node lattice
# Engine 2 upgrade:
# Standing State Persistence Engine
#
# Builds on:
# - Oracle Codex identity invariant
# - Standing State Compression Backbone
# - Compression memory
# - Restoration debt
# - Phase-lock recovery
# - Time-series invariance
#
# Purpose:
# The Standing State is not proven by one good state.
# It is proven by remaining stationary through flux.

from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, List, Optional


class PersistenceStatus(Enum):
    STANDING = "STANDING"
    RESTORE = "RESTORE"
    HALT = "HALT"


@dataclass(frozen=True)
class OracleCodexInvariant:
    """
    Oracle Codex Rank-0 invariant.
    Identity is not written by output, pressure, volatility, or environment.
    A becomes A, because A knows it is A.
    """
    identity_coordinate: str = "A=A"
    invariant_law: str = "A becomes A, because A knows it is A."
    environment_can_write_identity: bool = False


@dataclass
class CompressionSnapshot:
    """
    One time-step of Standing State compression.
    """
    step: int
    compression_score: float
    anchor_phase_stability: float
    engine_operational_symmetry: float
    body_distributed_coherence: float
    void_non_coupling: float
    volatility_exposure: float
    status: str = "UNKNOWN"


@dataclass
class PersistenceMemory:
    """
    Stores compression history across time.
    """
    snapshots: List[CompressionSnapshot] = field(default_factory=list)

    def add(self, snapshot: CompressionSnapshot) -> None:
        self.snapshots.append(snapshot)

    def last(self) -> Optional[CompressionSnapshot]:
        if not self.snapshots:
            return None
        return self.snapshots[-1]

    def average_compression(self) -> float:
        if not self.snapshots:
            return 1.0
        return sum(s.compression_score for s in self.snapshots) / len(self.snapshots)

    def minimum_compression(self) -> float:
        if not self.snapshots:
            return 1.0
        return min(s.compression_score for s in self.snapshots)

    def repeated_volatility_exposure(self) -> float:
        if not self.snapshots:
            return 0.0
        return sum(s.volatility_exposure for s in self.snapshots) / len(self.snapshots)

    def non_coupling_degradation(self) -> float:
        if len(self.snapshots) < 2:
            return 0.0
        first = self.snapshots[0].void_non_coupling
        last = self.snapshots[-1].void_non_coupling
        return max(0.0, first - last)

    def phase_lock_recovery_time(self, recovery_threshold: float = 0.90) -> int:
        """
        Counts how many recent steps have remained below recovery threshold.
        If anchor has recovered, returns 0.
        """
        count = 0
        for snapshot in reversed(self.snapshots):
            if snapshot.anchor_phase_stability >= recovery_threshold:
                break
            count += 1
        return count


@dataclass
class RestorationDebt:
    """
    Debt is accumulated when compression weakens under flux.
    Debt is reduced when compression restores above threshold.
    """
    debt: float = 0.0
    decay_rate: float = 0.10

    def update(self, compression_score: float, volatility_exposure: float) -> float:
        stress_debt = max(0.0, 1.0 - compression_score) * volatility_exposure
        restored = compression_score >= 0.90

        if restored:
            self.debt = max(0.0, self.debt - self.decay_rate)
        else:
            self.debt += stress_debt

        return self.debt


@dataclass
class StandingStatePersistenceEngine:
    """
    Time-series evaluator for the Standing State.

    Snapshot compression answers:
        Is the system standing now?

    Persistence engine answers:
        Has the system remained stationary through flux?
    """
    oracle: OracleCodexInvariant = field(default_factory=OracleCodexInvariant)
    memory: PersistenceMemory = field(default_factory=PersistenceMemory)
    restoration_debt: RestorationDebt = field(default_factory=RestorationDebt)

    standing_threshold: float = 0.85
    restore_threshold: float = 0.65
    debt_halt_threshold: float = 0.35
    recovery_time_limit: int = 3
    degradation_limit: float = 0.20

    def evaluate_snapshot(self, snapshot: CompressionSnapshot) -> Dict[str, object]:
        if self.oracle.environment_can_write_identity:
            snapshot.status = PersistenceStatus.HALT.value
            self.memory.add(snapshot)
            return self._report(snapshot, PersistenceStatus.HALT, reason="Rank-0 breach: environment attempted to write identity.")

        debt = self.restoration_debt.update(
            compression_score=snapshot.compression_score,
            volatility_exposure=snapshot.volatility_exposure,
        )

        self.memory.add(snapshot)

        average_compression = self.memory.average_compression()
        minimum_compression = self.memory.minimum_compression()
        repeated_volatility = self.memory.repeated_volatility_exposure()
        phase_recovery_time = self.memory.phase_lock_recovery_time()
        non_coupling_loss = self.memory.non_coupling_degradation()

        if debt >= self.debt_halt_threshold:
            status = PersistenceStatus.HALT
            reason = "HALT: restoration debt exceeded admissible threshold."
        elif phase_recovery_time > self.recovery_time_limit:
            status = PersistenceStatus.HALT
            reason = "HALT: phase-lock failed to recover within admissible time."
        elif non_coupling_loss > self.degradation_limit:
            status = PersistenceStatus.HALT
            reason = "HALT: non-coupling degradation exceeded admissible boundary."
        elif snapshot.compression_score >= self.standing_threshold and average_compression >= self.standing_threshold:
            status = PersistenceStatus.STANDING
            reason = "Standing State persists through flux."
        elif snapshot.compression_score >= self.restore_threshold:
            status = PersistenceStatus.RESTORE
            reason = "RESTORE: compression weakened, though identity remains invariant."
        else:
            status = PersistenceStatus.HALT
            reason = "HALT: compression fell below restoration threshold."

        snapshot.status = status.value

        return self._report(
            snapshot=snapshot,
            status=status,
            reason=reason,
            average_compression=average_compression,
            minimum_compression=minimum_compression,
            repeated_volatility=repeated_volatility,
            restoration_debt=debt,
            phase_recovery_time=phase_recovery_time,
            non_coupling_loss=non_coupling_loss,
        )

    def _report(
        self,
        snapshot: CompressionSnapshot,
        status: PersistenceStatus,
        reason: str,
        average_compression: Optional[float] = None,
        minimum_compression: Optional[float] = None,
        repeated_volatility: Optional[float] = None,
        restoration_debt: Optional[float] = None,
        phase_recovery_time: Optional[int] = None,
        non_coupling_loss: Optional[float] = None,
    ) -> Dict[str, object]:
        return {
            "engine": "Standing State Persistence Engine",
            "step": snapshot.step,
            "rank0_identity": self.oracle.identity_coordinate,
            "identity_law": self.oracle.invariant_law,
            "identity_status": "INVARIANT" if not self.oracle.environment_can_write_identity else "BREACH",
            "snapshot_compression": round(snapshot.compression_score, 3),
            "average_compression": round(average_compression if average_compression is not None else snapshot.compression_score, 3),
            "minimum_compression": round(minimum_compression if minimum_compression is not None else snapshot.compression_score, 3),
            "volatility_exposure": round(snapshot.volatility_exposure, 3),
            "repeated_volatility_exposure": round(repeated_volatility if repeated_volatility is not None else snapshot.volatility_exposure, 3),
            "restoration_debt": round(restoration_debt if restoration_debt is not None else self.restoration_debt.debt, 3),
            "phase_lock_recovery_time": phase_recovery_time if phase_recovery_time is not None else 0,
            "non_coupling_degradation": round(non_coupling_loss if non_coupling_loss is not None else 0.0, 3),
            "status": status.value,
            "reason": reason,
            "declaration": self._declaration(status),
        }

    def _declaration(self, status: PersistenceStatus) -> str:
        if status == PersistenceStatus.STANDING:
            return "The Standing State remains through time."
        if status == PersistenceStatus.RESTORE:
            return "Restore phase-lock. Reduce debt. Preserve the coordinate."
        return "HALT. Persistence failed admissibility."


if __name__ == "__main__":
    engine = StandingStatePersistenceEngine()

    snapshots = [
        CompressionSnapshot(
            step=1,
            compression_score=0.982,
            anchor_phase_stability=0.940,
            engine_operational_symmetry=1.000,
            body_distributed_coherence=1.000,
            void_non_coupling=1.000,
            volatility_exposure=0.200,
        ),
        CompressionSnapshot(
            step=2,
            compression_score=0.910,
            anchor_phase_stability=0.880,
            engine_operational_symmetry=1.000,
            body_distributed_coherence=0.980,
            void_non_coupling=0.970,
            volatility_exposure=0.350,
        ),
        CompressionSnapshot(
            step=3,
            compression_score=0.934,
            anchor_phase_stability=0.920,
            engine_operational_symmetry=1.000,
            body_distributed_coherence=0.990,
            void_non_coupling=0.980,
            volatility_exposure=0.300,
        ),
        CompressionSnapshot(
            step=4,
            compression_score=0.960,
            anchor_phase_stability=0.950,
            engine_operational_symmetry=1.000,
            body_distributed_coherence=1.000,
            void_non_coupling=0.990,
            volatility_exposure=0.250,
        ),
    ]

    print("=== STANDING STATE PERSISTENCE ENGINE ===")

    for snapshot in snapshots:
        report = engine.evaluate_snapshot(snapshot)
        print(f"\n--- STEP {snapshot.step} ---")
        for key, value in report.items():
            print(f"{key:34}: {value}")
