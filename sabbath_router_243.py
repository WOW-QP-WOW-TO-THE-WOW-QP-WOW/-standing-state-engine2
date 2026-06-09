# lattice/sabbath_router_243.py
# Standing State 243-node lattice
# Sabbath DAO nervous router:
# same I*, different jurisdictions, phase-locked specialization

from dataclasses import dataclass
from enum import Enum
from typing import Dict, List, Optional


class SignalType(Enum):
    STRESS = "STRESS"
    THREAT = "THREAT"
    MEMORY = "MEMORY"
    EXECUTION = "EXECUTION"
    RESTORATION = "RESTORATION"
    UNKNOWN = "UNKNOWN"


class RouteAction(Enum):
    ADMIT = "ADMIT"
    ROUTE = "ROUTE"
    MODULATE = "MODULATE"
    QUARANTINE = "QUARANTINE"
    RESTORE = "RESTORE"
    HARDEN = "HARDEN"
    HALT = "HALT"
    REJECT = "REJECT"


@dataclass
class SabbathSignal:
    signal_id: str
    signal_type: SignalType
    source_node: int
    target_system: str
    sigma: float
    coherence: float
    phase_lock: float
    trust: float
    jurisdiction_match: float
    payload: str = ""


@dataclass
class RouterDecision:
    signal_id: str
    action: RouteAction
    authority: float
    admissibility: float
    reason: str
    routed_to: Optional[str] = None


# -----------------------------
# THRESHOLDS
# -----------------------------

AUTHORITY_MIN = 0.50
ADMISSIBLE_MIN = 0.00
RESTORE_MIN = -0.20
HARDEN_MIN = -0.50


# -----------------------------
# SABBATH DAO ROUTER CORE
# -----------------------------

def authority(signal: SabbathSignal) -> float:
    """
    Authority is not majority vote.
    Authority = coherence × phase-lock × trust × jurisdiction match.
    """
    return (
        signal.coherence
        * signal.phase_lock
        * signal.trust
        * signal.jurisdiction_match
    )


def admissibility(signal: SabbathSignal) -> float:
    """
    Positive or near-zero = admissible enough to route.
    Negative = restoration / harden / reject territory.

    This is a router-level simplified Φ inversion:
    high authority reduces load pressure.
    """
    return authority(signal) - signal.sigma


def route_target(signal: SabbathSignal) -> str:
    """
    Jurisdictional routing.
    Same I*, different lawful organ systems.
    """
    if signal.signal_type == SignalType.STRESS:
        return "ENDOCRINE"

    if signal.signal_type == SignalType.THREAT:
        return "IMMUNE"

    if signal.signal_type == SignalType.MEMORY:
        return "LYMPHATIC"

    if signal.signal_type == SignalType.EXECUTION:
        return "MUSCULOSKELETAL"

    if signal.signal_type == SignalType.RESTORATION:
        return "REGENERATIVE"

    return signal.target_system or "NERVOUS"


