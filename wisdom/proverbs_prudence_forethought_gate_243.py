# wisdom/proverbs_prudence_forethought_gate_243.py
# Standing State 243 — Engine 2
# Proverbs Prudence & Forethought Gate
#
# Placement:
# Correction & Rebuke -> Prudence & Forethought -> Marketplace
#
# Function:
# Wisdom sees downstream before motion executes.
# Prudence forecasts consequence before action enters lawful motion.

from dataclasses import dataclass
from enum import Enum


class GateStatus(str, Enum):
    EXECUTE = "EXECUTE"
    RESTORE = "RESTORE"
    HALT = "HALT"


@dataclass
class PrudenceForethoughtInput:
    identity_coordinate: str
    intended_action: str
    intended_outcome: str

    long_horizon_awareness: float = 1.0
    consequence_visibility: float = 1.0
    restraint_level: float = 1.0
    patience_level: float = 1.0
    lawful_alignment: float = 1.0
    preparedness_level: float = 1.0

    impulsivity_pressure: float = 0.0
    short_term_reward_pressure: float = 0.0
    fear_pressure: float = 0.0
    fantasy_pressure: float = 0.0
    haste_pressure: float = 0.0
    social_pressure: float = 0.0


@dataclass
class PrudenceForethoughtResult:
    status: GateStatus
    reason: str
    action_authorized: bool
    prudence_pass: bool
    restraint_pass: bool
    lawful_alignment_pass: bool
    drift_detected: bool
    compression: str


def clamp(value: float) -> float:
    return max(0.0, min(1.0, value))


def proverbs_prudence_forethought_gate(
    state: PrudenceForethoughtInput,
    restore_threshold: float = 0.35,
    execute_threshold: float = 0.70,
    halt_threshold: float = 0.65,
) -> PrudenceForethoughtResult:
    """
    Proverbs Prudence & Forethought Gate:
    Action is forecast before execution.

    It must be filtered through:
    - long-horizon awareness
    - consequence visibility
    - restraint
    - patience
    - lawful alignment
    - preparedness

    It halts when action is captured by:
    - impulsivity
    - short-term reward
    - fear
    - fantasy
    - haste
    - social pressure
    """

    horizon = clamp(state.long_horizon_awareness)
    consequence = clamp(state.consequence_visibility)
    restraint = clamp(state.restraint_level)
    patience = clamp(state.patience_level)
    lawful = clamp(state.lawful_alignment)
    preparedness = clamp(state.preparedness_level)

    impulsive = clamp(state.impulsivity_pressure)
    short_term = clamp(state.short_term_reward_pressure)
    fear = clamp(state.fear_pressure)
    fantasy = clamp(state.fantasy_pressure)
    haste = clamp(state.haste_pressure)
    social = clamp(state.social_pressure)

    drift_load = max(
        impulsive,
        short_term,
        fear,
        fantasy,
        haste,
        social,
    )

    prudence_capacity = min(
        horizon,
        consequence,
        restraint,
        patience,
        lawful,
        preparedness,
    )

    prudence_pass = prudence_capacity >= execute_threshold
    restraint_pass = restraint >= restore_threshold
    lawful_alignment_pass = lawful >= execute_threshold
    drift_detected = drift_load >= restore_threshold

    if not state.identity_coordinate:
        return PrudenceForethoughtResult(
            status=GateStatus.HALT,
            reason="missing identity coordinate; prudence cannot execute without I* reference",
            action_authorized=False,
            prudence_pass=False,
            restraint_pass=False,
            lawful_alignment_pass=False,
            drift_detected=True,
            compression="No I*, no lawful foresight.",
        )

    if not state.intended_action.strip():
        return PrudenceForethoughtResult(
            status=GateStatus.RESTORE,
            reason="no intended action provided",
            action_authorized=False,
            prudence_pass=False,
            restraint_pass=restraint_pass,
            lawful_alignment_pass=lawful_alignment_pass,
            drift_detected=False,
            compression="Motion waits until direction becomes clear.",
        )

    if drift_load >= halt_threshold:
        return PrudenceForethoughtResult(
            status=GateStatus.HALT,
            reason="action captured by impulsivity, fear, fantasy, haste, reward seeking, or social pressure",
            action_authorized=False,
            prudence_pass=prudence_pass,
            restraint_pass=restraint_pass,
            lawful_alignment_pass=lawful_alignment_pass,
            drift_detected=True,
            compression="Motion captured by short horizon. Halt before execution.",
        )

    if prudence_capacity < restore_threshold:
        return PrudenceForethoughtResult(
            status=GateStatus.RESTORE,
            reason="prudence insufficient; restoration required before action",
            action_authorized=False,
            prudence_pass=False,
            restraint_pass=restraint_pass,
            lawful_alignment_pass=lawful_alignment_pass,
            drift_detected=drift_detected,
            compression="Wisdom waits until downstream becomes visible.",
        )

    if lawful < execute_threshold:
        return PrudenceForethoughtResult(
            status=GateStatus.HALT,
            reason="lawful alignment below execution threshold",
            action_authorized=False,
            prudence_pass=prudence_pass,
            restraint_pass=restraint_pass,
            lawful_alignment_pass=False,
            drift_detected=drift_detected,
            compression="Action misaligned with lawful direction.",
        )

    return PrudenceForethoughtResult(
        status=GateStatus.EXECUTE,
        reason="prudence passed downstream visibility, patience, restraint, preparedness, and lawful alignment",
        action_authorized=True,
        prudence_pass=True,
        restraint_pass=True,
        lawful_alignment_pass=True,
        drift_detected=drift_detected,
        compression="Wisdom sees downstream before motion executes.",
    )


def module_status():
    return {
        "module": "wisdom/proverbs_prudence_forethought_gate_243.py",
        "status": "PASS",
        "family": "Wisdom / Prudence & Forethought",
        "placement": "Correction & Rebuke -> Prudence -> Marketplace",
        "description": "Forecasts downstream consequence through prudence, patience, restraint, preparedness, and lawful alignment before execution.",
        "compression": "Wisdom sees downstream before motion executes.",
    }


if __name__ == "__main__":
    sample = PrudenceForethoughtInput(
        identity_coordinate="I*",
        intended_action="execute lawful motion",
        intended_outcome="coherent future stability",
        long_horizon_awareness=0.90,
        consequence_visibility=0.85,
        restraint_level=0.90,
        patience_level=0.85,
        lawful_alignment=0.95,
        preparedness_level=0.80,
        impulsivity_pressure=0.05,
        short_term_reward_pressure=0.05,
        fear_pressure=0.05,
        fantasy_pressure=0.00,
        haste_pressure=0.10,
        social_pressure=0.05,
    )

    result = proverbs_prudence_forethought_gate(sample)

    print("=== PROVERBS PRUDENCE & FORETHOUGHT GATE ===")
    print("status                    :", result.status.value)
    print("reason                    :", result.reason)
    print("action authorized         :", result.action_authorized)
    print("prudence pass             :", result.prudence_pass)
    print("restraint pass            :", result.restraint_pass)
    print("lawful alignment pass     :", result.lawful_alignment_pass)
    print("drift detected            :", result.drift_detected)
    print("compression               :", result.compression)
