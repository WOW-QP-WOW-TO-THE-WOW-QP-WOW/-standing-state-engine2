# wisdom/proverbs_marketplace_integrity_gate_243.py
# Standing State 243 — Engine 2
# Proverbs Marketplace Integrity Gate
#
# Placement:
# Companion & Influence -> Marketplace Integrity -> Marketplace
#
# Function:
# The marketplace magnifies character.
# Exchange, work, trade, public action, and visible output
# must pass integrity before entering the marketplace.

from dataclasses import dataclass
from enum import Enum


class GateStatus(str, Enum):
    EXECUTE = "EXECUTE"
    RESTORE = "RESTORE"
    HALT = "HALT"


@dataclass
class MarketplaceIntegrityInput:
    identity_coordinate: str
    marketplace_action: str
    exchange_context: str

    honesty_alignment: float = 1.0
    fairness_alignment: float = 1.0
    covenant_integrity: float = 1.0
    value_creation: float = 1.0
    stewardship_level: float = 1.0
    consequence_visibility: float = 1.0

    exploitation_pressure: float = 0.0
    manipulation_pressure: float = 0.0
    greed_pressure: float = 0.0
    unjust_gain_pressure: float = 0.0
    reputation_hunger: float = 0.0
    shortcut_pressure: float = 0.0


@dataclass
class MarketplaceIntegrityResult:
    status: GateStatus
    reason: str
    marketplace_authorized: bool
    honesty_pass: bool
    fairness_pass: bool
    covenant_pass: bool
    drift_detected: bool
    compression: str


def clamp(value: float) -> float:
    return max(0.0, min(1.0, value))


