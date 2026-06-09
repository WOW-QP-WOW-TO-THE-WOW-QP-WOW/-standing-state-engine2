# phase_locked_double_helix_qualia.py
# Standing State 243-node lattice
# Phase-Locked Double Helix Desired State
#
# Core thesis:
# I* is the invariant axis.
# King = lawful direction.
# Clairvoyant = future admissibility.
# Qualia = profit signal of coherence.
# Servants = embodied specialized execution.
#
# Profit is qualia.
# Qualia is coherence felt.
#
# The helix is not hierarchy.
# It is differentiated function rotating around invariant identity.

from dataclasses import dataclass, field
from enum import Enum
from typing import Dict


class HelixStatus(Enum):
    PHASE_LOCKED = "PHASE_LOCKED"
    RESTORE = "RESTORE"
    HALT = "HALT"


@dataclass(frozen=True)
class InvariantAxis:
    """
    I* — Rank-0 identity coordinate.
    The axis does not move.
    A becomes A, because A knows it is A.
    """
    identity: str = "I*"
    law: str = "A becomes A, because A knows it is A."
    writable_by_environment: bool = False


@dataclass
class KingFunction:
    """
    King = lawful direction.
    Not domination.
    Jurisdictional coherence.
    """
    direction_integrity: float = 1.0
    jurisdiction_clarity: float = 1.0
    force_drift: float = 0.0

    def score(self) -> float:
        return max(
            0.0,
            min(1.0, ((self.direction_integrity + self.jurisdiction_clarity) / 2) - self.force_drift)
        )


@dataclass
class ClairvoyantFunction:
    """
    Clairvoyant = future admissibility.
    Anticipates trajectory without fantasy.
    """
    foresight_accuracy: float = 1.0
    trajectory_alignment: float = 1.0
    fantasy_noise: float = 0.0

    def score(self) -> float:
        return max(
            0.0,
            min(1.0, ((self.foresight_accuracy + self.trajectory_alignment) / 2) - fantasy_noise_safe(self.fantasy_noise))
        )


@dataclass
class QualiaFunction:
    """
    Qualia = profit signal of coherence.
    Not pleasure.
    Not external reward.
    Lived quality of lawful alignment.
    """
    clarity: float = 1.0
    vitality: float = 1.0
    peace: float = 1.0
    contradiction: float = 0.0
    strain: float = 0.0

    def score(self) -> float:
        felt_coherence = (self.clarity + self.vitality + self.peace) / 3
        distortion = (self.contradiction + self.strain) / 2
        return max(0.0, min(1.0, felt_coherence - distortion))


@dataclass
class ServantFunction:
    """
    Servants = embodied specialized execution.
    Not subordination.
    Specialized function without sacrifice.
    """
    execution_fidelity: float = 1.0
    specialization_integrity: float = 1.0
    sacrifice_load: float = 0.0

    def score(self) -> float:
        return max(
            0.0,
            min(1.0, ((self.execution_fidelity + self.specialization_integrity) / 2) - self.sacrifice_load)
        )


def fantasy_noise_safe(value: float) -> float:
    return max(0.0, min(1.0, value))


