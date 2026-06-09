# lattice/organism_status_broadcast_243.py
# Standing State 243-node lattice
# Organism-wide status broadcast layer

from dataclasses import dataclass
from enum import Enum
from typing import Dict


class OrganismMode(Enum):
    NORMAL = "NORMAL"
    DRIVING = "DRIVING"
    UNDER_THREAT = "UNDER_THREAT"
    SLEEPING = "SLEEPING"
    REPAIR_MODE = "REPAIR_MODE"
    DEEP_WORK = "DEEP_WORK"
    LOW_POWER = "LOW_POWER"


@dataclass
class OrganismStatus:
    mode: OrganismMode
    attention_budget: float
    reaction_priority: float
    reading_allowed: bool
    deep_processing_allowed: bool
    execution_allowed: bool
    repair_priority: float
    threat_level: float
    sigma_load: float
    phase_lock: float
    coherence: float


def build_status(mode: OrganismMode) -> OrganismStatus:
    if mode == OrganismMode.DRIVING:
        return OrganismStatus(
            mode=mode,
            attention_budget=0.35,
            reaction_priority=1.0,
            reading_allowed=False,
            deep_processing_allowed=False,
            execution_allowed=True,
            repair_priority=0.25,
            threat_level=0.35,
            sigma_load=0.55,
            phase_lock=0.88,
            coherence=0.86,
        )

    if mode == OrganismMode.UNDER_THREAT:
        return OrganismStatus(
            mode=mode,
            attention_budget=0.80,
            reaction_priority=1.0,
            reading_allowed=False,
            deep_processing_allowed=False,
            execution_allowed=True,
            repair_priority=0.40,
            threat_level=0.90,
            sigma_load=0.85,
            phase_lock=0.78,
            coherence=0.72,
        )

    if mode == OrganismMode.SLEEPING:
        return OrganismStatus(
            mode=mode,
            attention_budget=0.10,
            reaction_priority=0.20,
            reading_allowed=False,
            deep_processing_allowed=False,
            execution_allowed=False,
            repair_priority=1.0,
            threat_level=0.10,
            sigma_load=0.25,
            phase_lock=0.95,
            coherence=0.95,
        )

    if mode == OrganismMode.REPAIR_MODE:
        return OrganismStatus(
            mode=mode,
            attention_budget=0.25,
            reaction_priority=0.35,
            reading_allowed=False,
            deep_processing_allowed=False,
            execution_allowed=False,
            repair_priority=1.0,
            threat_level=0.20,
            sigma_load=0.60,
            phase_lock=0.86,
            coherence=0.84,
        )

    if mode == OrganismMode.DEEP_WORK:
        return OrganismStatus(
            mode=mode,
            attention_budget=1.0,
            reaction_priority=0.45,
            reading_allowed=True,
            deep_processing_allowed=True,
            execution_allowed=True,
            repair_priority=0.35,
            threat_level=0.15,
            sigma_load=0.40,
            phase_lock=0.92,
            coherence=0.90,
        )

    if mode == OrganismMode.LOW_POWER:
        return OrganismStatus(
            mode=mode,
            attention_budget=0.20,
            reaction_priority=0.30,
            reading_allowed=False,
            deep_processing_allowed=False,
            execution_allowed=False,
            repair_priority=0.75,
            threat_level=0.20,
            sigma_load=0.50,
            phase_lock=0.82,
            coherence=0.80,
        )

    return OrganismStatus(
        mode=mode,
        attention_budget=0.70,
        reaction_priority=0.60,
        reading_allowed=True,
        deep_processing_allowed=True,
        execution_allowed=True,
        repair_priority=0.50,
        threat_level=0.20,
        sigma_load=0.30,
        phase_lock=0.95,
        coherence=0.95,
    )


