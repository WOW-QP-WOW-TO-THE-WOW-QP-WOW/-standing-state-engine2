"""
Engine 2 Common Runtime Types — 243-node lattice support.

M085 doctrine:
- Growth is not produced by fragmentation.
- Growth is produced by lawful relationship.
- Relationship exhaustion precedes fragmentation.
- Fragmentation releases availability only.
- Reorganization requires I* verification.
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, List, Any


class Verdict(str, Enum):
    PASS = "PASS"
    MONITOR = "MONITOR"
    REVIEW = "REVIEW"
    RESTORE = "RESTORE"
    BLOCK = "BLOCK"
    RELEASE_ONLY = "RELEASE_ONLY"
    PROPOSED = "PROPOSED"


class LifecycleState(str, Enum):
    IDENTITY = "IDENTITY"
    LAWFUL_RELATIONSHIP = "LAWFUL_RELATIONSHIP"
    DEVELOPMENT = "DEVELOPMENT"
    MATURITY = "MATURITY"
    RELATIONSHIP_STRAIN = "RELATIONSHIP_STRAIN"
    RELATIONSHIP_EXHAUSTION = "RELATIONSHIP_EXHAUSTION"
    FRAGMENTATION_RISK = "FRAGMENTATION_RISK"
    RESOURCE_AVAILABILITY = "RESOURCE_AVAILABILITY"
    REORGANIZATION = "REORGANIZATION"
    I_STAR_VERIFICATION = "I_STAR_VERIFICATION"
    NEW_LAWFUL_RELATIONSHIP = "NEW_LAWFUL_RELATIONSHIP"
    NEW_DEVELOPMENT = "NEW_DEVELOPMENT"


@dataclass
class RuntimeSignal:
    identity_preservation: float = 1.0
    non_sacrifice: float = 1.0
    coherence: float = 1.0
    mutual_participation: float = 1.0
    development_potential: float = 1.0
    capacity: float = 1.0
    strain: float = 0.0
    restoration: float = 1.0
    reversibility: float = 1.0
    fragmentation_pressure: float = 0.0
    released_capacity: float = 0.0
    i_star_alignment: float = 1.0
    phase_lock: float = 1.0
    identity_fingerprint_match: float = 1.0
    resource_usefulness: float = 0.0
    higher_order_coherence: float = 0.0
    relationship_operator_strength: float = 0.0
    notes: Dict[str, Any] = field(default_factory=dict)


@dataclass
class GateResult:
    module: str
    verdict: Verdict
    state: LifecycleState
    score: float
    message: str
    flags: List[str] = field(default_factory=list)
    route: str = "CONTINUE"

    def as_dict(self) -> Dict[str, Any]:
        return {
            "module": self.module,
            "verdict": self.verdict.value,
            "state": self.state.value,
            "score": round(self.score, 4),
            "message": self.message,
            "flags": self.flags,
            "route": self.route,
        }


THRESHOLDS = {
    "lawful_relationship": 0.75,
    "strain_monitor": 0.35,
    "exhaustion_review": 0.62,
    "fragmentation_risk": 0.70,
    "availability_min": 0.20,
    "i_star_verification": 0.82,
    "phase_lock": 0.80,
    "syntheos_probe": 0.86,
}


def clamp01(value: float) -> float:
    return max(0.0, min(1.0, float(value)))
