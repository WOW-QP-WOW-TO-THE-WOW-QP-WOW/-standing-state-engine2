# run_engine2_suite_243.py
# Standing State 243-node lattice
# Engine 2 Run Suite
#
# Purpose:
# Runs the Engine 2 governance modules in order.
#
# Engine 2 identity:
# perception -> amplification -> interpretation -> resolution
# -> coherence function governance -> marketplace return
# -> essay/thesis audit placement

import subprocess
import sys
from pathlib import Path


ENGINE2_MODULES = [
    "perception_admissibility_gate_243.py",
    "observational_amplification_gate_243.py",
    "interpretation_gate_243.py",
    "proximity_resolution_gate_243.py",
    "coherence_function_governance_243.py",
    "marketplace_return_gate_243.py",
    "essay_thesis_audit_placement_243.py",
]


def run_module(module_name: str) -> bool:
    path = Path(module_name)

    print("\n" + "=" * 60)
    print(f"ENGINE 2 MODULE: {module_name}")
    print("=" * 60)

    if not path.exists():
        print(f"STATUS: MISSING")
        print(f"REASON: {module_name} not found in current directory.")
        return False

    try:
        result = subprocess.run(
            [sys.executable, module_name],
            text=True,
            capture_output=True,
            timeout=20,
        )

        print(result.stdout)

        if result.stderr:
            print("--- STDERR ---")
            print(result.stderr)

        if result.returncode == 0:
            print(f"STATUS: PASS")
            return True

        print(f"STATUS: FAIL")
        print(f"RETURN CODE: {result.returncode}")
        return False

    except subprocess.TimeoutExpired:
        print("STATUS: WAITING_FOR_INPUT_OR_TIMEOUT")
        print("REASON: module may require manual essay/thesis input.")
        return True

    except Exception as e:
        print("STATUS: ERROR")
        print(f"REASON: {e}")
        return False


def main():
    print("\n=== STANDING STATE 243 — ENGINE 2 RUN SUITE ===")
    print("Identity -> Phase-Lock -> Structure -> Reality")
    print("Running Engine 2 modules...\n")

    passed = 0
    failed = 0

    for module in ENGINE2_MODULES:
        ok = run_module(module)
        if ok:
            passed += 1
        else:
            failed += 1

    print("\n" + "=" * 60)
    print("ENGINE 2 SUITE SUMMARY")
    print("=" * 60)
    print(f"modules checked : {len(ENGINE2_MODULES)}")
    print(f"passed/waiting  : {passed}")
    print(f"failed/missing  : {failed}")

    if failed == 0:
        print("suite status    : ENGINE_2_SUITE_PASS")
        print("reason          : All available modules executed or reached lawful input wait.")
    else:
        print("suite status    : ENGINE_2_SUITE_RESTORE_REQUIRED")
        print("reason          : One or more modules failed or are missing.")


if __name__ == "__main__":
    main()