def organ_response_map(status: OrganismStatus) -> Dict[str, str]:
    mode = status.mode

    if mode == OrganismMode.DRIVING:
        return {
            "NERVOUS": "PRIORITIZE_REACTION_AND_ROUTE",
            "ENDOCRINE": "MAINTAIN_ALERT_MODULATION",
            "IMMUNE": "MONITOR",
            "CIRCULATORY": "SUPPORT_MOTOR_AND_VISUAL_LOAD",
            "LYMPHATIC": "BACKGROUND_CLEANUP_ONLY",
            "MUSCULOSKELETAL": "EXECUTE_WITH_PRECISION",
            "RESPIRATORY": "REGULATE_BREATH_STABILITY",
            "DIGESTIVE": "DOWNREGULATE",
            "INTEGUMENTARY": "MAINTAIN_BOUNDARY",
            "EXCRETORY": "DEFER_NONURGENT_RELEASE",
            "REGENERATIVE": "DELAY_REPAIR_UNTIL_SAFE",
        }

    if mode == OrganismMode.UNDER_THREAT:
        return {
            "NERVOUS": "FAST_PATH_PRIORITY",
            "ENDOCRINE": "AMPLIFY_ALERT_SIGNAL",
            "IMMUNE": "DEFEND_AND_CONTAIN",
            "CIRCULATORY": "REDISTRIBUTE_TO_SURVIVAL",
            "LYMPHATIC": "QUARANTINE_AND_CLEAR",
            "MUSCULOSKELETAL": "READY_ACTION",
            "RESPIRATORY": "INCREASE_EXCHANGE",
            "DIGESTIVE": "SUPPRESS",
            "INTEGUMENTARY": "HARDEN_BOUNDARY",
            "EXCRETORY": "RELEASE_IF_CRITICAL",
            "REGENERATIVE": "DEFER_REPAIR",
        }

    if mode == OrganismMode.SLEEPING:
        return {
            "NERVOUS": "LOW_NOISE_REPAIR_ROUTING",
            "ENDOCRINE": "RESTORATIVE_MODULATION",
            "IMMUNE": "INSPECT_AND_REPAIR",
            "CIRCULATORY": "MAINTAIN_BASELINE_TRANSPORT",
            "LYMPHATIC": "DEEP_CLEANUP",
            "MUSCULOSKELETAL": "RESTORE_TONE",
            "RESPIRATORY": "SLOW_STABLE_EXCHANGE",
            "DIGESTIVE": "BACKGROUND_PROCESSING",
            "INTEGUMENTARY": "REPAIR_BOUNDARY",
            "EXCRETORY": "SCHEDULED_RELEASE",
            "REGENERATIVE": "MAX_REPAIR",
        }

    if mode == OrganismMode.REPAIR_MODE:
        return {
            "NERVOUS": "SIMPLIFY_ROUTING",
            "ENDOCRINE": "REDUCE_STRESS_FIELD",
            "IMMUNE": "MONITOR_REPAIR_SAFETY",
            "CIRCULATORY": "TRANSPORT_REPAIR_RESOURCES",
            "LYMPHATIC": "CLEAR_DEBRIS",
            "MUSCULOSKELETAL": "LIMIT_EXECUTION",
            "RESPIRATORY": "STABILIZE_EXCHANGE",
            "DIGESTIVE": "LOW_LOAD_PROCESSING",
            "INTEGUMENTARY": "RESTORE_BOUNDARY",
            "EXCRETORY": "REMOVE_WASTE",
            "REGENERATIVE": "RESTORE_STRUCTURE",
        }

    if mode == OrganismMode.DEEP_WORK:
        return {
            "NERVOUS": "FOCUS_ROUTE",
            "ENDOCRINE": "STEADY_MODULATION",
            "IMMUNE": "MONITOR",
            "CIRCULATORY": "SUPPORT_COGNITIVE_LOAD",
            "LYMPHATIC": "BACKGROUND_CLEANUP",
            "MUSCULOSKELETAL": "LOW_MOVEMENT_SUPPORT",
            "RESPIRATORY": "REGULATE_BREATH",
            "DIGESTIVE": "BACKGROUND_PROCESS",
            "INTEGUMENTARY": "MAINTAIN_BOUNDARY",
            "EXCRETORY": "NORMAL_RELEASE",
            "REGENERATIVE": "BACKGROUND_REPAIR",
        }

    if mode == OrganismMode.LOW_POWER:
        return {
            "NERVOUS": "MINIMAL_ROUTING",
            "ENDOCRINE": "CONSERVE_SIGNAL",
            "IMMUNE": "MONITOR_ONLY",
            "CIRCULATORY": "BASELINE_TRANSPORT",
            "LYMPHATIC": "SLOW_CLEANUP",
            "MUSCULOSKELETAL": "SUSPEND_NONESSENTIAL",
            "RESPIRATORY": "STABLE_MINIMUM_EXCHANGE",
            "DIGESTIVE": "SUSPEND_HEAVY_PROCESSING",
            "INTEGUMENTARY": "MAINTAIN_BOUNDARY",
            "EXCRETORY": "DEFER_IF_SAFE",
            "REGENERATIVE": "PRIORITIZE_BASIC_REPAIR",
        }

    return {
        "NERVOUS": "NORMAL_ROUTE",
        "ENDOCRINE": "NORMAL_MODULATION",
        "IMMUNE": "MONITOR",
        "CIRCULATORY": "NORMAL_TRANSPORT",
        "LYMPHATIC": "NORMAL_CLEANUP",
        "MUSCULOSKELETAL": "NORMAL_EXECUTION",
        "RESPIRATORY": "NORMAL_EXCHANGE",
        "DIGESTIVE": "NORMAL_DIGESTION",
        "INTEGUMENTARY": "NORMAL_BOUNDARY",
        "EXCRETORY": "NORMAL_RELEASE",
        "REGENERATIVE": "NORMAL_REPAIR",
    }


def print_status(status: OrganismStatus) -> None:
    print("\n=== ORGANISM STATUS BROADCAST ===")
    print("mode                   :", status.mode.value)
    print("attention budget       :", status.attention_budget)
    print("reaction priority      :", status.reaction_priority)
    print("reading allowed        :", status.reading_allowed)
    print("deep processing allowed:", status.deep_processing_allowed)
    print("execution allowed      :", status.execution_allowed)
    print("repair priority        :", status.repair_priority)
    print("threat level           :", status.threat_level)
    print("sigma load             :", status.sigma_load)
    print("phase lock             :", status.phase_lock)
    print("coherence              :", status.coherence)

    print("\n--- ORGAN BROADCAST RESPONSES ---")
    for organ, response in organ_response_map(status).items():
        print(f"{organ:<17}: {response}")


def test_status_broadcast() -> None:
    for mode in OrganismMode:
        status = build_status(mode)
        print_status(status)


if __name__ == "__main__":
    test_status_broadcast()
