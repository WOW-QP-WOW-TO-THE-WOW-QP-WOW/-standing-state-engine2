# lattice/thesis_forecast_243.py
# Standing State 243-node lattice
# Thesis Forecast:
# predicts where a thesis will drift if expanded under load.

from dataclasses import dataclass
from enum import Enum
from typing import List


class ForecastAction(Enum):
    CONTINUE = "CONTINUE"
    EARLY_REBALANCE = "EARLY_REBALANCE"
    TARGETED_REPAIR = "TARGETED_REPAIR"
    META_REPAIR = "META_REPAIR"
    HALT_EXPANSION = "HALT_EXPANSION"


@dataclass
class ThesisAuditInput:
    title: str
    identity_alignment: float
    coherence: float
    register_alignment: float
    symbolic_consistency: float
    geometry_consistency: float
    contamination: float
    expansion_pressure: float
    criticism_pressure: float


@dataclass
class ThesisForecast:
    domain: str
    risk: float
    recommendation: str


@dataclass
class ThesisForecastDecision:
    action: ForecastAction
    reason: str
    priority_repairs: List[str]
    expansion_allowed: bool


def clamp(value: float) -> float:
    return round(max(0.0, min(1.0, value)), 4)


def forecast_thesis(input_data: ThesisAuditInput, cycles: int = 5) -> List[ThesisForecast]:
    identity_risk = clamp((1.0 - input_data.identity_alignment) + (input_data.contamination * 0.7))
    coherence_risk = clamp((1.0 - input_data.coherence) + (input_data.expansion_pressure * 0.25))
    register_risk = clamp((1.0 - input_data.register_alignment) + (input_data.expansion_pressure * 0.35))
    symbolic_risk = clamp((1.0 - input_data.symbolic_consistency) + (input_data.expansion_pressure * 0.20))
    geometry_risk = clamp((1.0 - input_data.geometry_consistency) + (input_data.expansion_pressure * 0.20))
    criticism_risk = clamp(input_data.criticism_pressure * (1.0 - input_data.coherence + 0.25))
    contamination_risk = clamp(input_data.contamination + (input_data.criticism_pressure * 0.30))

    for _ in range(cycles):
        coherence_risk = clamp(coherence_risk + (register_risk * 0.03))
        register_risk = clamp(register_risk + (symbolic_risk * 0.02))
        symbolic_risk = clamp(symbolic_risk + (geometry_risk * 0.015))
        contamination_risk = clamp(contamination_risk + (criticism_risk * 0.02))

        if input_data.identity_alignment >= 0.85:
            identity_risk = clamp(identity_risk - 0.03)
        else:
            identity_risk = clamp(identity_risk + 0.04)

        if input_data.coherence >= 0.85:
            coherence_risk = clamp(coherence_risk - 0.02)

    forecasts = [
        ThesisForecast("IDENTITY_DRIFT", identity_risk, recommendation("IDENTITY_DRIFT", identity_risk)),
        ThesisForecast("COHERENCE_DECAY", coherence_risk, recommendation("COHERENCE_DECAY", coherence_risk)),
        ThesisForecast("REGISTER_MIXING", register_risk, recommendation("REGISTER_MIXING", register_risk)),
        ThesisForecast("SYMBOL_OVERLOAD", symbolic_risk, recommendation("SYMBOL_OVERLOAD", symbolic_risk)),
        ThesisForecast("GEOMETRY_DRIFT", geometry_risk, recommendation("GEOMETRY_DRIFT", geometry_risk)),
        ThesisForecast("CRITICISM_LOAD", criticism_risk, recommendation("CRITICISM_LOAD", criticism_risk)),
        ThesisForecast("CONTAMINATION_RISK", contamination_risk, recommendation("CONTAMINATION_RISK", contamination_risk)),
    ]

    return sorted(forecasts, key=lambda f: f.risk, reverse=True)


def recommendation(domain: str, risk: float) -> str:
    if risk >= 0.85:
        return f"{domain}_CRITICAL_REPAIR_REQUIRED"
    if risk >= 0.70:
        return f"{domain}_TARGETED_REPAIR_REQUIRED"
    if risk >= 0.50:
        return f"{domain}_RISING"
    return "STABLE"


def decide_forecast(forecasts: List[ThesisForecast]) -> ThesisForecastDecision:
    critical = [f for f in forecasts if f.risk >= 0.85]
    high = [f for f in forecasts if f.risk >= 0.70]
    rising = [f for f in forecasts if f.risk >= 0.50]

    if len(critical) >= 2:
        return ThesisForecastDecision(
            action=ForecastAction.HALT_EXPANSION,
            reason="Multiple thesis domains at critical risk. Expansion would likely fracture coherence.",
            priority_repairs=[f.domain for f in critical],
            expansion_allowed=False,
        )

    if len(high) >= 3:
        return ThesisForecastDecision(
            action=ForecastAction.META_REPAIR,
            reason="Distributed high thesis risk. Full structural repair recommended before expansion.",
            priority_repairs=[f.domain for f in high],
            expansion_allowed=False,
        )

    if len(high) >= 1:
        return ThesisForecastDecision(
            action=ForecastAction.TARGETED_REPAIR,
            reason="One or more thesis domains at high risk. Repair before major publication expansion.",
            priority_repairs=[f.domain for f in high],
            expansion_allowed=True,
        )

    if len(rising) >= 2:
        return ThesisForecastDecision(
            action=ForecastAction.EARLY_REBALANCE,
            reason="Early drift detected. Clarify terms before expansion.",
            priority_repairs=[f.domain for f in rising],
            expansion_allowed=True,
        )

    return ThesisForecastDecision(
        action=ForecastAction.CONTINUE,
        reason="Thesis remains stable under forecast pressure.",
        priority_repairs=[],
        expansion_allowed=True,
    )


def print_forecast(title: str, forecasts: List[ThesisForecast], decision: ThesisForecastDecision) -> None:
    print("\n=== 243 THESIS FORECAST ===")
    print("title             :", title)

    print("\n--- DOMAIN RISKS ---")
    for f in forecasts:
        print(f"{f.domain:<20} risk={f.risk:<5} rec={f.recommendation}")

    print("\n--- FORECAST DECISION ---")
    print("action            :", decision.action.value)
    print("reason            :", decision.reason)
    print("priority repairs  :", decision.priority_repairs)
    print("expansion allowed :", decision.expansion_allowed)


def test_thesis_forecast() -> None:
    sample = ThesisAuditInput(
        title="The I Am: Mastering Duality Across Planes of Existence",
        identity_alignment=1.0,
        coherence=1.0,
        register_alignment=0.75,
        symbolic_consistency=0.85,
        geometry_consistency=0.89,
        contamination=0.0,
        expansion_pressure=0.60,
        criticism_pressure=0.40,
    )

    forecasts = forecast_thesis(sample, cycles=5)
    decision = decide_forecast(forecasts)
    print_forecast(sample.title, forecasts, decision)


if __name__ == "__main__":
    test_thesis_forecast()