def proverbs_marketplace_integrity_gate(
    state: MarketplaceIntegrityInput,
    restore_threshold: float = 0.35,
    execute_threshold: float = 0.70,
    halt_threshold: float = 0.65,
) -> MarketplaceIntegrityResult:
    """
    Proverbs Marketplace Integrity Gate:
    Marketplace action is treated as visible character under exchange.

    It must be filtered through:
    - honesty
    - fairness
    - covenant integrity
    - value creation
    - stewardship
    - consequence visibility

    It halts when action is captured by:
    - exploitation
    - manipulation
    - greed
    - unjust gain
    - reputation hunger
    - shortcuts
    """

    honesty = clamp(state.honesty_alignment)
    fairness = clamp(state.fairness_alignment)
    covenant = clamp(state.covenant_integrity)
    value = clamp(state.value_creation)
    stewardship = clamp(state.stewardship_level)
    consequence = clamp(state.consequence_visibility)

    exploitation = clamp(state.exploitation_pressure)
    manipulation = clamp(state.manipulation_pressure)
    greed = clamp(state.greed_pressure)
    unjust_gain = clamp(state.unjust_gain_pressure)
    reputation = clamp(state.reputation_hunger)
    shortcut = clamp(state.shortcut_pressure)

    drift_load = max(
        exploitation,
        manipulation,
        greed,
        unjust_gain,
        reputation,
        shortcut,
    )

    marketplace_capacity = min(
        honesty,
        fairness,
        covenant,
        value,
        stewardship,
        consequence,
    )

    honesty_pass = honesty >= execute_threshold
    fairness_pass = fairness >= execute_threshold
    covenant_pass = covenant >= execute_threshold
    drift_detected = drift_load >= restore_threshold

    if not state.identity_coordinate:
        return MarketplaceIntegrityResult(
            status=GateStatus.HALT,
            reason="missing identity coordinate; marketplace action cannot execute without I* reference",
            marketplace_authorized=False,
            honesty_pass=False,
            fairness_pass=False,
            covenant_pass=False,
            drift_detected=True,
            compression="No I*, no lawful marketplace action.",
        )

    if not state.marketplace_action.strip():
        return MarketplaceIntegrityResult(
            status=GateStatus.RESTORE,
            reason="no marketplace action present; restraint remains admissible",
            marketplace_authorized=False,
            honesty_pass=honesty_pass,
            fairness_pass=fairness_pass,
            covenant_pass=covenant_pass,
            drift_detected=False,
            compression="Marketplace waits until exchange has lawful form.",
        )

    if drift_load >= halt_threshold:
        return MarketplaceIntegrityResult(
            status=GateStatus.HALT,
            reason="marketplace action captured by exploitation, manipulation, greed, unjust gain, reputation hunger, or shortcut pressure",
            marketplace_authorized=False,
            honesty_pass=honesty_pass,
            fairness_pass=fairness_pass,
            covenant_pass=covenant_pass,
            drift_detected=True,
            compression="Exchange captured by drift. Halt before public force.",
        )

    if honesty < execute_threshold:
        return MarketplaceIntegrityResult(
            status=GateStatus.HALT,
            reason="honesty alignment below marketplace execution threshold",
            marketplace_authorized=False,
            honesty_pass=False,
            fairness_pass=fairness_pass,
            covenant_pass=covenant_pass,
            drift_detected=drift_detected,
            compression="Dishonest exchange cannot carry lawful force.",
        )

    if fairness < execute_threshold:
        return MarketplaceIntegrityResult(
            status=GateStatus.HALT,
            reason="fairness alignment below marketplace execution threshold",
            marketplace_authorized=False,
            honesty_pass=honesty_pass,
            fairness_pass=False,
            covenant_pass=covenant_pass,
            drift_detected=drift_detected,
            compression="Unjust measure cannot enter lawful exchange.",
        )

    if covenant < execute_threshold:
        return MarketplaceIntegrityResult(
            status=GateStatus.HALT,
            reason="covenant integrity below marketplace execution threshold",
            marketplace_authorized=False,
            honesty_pass=honesty_pass,
            fairness_pass=fairness_pass,
            covenant_pass=False,
            drift_detected=drift_detected,
            compression="Marketplace action cannot bypass covenant integrity.",
        )

    if marketplace_capacity < restore_threshold:
        return MarketplaceIntegrityResult(
            status=GateStatus.RESTORE,
            reason="marketplace action requires restoration: value, stewardship, consequence, honesty, fairness, or covenant is insufficient",
            marketplace_authorized=False,
            honesty_pass=honesty_pass,
            fairness_pass=fairness_pass,
            covenant_pass=covenant_pass,
            drift_detected=drift_detected,
            compression="Marketplace waits until integrity can carry exchange.",
        )

    return MarketplaceIntegrityResult(
        status=GateStatus.EXECUTE,
        reason="marketplace action passed honesty, fairness, covenant integrity, value creation, stewardship, consequence, and drift checks",
        marketplace_authorized=True,
        honesty_pass=True,
        fairness_pass=True,
        covenant_pass=True,
        drift_detected=drift_detected,
        compression="The marketplace magnifies character.",
    )


def module_status():
    return {
        "module": "wisdom/proverbs_marketplace_integrity_gate_243.py",
        "status": "PASS",
        "family": "Wisdom / Marketplace Integrity",
        "placement": "Companion & Influence -> Marketplace Integrity -> Marketplace",
        "description": "Filters exchange through honesty, fairness, covenant integrity, value creation, stewardship, consequence visibility, and drift detection before public action.",
        "compression": "The marketplace magnifies character.",
    }


if __name__ == "__main__":
    sample = MarketplaceIntegrityInput(
        identity_coordinate="I*",
        marketplace_action="enter lawful exchange",
        exchange_context="public service, value creation, and visible output",
        honesty_alignment=0.95,
        fairness_alignment=0.90,
        covenant_integrity=0.95,
        value_creation=0.90,
        stewardship_level=0.85,
        consequence_visibility=0.85,
        exploitation_pressure=0.00,
        manipulation_pressure=0.00,
        greed_pressure=0.05,
        unjust_gain_pressure=0.00,
        reputation_hunger=0.05,
        shortcut_pressure=0.05,
    )

    result = proverbs_marketplace_integrity_gate(sample)

    print("=== PROVERBS MARKETPLACE INTEGRITY GATE ===")
    print("status                    :", result.status.value)
    print("reason                    :", result.reason)
    print("marketplace authorized    :", result.marketplace_authorized)
    print("honesty pass              :", result.honesty_pass)
    print("fairness pass             :", result.fairness_pass)
    print("covenant pass             :", result.covenant_pass)
    print("drift detected            :", result.drift_detected)
    print("compression               :", result.compression)
