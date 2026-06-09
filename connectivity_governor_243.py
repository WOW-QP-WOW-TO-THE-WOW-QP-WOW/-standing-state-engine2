# connectivity_governor_243.py
# Standing State 243 — Connectivity Governor
#
# Purpose:
# Detect connectivity route state, classify Wi-Fi/cellular readiness,
# avoid blind retry loops, and write a latest JSON signal for actuator binding.
#
# Refinement:
# DNS failure must not be inferred from missing shell tools.
# DNS is verified through Python socket resolution.
#
# Law:
# Connectivity may affect execution path.
# Connectivity may not redefine identity.
# The map may guide navigation.
# The map is not the territory.
# Reality verifies the route.
# I* remains invariant.

import json
import time
import socket
import argparse
import subprocess
from pathlib import Path


CONNECTIVITY_DIR = Path("sbp_connectivity")
CONNECTIVITY_FILE = CONNECTIVITY_DIR / "connectivity_governor_report.jsonl"
LATEST_FILE = CONNECTIVITY_DIR / "connectivity_governor_latest.json"


IP_TEST_HOSTS = [
    "1.1.1.1",
    "8.8.8.8",
]

DNS_TEST_HOSTS = [
    "cloudflare.com",
    "google.com",
]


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


def run_command(command, timeout=4):
    try:
        result = subprocess.run(
            command,
            text=True,
            capture_output=True,
            timeout=timeout,
        )

        return {
            "ok": result.returncode == 0,
            "returncode": result.returncode,
            "stdout": result.stdout[-500:],
            "stderr": result.stderr[-500:],
            "probe_error": False,
        }

    except subprocess.TimeoutExpired:
        return {
            "ok": False,
            "returncode": None,
            "stdout": "",
            "stderr": "TIMEOUT",
            "probe_error": True,
        }

    except Exception as exc:
        return {
            "ok": False,
            "returncode": None,
            "stdout": "",
            "stderr": str(exc),
            "probe_error": True,
        }


def ping_host(host):
    return run_command(["ping", "-c", "1", "-W", "2", host], timeout=4)


def check_dns(host):
    try:
        resolved_ip = socket.gethostbyname(host)

        return {
            "ok": True,
            "returncode": 0,
            "stdout": f"{host} -> {resolved_ip}",
            "stderr": "",
            "probe_error": False,
            "resolved_ip": resolved_ip,
        }

    except socket.gaierror as exc:
        return {
            "ok": False,
            "returncode": None,
            "stdout": "",
            "stderr": f"DNS_LOOKUP_FAILED: {exc}",
            "probe_error": False,
            "resolved_ip": "",
        }

    except Exception as exc:
        return {
            "ok": False,
            "returncode": None,
            "stdout": "",
            "stderr": f"DNS_PROBE_ERROR: {exc}",
            "probe_error": True,
            "resolved_ip": "",
        }


def classify_connectivity(ip_success, dns_success, ip_probe_errors, dns_probe_errors):
    ip_ready = ip_success > 0
    dns_ready = dns_success > 0

    if ip_ready and dns_ready:
        return {
            "status": "ONLINE",
            "action": "ALLOW_NETWORK_EXECUTION",
            "runtime_authorized": True,
            "route_class": "NETWORK_ROUTE_READY",
            "reason": "IP route and DNS route are both verified.",
        }

    if ip_ready and dns_probe_errors > 0 and dns_success == 0:
        return {
            "status": "DNS_UNVERIFIED",
            "action": "ALLOW_IP_ROUTE_WITH_DNS_OBSERVATION",
            "runtime_authorized": True,
            "route_class": "DNS_MEASUREMENT_UNCERTAIN",
            "reason": "IP route is verified, but DNS verification encountered probe uncertainty.",
        }

    if ip_ready and not dns_ready:
        return {
            "status": "DNS_RESTORE",
            "action": "ALLOW_IP_ONLY_AND_RESTORE_DNS",
            "runtime_authorized": True,
            "route_class": "PARTIAL_NETWORK_ROUTE",
            "reason": "IP route is available, but DNS lookup failed and requires restoration.",
        }

    if not ip_ready and dns_ready:
        return {
            "status": "ROUTE_UNSTABLE",
            "action": "VERIFY_ROUTE_BEFORE_NETWORK_EXECUTION",
            "runtime_authorized": False,
            "route_class": "UNSTABLE_NETWORK_ROUTE",
            "reason": "DNS resolves, but direct IP route did not verify.",
        }

    if ip_probe_errors > 0 and not ip_ready:
        return {
            "status": "ROUTE_UNVERIFIED",
            "action": "RESTORE_CONNECTIVITY_PROBES",
            "runtime_authorized": False,
            "route_class": "MEASUREMENT_UNCERTAIN",
            "reason": "Connectivity probes failed before route state could be verified.",
        }

    return {
        "status": "OFFLINE",
        "action": "HALT_NETWORK_DEPENDENT_EXECUTION",
        "runtime_authorized": False,
        "route_class": "NO_NETWORK_ROUTE",
        "reason": "No verified IP or DNS route is available.",
    }


