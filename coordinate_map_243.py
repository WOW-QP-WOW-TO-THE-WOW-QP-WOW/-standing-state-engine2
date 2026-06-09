# coordinate_map_243.py
# Standing State 243 — Coordinate Map
#
# Purpose:
# Maintain navigational map without confusing map for territory.
#
# Law:
# The map may guide navigation.
# The map is not the territory.
# Reality verifies the route.
# I* remains invariant.

import json
import time
import argparse
from pathlib import Path


MAP_DIR = Path("sbp_map")
MAP_FILE = MAP_DIR / "coordinate_map_report.jsonl"
LATEST_FILE = MAP_DIR / "coordinate_map_latest.json"


ROUTES = {
    "INPUT": ["input_console_243.py", "engine2_actuator_binding_243.py", "run_governance_stack_243.py"],
    "CONNECTIVITY": ["connectivity_governor_243.py", "engine2_actuator_binding_243.py", "run_governance_stack_243.py"],
    "CONTINUITY": ["hardware_guard_243.py", "execution_scheduler_243.py", "thesis_memory_243.py"],
    "RESTORE": ["jurisdictional_closure_243.py", "k_auto_governance.py", "engine2_phase_locked_maintenance.py"],
}


def now():
    return time.time()


def write_json(path, record):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(record, f, indent=2, ensure_ascii=False)


def write_jsonl(path, record):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


def build_map(route_name="INPUT"):
    route_name = route_name.upper()
    route = ROUTES.get(route_name, ROUTES["INPUT"])

    record = {
        "timestamp": now(),
        "route_name": route_name,
        "route": route,
        "status": "MAP_AVAILABLE",
        "action": "GUIDE_NAVIGATION",
        "reason": "Coordinate map provides route structure; reality must verify execution.",
        "map_law": "The map may guide navigation. The map is not the territory.",
        "territory_law": "Reality verifies the route.",
        "identity_rule": "I* remains invariant.",
        "jurisdiction": "coordinate map",
    }

    write_jsonl(MAP_FILE, record)
    write_json(LATEST_FILE, record)

    return record


def print_report(record):
    print("\n==============================")
    print("COORDINATE MAP 243")
    print("==============================")
    print("route name:", record["route_name"])
    print("status    :", record["status"])
    print("action    :", record["action"])
    print("reason    :", record["reason"])

    print("\n--- ROUTE ---")
    for item in record["route"]:
        print("-", item)

    print("\nLAW:")
    print(record["map_law"])
    print(record["territory_law"])
    print(record["identity_rule"])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--auto", action="store_true")
    parser.add_argument("--route", default="INPUT")
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args()

    record = build_map(args.route)

    if args.quiet:
        print(record["status"])
    else:
        print_report(record)


if __name__ == "__main__":
    main()
