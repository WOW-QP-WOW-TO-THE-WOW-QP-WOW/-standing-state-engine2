# input_console_243.py
# Standing State 243 — Input Console Lens
#
# Purpose:
# Convert raw human input into typed life-intake routing.
#
# Law:
# Input may authorize attention.
# Input may not redefine identity.
# The map may guide navigation.
# The map is not the territory.
# Reality verifies the route.
# I* remains invariant.

import json
import time
import argparse
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
INTAKE_DIR = BASE_DIR / "intake"

if str(INTAKE_DIR) not in sys.path:
    sys.path.insert(0, str(INTAKE_DIR))

from intake.life_intake_console_243 import (
    LifeIntakeConsoleInput,
    InputType,
    life_intake_console,
)


INPUT_DIR = Path("sbp_input")
INPUT_FILE = INPUT_DIR / "input_console_report.jsonl"
LATEST_FILE = INPUT_DIR / "input_console_latest.json"


def now():
    return time.time()


def normalize(text):
    return " ".join(str(text).lower().split())


def detect_input_type(text):
    t = normalize(text)

    if any(x in t for x in ["health", "body", "sleep", "food", "pain", "energy", "fatigue"]):
        return InputType.HEALTH

    if any(x in t for x in ["relationship", "person", "friend", "family", "partner", "wife", "husband"]):
        return InputType.RELATIONSHIP

    if any(x in t for x in ["opportunity", "marketplace", "business", "offer", "client", "deal"]):
        return InputType.OPPORTUNITY

    if any(x in t for x in ["event", "happened", "situation", "incident", "meeting"]):
        return InputType.EVENT

    return InputType.DECISION


def classify_route(text):
    t = normalize(text)

    if any(x in t for x in ["new", "first", "unknown", "explore", "build", "create", "audit"]):
        return "UNKNOWN_ROUTE", "HIGH_CONSCIOUS_ATTENTION"

    if any(x in t for x in ["again", "return", "rerun", "continue", "repeat", "resume", "home"]):
        return "KNOWN_ROUTE", "MEMORY_ASSISTED_ATTENTION"

    if any(x in t for x in ["map", "gps", "route", "coordinate", "territory", "path"]):
        return "MAP_ROUTE", "OBSERVATION_ATTENTION"

    return "UNCLASSIFIED_ROUTE", "ORIENTING_ATTENTION"


def identity_risk(text):
    t = normalize(text)
    risks = [
        "redefine identity",
        "change i*",
        "replace identity",
        "state defines identity",
        "marketplace defines identity",
        "outcome determines identity",
    ]
    return [risk for risk in risks if risk in t]


def write_json(path, record):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(record, f, indent=2, ensure_ascii=False)


def write_jsonl(path, record):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


def input_console_lens(text, context="", identity_coordinate="I*"):
    risks = identity_risk(text)
    route_class, attention_mode = classify_route(text)
    input_type = detect_input_type(text)

    if risks:
        record = {
            "timestamp": now(),
            "raw_input": text,
            "context": context,
            "identity_coordinate": identity_coordinate,
            "status": "HALT",
            "admitted": False,
            "runtime_authorized": False,
            "input_type": input_type.value,
            "route_class": "INVALID_ROUTE",
            "attention_mode": "IDENTITY_PROTECTION",
            "recommended_path": "HALT -> I* Phase Lock Guardian",
            "reason": "Input contains identity-redefinition risk.",
            "identity_risks": risks,
            "lens_law": "Input may authorize attention. Input may not redefine identity.",
            "map_law": "The map may guide navigation. The map is not the territory.",
            "territory_law": "Reality verifies the route.",
            "identity_rule": "I* remains invariant.",
            "jurisdiction": "input console lens",
        }

        write_jsonl(INPUT_FILE, record)
        write_json(LATEST_FILE, record)
        return record

    result = life_intake_console(
        LifeIntakeConsoleInput(
            identity_coordinate=identity_coordinate,
            input_type=input_type,
            life_signal=text,
            context=context,
        )
    )

    record = {
        "timestamp": now(),
        "raw_input": text,
        "context": context,
        "identity_coordinate": identity_coordinate,
        "status": result.status.value,
        "admitted": result.admitted,
        "runtime_authorized": result.runtime_authorized,
        "input_type": result.input_type,
        "route_class": route_class,
        "attention_mode": attention_mode,
        "recommended_path": result.recommended_path,
        "reason": result.reason,
        "compression": result.compression,
        "lens_law": "Input Console classifies route and attention before life intake.",
        "intake_law": "Life Intake Console filters motion before runtime.",
        "map_law": "The map may guide navigation. The map is not the territory.",
        "territory_law": "Reality verifies the route.",
        "identity_rule": "I* remains invariant.",
        "jurisdiction": "input console lens",
    }

    write_jsonl(INPUT_FILE, record)
    write_json(LATEST_FILE, record)

    return record


def print_report(record):
    print("\n==============================")
    print("INPUT CONSOLE LENS 243")
    print("==============================")
    print("status             :", record["status"])
    print("input type         :", record["input_type"])
    print("admitted           :", record["admitted"])
    print("runtime authorized :", record["runtime_authorized"])
    print("route class        :", record["route_class"])
    print("attention mode     :", record["attention_mode"])
    print("recommended path   :", record["recommended_path"])
    print("reason             :", record["reason"])

    print("\nLAW:")
    print(record["identity_rule"])
    print(record["map_law"])
    print(record["territory_law"])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--auto", action="store_true")
    parser.add_argument("--quiet", action="store_true")
    parser.add_argument("--text", default="")
    parser.add_argument("--context", default="")
    args = parser.parse_args()

    if args.auto:
        text = args.text.strip() or "orient first"
        record = input_console_lens(text, context=args.context)

        if args.quiet:
            print(record["status"])
        else:
            print_report(record)

        return

    text = input("Input > ").strip()
    context = input("Context > ").strip()
    record = input_console_lens(text, context=context)
    print_report(record)


if __name__ == "__main__":
    main()
