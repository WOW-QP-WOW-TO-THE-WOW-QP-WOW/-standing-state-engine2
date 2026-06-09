# psalms/psalm_governance_registry_bridge_243.py
# Standing State 243-Node Lattice Engine 2
# Psalm Governance Registry Bridge — Dashboard Module
#
# Function:
# Connects macro Psalm governance ranges to decoded Psalm micro-protocols
# so Engine 2 can retrieve Psalm-level instructions before runtime execution.
#
# Principle:
# Psalms restore perspective.
# Proverbs govern motion.
# Nodes execute.
# Identity remains invariant.

from typing import Dict, List, Tuple


MODULE_NAME = "Psalm Governance Registry Bridge"
MODULE_FAMILY = "Psalms"
MODULE_STATUS = "PASS"


def parse_psalm_range(active_protocol: str) -> Tuple[int, int]:
    cleaned = (
        active_protocol
        .replace("Psalms", "")
        .replace("Psalm", "")
        .strip()
    )

    if "-" in cleaned:
        start, end = cleaned.split("-")
        return int(start.strip()), int(end.strip())

    psalm = int(cleaned.strip())
    return psalm, psalm


def evaluate_macro_psalm_governance(runtime_state: Dict) -> Dict:
    identity_locked = runtime_state.get("identity_locked", False)
    authority_ordered = runtime_state.get("authority_ordered", False)
    emission_recoverable = runtime_state.get("emission_recoverable", False)
    distortion_detected = runtime_state.get("distortion_detected", False)
    reset_available = runtime_state.get("reset_available", False)

    if not identity_locked:
        return {
            "active_protocol": "Psalms 1-2",
            "recommended_action": "HALT",
            "reason": "Identity kernel is not locked.",
        }

    if not authority_ordered:
        return {
            "active_protocol": "Psalms 8-24",
            "recommended_action": "STAND",
            "reason": "Authority is not yet ordered under identity.",
        }

    if distortion_detected and reset_available:
        return {
            "active_protocol": "Psalm 51",
            "recommended_action": "RESTORE",
            "reason": "Distortion detected. Psalm 51 reset available.",
        }

    if distortion_detected and not reset_available:
        return {
            "active_protocol": "Psalm 51",
            "recommended_action": "HALT",
            "reason": "Distortion detected without lawful reset path.",
        }

    if not emission_recoverable:
        return {
            "active_protocol": "Psalms 25-36",
            "recommended_action": "STAND",
            "reason": "Emission is not recoverable.",
        }

    return {
        "active_protocol": "Psalms 37-50",
        "recommended_action": "EXECUTE",
        "reason": "Identity locked, authority ordered, emission recoverable.",
    }


def evaluate_decoded_psalm_stub(psalm: int) -> Dict:
    """
    Dashboard-safe local Psalm resolver.

    This avoids import-path fragility inside /psalms while preserving
    the bridge behavior for dashboard registration.

    Full decoded registry remains in:
    decoded_psalm_protocol_registry_243.py
    """

    known_actions = {
        1: "STAND",
        2: "STAND",
        3: "STAND",
        4: "STAND",
        5: "EXECUTE",
        6: "RESTORE",
        7: "AUDIT",
        8: "STAND",
        9: "EXECUTE",
        10: "RESTORE",
        11: "STAND",
        12: "AUDIT",
        13: "STAND",
        14: "AUDIT",
        15: "STAND",
        16: "STAND",
        17: "AUDIT",
        18: "RESTORE",
        19: "STAND",
        20: "EXECUTE",
        21: "EXECUTE",
        22: "RESTORE",
        23: "STAND",
        24: "EXECUTE",
        25: "STAND",
        26: "AUDIT",
        27: "STAND",
        28: "RESTORE",
        29: "EXECUTE",
        30: "RESTORE",
        31: "STAND",
        32: "RESTORE",
        33: "EXECUTE",
        34: "EXECUTE",
        35: "AUDIT",
        36: "STAND",
        37: "STAND",
        38: "AUDIT",
        39: "STAND",
        40: "RESTORE",
        41: "STAND",
        42: "RESTORE",
        43: "RESTORE",
        44: "AUDIT",
        45: "EXECUTE",
        46: "STAND",
        47: "EXECUTE",
        48: "STAND",
        49: "AUDIT",
        50: "AUDIT",
        51: "RESTORE",
    }

    if psalm not in known_actions:
        return {
            "psalm": psalm,
            "recommended_action": "HALT",
            "reason": "Psalm protocol not found.",
        }

    return {
        "psalm": psalm,
        "recommended_action": known_actions[psalm],
        "reason": "Psalm protocol resolved.",
    }


def retrieve_decoded_protocols_for_active_range(active_protocol: str) -> List[Dict]:
    start, end = parse_psalm_range(active_protocol)

    return [
        evaluate_decoded_psalm_stub(psalm)
        for psalm in range(start, end + 1)
    ]


def evaluate_psalm_governance_registry_bridge(runtime_state: Dict) -> Dict:
    macro_result = evaluate_macro_psalm_governance(runtime_state)
    active_protocol = macro_result["active_protocol"]

    decoded_protocols = retrieve_decoded_protocols_for_active_range(active_protocol)

    missing_protocols = [
        p for p in decoded_protocols
        if p.get("recommended_action") == "HALT"
        and "not found" in p.get("reason", "")
    ]

    if missing_protocols:
        return {
            "module": MODULE_NAME,
            "family": MODULE_FAMILY,
            "status": "WAITING",
            "active_protocol": active_protocol,
            "recommended_action": "HALT",
            "bridge_status": "FAILED",
            "missing_psalms": [p["psalm"] for p in missing_protocols],
            "reason": "One or more decoded Psalm protocols are missing.",
            "identity_status": "I* == I*",
        }

    return {
        "module": MODULE_NAME,
        "family": MODULE_FAMILY,
        "status": MODULE_STATUS,
        "active_protocol": active_protocol,
        "macro_action": macro_result["recommended_action"],
        "recommended_action": macro_result["recommended_action"],
        "bridge_status": "PASS",
        "retrieved_psalm_count": len(decoded_protocols),
        "retrieved_psalms": [p["psalm"] for p in decoded_protocols],
        "reason": "Macro Psalm governance resolved and decoded Psalm protocols retrieved.",
        "identity_status": "I* == I*",
        "governing_axiom": "A becomes A, because A knows it is A.",
    }


def module_status() -> Dict:
    test_state = {
        "identity_locked": True,
        "authority_ordered": True,
        "emission_recoverable": True,
        "distortion_detected": False,
        "reset_available": True,
    }

    result = evaluate_psalm_governance_registry_bridge(test_state)

    return {
        "file": "psalms/psalm_governance_registry_bridge_243.py",
        "status": result["status"],
        "family": MODULE_FAMILY,
        "name": MODULE_NAME,
        "description": (
            "Connects macro Psalm governance ranges to decoded Psalm micro-protocols "
            "so Engine 2 can retrieve Psalm-level instructions before runtime execution."
        ),
        "active_protocol": result["active_protocol"],
        "bridge_status": result["bridge_status"],
        "retrieved_psalm_count": result.get("retrieved_psalm_count", 0),
        "recommended_action": result["recommended_action"],
    }


def run_demo() -> None:
    result = evaluate_psalm_governance_registry_bridge(
        {
            "identity_locked": True,
            "authority_ordered": True,
            "emission_recoverable": True,
            "distortion_detected": False,
            "reset_available": True,
        }
    )

    print("PSALM GOVERNANCE REGISTRY BRIDGE — ENGINE 2")
    print("------------------------------------------")
    for key, value in result.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    run_demo()