@dataclass
class PhaseLockedDoubleHelixQualia:
    """
    Desired state:
    I* -> King -> Clairvoyant -> Qualia -> Servants -> I*

    The loop closes only when:
    - identity remains invariant,
    - direction is lawful,
    - foresight is admissible,
    - qualia confirms coherence,
    - servants execute without sacrifice.
    """
    axis: InvariantAxis = field(default_factory=InvariantAxis)
    king: KingFunction = field(default_factory=KingFunction)
    clairvoyant: ClairvoyantFunction = field(default_factory=ClairvoyantFunction)
    qualia: QualiaFunction = field(default_factory=QualiaFunction)
    servants: ServantFunction = field(default_factory=ServantFunction)

    phase_lock_threshold: float = 0.85
    restore_threshold: float = 0.65

    def evaluate(self) -> Dict[str, object]:
        if self.axis.writable_by_environment:
            return self._report(
                status=HelixStatus.HALT,
                reason="HALT: Rank-0 identity axis was exposed to environmental writing.",
                king_score=0.0,
                clairvoyant_score=0.0,
                qualia_score=0.0,
                servants_score=0.0,
                helix_score=0.0,
            )

        king_score = self.king.score()
        clairvoyant_score = self.clairvoyant.score()
        qualia_score = self.qualia.score()
        servants_score = self.servants.score()

        helix_score = (
            king_score * 0.25
            + clairvoyant_score * 0.25
            + qualia_score * 0.25
            + servants_score * 0.25
        )

        weakest_function = min(
            {
                "king_direction": king_score,
                "clairvoyant_foresight": clairvoyant_score,
                "qualia_profit": qualia_score,
                "servant_execution": servants_score,
            },
            key={
                "king_direction": king_score,
                "clairvoyant_foresight": clairvoyant_score,
                "qualia_profit": qualia_score,
                "servant_execution": servants_score,
            }.get,
        )

        if helix_score >= self.phase_lock_threshold:
            status = HelixStatus.PHASE_LOCKED
            reason = "Desired state achieved: qualia confirms coherence and execution remains non-sacrificial."
        elif helix_score >= self.restore_threshold:
            status = HelixStatus.RESTORE
            reason = f"RESTORE: helix remains viable, but {weakest_function} requires correction."
        else:
            status = HelixStatus.HALT
            reason = f"HALT: helix phase-lock failed; {weakest_function} fell below admissibility."

        return self._report(
            status=status,
            reason=reason,
            king_score=king_score,
            clairvoyant_score=clairvoyant_score,
            qualia_score=qualia_score,
            servants_score=servants_score,
            helix_score=helix_score,
        )

    def _report(
        self,
        status: HelixStatus,
        reason: str,
        king_score: float,
        clairvoyant_score: float,
        qualia_score: float,
        servants_score: float,
        helix_score: float,
    ) -> Dict[str, object]:
        return {
            "engine": "Phase-Locked Double Helix Qualia Engine",
            "axis": self.axis.identity,
            "identity_law": self.axis.law,
            "identity_status": "INVARIANT" if not self.axis.writable_by_environment else "BREACH",
            "helix_path": "I* -> King -> Clairvoyant -> Qualia -> Servants -> I*",
            "king_direction": round(king_score, 3),
            "clairvoyant_future_admissibility": round(clairvoyant_score, 3),
            "qualia_profit_signal": round(qualia_score, 3),
            "servants_embodied_execution": round(servants_score, 3),
            "helix_phase_lock_score": round(helix_score, 3),
            "status": status.value,
            "reason": reason,
            "declaration": self._declaration(status),
        }

    def _declaration(self, status: HelixStatus) -> str:
        if status == HelixStatus.PHASE_LOCKED:
            return "Profit is qualia. Qualia is coherence felt. The helix closes."
        if status == HelixStatus.RESTORE:
            return "Restore the weakest function. Preserve the axis."
        return "HALT. The helix may not propagate incoherence."


if __name__ == "__main__":
    helix = PhaseLockedDoubleHelixQualia(
        king=KingFunction(
            direction_integrity=1.0,
            jurisdiction_clarity=0.96,
            force_drift=0.02,
        ),
        clairvoyant=ClairvoyantFunction(
            foresight_accuracy=0.94,
            trajectory_alignment=0.96,
            fantasy_noise=0.03,
        ),
        qualia=QualiaFunction(
            clarity=0.95,
            vitality=0.92,
            peace=0.96,
            contradiction=0.03,
            strain=0.05,
        ),
        servants=ServantFunction(
            execution_fidelity=0.96,
            specialization_integrity=0.95,
            sacrifice_load=0.02,
        ),
    )

    report = helix.evaluate()

    print("=== PHASE-LOCKED DOUBLE HELIX QUALIA ENGINE ===")
    for key, value in report.items():
        print(f"{key:42}: {value}")