def sabbath_route(signal: SabbathSignal) -> RouterDecision:
    a = round(authority(signal), 4)
    m = round(admissibility(signal), 4)

    # catastrophic low phase-lock means no lawful propagation
    if signal.phase_lock <= 0.20:
        return RouterDecision(
            signal_id=signal.signal_id,
            action=RouteAction.HALT,
            authority=a,
            admissibility=m,
            reason="HALT: phase-lock collapse. Signal cannot propagate lawfully.",
        )

    # jurisdiction violation
    if signal.jurisdiction_match <= 0.20:
        return RouterDecision(
            signal_id=signal.signal_id,
            action=RouteAction.REJECT,
            authority=a,
            admissibility=m,
            reason="REJECT: signal violates jurisdictional boundary.",
        )

    # trusted enough and admissible
    if a >= AUTHORITY_MIN and m >= ADMISSIBLE_MIN:
        target = route_target(signal)
        return RouterDecision(
            signal_id=signal.signal_id,
            action=RouteAction.ROUTE,
            authority=a,
            admissibility=m,
            reason=f"ROUTE: authority phase-locked and admissible. Routed to {target}.",
            routed_to=target,
        )

    # repairable drift
    if m >= RESTORE_MIN:
        return RouterDecision(
            signal_id=signal.signal_id,
            action=RouteAction.RESTORE,
            authority=a,
            admissibility=m,
            reason="RESTORE: signal is repairable but not ready for full propagation.",
            routed_to="REGENERATIVE",
        )

    # rising danger
    if m >= HARDEN_MIN:
        return RouterDecision(
            signal_id=signal.signal_id,
            action=RouteAction.HARDEN,
            authority=a,
            admissibility=m,
            reason="HARDEN: boundary pressure rising. Route to immune/endocrine modulation.",
            routed_to="IMMUNE",
        )

    # incoherent / contaminated
    return RouterDecision(
        signal_id=signal.signal_id,
        action=RouteAction.QUARANTINE,
        authority=a,
        admissibility=m,
        reason="QUARANTINE: insufficient authority under load. Hold outside execution path.",
        routed_to="LYMPHATIC",
    )


def route_batch(signals: List[SabbathSignal]) -> List[RouterDecision]:
    return [sabbath_route(signal) for signal in signals]


def router_summary(decisions: List[RouterDecision]) -> Dict[str, int]:
    summary = {action.value.lower(): 0 for action in RouteAction}
    summary["total"] = len(decisions)

    for decision in decisions:
        summary[decision.action.value.lower()] += 1

    return summary


def print_decisions(decisions: List[RouterDecision]) -> None:
    print("\n=== SABBATH DAO ROUTER DECISIONS ===")
    for d in decisions:
        print(
            f"{d.signal_id}: {d.action.value} "
            f"| authority={d.authority} "
            f"| admissibility={d.admissibility} "
            f"| routed_to={d.routed_to} "
            f"| {d.reason}"
        )

    print("\n=== ROUTER SUMMARY ===")
    print(router_summary(decisions))


# -----------------------------
# TESTS
# -----------------------------

def test_sabbath_router() -> None:
    signals = [
        SabbathSignal(
            signal_id="stress_good",
            signal_type=SignalType.STRESS,
            source_node=12,
            target_system="ENDOCRINE",
            sigma=0.20,
            coherence=0.95,
            phase_lock=0.95,
            trust=0.90,
            jurisdiction_match=0.95,
            payload="system stress rising",
        ),
        SabbathSignal(
            signal_id="threat_good",
            signal_type=SignalType.THREAT,
            source_node=44,
            target_system="IMMUNE",
            sigma=0.30,
            coherence=0.90,
            phase_lock=0.92,
            trust=0.90,
            jurisdiction_match=0.90,
            payload="possible incoherence detected",
        ),
        SabbathSignal(
            signal_id="memory_drift",
            signal_type=SignalType.MEMORY,
            source_node=91,
            target_system="LYMPHATIC",
            sigma=0.60,
            coherence=0.70,
            phase_lock=0.70,
            trust=0.70,
            jurisdiction_match=0.80,
            payload="stale memory trace",
        ),
        SabbathSignal(
            signal_id="jurisdiction_violation",
            signal_type=SignalType.EXECUTION,
            source_node=120,
            target_system="MUSCULOSKELETAL",
            sigma=0.40,
            coherence=0.90,
            phase_lock=0.90,
            trust=0.90,
            jurisdiction_match=0.10,
            payload="attempting unauthorized execution",
        ),
        SabbathSignal(
            signal_id="phase_collapse",
            signal_type=SignalType.UNKNOWN,
            source_node=188,
            target_system="NERVOUS",
            sigma=0.90,
            coherence=0.20,
            phase_lock=0.10,
            trust=0.50,
            jurisdiction_match=0.50,
            payload="severe incoherence",
        ),
    ]

    decisions = route_batch(signals)
    print_decisions(decisions)


if __name__ == "__main__":
    test_sabbath_router()