def collect_connectivity():
    ip_results = {}
    dns_results = {}

    for host in IP_TEST_HOSTS:
        ip_results[host] = ping_host(host)

    for host in DNS_TEST_HOSTS:
        dns_results[host] = check_dns(host)

    ip_success = sum(1 for item in ip_results.values() if item["ok"])
    dns_success = sum(1 for item in dns_results.values() if item["ok"])

    ip_probe_errors = sum(1 for item in ip_results.values() if item.get("probe_error"))
    dns_probe_errors = sum(1 for item in dns_results.values() if item.get("probe_error"))

    classification = classify_connectivity(
        ip_success=ip_success,
        dns_success=dns_success,
        ip_probe_errors=ip_probe_errors,
        dns_probe_errors=dns_probe_errors,
    )

    record = {
        "timestamp": now(),
        **classification,
        "ip_ready": ip_success > 0,
        "dns_ready": dns_success > 0,
        "ip_success": ip_success,
        "dns_success": dns_success,
        "ip_probe_errors": ip_probe_errors,
        "dns_probe_errors": dns_probe_errors,
        "ip_results": ip_results,
        "dns_results": dns_results,
        "restoration_ladder": [
            "DETECT",
            "VERIFY_IP_ROUTE",
            "VERIFY_DNS_ROUTE",
            "DISTINGUISH_ROUTE_FAILURE_FROM_PROBE_FAILURE",
            "SWITCH_PATH_IF_AVAILABLE",
            "RESTORE_OR_HALT_NETWORK_DEPENDENT_EXECUTION",
        ],
        "connectivity_law": "Connectivity may affect execution path. Connectivity may not redefine identity.",
        "retry_law": "No blind retry loops. Failed routes must restore or halt.",
        "map_law": "The map may guide navigation. The map is not the territory.",
        "territory_law": "Reality verifies the route.",
        "identity_rule": "I* remains invariant.",
        "jurisdiction": "connectivity governor",
    }

    return record


def run_governor():
    record = collect_connectivity()
    write_jsonl(CONNECTIVITY_FILE, record)
    write_json(LATEST_FILE, record)
    return record


def print_report(record):
    print("\n==============================")
    print("CONNECTIVITY GOVERNOR 243")
    print("==============================")
    print("status              :", record["status"])
    print("action              :", record["action"])
    print("runtime authorized  :", record["runtime_authorized"])
    print("route class         :", record["route_class"])
    print("ip ready            :", record["ip_ready"])
    print("dns ready           :", record["dns_ready"])
    print("ip success          :", record["ip_success"])
    print("dns success         :", record["dns_success"])
    print("ip probe errors     :", record["ip_probe_errors"])
    print("dns probe errors    :", record["dns_probe_errors"])
    print("reason              :", record["reason"])

    print("\n--- DNS RESULTS ---")
    for host, result in record["dns_results"].items():
        print("-", host, "=>", "PASS" if result["ok"] else "FAIL", "|", result["stderr"] or result["stdout"])

    print("\n--- RESTORATION LADDER ---")
    for step in record["restoration_ladder"]:
        print("-", step)

    print("\nLAW:")
    print(record["connectivity_law"])
    print(record["retry_law"])
    print(record["map_law"])
    print(record["territory_law"])
    print(record["identity_rule"])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--auto", action="store_true")
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args()

    record = run_governor()

    if args.quiet:
        print(record["status"])
    else:
        print_report(record)


if __name__ == "__main__":
    main()
