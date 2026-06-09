# reversibility_bio_loop_243.py
# Standing State 243 — Reversibility Bio Loop
#
# Purpose:
# Embody the hypothesis:
# Identity projects into reality.
# Reality returns fruit.
# Fruit updates projection.
# Repeated fruit updates memory.
# Embodied coherence is reflected through heart-state regulation.
#
# Functional organs:
# - Amygdala  : salience / threat detection
# - Hippocampus : map / memory update
# - Heart : coherence / embodied load signal
#
# Law:
# Projection goes out.
# Fruit comes back.
# Reality closes the loop.
# Identity remains invariant.

import json
import time
import argparse
from dataclasses import dataclass, asdict
from pathlib import Path


BIO_DIR = Path("sbp_bio")
BIO_FILE = BIO_DIR / "reversibility_bio_loop_report.jsonl"
LATEST_FILE = BIO_DIR / "reversibility_bio_loop_latest.json"


def now():
    return time.time()


def clamp(x, low=0.0, high=1.0):
    return max(low, min(high, float(x)))


def write_json(path, record):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(record, f, indent=2, ensure_ascii=False)


def write_jsonl(path, record):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


@dataclass
class BioLoopInput:
    identity_coordinate: str
    projection: str
    fruit: str
    expected_alignment: float = 0.75
    reality_alignment: float = 0.75
    perceived_threat: float = 0.20
    body_load: float = 0.25
    repeated_fruit_count: int = 1


@dataclass
class AmygdalaResult:
    salience: float
    threat: float
    status: str
    action: str


@dataclass
class HippocampusResult:
    projection_error: float
    memory_update_pressure: float
    status: str
    action: str


@dataclass
class HeartResult:
    coherence_load: float
    regulation_need: float
    status: str
    action: str


def amygdala_gate(state: BioLoopInput) -> AmygdalaResult:
    threat = clamp(state.perceived_threat)
    mismatch = abs(clamp(state.expected_alignment) - clamp(state.reality_alignment))
    salience = clamp((0.65 * threat) + (0.35 * mismatch))

    if salience >= 0.75:
        status = "HIGH_SALIENCE"
        action = "PAUSE_AND_PROTECT_ATTENTION"
    elif salience >= 0.45:
        status = "MODERATE_SALIENCE"
        action = "SLOW_DOWN_AND_VERIFY_FRUIT"
    else:
        status = "LOW_SALIENCE"
        action = "ALLOW_NORMAL_PROCESSING"

    return AmygdalaResult(
        salience=round(salience, 4),
        threat=round(threat, 4),
        status=status,
        action=action,
    )


def hippocampus_map_update(state: BioLoopInput) -> HippocampusResult:
    expected = clamp(state.expected_alignment)
    actual = clamp(state.reality_alignment)

    projection_error = clamp(abs(expected - actual))
    repetition = max(1, int(state.repeated_fruit_count))

    memory_update_pressure = clamp(projection_error * min(repetition / 5.0, 1.0))

    if projection_error >= 0.45 and repetition >= 3:
        status = "MAP_UPDATE_REQUIRED"
        action = "UPDATE_LONG_TERM_MAP_FROM_REPEATED_FRUIT"
    elif projection_error >= 0.25:
        status = "PROJECTION_UPDATE_REQUIRED"
        action = "UPDATE_SHORT_TERM_PROJECTION"
    else:
        status = "MAP_STABLE"
        action = "PRESERVE_MAP_AND_CONTINUE"

    return HippocampusResult(
        projection_error=round(projection_error, 4),
        memory_update_pressure=round(memory_update_pressure, 4),
        status=status,
        action=action,
    )


def heart_coherence_gate(state: BioLoopInput, amygdala: AmygdalaResult) -> HeartResult:
    body_load = clamp(state.body_load)
    salience = clamp(amygdala.salience)

    coherence_load = clamp((0.55 * body_load) + (0.45 * salience))
    regulation_need = coherence_load

    if coherence_load >= 0.75:
        status = "REGULATE_FIRST"
        action = "RESTORE_BREATH_RHYTHM_AND_DELAY_EXECUTION"
    elif coherence_load >= 0.45:
        status = "COHERENCE_ATTENTION"
        action = "SLOW_EXECUTION_AND_REDUCE_LOAD"
    else:
        status = "COHERENT"
        action = "ALLOW_ACTION"

    return HeartResult(
        coherence_load=round(coherence_load, 4),
        regulation_need=round(regulation_need, 4),
        status=status,
        action=action,
    )


