# lattice/sovereign_organ_dao_243.py
# Standing State 243-node lattice
# Sovereign Organ DAO Layer
#
# same I*
# different jurisdictions
# phase-locked specialization
# organ sovereignty within lawful scope

from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, List, Optional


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


class SignalType(Enum):
    STRESS = "STRESS"
    THREAT = "THREAT"
    MEMORY = "MEMORY"
    EXECUTION = "EXECUTION"
    RESTORATION = "RESTORATION"
    EXCHANGE = "EXCHANGE"
    WASTE = "WASTE"
    RAW_INPUT = "RAW_INPUT"
    BOUNDARY = "BOUNDARY"
    UNKNOWN = "UNKNOWN"


class DAODecision(Enum):
    ACCEPT = "ACCEPT"
    ROUTE_AWAY = "ROUTE_AWAY"
    COORDINATE = "COORDINATE"
    RESTORE = "RESTORE"
    HARDEN = "HARDEN"
    HALT = "HALT"
    REJECT = "REJECT"


@dataclass
class OrganSignal:
    signal_id: str
    signal_type: SignalType
    source_node: int
    sigma: float
    coherence: float
    phase_lock: float
    trust: float
    target_organ: Optional[OrganSystem] = None
    payload: str = ""


@dataclass
class OrganDAOResult:
    signal_id: str
    organ: OrganSystem
    decision: DAODecision
    authority: float
    phi: float
    routed_to: Optional[OrganSystem]
    reason: str


@dataclass
class OrganDAO:
    organ: OrganSystem
    jurisdiction: List[SignalType]
    member_nodes: List[int] = field(default_factory=list)

    phase_lock: float = 0.95
    coherence: float = 0.95
    trust: float = 0.95
    boundary: float = 0.95
    capacity: float = 1.0
    k_auto: float = 0.10
    latch: bool = False

    def authority(self) -> float:
        return round(self.phase_lock * self.coherence * self.trust * self.boundary, 4)

    def phi(self, signal: OrganSignal) -> float:
        if self.capacity <= 0:
            return 999.0
        return round((signal.sigma * (1.0 - self.boundary) / self.capacity) - self.k_auto, 4)

    def owns_signal(self, signal: OrganSignal) -> bool:
        return signal.signal_type in self.jurisdiction

    def decide(self, signal: OrganSignal) -> OrganDAOResult:
        authority = self.authority()
        phi_value = self.phi(signal)

        if self.latch:
            return OrganDAOResult(
                signal.signal_id,
                self.organ,
                DAODecision.HALT,
                authority,
                phi_value,
                None,
                "HALT: organ latch active; execution authority suspended.",
            )

        if signal.phase_lock <= 0.20:
            return OrganDAOResult(
                signal.signal_id,
                self.organ,
                DAODecision.HALT,
                authority,
                phi_value,
                None,
                "HALT: incoming signal phase-lock collapsed.",
            )

        if not self.owns_signal(signal):
            routed = jurisdiction_router(signal.signal_type)
            return OrganDAOResult(
                signal.signal_id,
                self.organ,
                DAODecision.ROUTE_AWAY,
                authority,
                phi_value,
                routed,
                f"ROUTE_AWAY: {signal.signal_type.value} is outside {self.organ.value} jurisdiction.",
            )

        if phi_value >= 0.75:
            return OrganDAOResult(
                signal.signal_id,
                self.organ,
                DAODecision.HALT,
                authority,
                phi_value,
                None,
                "HALT: breach exceeds organ restoration capacity.",
            )

        if phi_value >= 0.20:
            return OrganDAOResult(
                signal.signal_id,
                self.organ,
                DAODecision.HARDEN,
                authority,
                phi_value,
                self.organ,
                "HARDEN: organ boundary stress rising; contain before collapse.",
            )

        if signal.coherence < 0.60 or signal.phase_lock < 0.70:
            return OrganDAOResult(
                signal.signal_id,
                self.organ,
                DAODecision.RESTORE,
                authority,
                phi_value,
                self.organ,
                "RESTORE: signal belongs here but requires repair before execution.",
            )

        if requires_coordination(signal.signal_type):
            return OrganDAOResult(
                signal.signal_id,
                self.organ,
                DAODecision.COORDINATE,
                authority,
                phi_value,
                self.organ,
                "COORDINATE: signal belongs here and requires inter-organ coordination.",
            )

        return OrganDAOResult(
            signal.signal_id,
            self.organ,
            DAODecision.ACCEPT,
            authority,
            phi_value,
            self.organ,
            "ACCEPT: signal belongs within organ jurisdiction and remains admissible.",
        )


def jurisdiction_router(signal_type: SignalType) -> OrganSystem:
    routing = {
        SignalType.STRESS: OrganSystem.ENDOCRINE,
        SignalType.THREAT: OrganSystem.IMMUNE,
        SignalType.MEMORY: OrganSystem.LYMPHATIC,
        SignalType.EXECUTION: OrganSystem.MUSCULOSKELETAL,
        SignalType.RESTORATION: OrganSystem.REGENERATIVE,
        SignalType.EXCHANGE: OrganSystem.RESPIRATORY,
        SignalType.WASTE: OrganSystem.EXCRETORY,
        SignalType.RAW_INPUT: OrganSystem.DIGESTIVE,
        SignalType.BOUNDARY: OrganSystem.INTEGUMENTARY,
        SignalType.UNKNOWN: OrganSystem.NERVOUS,
    }
    return routing[signal_type]


