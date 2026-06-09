# serpent_dove_growth_gate.py
# Engine 2 — Serpent / Dove Growth Gate
#
# Concept:
# Wise as serpent. Harmless as dove.
#
# Structural reading:
# Serpent = adaptive renewal, perception, shedding obsolete boundary from within.
# Dove = innocence, non-corruption, coherence, harmlessness.
#
# Law:
# Grow by shedding obsolete boundary.
# Do not shed identity.
#
# Compression:
# Adaptation without corruption.
# Renewal without identity loss.
# Perception sharp. Identity intact.

from dataclasses import dataclass
from enum import Enum
from typing import Dict, Any, List


class GrowthStatus(str, Enum):
    EXECUTE = "EXECUTE"
    RESTORE = "RESTORE"
    HALT = "HALT"


@dataclass
class SerpentDoveResult:
    status: GrowthStatus
    score: float
    serpent_score: float
    dove_score: float
    notes: List[str]


class SerpentDoveGrowthGate:
    """
    Governs adaptive renewal under invariant identity.

    The serpent outgrows old boundary from within.
    The dove preserves innocence and non-corruption.

    This gate allows transformation only when:
    1. old boundary is obsolete,
    2. renewal is internally generated,
    3. identity remains intact,
    4. adaptation does not become predation,
    5. innocence does not become naivety.
    """

    def __init__(self):
        self.execute_threshold = 0.82
        self.restore_threshold = 0.58

    def evaluate(self, packet: Dict[str, Any]) -> SerpentDoveResult:
        # Serpent variables
        perception_clarity = packet.get("perception_clarity", 1.0)
        obsolete_boundary_detected = packet.get("obsolete_boundary_detected", 1.0)
        internal_growth_pressure = packet.get("internal_growth_pressure", 1.0)
        adaptive_capacity = packet.get("adaptive_capacity", 1.0)

        # Dove variables
        identity_integrity = packet.get("identity_integrity", 1.0)
        harmlessness = packet.get("harmlessness", 1.0)
        innocence_preserved = packet.get("innocence_preserved", 1.0)
        corruption_pressure = packet.get("corruption_pressure", 0.0)

        serpent_score = self._clamp(
            (
                perception_clarity
                + obsolete_boundary_detected
                + internal_growth_pressure
                + adaptive_capacity
            )
            / 4
        )

        dove_score = self._clamp(
            (
                identity_integrity
                + harmlessness
                + innocence_preserved
            )
            / 3
            - corruption_pressure
        )

        score = round(min(serpent_score, dove_score), 3)

        notes = []

        if obsolete_boundary_detected < self.execute_threshold:
            notes.append("Boundary may not yet be obsolete. Do not shed prematurely.")

        if internal_growth_pressure < self.execute_threshold:
            notes.append("Growth pressure is not sufficiently internal. Avoid external imitation.")

        if identity_integrity < self.execute_threshold:
            notes.append("Identity integrity weak. Transformation risks deformation.")

        if harmlessness < self.execute_threshold:
            notes.append("Dove condition weak. Adaptation may become predatory or reactive.")

        if corruption_pressure > 0.18:
            notes.append("Corruption pressure detected. Restore innocence before execution.")

        if score >= self.execute_threshold:
            status = GrowthStatus.EXECUTE
            notes.append("EXECUTE: shed obsolete boundary while preserving identity.")

        elif score >= self.restore_threshold:
            status = GrowthStatus.RESTORE
            notes.append("RESTORE: renewal is possible, but serpent/dove balance requires correction.")

        else:
            status = GrowthStatus.HALT
            notes.append("HALT: transformation would deform identity or corrupt innocence.")

        return SerpentDoveResult(
            status=status,
            score=score,
            serpent_score=round(serpent_score, 3),
            dove_score=round(dove_score, 3),
            notes=notes,
        )

    def _clamp(self, value: float) -> float:
        return max(0.0, min(1.0, value))


def run_serpent_dove_growth_gate(packet: Dict[str, Any]) -> Dict[str, Any]:
    gate = SerpentDoveGrowthGate()
    result = gate.evaluate(packet)

    return {
        "engine": "Engine 2",
        "module": "Serpent / Dove Growth Gate",
        "status": result.status.value,
        "score": result.score,
        "serpent_score": result.serpent_score,
        "dove_score": result.dove_score,
        "ruling": (
            "Adaptation is lawful only when old boundary is shed without identity loss."
        ),
        "compression": (
            "Wise as serpent: perceive and shed obsolete boundary. "
            "Harmless as dove: remain uncorrupted and identity-intact."
        ),
        "notes": result.notes,
    }


if __name__ == "__main__":
    test_packet = {
        "perception_clarity": 0.91,
        "obsolete_boundary_detected": 0.88,
        "internal_growth_pressure": 0.90,
        "adaptive_capacity": 0.86,

        "identity_integrity": 0.94,
        "harmlessness": 0.91,
        "innocence_preserved": 0.89,
        "corruption_pressure": 0.03,
    }

    print(run_serpent_dove_growth_gate(test_packet))
