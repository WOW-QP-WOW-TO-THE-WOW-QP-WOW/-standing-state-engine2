# lattice/organism_243.py
# Standing State 243-node lattice
# Integrated organism pipeline:
# status -> memory -> forecast -> meta-governance

from dataclasses import dataclass
from enum import Enum
from typing import List


class OrganismMode(Enum):
    NORMAL = "NORMAL"
    DRIVING = "DRIVING"
    UNDER_THREAT = "UNDER_THREAT"
    SLEEPING = "SLEEPING"
    REPAIR_MODE = "REPAIR_MODE"
    DEEP_WORK = "DEEP_WORK"
    LOW_POWER = "LOW_POWER"


class MetaAction(Enum):
    CONTINUE = "CONTINUE"
    EARLY_REBALANCE = "EARLY_REBALANCE"
    LOAD_REBALANCE = "LOAD_REBALANCE"
    TARGETED_REPAIR = "TARGETED_REPAIR"
    META_REPAIR = "META_REPAIR"
    HALT_NONESSENTIAL = "HALT_NONESSENTIAL"


@dataclass
class OrganRisk:
    organ: str
    risk: float
    recommendation: str


@dataclass
class MetaDecision:
    action: MetaAction
    reason: str
    priority_organs: List[str]
    suppressed_organs: List[str]
    repair_organs: List[str]
    execution_allowed: bool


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


class OrganDebt:
    def __init__(self):
        self.fatigue = 0.0
        self.suppression = 0.0
        self.repair_debt = 0.0
        self.stress_debt = 0.0


class Organism243:
    def __init__(self):
        self.identity = "I*"
        self.law = "state does not redefine identity"
        self.history: List[OrganismMode] = []
        self.debts = {organ: OrganDebt() for organ in ORGANS}

    def clamp(self, value: float) -> float:
        return round(max(0.0, min(1.0, value)), 4)

    def record_mode(self, mode: OrganismMode) -> None:
        self.history.append(mode)
        self.apply_mode(mode)

    def apply_mode(self, mode: OrganismMode) -> None:
        for organ, debt in self.debts.items():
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

    def forecast_if_continue(self, mode: OrganismMode, cycles: int) -> List[OrganRisk]:
        model = Organism243()

        # copy current state
        for organ in ORGANS:
            model.debts[organ].fatigue = self.debts[organ].fatigue
            model.debts[organ].suppression = self.debts[organ].suppression
            model.debts[organ].repair_debt = self.debts[organ].repair_debt
            model.debts[organ].stress_debt = self.debts[organ].stress_debt

        for _ in range(cycles):
            model.apply_mode(mode)

        risks = []
        for organ, debt in model.debts.items():
            risk = max(
                debt.fatigue,
                debt.suppression,
                debt.repair_debt,
                debt.stress_debt,
            )
            risks.append(
                OrganRisk(
                    organ=organ,
                    risk=round(risk, 4),
                    recommendation=self.recommendation(debt),
                )
            )

        return sorted(risks, key=lambda r: r.risk, reverse=True)

    def recommendation(self, debt: OrganDebt) -> str:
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

    def decide_meta(self, risks: List[OrganRisk]) -> MetaDecision:
        critical = [r for r in risks if r.risk >= 0.85]
        high = [r for r in risks if r.risk >= 0.75]
        rising = [r for r in risks if r.risk >= 0.50]

        repair_organs = [
            r.organ for r in risks
            if "REPAIR" in r.recommendation
            or "REST" in r.recommendation
            or "DOWNREGULATION" in r.recommendation
        ]

        if len(critical) >= 3:
            return MetaDecision(
                MetaAction.HALT_NONESSENTIAL,
                "Multiple organs at critical risk. Suspend nonessential execution.",
                [r.organ for r in critical],
                ["DIGESTIVE", "EXCRETORY", "MUSCULOSKELETAL"],
                repair_organs,
                False,
            )

        if len(high) >= 3:
            return MetaDecision(
                MetaAction.META_REPAIR,
                "Multiple organs at high risk. Whole-organism repair mode required.",
                [r.organ for r in high],
                ["DIGESTIVE", "EXCRETORY", "MUSCULOSKELETAL"],
                repair_organs,
                False,
            )

        if len(high) >= 1:
            return MetaDecision(
                MetaAction.TARGETED_REPAIR,
                "One or more organs crossed high-risk threshold.",
                [r.organ for r in high],
                [],
                repair_organs,
                True,
            )

        if len(rising) >= 4:
            return MetaDecision(
                MetaAction.LOAD_REBALANCE,
                "Distributed rising risk detected.",
                [r.organ for r in rising],
                [],
                repair_organs,
                True,
            )

        if len(rising) >= 1:
            return MetaDecision(
                MetaAction.EARLY_REBALANCE,
                "Early risk detected.",
                [r.organ for r in rising],
                [],
                repair_organs,
                True,
            )

        return MetaDecision(
            MetaAction.CONTINUE,
            "All organs below rising-risk threshold.",
            [],
            [],
            [],
            True,
        )

    def pressure(self) -> float:
        total = 0.0
        count = 0
        for debt in self.debts.values():
            total += debt.fatigue + debt.suppression + debt.repair_debt + debt.stress_debt
            count += 4
        return round(total / count, 4)

    def print_current_state(self) -> None:
        print("\n=== ORGANISM 243 CURRENT STATE ===")
        print("identity        :", self.identity)
        print("law             :", self.law)
        print("history length  :", len(self.history))
        print("pressure        :", self.pressure())

        print("\n--- CURRENT ORGAN DEBTS ---")
        for organ, debt in self.debts.items():
            print(
                f"{organ:<17} "
                f"fatigue={debt.fatigue:<5} "
                f"suppression={debt.suppression:<5} "
                f"repair={debt.repair_debt:<5} "
                f"stress={debt.stress_debt:<5}"
            )

    def print_forecast_and_decision(self, mode: OrganismMode, cycles: int) -> None:
        risks = self.forecast_if_continue(mode, cycles)
        decision = self.decide_meta(risks)

        print("\n=== FORECAST IF CONTINUE ===")
        print("mode       :", mode.value)
        print("cycles     :", cycles)

        print("\n--- RISKS ---")
        for r in risks:
            print(f"{r.organ:<17} risk={r.risk:<5} rec={r.recommendation}")

        print("\n--- META DECISION ---")
        print("action            :", decision.action.value)
        print("reason            :", decision.reason)
        print("execution allowed :", decision.execution_allowed)
        print("priority organs   :", decision.priority_organs)
        print("suppressed organs :", decision.suppressed_organs)
        print("repair organs     :", decision.repair_organs)


def test_organism_243() -> None:
    organism = Organism243()

    sequence = [
        OrganismMode.NORMAL,
        OrganismMode.DRIVING,
        OrganismMode.DRIVING,
        OrganismMode.UNDER_THREAT,
        OrganismMode.DRIVING,
    ]

    for mode in sequence:
        print(f"\nRecording mode: {mode.value}")
        organism.record_mode(mode)

    organism.print_current_state()
    organism.print_forecast_and_decision(OrganismMode.DRIVING, 6)
    organism.print_forecast_and_decision(OrganismMode.SLEEPING, 6)


if __name__ == "__main__":
    test_organism_243()
