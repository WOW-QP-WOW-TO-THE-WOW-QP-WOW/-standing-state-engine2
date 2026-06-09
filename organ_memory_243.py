# lattice/organ_memory_243.py
# Standing State 243-node lattice
# Three-layer organism memory:
# 1. identity memory
# 2. global stress memory
# 3. specialized organ memory

from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, List


class OrganSystem(Enum):
    NERVOUS = "NERVOUS"
    ENDOCRINE = "ENDOCRINE"
    IMMUNE = "IMMUNE"
    CIRCULATORY = "CIRCULATORY"
    LYMPHATIC = "LYMPHATIC"
    MUSCULOSKELETAL = "MUSCULOSKELETAL"
    RESPIRATORY = "RESPIRATORY"
    DIGESTIVE = "DIGESTIVE"
    INTEGUMENTARY = "INTEGUMENTARY"
    EXCRETORY = "EXCRETORY"
    REGENERATIVE = "REGENERATIVE"


class StressType(Enum):
    GENERAL = "GENERAL"
    THREAT = "THREAT"
    MEMORY_DRIFT = "MEMORY_DRIFT"
    EXECUTION_LOAD = "EXECUTION_LOAD"
    RESTORATION_NEED = "RESTORATION_NEED"
    BOUNDARY_PRESSURE = "BOUNDARY_PRESSURE"
    WASTE_LOAD = "WASTE_LOAD"


@dataclass
class IdentityMemory:
    identity_coordinate: str = "I*"
    invariant: bool = True
    law: str = "state does not redefine identity"


@dataclass
class StressEvent:
    event_id: str
    stress_type: StressType
    sigma: float
    phase_lock: float
    coherence: float
    source: str


@dataclass
class GlobalStressMemory:
    events: List[StressEvent] = field(default_factory=list)
    max_events: int = 50

    def add(self, event: StressEvent) -> None:
        self.events.append(event)
        if len(self.events) > self.max_events:
            self.events.pop(0)

    def avg_sigma(self) -> float:
        if not self.events:
            return 0.0
        return round(sum(e.sigma for e in self.events) / len(self.events), 4)

    def avg_phase_lock(self) -> float:
        if not self.events:
            return 1.0
        return round(sum(e.phase_lock for e in self.events) / len(self.events), 4)

    def avg_coherence(self) -> float:
        if not self.events:
            return 1.0
        return round(sum(e.coherence for e in self.events) / len(self.events), 4)

    def global_state(self) -> str:
        sigma = self.avg_sigma()
        phase = self.avg_phase_lock()
        coherence = self.avg_coherence()

        if phase < 0.30 or coherence < 0.30:
            return "HALT_RISK"

        if sigma >= 0.75:
            return "HIGH_STRESS"

        if sigma >= 0.45:
            return "RESTORE_PRESSURE"

        return "STABLE"


@dataclass
class OrganMemory:
    organ: OrganSystem
    events: List[StressEvent] = field(default_factory=list)
    response_history: List[str] = field(default_factory=list)
    max_events: int = 25

    def add(self, event: StressEvent, response: str) -> None:
        self.events.append(event)
        self.response_history.append(response)

        if len(self.events) > self.max_events:
            self.events.pop(0)

        if len(self.response_history) > self.max_events:
            self.response_history.pop(0)

    def local_sigma(self) -> float:
        if not self.events:
            return 0.0
        return round(sum(e.sigma for e in self.events) / len(self.events), 4)

    def last_response(self) -> str:
        if not self.response_history:
            return "NONE"
        return self.response_history[-1]

    def interpret_stress(self, event: StressEvent, global_state: str) -> str:
        """
        Same stress memory.
        Different organ interpretation.
        """

        if global_state == "HALT_RISK":
            return "DEFER_TO_META_GOVERNOR"

        if self.organ == OrganSystem.NERVOUS:
            return "PRIORITIZE_ROUTE"

        if self.organ == OrganSystem.ENDOCRINE:
            return "MODULATE_STRESS_FIELD"

        if self.organ == OrganSystem.IMMUNE:
            if event.stress_type in {StressType.THREAT, StressType.BOUNDARY_PRESSURE}:
                return "DEFEND_AND_CONTAIN"
            return "MONITOR"

        if self.organ == OrganSystem.CIRCULATORY:
            return "REDISTRIBUTE_RESOURCES"

        if self.organ == OrganSystem.LYMPHATIC:
            return "CLEANUP_AND_QUARANTINE"

        if self.organ == OrganSystem.MUSCULOSKELETAL:
            if event.stress_type == StressType.EXECUTION_LOAD:
                return "EXECUTE_WITH_CAUTION"
            return "HOLD_EXECUTION_READY"

        if self.organ == OrganSystem.RESPIRATORY:
            return "REGULATE_EXCHANGE"

        if self.organ == OrganSystem.DIGESTIVE:
            if global_state in {"HIGH_STRESS", "RESTORE_PRESSURE"}:
                return "DOWNREGULATE_DIGESTION"
            return "DIGEST_INPUT"

        if self.organ == OrganSystem.INTEGUMENTARY:
            return "STRENGTHEN_BOUNDARY"

        if self.organ == OrganSystem.EXCRETORY:
            return "RELEASE_WASTE"

        if self.organ == OrganSystem.REGENERATIVE:
            if global_state == "HIGH_STRESS":
                return "DELAY_REPAIR_UNTIL_SAFE"
            return "RESTORE_STRUCTURE"

        return "MONITOR"