def determine_loop_status(amygdala, hippocampus, heart):
    reasons = []

    if heart.status == "REGULATE_FIRST":
        reasons.append("Heart coherence gate requires regulation before execution.")
        return "RESTORE", "RESTORE_EMBODIED_COHERENCE", reasons

    if amygdala.status == "HIGH_SALIENCE":
        reasons.append("Amygdala salience gate requires attention protection.")
        return "ORIENT_FIRST", "VERIFY_FRUIT_BEFORE_ACTION", reasons

    if hippocampus.status == "MAP_UPDATE_REQUIRED":
        reasons.append("Repeated fruit requires long-term map update.")
        return "MAP_UPDATE", "UPDATE_MEMORY_MAP", reasons

    if hippocampus.status == "PROJECTION_UPDATE_REQUIRED":
        reasons.append("Fruit requires short-term projection update.")
        return "PROJECTION_UPDATE", "UPDATE_PROJECTION", reasons

    reasons.append("Projection, memory, and embodied coherence remain admissible.")
    return "EXECUTE", "ALLOW_LAWFUL_ACTION", reasons


def run_reversibility_loop(state: BioLoopInput):
    if not state.identity_coordinate:
        record = {
            "timestamp": now(),
            "status": "HALT",
            "action": "RESTORE_IDENTITY_COORDINATE",
            "reason": "Missing identity coordinate.",
            "identity_rule": "No I*, no lawful projection.",
        }
        write_jsonl(BIO_FILE, record)
        write_json(LATEST_FILE, record)
        return record

    amygdala = amygdala_gate(state)
    hippocampus = hippocampus_map_update(state)
    heart = heart_coherence_gate(state, amygdala)

    status, action, reasons = determine_loop_status(amygdala, hippocampus, heart)

    record = {
        "timestamp": now(),
        "identity_coordinate": state.identity_coordinate,
        "projection": state.projection,
        "fruit": state.fruit,
        "status": status,
        "action": action,
        "execution_allowed": status == "EXECUTE",
        "amygdala": asdict(amygdala),
        "hippocampus": asdict(hippocampus),
        "heart": asdict(heart),
        "expected_alignment": clamp(state.expected_alignment),
        "reality_alignment": clamp(state.reality_alignment),
        "repeated_fruit_count": max(1, int(state.repeated_fruit_count)),
        "reasons": reasons,
        "preservation_chain": "Identity -> Memory -> Projection -> Action",
        "correction_chain": "Reality -> Fruit -> Projection Update -> Memory Update -> Development",
        "reversibility_law": "Projection goes out. Fruit comes back. Reality closes the loop.",
        "memory_law": "Temporary fruit updates projection. Persistent fruit updates map.",
        "identity_rule": "I* remains invariant.",
        "jurisdiction": "reversibility bio loop",
    }

    write_jsonl(BIO_FILE, record)
    write_json(LATEST_FILE, record)

    return record


def print_report(record):
    print("\n==============================")
    print("REVERSIBILITY BIO LOOP 243")
    print("==============================")
    print("status            :", record["status"])
    print("action            :", record["action"])
    print("execution allowed :", record["execution_allowed"])
    print("projection        :", record["projection"])
    print("fruit             :", record["fruit"])

    print("\n--- AMYGDALA ---")
    for key, value in record["amygdala"].items():
        print(key + ":", value)

    print("\n--- HIPPOCAMPUS ---")
    for key, value in record["hippocampus"].items():
        print(key + ":", value)

    print("\n--- HEART ---")
    for key, value in record["heart"].items():
        print(key + ":", value)

    print("\n--- REASONS ---")
    for reason in record["reasons"]:
        print("-", reason)

    print("\nLAW:")
    print(record["reversibility_law"])
    print(record["memory_law"])
    print(record["identity_rule"])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--auto", action="store_true")
    parser.add_argument("--quiet", action="store_true")
    parser.add_argument("--projection", default="Proceed by current map.")
    parser.add_argument("--fruit", default="Reality returned stable fruit.")
    parser.add_argument("--expected", type=float, default=0.75)
    parser.add_argument("--reality", type=float, default=0.75)
    parser.add_argument("--threat", type=float, default=0.20)
    parser.add_argument("--body-load", type=float, default=0.25)
    parser.add_argument("--repeated", type=int, default=1)
    args = parser.parse_args()

    state = BioLoopInput(
        identity_coordinate="I*",
        projection=args.projection,
        fruit=args.fruit,
        expected_alignment=args.expected,
        reality_alignment=args.reality,
        perceived_threat=args.threat,
        body_load=args.body_load,
        repeated_fruit_count=args.repeated,
    )

    record = run_reversibility_loop(state)

    if args.quiet:
        print(record["status"])
    else:
        print_report(record)


if __name__ == "__main__":
    main()
