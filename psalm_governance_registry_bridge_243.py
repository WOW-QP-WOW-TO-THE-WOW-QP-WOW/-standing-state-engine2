# psalm_governance_registry_bridge_243.py
# Standing State 243-Node Lattice Engine 2
# Bridge Layer: Macro Psalm Governance → Micro Decoded Psalm Registry
#
# Function:
# Connects active Psalm ranges from psalm_governance_protocol_243.py
# to individual decoded Psalm protocol objects from decoded_psalm_protocol_registry_243.py.
#
# Principle:
# Macro layer selects the governance range.
# Micro layer retrieves the Psalm-level instructions.
# Nodes execute only after governance resolves.

from typing import Dict, List, Tuple

from psalm_governance_protocol_243 import evaluate_psalm_governance_state
from decoded_psalm_protocol_registry_243 import evaluate_decoded_psalm


def parse_psalm_range(active_protocol: str) -> Tuple[int, int]:
    """
    Converts strings like:
    - 'Psalm 51'
    - 'Psalms 37-50'
    - 'Psalms 1-2'

    into numeric ranges.
    """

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


def retrieve_decoded_protocols_for_active_range(active_protocol: str) -> List[Dict]:
    start, end = parse_psalm_range(active_protocol)

    protocols = []
    for psalm in range(start, end + 1):
        protocols.append(evaluate_decoded_psalm(psalm))

    return protocols


def evaluate_engine2_with_psalm_bridge(runtime_state: Dict) -> Dict:
    macro_result = evaluate_psalm_governance_state(runtime_state)
    active_protocol = macro_result.get("active_protocol")

    decoded_protocols = retrieve_decoded_protocols_for_active_range(active_protocol)

    missing_protocols = [
        p for p in decoded_protocols
        if p.get("recommended_action") == "HALT"
        and "not found" in p.get("reason", "")
    ]

    if missing_protocols:
        return {
            "engine": "ENGINE_2",
            "layer": "PSALM_GOVERNANCE_REGISTRY_BRIDGE_243",
            "macro_action": macro_result.get("recommended_action"),
            "active_protocol": active_protocol,
            "bridge_status": "FAILED",
            "recommended_action": "HALT",
            "reason": "One or more decoded Psalm protocols are missing.",
            "missing_psalms": [p["psalm"] for p in missing_protocols],
            "identity_status": "I* == I*",
        }

    return {
        "engine": "ENGINE_2",
        "layer": "PSALM_GOVERNANCE_REGISTRY_BRIDGE_243",
        "macro_action": macro_result.get("recommended_action"),
        "active_protocol": active_protocol,
        "bridge_status": "PASS",
        "retrieved_psalm_count": len(decoded_protocols),
        "retrieved_psalms": [p["psalm"] for p in decoded_protocols],
        "decoded_protocols": decoded_protocols,
        "recommended_action": macro_result.get("recommended_action"),
        "reason": "Macro Psalm governance resolved and decoded Psalm protocols retrieved.",
        "identity_status": "I* == I*",
        "governing_axiom": "A becomes A, because A knows it is A.",
    }


def print_bridge_result(result: Dict) -> None:
    print("ENGINE 2 PSALM GOVERNANCE → DECODED REGISTRY BRIDGE")
    print("---------------------------------------------------")
    print(f"Layer: {result['layer']}")
    print(f"Bridge Status: {result['bridge_status']}")
    print(f"Active Protocol: {result['active_protocol']}")
    print(f"Macro Action: {result['macro_action']}")
    print(f"Recommended Action: {result['recommended_action']}")
    print(f"Identity Status: {result['identity_status']}")
    print(f"Reason: {result['reason']}")
    print()

    if result["bridge_status"] == "FAILED":
        print(f"Missing Psalms: {result['missing_psalms']}")
        return

    print(f"Retrieved Psalm Count: {result['retrieved_psalm_count']}")
    print(f"Retrieved Psalms: {result['retrieved_psalms']}")
    print()

    print("DECODED PROTOCOLS")
    print("-----------------")
    for protocol in result["decoded_protocols"]:
        print(f"Psalm {protocol['psalm']}: {protocol['title']}")
        print(f"  Function: {protocol['engine_function']}")
        print(f"  Failure Mode: {protocol['failure_mode']}")
        print(f"  Correction: {protocol['correction']}")
        print(f"  Outcome: {protocol['outcome']}")
        print(f"  Action: {protocol['recommended_action']}")
        print()


if __name__ == "__main__":
    test_state = {
        "identity_locked": True,
        "authority_ordered": True,
        "emission_recoverable": True,
        "distortion_detected": False,
        "reset_available": True,
    }

    result = evaluate_engine2_with_psalm_bridge(test_state)
    print_bridge_result(result)