def requires_coordination(signal_type: SignalType) -> bool:
    return signal_type in {
        SignalType.STRESS,
        SignalType.THREAT,
        SignalType.RESTORATION,
        SignalType.EXECUTION,
    }


def build_organ_daos() -> Dict[OrganSystem, OrganDAO]:
    daos = {
        OrganSystem.NERVOUS: OrganDAO(
            OrganSystem.NERVOUS,
            [SignalType.UNKNOWN],
            list(range(0, 23)),
        ),
        OrganSystem.ENDOCRINE: OrganDAO(
            OrganSystem.ENDOCRINE,
            [SignalType.STRESS],
            list(range(23, 45)),
        ),
        OrganSystem.IMMUNE: OrganDAO(
            OrganSystem.IMMUNE,
            [SignalType.THREAT],
            list(range(45, 67)),
        ),
        OrganSystem.CIRCULATORY: OrganDAO(
            OrganSystem.CIRCULATORY,
            [],
            list(range(67, 89)),
        ),
        OrganSystem.LYMPHATIC: OrganDAO(
            OrganSystem.LYMPHATIC,
            [SignalType.MEMORY],
            list(range(89, 111)),
        ),
        OrganSystem.MUSCULOSKELETAL: OrganDAO(
            OrganSystem.MUSCULOSKELETAL,
            [SignalType.EXECUTION],
            list(range(111, 133)),
        ),
        OrganSystem.RESPIRATORY: OrganDAO(
            OrganSystem.RESPIRATORY,
            [SignalType.EXCHANGE],
            list(range(133, 155)),
        ),
        OrganSystem.DIGESTIVE: OrganDAO(
            OrganSystem.DIGESTIVE,
            [SignalType.RAW_INPUT],
            list(range(155, 177)),
        ),
        OrganSystem.INTEGUMENTARY: OrganDAO(
            OrganSystem.INTEGUMENTARY,
            [SignalType.BOUNDARY],
            list(range(177, 199)),
        ),
        OrganSystem.EXCRETORY: OrganDAO(
            OrganSystem.EXCRETORY,
            [SignalType.WASTE],
            list(range(199, 221)),
        ),
        OrganSystem.REGENERATIVE: OrganDAO(
            OrganSystem.REGENERATIVE,
            [SignalType.RESTORATION],
            list(range(221, 243)),
        ),
    }

    return daos


def sovereign_organ_route(signal: OrganSignal, daos: Dict[OrganSystem, OrganDAO]) -> OrganDAOResult:
    target = signal.target_organ or jurisdiction_router(signal.signal_type)
    dao = daos[target]
    return dao.decide(signal)


def print_result(result: OrganDAOResult) -> None:
    routed = result.routed_to.value if result.routed_to else None
    print(
        f"{result.signal_id}: {result.decision.value} "
        f"| organ={result.organ.value} "
        f"| authority={result.authority} "
        f"| phi={result.phi} "
        f"| routed_to={routed} "
        f"| {result.reason}"
    )


def test_sovereign_organ_dao() -> None:
    daos = build_organ_daos()

    signals = [
        OrganSignal(
            signal_id="stress_to_endocrine",
            signal_type=SignalType.STRESS,
            source_node=10,
            sigma=0.30,
            coherence=0.95,
            phase_lock=0.95,
            trust=0.90,
        ),
        OrganSignal(
            signal_id="threat_to_immune",
            signal_type=SignalType.THREAT,
            source_node=44,
            sigma=0.40,
            coherence=0.92,
            phase_lock=0.92,
            trust=0.90,
        ),
        OrganSignal(
            signal_id="waste_to_excretory",
            signal_type=SignalType.WASTE,
            source_node=155,
            sigma=0.20,
            coherence=0.90,
            phase_lock=0.90,
            trust=0.90,
        ),
        OrganSignal(
            signal_id="wrong_jurisdiction",
            signal_type=SignalType.THREAT,
            source_node=20,
            target_organ=OrganSystem.ENDOCRINE,
            sigma=0.30,
            coherence=0.90,
            phase_lock=0.90,
            trust=0.90,
        ),
        OrganSignal(
            signal_id="phase_collapse",
            signal_type=SignalType.EXECUTION,
            source_node=120,
            sigma=0.80,
            coherence=0.20,
            phase_lock=0.10,
            trust=0.50,
        ),
        OrganSignal(
            signal_id="repairable_restore",
            signal_type=SignalType.RESTORATION,
            source_node=222,
            sigma=0.50,
            coherence=0.55,
            phase_lock=0.65,
            trust=0.80,
        ),
    ]

    print("\n=== SOVEREIGN ORGAN DAO TEST ===")
    for signal in signals:
        result = sovereign_organ_route(signal, daos)
        print_result(result)


if __name__ == "__main__":
    test_sovereign_organ_dao()
