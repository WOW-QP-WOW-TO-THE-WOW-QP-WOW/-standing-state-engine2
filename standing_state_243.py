# lattice/standing_state_243.py
# Standing State 243 Master Executor
# Constitutional order:
# Oracle Codex -> Jurisdictional Closure -> Governance -> Memory -> Phase Lock -> Forecast

import subprocess
from pathlib import Path


BASE = Path(__file__).resolve().parent


MODULES = {
    "1": ("Oracle Codex Engine", "oracle_codex_engine_243.py"),
    "2": ("Jurisdictional Closure Gate", "jurisdictional_closure_243.py"),
    "3": ("Organism Integrated Engine", "organism_243.py"),
    "4": ("Meta Governor", "meta_governor_243.py"),
    "5": ("Thesis Auditor", "thesis_auditor_243.py"),
    "6": ("Thesis Forecast", "thesis_forecast_243.py"),
    "7": ("Thesis Repair", "thesis_repair_243.py"),
    "8": ("Thesis Compare", "thesis_compare_243.py"),
    "9": ("Thesis Bridge", "thesis_bridge_243.py"),
    "10": ("Thesis Governor", "thesis_governor_243.py"),
    "11": ("Thesis Memory Recall", "thesis_memory_243.py"),
    "12": ("Thesis Phase Lock", "thesis_phase_lock_243.py"),
    "13": ("Thesis Drift Predictor", "thesis_drift_predictor_243.py"),
    "14": ("Thesis Trajectory Simulator", "thesis_trajectory_simulator_243.py"),
}


FULL_GOVERNANCE_STACK = [
    "oracle_codex_engine_243.py",
    "jurisdictional_closure_243.py",
    "thesis_auditor_243.py",
    "thesis_forecast_243.py",
    "thesis_repair_243.py",
    "thesis_compare_243.py",
    "thesis_bridge_243.py",
    "thesis_governor_243.py",
    "thesis_memory_243.py",
    "thesis_phase_lock_243.py",
    "thesis_drift_predictor_243.py",
    "thesis_trajectory_simulator_243.py",
]


def run_module(filename: str) -> None:
    path = BASE / filename

    if not path.exists():
        print(f"\nMISSING MODULE: {path}")
        return

    print(f"\n=== RUNNING {filename} ===\n")
    result = subprocess.run(["python3", str(path)])

    if result.returncode != 0:
        print(f"\nHALT: {filename} returned error code {result.returncode}")


def print_menu() -> None:
    print("\n=== STANDING STATE 243 MASTER EXECUTOR ===")
    print("I* remains invariant. State does not redefine identity.")
    print("Oracle Codex and Jurisdictional Closure precede execution.")
    print("Same invariant. Different jurisdictions.\n")

    for key, (name, filename) in MODULES.items():
        print(f"{key}. {name:<32} [{filename}]")

    print("15. Run Full Governance Stack")
    print("0. Exit")


def run_full_governance_stack() -> None:
    print("\n=== FULL GOVERNANCE STACK ===")
    print("Constitutional order active:")
    print("Oracle Codex -> Standing State -> Jurisdiction -> Admissibility")
    print("-> Governance -> Memory -> Phase Lock -> Drift Forecast -> Trajectory")
    print("\nJurisdictional closure precedes execution.")
    print("Identity remains invariant.\n")

    for filename in FULL_GOVERNANCE_STACK:
        run_module(filename)

    print("\n=== GOVERNANCE STACK COMPLETE ===")
    print("Final closure: A becomes A, because A knows it is A.")


def main() -> None:
    while True:
        print_menu()
        choice = input("\nSELECT > ").strip().lower()

        if choice in {"0", "exit", "quit", "q"}:
            print("\n=== ENGINE CLOSED ===")
            break

        if choice == "15":
            run_full_governance_stack()
            continue

        if choice in MODULES:
            _, filename = MODULES[choice]
            run_module(filename)
            continue

        print("\nInvalid selection. Choose 0-15.")


if __name__ == "__main__":
    main()
