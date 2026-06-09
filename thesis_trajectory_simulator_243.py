# lattice/thesis_trajectory_simulator_243.py
# Standing State 243-node lattice
# Thesis Trajectory Simulator:
# simulates future thesis expansion steps and estimates drift pressure.

from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Any, List
import json


BASE = Path(__file__).resolve().parent
REGISTRY_PATH = BASE / "thesis_registry_243.json"


@dataclass
class StepForecast:
    step: int
    coherence: float
    symbol_stability: float
    identity_stability: float
    bridge_need: float
    drift_pressure: float
    status: str
    action: str


def load_registry() -> List[Dict[str, Any]]:
    if not REGISTRY_PATH.exists():
        return []

    try:
        with open(REGISTRY_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []


def corpus_baseline(records: List[Dict[str, Any]]) -> Dict[str, float]:
    if not records:
        return {
            "coherence": 0.5,
            "symbol_stability": 0.5,
            "identity_stability": 0.5,
            "bridge_need": 0.5,
        }

    scores = [float(r.get("thesis_score", 0.0)) for r in records]
    bridge_count = sum(1 for r in records if r.get("bridge_required"))
    admissible_count = sum(1 for r in records if r.get("admissibility") == "ADMISSIBLE")
    approved_count = sum(1 for r in records if "APPROVED" in r.get("final_verdict", ""))

    n = len(records)

    return {
        "coherence": round(sum(scores) / n, 4),
        "symbol_stability": round(1.0 - (bridge_count / n) * 0.35, 4),
        "identity_stability": round((admissible_count + approved_count) / (2 * n), 4),
        "bridge_need": round(bridge_count / n, 4),
    }


def classify_step(
    coherence: float,
    symbol_stability: float,
    identity_stability: float,
    bridge_need: float,
    drift_pressure: float,
) -> tuple[str, str]:

    if drift_pressure < 0.20 and coherence >= 0.75 and identity_stability >= 0.80:
        return "STABLE", "CONTINUE"

    if drift_pressure < 0.35 and bridge_need < 0.80:
        return "WATCH", "ADD_LIGHT_BRIDGE"

    if drift_pressure < 0.55:
        return "DRIFT_RISING", "ADD_CANONICAL_BRIDGE"

    if drift_pressure < 0.75:
        return "PRE_HALT", "REPAIR_BEFORE_EXPANSION"

    return "HALT_RISK", "HALT_AND_REBUILD_INVARIANT"


def simulate_trajectory(
    steps: int = 12,
    expansion_pressure: float = 0.045,
    symbol_decay: float = 0.035,
    repair_rate: float = 0.025,
) -> List[StepForecast]:

    records = load_registry()
    base = corpus_baseline(records)

    coherence = base["coherence"]
    symbol_stability = base["symbol_stability"]
    identity_stability = base["identity_stability"]
    bridge_need = base["bridge_need"]

    forecasts = []

    for step in range(1, steps + 1):
        pressure = expansion_pressure * step

        coherence = max(0.0, min(1.0, coherence - pressure * 0.18 + repair_rate))
        symbol_stability = max(0.0, min(1.0, symbol_stability - symbol_decay + repair_rate * 0.5))
        identity_stability = max(0.0, min(1.0, identity_stability - pressure * 0.04))

        # successful corpus support reduces bridge burden over time
        bridge_need = max(
         0.0,
        min(
        1.0,
        bridge_need
        - repair_rate * 1.2
        - coherence * 0.02
        + symbol_decay * 0.15
          )
        )

        drift_pressure = round(
            (1.0 - coherence) * 0.35
            + (1.0 - symbol_stability) * 0.25
            + (1.0 - identity_stability) * 0.30
            + bridge_need * 0.10,
            4,
        )

        status, action = classify_step(
            coherence,
            symbol_stability,
            identity_stability,
            bridge_need,
            drift_pressure,
        )

        forecasts.append(
            StepForecast(
                step=step,
                coherence=round(coherence, 4),
                symbol_stability=round(symbol_stability, 4),
                identity_stability=round(identity_stability, 4),
                bridge_need=round(bridge_need, 4),
                drift_pressure=drift_pressure,
                status=status,
                action=action,
            )
        )

    return forecasts


def print_forecast(forecasts: List[StepForecast]) -> None:
    print("\n=== 243 THESIS TRAJECTORY SIMULATOR ===")
    print("future expansion forecast\n")

    for f in forecasts:
        print(
            f"T+{f.step:<2} "
            f"coh={f.coherence:<6} "
            f"sym={f.symbol_stability:<6} "
            f"id={f.identity_stability:<6} "
            f"bridge={f.bridge_need:<6} "
            f"drift={f.drift_pressure:<6} "
            f"status={f.status:<13} "
            f"action={f.action}"
        )


def test_simulator() -> None:
    forecasts = simulate_trajectory(steps=12)
    print_forecast(forecasts)


if __name__ == "__main__":
    test_simulator()