@dataclass
class OrganismMemory:
    identity: IdentityMemory = field(default_factory=IdentityMemory)
    global_memory: GlobalStressMemory = field(default_factory=GlobalStressMemory)
    organ_memories: Dict[OrganSystem, OrganMemory] = field(default_factory=dict)

    def __post_init__(self):
        if not self.organ_memories:
            self.organ_memories = {
                organ: OrganMemory(organ=organ)
                for organ in OrganSystem
            }

    def record_stress(self, event: StressEvent) -> Dict[str, str]:
        """
        Records one shared stress event globally,
        then lets each organ interpret it through its own jurisdiction.
        """
        self.global_memory.add(event)
        global_state = self.global_memory.global_state()

        responses: Dict[str, str] = {}

        for organ, memory in self.organ_memories.items():
            response = memory.interpret_stress(event, global_state)
            memory.add(event, response)
            responses[organ.value] = response

        return responses

    def summary(self) -> Dict:
        return {
            "identity": self.identity.identity_coordinate,
            "identity_invariant": self.identity.invariant,
            "law": self.identity.law,
            "global_sigma": self.global_memory.avg_sigma(),
            "global_phase_lock": self.global_memory.avg_phase_lock(),
            "global_coherence": self.global_memory.avg_coherence(),
            "global_state": self.global_memory.global_state(),
            "organ_last_responses": {
                organ.value: memory.last_response()
                for organ, memory in self.organ_memories.items()
            },
        }


def print_memory_summary(summary: Dict) -> None:
    print("\n=== ORGANISM MEMORY SUMMARY ===")
    print("identity          :", summary["identity"])
    print("identity invariant:", summary["identity_invariant"])
    print("law               :", summary["law"])
    print("global sigma      :", summary["global_sigma"])
    print("global phase lock :", summary["global_phase_lock"])
    print("global coherence  :", summary["global_coherence"])
    print("global state      :", summary["global_state"])

    print("\n--- ORGAN RESPONSES ---")
    for organ, response in summary["organ_last_responses"].items():
        print(f"{organ:<17}: {response}")


def test_organ_memory() -> None:
    memory = OrganismMemory()

    events = [
        StressEvent(
            event_id="stress_01",
            stress_type=StressType.GENERAL,
            sigma=0.30,
            phase_lock=0.95,
            coherence=0.95,
            source="baseline",
        ),
        StressEvent(
            event_id="threat_01",
            stress_type=StressType.THREAT,
            sigma=0.60,
            phase_lock=0.80,
            coherence=0.75,
            source="outer_boundary",
        ),
        StressEvent(
            event_id="load_01",
            stress_type=StressType.EXECUTION_LOAD,
            sigma=0.85,
            phase_lock=0.72,
            coherence=0.70,
            source="musculoskeletal",
        ),
    ]

    for event in events:
        print(f"\nRecording event: {event.event_id}")
        memory.record_stress(event)
        print_memory_summary(memory.summary())


if __name__ == "__main__":
    test_organ_memory()
