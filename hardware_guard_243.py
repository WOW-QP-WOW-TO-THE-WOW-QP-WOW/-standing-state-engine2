# hardware_guard_243.py
# Standing State 243 — Hardware Guard
# Dual-mode organ:
# - manual mode: human menu
# - autonomous mode: runner-safe, no waiting
#
# Law:
# Survivability precedes optimization.
# The first principle is arriving alive.
#
# Specialization:
# This module only evaluates hardware execution safety.
# It does not run the lattice.
# It does not schedule workload.
# It does not redefine identity.

import os
import json
import time
import shutil
import argparse
import subprocess
from pathlib import Path


GUARD_DIR = Path("sbp_hardware")
GUARD_FILE = GUARD_DIR / "hardware_guard_report.jsonl"
LATEST_FILE = GUARD_DIR / "hardware_guard_latest.json"


def now():
    return time.time()


def write_jsonl(path, record):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


def write_latest(path, record):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(record, f, indent=2, ensure_ascii=False)


def safe_float(value, default=-1.0):
    try:
        return float(value)
    except Exception:
        return default


def read_file(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read().strip()
    except Exception:
        return ""


def get_battery_level():
    battery_paths = [
        "/sys/class/power_supply/battery/capacity",
        "/sys/class/power_supply/BAT0/capacity",
        "/sys/class/power_supply/maxfg/capacity",
    ]

    for path in battery_paths:
        value = read_file(path)
        if value:
            battery = safe_float(value)
            if 0 <= battery <= 100:
                return battery

    try:
        result = subprocess.check_output(
            ["termux-battery-status"],
            text=True,
            timeout=3,
        )
        data = json.loads(result)
        battery = safe_float(data.get("percentage", -1))
        if 0 <= battery <= 100:
            return battery
    except Exception:
        pass

    return -1.0


def get_charging_state():
    try:
        result = subprocess.check_output(
            ["termux-battery-status"],
            text=True,
            timeout=3,
        )
        data = json.loads(result)
        status = str(data.get("status", "")).upper()
        return status in ["CHARGING", "FULL"]
    except Exception:
        pass

    status_paths = [
        "/sys/class/power_supply/battery/status",
        "/sys/class/power_supply/BAT0/status",
    ]

    for path in status_paths:
        status = read_file(path).upper()
        if status in ["CHARGING", "FULL"]:
            return True

    return False


def get_thermal_celsius():
    root = Path("/sys/class/thermal")
    temps = []

    if root.exists():
        for temp_file in root.glob("thermal_zone*/temp"):
            raw = read_file(temp_file)
            temp = safe_float(raw)

            if temp <= 0:
                continue

            if temp > 1000:
                temp = temp / 1000.0

            if 10 <= temp <= 120:
                temps.append(temp)

    if not temps:
        return -1.0

    return round(max(temps), 2)


def get_storage_free_mb(path="."):
    try:
        usage = shutil.disk_usage(path)
        return round(usage.free / (1024 * 1024), 2)
    except Exception:
        return -1.0


def get_memory_available_mb():
    meminfo = read_file("/proc/meminfo")

    for line in meminfo.splitlines():
        if line.startswith("MemAvailable:"):
            parts = line.split()
            if len(parts) >= 2:
                return round(safe_float(parts[1]) / 1024.0, 2)

    return -1.0


def get_load_average():
    try:
        one, five, fifteen = os.getloadavg()
        return round(one, 2), round(five, 2), round(fifteen, 2)
    except Exception:
        return -1.0, -1.0, -1.0


def get_cpu_count():
    return os.cpu_count() or 1


def classify_hardware(
    battery_level,
    charging,
    thermal_celsius,
    storage_free_mb,
    memory_available_mb,
    load_one,
    cpu_count,
):
    heat_risk = 0.0
    battery_risk = 0.0
    storage_risk = 0.0
    memory_risk = 0.0
    load_risk = 0.0

    if thermal_celsius < 0:
        heat_risk = 0.25
    elif thermal_celsius >= 45:
        heat_risk = 1.0
    elif thermal_celsius >= 40:
        heat_risk = 0.65
    elif thermal_celsius >= 36:
        heat_risk = 0.35

    if battery_level < 0:
        battery_risk = 0.20
    elif battery_level <= 5:
        battery_risk = 1.0
    elif battery_level <= 15:
        battery_risk = 0.85
    elif battery_level <= 30:
        battery_risk = 0.50

    if charging and battery_level > 15:
        battery_risk = max(0.0, battery_risk - 0.20)

    if storage_free_mb < 0:
        storage_risk = 0.20
    elif storage_free_mb <= 250:
        storage_risk = 1.0
    elif storage_free_mb <= 750:
        storage_risk = 0.65
    elif storage_free_mb <= 1500:
        storage_risk = 0.35

    if memory_available_mb < 0:
        memory_risk = 0.20
    elif memory_available_mb <= 250:
        memory_risk = 1.0
    elif memory_available_mb <= 600:
        memory_risk = 0.65
    elif memory_available_mb <= 1200:
        memory_risk = 0.35

    if load_one < 0:
        load_risk = 0.20
    else:
        load_ratio = load_one / max(1, cpu_count)

        if load_ratio >= 1.5:
            load_risk = 1.0
        elif load_ratio >= 1.0:
            load_risk = 0.65
        elif load_ratio >= 0.70:
            load_risk = 0.35

    hardware_risk = round(
        0.30 * heat_risk
        + 0.25 * memory_risk
        + 0.25 * battery_risk
        + 0.10 * storage_risk
        + 0.10 * load_risk,
        4,
    )

    if heat_risk >= 1.0:
        status = "HALT_COMPUTE"
        action = "SAVE_STATE_AND_STOP"
        reason = "Critical heat threatens continuity. Arriving alive outranks optimization."

    elif memory_risk >= 1.0:
        status = "HALT_COMPUTE"
        action = "SAVE_STATE_AND_STOP"
        reason = "Critical memory pressure threatens continuity."

    elif battery_level >= 0 and battery_level <= 5:
        status = "HALT_COMPUTE"
        action = "SAVE_STATE_AND_STOP"
        reason = "Critical battery level. Preserve lawful arrival."

    elif battery_level >= 0 and battery_level <= 15:
        status = "THROTTLE"
        action = "LIMIT_TO_LIGHT_MODULES"
        reason = "Low battery detected. Reserve energy for lawful arrival."

    elif battery_level >= 0 and battery_level <= 30:
        status = "LIMITED_EXECUTION"
        action = "REDUCE_SIMULATION_LOAD"
        reason = "Moderate battery level. Heavy execution temporarily constrained."

    elif hardware_risk >= 0.70:
        status = "REST_PHONE"
        action = "PRESERVE_STATE_AND_REST"
        reason = "Hardware risk is high. Preserve continuity before computation."

    elif hardware_risk >= 0.40:
        status = "THROTTLE"
        action = "LIMIT_HEAVY_MODULES"
        reason = "Hardware pressure rising. Reduce execution intensity."

    else:
        status = "FULL_EXECUTION"
        action = "ALLOW_NORMAL_EXECUTION"
        reason = "Hardware substrate can presently support execution."

    return {
        "heat_risk": round(heat_risk, 4),
        "battery_risk": round(battery_risk, 4),
        "storage_risk": round(storage_risk, 4),
        "memory_risk": round(memory_risk, 4),
        "load_risk": round(load_risk, 4),
        "hardware_risk": hardware_risk,
        "status": status,
        "action": action,
        "reason": reason,
    }


def collect_hardware_record():
    battery = get_battery_level()
    charging = get_charging_state()
    thermal = get_thermal_celsius()
    storage = get_storage_free_mb(".")
    memory = get_memory_available_mb()
    load_one, load_five, load_fifteen = get_load_average()
    cpu_count = get_cpu_count()

    result = classify_hardware(
        battery,
        charging,
        thermal,
        storage,
        memory,
        load_one,
        cpu_count,
    )

    return {
        "timestamp": now(),
        "battery_level": battery,
        "charging": charging,
        "thermal_celsius": thermal,
        "storage_free_mb": storage,
        "memory_available_mb": memory,
        "load_one": load_one,
        "load_five": load_five,
        "load_fifteen": load_fifteen,
        "cpu_count": cpu_count,
        **result,
        "hardware_law": "Survivability precedes optimization.",
        "arrival_rule": "The first principle is arriving alive.",
        "identity_rule": "I* remains invariant. Hardware limits may throttle execution.",
        "organ_mode": "AUTO_OR_MANUAL",
        "jurisdiction": "hardware substrate guard",
    }


def run_guard(auto=False, quiet=False):
    record = collect_hardware_record()
    write_jsonl(GUARD_FILE, record)
    write_latest(LATEST_FILE, record)

    if not quiet:
        print_report(record)

    return record


def print_report(record):
    print("\n==============================")
    print("HARDWARE GUARD 243")
    print("==============================")
    print("battery level:", record["battery_level"])
    print("charging:", record["charging"])
    print("thermal celsius:", record["thermal_celsius"])
    print("storage free MB:", record["storage_free_mb"])
    print("memory available MB:", record["memory_available_mb"])
    print("load avg 1m:", record["load_one"])
    print("cpu count:", record["cpu_count"])

    print("\n--- RISK ---")
    print("heat risk:", record["heat_risk"])
    print("battery risk:", record["battery_risk"])
    print("storage risk:", record["storage_risk"])
    print("memory risk:", record["memory_risk"])
    print("load risk:", record["load_risk"])
    print("hardware risk:", record["hardware_risk"])

    print("\n--- VERDICT ---")
    print("status:", record["status"])
    print("action:", record["action"])
    print("reason:", record["reason"])

    print("\nHARDWARE LAW:")
    print("Survivability precedes optimization.")
    print("The first principle is arriving alive.")
    print("The phone substrate may throttle execution.")
    print("The phone substrate may not redefine identity.")
    print("I* remains invariant.")


def summarize():
    if not GUARD_FILE.exists():
        print("\nNo hardware guard records found.")
        return

    records = []

    with GUARD_FILE.open("r", encoding="utf-8") as f:
        for line in f:
            try:
                records.append(json.loads(line))
            except Exception:
                continue

    print("\n==============================")
    print("HARDWARE GUARD SUMMARY")
    print("==============================")
    print("records:", len(records))

    counts = {}

    for record in records:
        status = record.get("status", "UNKNOWN")
        counts[status] = counts.get(status, 0) + 1

    for key in [
        "FULL_EXECUTION",
        "LIMITED_EXECUTION",
        "THROTTLE",
        "REST_PHONE",
        "HALT_COMPUTE",
    ]:
        print(key + ":", counts.get(key, 0))

    print("\n--- RECENT ---")
    for record in records[-5:]:
        print("\nstatus:", record.get("status"))
        print("risk:", record.get("hardware_risk"))
        print("battery:", record.get("battery_level"))
        print("charging:", record.get("charging"))
        print("thermal:", record.get("thermal_celsius"))
        print("memory MB:", record.get("memory_available_mb"))
        print("reason:", record.get("reason"))


def demo_manual():
    print("\n==============================")
    print("HARDWARE GUARD DEMO")
    print("==============================")
    print("1. Cool phone")
    print("2. Warm phone")
    print("3. Hot phone")
    print("4. Low memory")
    print("5. Low battery")
    print("6. Critical battery")
    print("7. Charging and cool")

    choice = input("Select > ").strip()

    scenarios = {
        "1": (80, False, 32, 10000, 3000, 1.0, 8),
        "2": (65, False, 39, 6000, 1500, 4.0, 8),
        "3": (55, False, 46, 6000, 1200, 6.0, 8),
        "4": (70, False, 35, 5000, 180, 3.0, 8),
        "5": (8, False, 34, 5000, 1500, 2.0, 8),
        "6": (4, False, 34, 5000, 1500, 2.0, 8),
        "7": (90, True, 32, 10000, 3000, 1.0, 8),
    }

    data = scenarios.get(choice)

    if not data:
        print("Invalid selection.")
        return

    battery, charging, thermal, storage, memory, load_one, cpu_count = data

    result = classify_hardware(
        battery,
        charging,
        thermal,
        storage,
        memory,
        load_one,
        cpu_count,
    )

    record = {
        "timestamp": now(),
        "battery_level": battery,
        "charging": charging,
        "thermal_celsius": thermal,
        "storage_free_mb": storage,
        "memory_available_mb": memory,
        "load_one": load_one,
        "load_five": load_one,
        "load_fifteen": load_one,
        "cpu_count": cpu_count,
        **result,
        "hardware_law": "Survivability precedes optimization.",
        "arrival_rule": "The first principle is arriving alive.",
        "identity_rule": "I* remains invariant. Hardware limits may throttle execution.",
        "organ_mode": "MANUAL_DEMO",
        "jurisdiction": "hardware substrate guard",
    }

    write_jsonl(GUARD_FILE, record)
    write_latest(LATEST_FILE, record)
    print_report(record)


def manual_menu():
    while True:
        print("\n==============================")
        print("STANDING STATE HARDWARE GUARD")
        print("==============================")
        print("1. Run hardware guard")
        print("2. Summary")
        print("3. Demo scenarios")
        print("4. Exit")

        choice = input("Select > ").strip()

        if choice == "1":
            run_guard(auto=False, quiet=False)
        elif choice == "2":
            summarize()
        elif choice == "3":
            demo_manual()
        elif choice == "4":
            print("Hardware guard closed.")
            break
        else:
            print("Invalid selection.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--auto", action="store_true", help="Run once without menu.")
    parser.add_argument("--quiet", action="store_true", help="Suppress report output.")
    args = parser.parse_args()

    if args.auto:
        record = run_guard(auto=True, quiet=args.quiet)

        if args.quiet:
            print(record["status"])

        return

    manual_menu()


if __name__ == "__main__":
    main()
