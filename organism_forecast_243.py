# lattice/organism_forecast_243.py
# Standing State 243-node lattice
# Forecasting layer:
# predicts future organ debt under repeated modes
# before breakdown occurs.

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


@dataclass
class ForecastResult:
    organ: str
    risk: float
    recommendation: str


@dataclass
class OrganismForecast:
    organ_debts: Dict[str, OrganDebt] = field(default_factory=lambda: {
        organ: OrganDebt() for organ in ORGANS
    })

    def clamp(self, value: float) -> float:
        return round(max(0.0, min(1.0, value)), 4)

    def apply_mode_tick(self, mode: OrganismMode) -> None:
        for organ, debt in self.organ_debts.items():
            debt.fatigue = self.clamp(debt.fatigue - 0.03)
            debt.suppression = self.clamp(debt.suppression - 0.02)
            debt.repair_debt = self.clamp(debt.repair_debt - 0.02)
            debt.stress_debt = self.clamp(debt.stress_debt - 0.02)

            if mode == OrganismMode.DRIVING:
                if organ in {"NERVOUS", "MUSCULOSKELETAL", "CIRCULATORY", "RESPIRATORY"}:
                    debt.fatigue = self.clamp(debt.fatigue + 0.12)
                if organ in {"DIGESTIVE", "REGENERATIVE", "EXCRETORY", "LYMPHATIC"}:
                    debt.suppression = self.clamp(debt.suppression + 0.10)
                    debt.repair_debt = self.clamp(debt.repair_debt + 0.06)

            elif mode == OrganismMode.UNDER_THREAT:
                if organ in {"NERVOUS", "ENDOCRINE", "IMMUNE", "CIRCULATORY", "INTEGUMENTARY"}:
                    debt.stress_debt = self.clamp(debt.stress_debt + 0.16)
                    debt.fatigue = self.clamp(debt.fatigue + 0.08)
                if organ in {"DIGESTIVE", "REGENERATIVE"}:
                    debt.suppression = self.clamp(debt.suppression + 0.14)
                    debt.repair_debt = self.clamp(debt.repair_debt + 0.08)

            elif mode == OrganismMode.SLEEPING:
                debt.repair_debt = self.clamp(debt.repair_debt - 0.14)
                debt.fatigue = self.clamp(debt.fatigue - 0.10)
                debt.stress_debt = self.clamp(debt.stress_debt - 0.08)

            elif mode == OrganismMode.REPAIR_MODE:
                debt.repair_debt = self.clamp(debt.repair_debt - 0.18)
                debt.fatigue = self.clamp(debt.fatigue - 0.05)

            elif mode == OrganismMode.DEEP_WORK:
                if organ in {"NERVOUS", "CIRCULATORY", "RESPIRATORY"}:
                    debt.fatigue = self.clamp(debt.fatigue + 0.08)
                if organ in {"DIGESTIVE", "MUSCULOSKELETAL"}:
                    debt.suppression = self.clamp(debt.suppression + 0.05)

            elif mode == OrganismMode.LOW_POWER:
                if organ in {"MUSCULOSKELETAL", "DIGESTIVE"}:
                    debt.suppression = self.clamp(debt.suppression + 0.08)
                debt.repair_debt = self.clamp(debt.repair_debt - 0.06)
                debt.fatigue = self.clamp(debt.fatigue - 0.04)

    def forecast(self, mode: OrganismMode, cycles: int) -> List[ForecastResult]:
        for _ in range(cycles):
            self.apply_mode_tick(mode)

        results = []

        for organ, debt in self.organ_debts.items():
            risk = round(
                max(
                    debt.fatigue,
                    debt.suppression,
                    debt.repair_debt,
                    debt.stress_debt,
                ),
                4,
            )

            results.append(
                ForecastResult(
                    organ=organ,
                    risk=risk,
                    recommendation=self.recommendation(organ, debt),
                )
            )

        return sorted(results, key=lambda x: x.risk, reverse=True)

    def recommendation(self, organ: str, debt: OrganDebt) -> str:
        if debt.fatigue >= 0.75:
            return "REST_REQUIRED"
        if debt.suppression >= 0.75:
            return "REACTIVATION_WINDOW_REQUIRED"
        if debt.repair_debt >= 0.75:
            return "REPAIR_MODE_REQUIRED"
        if debt.stress_debt >= 0.75:
            return "STRESS_DOWNREGULATION_REQUIRED"

        if debt.fatigue >= 0.50:
            return "FATIGUE_RISING"
        if debt.suppression >= 0.50:
            return "SUPPRESSION_RISING"
        if debt.repair_debt >= 0.50:
            return "REPAIR_DEBT_RISING"
        if debt.stress_debt >= 0.50:
            return "STRESS_DEBT_RISING"

        return "STABLE"

    def organism_risk(self) -> float:
        total = 0.0
        count = 0

        for debt in self.organ_debts.values():
            total += debt.fatigue
            total += debt.suppression
            total += debt.repair_debt
            total += debt.stress_debt
            count += 4

        return round(total / count, 4)

    def meta_recommendation(self) -> str:
        risks = [
            max(
                d.fatigue,
                d.suppression,
                d.repair_debt,
                d.stress_debt,
            )
            for d in self.organ_debts.values()
        ]

        urgent = sum(1 for r in risks if r >= 0.75)
        rising = sum(1 for r in risks if r >= 0.50)

        if urgent >= 3:
            return "META_REPAIR_REQUIRED"
        if urgent >= 1:
            return "TARGETED_REPAIR_REQUIRED"
        if rising >= 4:
            return "LOAD_REBALANCE_REQUIRED"
        if rising >= 1:
            return "EARLY_REBALANCE_RECOMMENDED"

        return "CONTINUE_LAWFULLY"


def print_forecast(mode: OrganismMode, cycles: int, results: List[ForecastResult], model: OrganismForecast) -> None:
    print("\n=== ORGANISM FORECAST ===")
    print("mode forecasted :", mode.value)
    print("cycles          :", cycles)
    print("organism risk   :", model.organism_risk())
    print("meta action     :", model.meta_recommendation())

    print("\n--- ORGAN RISK FORECAST ---")
    for result in results:
        print(f"{result.organ:<17} risk={result.risk:<5} rec={result.recommendation}")


def test_forecast() -> None:
    tests = [
        (OrganismMode.DRIVING, 8),
        (OrganismMode.UNDER_THREAT, 6),
        (OrganismMode.DEEP_WORK, 10),
        (OrganismMode.SLEEPING, 6),
    ]

    for mode, cycles in tests:
        model = OrganismForecast()
        results = model.forecast(mode, cycles)
        print_forecast(mode, cycles, results, model)


if __name__ == "__main__":
    test_forecast()
