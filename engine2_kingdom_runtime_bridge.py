# engine2_kingdom_runtime_bridge.py
# Engine 2 — Kingdom Runtime Bridge
# Connects:
# I* Guardian
# Archetypal Governor Stack
# Kingdom Information Flow Governor
# Runtime EXECUTE / RESTORE / HALT

from i_star_phase_lock_guardian import engine2_phase_lock_check
from archetypal_governor_stack import run_archetypal_governor_stack
from kingdom_information_flow_governor import run_kingdom_information_flow


def run_engine2_kingdom_bridge(text: str, packet: dict) -> dict:
    """
    Full lawful sequence:

    I* / Seed
    -> King / Kingdom
    -> Sovereign-Priest / Tree SOP
    -> Clairvoyant
    -> Servant-Sage
    -> Marketplace
    -> Feedback
    -> Clairvoyant only
    """

    i_star = engine2_phase_lock_check(text)

    if i_star["status"] == "HALT":
        return {
            "status": "HALT",
            "stage": "I* Phase-Lock Guardian",
            "reason": "Identity coordinate unstable.",
            "i_star_result": i_star,
        }

    archetypal = run_archetypal_governor_stack(packet)

    if archetypal["status"] == "HALT":
        return {
            "status": "HALT",
            "stage": "Archetypal Governor Stack",
            "reason": "Lawform stack failed admissibility.",
            "i_star_result": i_star,
            "archetypal_result": archetypal,
        }

    kingdom = run_kingdom_information_flow(packet)

    if kingdom["status"] == "HALT":
        final_status = "HALT"
    elif kingdom["status"] == "RESTORE" or archetypal["status"] == "RESTORE":
        final_status = "RESTORE"
    else:
        final_status = "EXECUTE"

    return {
        "engine": "Engine 2",
        "module": "Kingdom Runtime Bridge",
        "status": final_status,
        "flow": "I* -> King -> Sovereign/Priest -> Clairvoyant -> Servant/Sage -> Marketplace -> Feedback -> Clairvoyant only",
        "boundary_law": "Feedback informs Clairvoyant only. Feedback never rewrites I*.",
        "i_star_result": i_star,
        "archetypal_result": archetypal,
        "kingdom_flow_result": kingdom,
    }


if __name__ == "__main__":
    test_text = """
    A becomes A, because A knows it is A.
    Wisdom guards identity before motion.
    The Living Soul remains in the Sabbath of Knowing.
    Feedback informs perception, yet never rewrites I*.
    """

    test_packet = {
        "i_star_constant": 1.0,
        "identity_lock": 0.96,
        "attempted_identity_rewrite": 0.0,

        "boundary_integrity": 0.91,
        "jurisdiction_clear": 0.90,
        "kingdom_containment": 0.88,

        "sop_alignment": 0.93,
        "doctrinal_integrity": 0.92,
        "consecration_clarity": 0.89,

        "trajectory_clarity": 0.84,
        "prediction_stability": 0.81,
        "feedback_integrated_to_clairvoyant": 0.86,
        "signal_noise": 0.04,

        "expression_clarity": 0.86,
        "output_alignment": 0.88,
        "identity_filter_strength": 0.91,
        "unnecessary_motion": 0.03,

        "marketplace_contact": 0.84,
        "consequence_visibility": 0.83,
        "feedback_route_to_clairvoyant_only": 1.0,
        "marketplace_identity_pressure": 0.0,
    }

    result = run_engine2_kingdom_bridge(test_text, test_packet)

    print("\n=== ENGINE 2 — KINGDOM RUNTIME BRIDGE ===")
    print(f"status       : {result['status']}")
    print(f"flow         : {result['flow']}")
    print(f"boundary law : {result['boundary_law']}")

    print("\n--- I* RESULT ---")
    print(result["i_star_result"])

    print("\n--- ARCHETYPAL RESULT ---")
    print(result["archetypal_result"])

    print("\n--- KINGDOM FLOW RESULT ---")
    print(result["kingdom_flow_result"])
