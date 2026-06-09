# lattice/cross_organ_memory_243.py
# Standing State 243-node lattice
# Cross-organ communication memory:
# tracks duration, fatigue, suppression, repair debt, and escalation over time.

from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, List


class OrganismMode(Enum):
    NORMAL = "NORMAL"
    DRIVING = "DRIVING"
    UNDER_THREAT = "UNDER_THREAT"
    SLEEPING = "SLEEPING"
    REPAIR_MODE = "REPAIR_MODE"
    DEEP_WORK = "DEEP_WORK"
    LOW_POWER = "LOW_POWER"


ORGANS = [
    "NERVOUS",
    "ENDOCRINE",
    "IMMUNE",
    "CIRCULATORY",
    "LYMPHATIC",
    "MUSCULOSKELETAL",
    "RESPIRATORY",
    "DIGESTIVE",
    "INTEGUMENTARY",
    "EXCRETORY",
    "REGENERATIVE",
]


@dataclass
class OrganDebt:
    fatigue: float = 0.0
    suppression: float = 0.0
    repair_debt: float = 0.0
    stress_debt: float = 0.0
    last_signal: str = "NONE"


@dataclass
class CrossOrganMemory:
    mode_history: List[OrganismMode] = field(default_factory=list)
    organ_debts: Dict[str, OrganDebt] = field(default_factory=lambda: {
        organ: OrganDebt() for organ in ORGANS
    })
    max_history: int = 25

    def record_mode(self, mode: OrganismMode) -> None:
        self.mode_history.append(mode)
        if len(self.mode_history) > self.max_history:
            self.mode_history.pop(0)

        self._update_debts(mode)

    def _clamp(self, value: float) -> float:
        return round(max(0.0, min(1.0, value)), 4)

    def _update_debts(self, mode: OrganismMode) -> None:
        for organ, debt in self.organ_debts.items():

            # natural recovery each tick
            debt.fatigue = self._clamp(debt.fatigue - 0.03)
            debt.suppression = self._clamp(debt.suppression - 0.02)
            debt.repair_debt = self._clamp(debt.repair_debt - 0.02)
            debt.stress_debt = self._clamp(debt.stress_debt - 0.02)

            if mode == OrganismMode.DRIVING:
                if organ in {"NERVOUS", "MUSCULOSKELETAL", "CIRCULATORY", "RESPIRATORY"}:
                    debt.fatigue = self._clamp(debt.fatigue + 0.12)
                    debt.last_signal = "HIGH_OPERATION"
                if organ in {"DIGESTIVE", "REGENERATIVE", "EXCRETORY", "LYMPHATIC"}:
                    debt.suppression = self._clamp(debt.suppression + 0.10)
                    debt.repair_debt = self._clamp(debt.repair_debt + 0.06)
                    debt.last_signal = "SUPPRESSED_FOR_DRIVING"

            elif mode == OrganismMode.UNDER_THREAT:
                if organ in {"NERVOUS", "ENDOCRINE", "IMMUNE", "CIRCULATORY", "INTEGUMENTARY"}:
                    debt.stress_debt = self._clamp(debt.stress_debt + 0.16)
                    debt.fatigue = self._clamp(debt.fatigue + 0.08)
                    debt.last_signal = "THREAT_LOAD"
                if organ in {"DIGESTIVE", "REGENERATIVE"}:
                    debt.suppression = self._clamp(debt.suppression + 0.14)
                    debt.repair_debt = self._clamp(debt.repair_debt + 0.08)
                    debt.last_signal = "SUPPRESSED_UNDER_THREAT"

            elif mode == OrganismMode.SLEEPING:
                debt.repair_debt = self._clamp(debt.repair_debt - 0.14)
                debt.fatigue = self._clamp(debt.fatigue - 0.10)
                debt.stress_debt = self._clamp(debt.stress_debt - 0.08)
                debt.last_signal = "RESTORING"

            elif mode == OrganismMode.REPAIR_MODE:
                debt.repair_debt = self._clamp(debt.repair_debt - 0.18)
                debt.fatigue = self._clamp(debt.fatigue - 0.05)
                debt.last_signal = "REPAIRING"

            elif mode == OrganismMode.DEEP_WORK:
                if organ in {"NERVOUS", "CIRCULATORY", "RESPIRATORY"}:
                    debt.fatigue = self._clamp(debt.fatigue + 0.08)
                    debt.last_signal = "COGNITIVE_LOAD"
                if organ in {"DIGESTIVE", "MUSCULOSKELETAL"}:
                    debt.suppression = self._clamp(debt.suppression + 0.05)
                    debt.last_signal = "BACKGROUND_SUPPRESSED"

            elif mode == OrganismMode.LOW_POWER:
                if organ in {"MUSCULOSKELETAL", "DIGESTIVE"}:
                    debt.suppression = self._clamp(debt.suppression + 0.08)
                    debt.last_signal = "LOW_POWER_SUPPRESSION"
                debt.repair_debt = self._clamp(debt.repair_debt - 0.06)
                debt.fatigue = self._clamp(debt.fatigue - 0.04)

    def recommendations(self) -> Dict[str, str]:
        recs = {}

        for organ, debt in self.organ_debts.items():
            if debt.fatigue >= 0.75:
                recs[organ] = "REQUEST_REST"
            elif debt.suppression >= 0.75:
                recs[organ] = "REQUEST_REACTIVATION_WINDOW"
            elif debt.repair_debt >= 0.75:
                recs[organ] = "REQUEST_REPAIR_MODE"
            elif debt.stress_debt >= 0.75:
                recs[organ] = "REQUEST_STRESS_DOWNREGULATION"
            else:
                recs[organ] = "STABLE"

        return recs

    def organism_pressure(self) -> float:
        total = 0.0
        count = 0

        for debt in self.organ_debts.values():
            total += debt.fatigue + debt.suppression + debt.repair_debt + debt.stress_debt
            count += 4

        return round(total / count, 4)

    def meta_state(self) -> str:
        pressure = self.organism_pressure()
        recs = self.recommendations()

        urgent = sum(1 for r in recs.values() if r != "STABLE")

        if pressure >= 0.70 or urgent >= 5:
            return "META_REPAIR_REQUIRED"

        if pressure >= 0.45 or urgent >= 3:
            return "LOAD_REBALANCE_REQUIRED"

        return "COHERENT"

    def print_summary(self) -> None:
        print("\n=== CROSS-ORGAN MEMORY SUMMARY ===")
        print("history length     :", len(self.mode_history))
        print("organism pressure  :", self.organism_pressure())
        print("meta state         :", self.meta_state())

        print("\n--- ORGAN DEBTS ---")
        recs = self.recommendations()
        for organ, debt in self.organ_debts.items():
            print(
                f"{organ:<17} "
                f"fatigue={debt.fatigue:<5} "
                f"suppression={debt.suppression:<5} "
                f"repair={debt.repair_debt:<5} "
                f"stress={debt.stress_debt:<5} "
                f"signal={debt.last_signal:<24} "
                f"rec={recs[organ]}"
            )


def test_cross_organ_memory() -> None:
    memory = CrossOrganMemory()

    sequence = [
        OrganismMode.NORMAL,
        OrganismMode.DRIVING,
        OrganismMode.DRIVING,
        OrganismMode.DRIVING,
        OrganismMode.UNDER_THREAT,
        OrganismMode.DRIVING,
        OrganismMode.LOW_POWER,
        OrganismMode.REPAIR_MODE,
        OrganismMode.SLEEPING,
    ]

    for mode in sequence:
        print(f"\nRecording mode: {mode.value}")
        memory.record_mode(mode)
        memory.print_summary()


if __name__ == "__main__":
    test_cross_organ_memory()
