# lattice/thesis_drift_predictor_243.py
# Standing State 243-node lattice
# Thesis Drift Predictor:
# predicts whether a thesis trajectory is stable, drifting, or breaking from corpus memory.

from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Any, List
import json
import re


BASE = Path(__file__).resolve().parent
REGISTRY_PATH = BASE / "thesis_registry_243.json"


@dataclass
class DriftPrediction:
    query_title: str
    corpus_attractor: float
    trajectory_score: float
    divergence: float
    memory_count: int
    warning_level: str
    action: str
    reason: str


def normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text.lower()).strip()


def load_registry() -> List[Dict[str, Any]]:
    if not REGISTRY_PATH.exists():
        return []

    try:
        with open(REGISTRY_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []


def token_set(text: str) -> set:
    stop = {
        "the", "a", "an", "and", "or", "of", "to", "in", "with",
        "under", "within", "through", "as", "is", "it", "this",
        "that", "but", "by", "from", "for",
    }
    return {t for t in re.findall(r"[a-zA-Z0-9_*]+", normalize(text)) if t not in stop}


def similarity(a: str, b: str) -> float:
    ta = token_set(a)
    tb = token_set(b)

    if not ta or not tb:
        return 0.0

    return round(len(ta & tb) / len(ta | tb), 4)


def record_field(record: Dict[str, Any]) -> str:
    return " ".join([
        record.get("title", ""),
        record.get("admissibility", ""),
        record.get("continuity", ""),
        record.get("final_verdict", ""),
        " ".join(record.get("canonical_links", [])),
        " ".join(record.get("notes", [])),
    ])


def corpus_attractor(records: List[Dict[str, Any]]) -> float:
    if not records:
        return 0.0

    values = []

    for r in records:
        thesis_score = float(r.get("thesis_score", 0.0))
        phi = float(r.get("phi", 0.0))

        admissible_bonus = 0.15 if r.get("admissibility") == "ADMISSIBLE" else -0.15
        verdict_bonus = 0.10 if "APPROVED" in r.get("final_verdict", "") else -0.10
        phi_bonus = 0.10 if phi <= 0 else -0.20

        values.append(thesis_score + admissible_bonus + verdict_bonus + phi_bonus)

    return round(max(0.0, min(1.0, sum(values) / len(values))), 4)


def trajectory_score(query_title: str, query_terms: str, records: List[Dict[str, Any]]) -> float:
    if not records:
        return 0.0

    scores = []

    for r in records:
        field = record_field(r)

        title_sim = similarity(query_title, r.get("title", ""))
        field_sim = similarity(query_terms, field)

        continuity_bonus = 0.15 if r.get("continuity") in {
            "SAME_STRUCTURE",
            "LAWFUL_TRANSLATION",
            "PARTIAL_CONTINUITY",
        } else -0.20

        bridge_bonus = 0.10 if r.get("bridge_required") else 0.0
        approved_bonus = 0.15 if "APPROVED" in r.get("final_verdict", "") else -0.20

        s = (
            (0.35 * title_sim)
            + (0.35 * field_sim)
            + continuity_bonus
            + bridge_bonus
            + approved_bonus
        )

        scores.append(max(0.0, min(1.0, s)))

    return round(sum(scores) / len(scores), 4)


def classify_divergence(divergence: float, trajectory: float) -> tuple[str, str, str]:
    if trajectory >= 0.60 and divergence <= 0.35:
        return (
            "STABLE_TRAJECTORY",
            "CONTINUE",
            "Current thesis remains aligned with corpus attractor.",
        )

    if trajectory >= 0.42 and divergence <= 0.55:
        return (
            "DRIFT_WATCH",
            "ADD_BRIDGE",
            "Trajectory is partially aligned. Add bridge language before canonical expansion.",
        )

    if trajectory >= 0.25 and divergence <= 0.75:
        return (
            "DRIFT_WARNING",
            "FORECAST_AND_REPAIR",
            "Trajectory is weakening. Run compare, bridge, and repair before publication.",
        )

    if divergence > 0.75:
        return (
            "TRAJECTORY_BREAK",
            "HALT_EXPANSION",
            "Current thesis is too far from corpus attractor. Halt expansion until invariant bridge is restored.",
        )

    return (
        "CONTRADICTION_EVENT",
        "HALT_AND_AUDIT",
        "Possible contradiction event. Audit identity, coherence, and jurisdiction before execution.",
    )


def predict_drift(query_title: str, query_terms: str) -> DriftPrediction:
    records = load_registry()
    attractor = corpus_attractor(records)
    trajectory = trajectory_score(query_title, query_terms, records)

    divergence = round(max(0.0, attractor - trajectory), 4)

    warning_level, action, reason = classify_divergence(divergence, trajectory)

    return DriftPrediction(
        query_title=query_title,
        corpus_attractor=attractor,
        trajectory_score=trajectory,
        divergence=divergence,
        memory_count=len(records),
        warning_level=warning_level,
        action=action,
        reason=reason,
    )


def print_prediction(pred: DriftPrediction) -> None:
    print("\n=== 243 THESIS DRIFT PREDICTOR ===")
    print("query title     :", pred.query_title)
    print("memory count    :", pred.memory_count)
    print("corpus attractor:", pred.corpus_attractor)
    print("trajectory score:", pred.trajectory_score)
    print("divergence      :", pred.divergence)
    print("warning level   :", pred.warning_level)
    print("action          :", pred.action)
    print("reason          :", pred.reason)


def test_predictor() -> None:
    query_title = "The I Am: Mastering Duality Across Planes of Existence"
    query_terms = """
    identity bridge approved Rank-0 Sabbath coherence I Am invariant coordinate
    admissible translation lawful motion under load
    """

    pred = predict_drift(query_title, query_terms)
    print_prediction(pred)


if __name__ == "__main__":
    test_predictor()
