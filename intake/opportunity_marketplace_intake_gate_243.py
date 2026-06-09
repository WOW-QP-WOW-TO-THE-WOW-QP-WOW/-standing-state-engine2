# intake/opportunity_marketplace_intake_gate_243.py
# Standing State 243 — Engine 2
# Opportunity / Marketplace Intake Gate
#
# Function:
# Govern offers, opportunities, partnerships, public platforms,
# business moves, money paths, and marketplace invitations before pursuit.
#
# Compression:
# Opportunities enter pursuit only after gain remains lawful.

from dataclasses import dataclass
from enum import Enum


class GateStatus(str, Enum):
    EXECUTE = "EXECUTE"
    RESTORE = "RESTORE"
    HALT = "HALT"


@dataclass
class OpportunityMarketplaceInput:
    identity_coordinate: str
    opportunity_signal: str
    marketplace_context: str

    identity_alignment: float = 1.0
    marketplace_integrity: float = 1.0
    stewardship_alignment: float = 1.0
    long_horizon_value: float = 1.0
    capacity_fit: float = 1.0
    lawful_gain_value: float = 1.0

    validation_pressure: float = 0.0
    greed_pressure: float = 0.0
    urgency_pressure: float = 0.0
    shortcut_pressure: float = 0.0
    reputation_hunger: float = 0.0
    overextension_pressure: float = 0.0


@dataclass
class OpportunityMarketplaceResult:
    status: GateStatus
    reason: str
    opportunity_admitted: bool
    pursuit_authorized: bool
    recommended_path: str
    drift_detected: bool
    compression: str


def clamp(value: float) -> float:
    return max(0.0, min(1.0, value))


def opportunity_marketplace_intake_gate(
    state: OpportunityMarketplaceInput,
    restore_threshold: float = 0.35,
    execute_threshold: float = 0.70,
    halt_threshold: float = 0.65,
) -> OpportunityMarketplaceResult:
    """
    Opportunity / Marketplace Intake Gate:
    Opportunities are treated as gain-force and public-path force.

    They must be filtered through:
    - identity alignment
    - marketplace integrity
    - stewardship alignment
    - long-horizon value
    - capacity fit
    - lawful gain value

    It halts when opportunity pursuit is captured by:
    - validation pressure
    - greed pressure
    - urgency pressure
    - shortcut pressure
    - reputation hunger
    - overextension pressure
    """

    identity = clamp(state.identity_alignment)
    marketplace = clamp(state.marketplace_integrity)
    stewardship = clamp(state.stewardship_alignment)
    horizon = clamp(state.long_horizon_value)
    capacity = clamp(state.capacity_fit)
    gain = clamp(state.lawful_gain_value)

    validation = clamp(state.validation_pressure)
    greed = clamp(state.greed_pressure)
    urgency = clamp(state.urgency_pressure)
    shortcut = clamp(state.shortcut_pressure)
    reputation = clamp(state.reputation_hunger)
    overextension = clamp(state.overextension_pressure)

    drift_load = max(
        validation,
        greed,
        urgency,
        shortcut,
        reputation,
        overextension,
    )

    opportunity_capacity = min(
        identity,
        marketplace,
        stewardship,
        horizon,
        capacity,
        gain,
    )

    if not state.identity_coordinate:
        return OpportunityMarketplaceResult(
            status=GateStatus.HALT,
            reason="missing identity coordinate; opportunity cannot be processed without I* reference",
            opportunity_admitted=False,
            pursuit_authorized=False,
            recommended_path="HALT -> I* Phase Lock Guardian",
            drift_detected=True,
            compression="No I*, no lawful opportunity.",
        )

    if not state.opportunity_signal.strip():
        return OpportunityMarketplaceResult(
            status=GateStatus.RESTORE,
            reason="no opportunity signal present",
            opportunity_admitted=False,
            pursuit_authorized=False,
            recommended_path="RESTORE -> wait for addressable opportunity signal",
            drift_detected=False,
            compression="Opportunity intake waits until signal becomes addressable.",
        )

    if drift_load >= halt_threshold:
        return OpportunityMarketplaceResult(
            status=GateStatus.HALT,
            reason="opportunity captured by validation, greed, urgency, shortcuts, reputation hunger, or overextension",
            opportunity_admitted=False,
            pursuit_authorized=False,
            recommended_path="HALT -> Desire Governance / Wealth Stewardship / Marketplace Integrity",
            drift_detected=True,
            compression="Opportunity captured by drift. Halt before pursuit.",
        )

    if identity < execute_threshold:
        return OpportunityMarketplaceResult(
            status=GateStatus.HALT,
            reason="identity alignment below execution threshold",
            opportunity_admitted=False,
            pursuit_authorized=False,
            recommended_path="HALT -> I* Phase Lock Guardian / Self-Witness",
            drift_detected=drift_load >= restore_threshold,
            compression="Opportunity cannot redirect identity.",
        )

    if marketplace < execute_threshold:
        return OpportunityMarketplaceResult(
            status=GateStatus.RESTORE,
            reason="marketplace integrity below execution threshold",
            opportunity_admitted=True,
            pursuit_authorized=False,
            recommended_path="RESTORE -> Proverbs Marketplace Integrity Gate",
            drift_detected=drift_load >= restore_threshold,
            compression="Marketplace integrity restores before pursuit.",
        )

    if stewardship < execute_threshold:
        return OpportunityMarketplaceResult(
            status=GateStatus.RESTORE,
            reason="stewardship alignment below execution threshold",
            opportunity_admitted=True,
            pursuit_authorized=False,
            recommended_path="RESTORE -> Wealth & Stewardship Gate",
            drift_detected=drift_load >= restore_threshold,
            compression="Gain waits until stewardship can carry it.",
        )

    if capacity < restore_threshold:
        return OpportunityMarketplaceResult(
            status=GateStatus.RESTORE,
            reason="capacity fit below restoration threshold",
            opportunity_admitted=True,
            pursuit_authorized=False,
            recommended_path="RESTORE -> Metabolic Debt / Sabbath Restoration",
            drift_detected=drift_load >= restore_threshold,
            compression="Opportunity waits until capacity can survive pursuit.",
        )

    if horizon < execute_threshold:
        return OpportunityMarketplaceResult(
            status=GateStatus.RESTORE,
            reason="long-horizon value below execution threshold",
            opportunity_admitted=True,
            pursuit_authorized=False,
            recommended_path="RESTORE -> Prudence & Forethought Gate",
            drift_detected=drift_load >= restore_threshold,
            compression="Short-horizon gain cannot govern pursuit.",
        )

    if opportunity_capacity < restore_threshold:
        return OpportunityMarketplaceResult(
            status=GateStatus.RESTORE,
            reason="opportunity capacity below restoration threshold",
            opportunity_admitted=True,
            pursuit_authorized=False,
            recommended_path="RESTORE -> Opportunity review stack",
            drift_detected=drift_load >= restore_threshold,
            compression="Opportunity waits until lawful gain can hold.",
        )

    return OpportunityMarketplaceResult(
        status=GateStatus.EXECUTE,
        reason="opportunity passed identity, marketplace integrity, stewardship, horizon, capacity, gain, and drift checks",
        opportunity_admitted=True,
        pursuit_authorized=True,
        recommended_path="EXECUTE -> Marketplace Integrity / Wealth Stewardship / 243 Runtime",
        drift_detected=drift_load >= restore_threshold,
        compression="Opportunities enter pursuit only after gain remains lawful.",
    )


def module_status():
    return {
        "module": "intake/opportunity_marketplace_intake_gate_243.py",
        "status": "PASS",
        "family": "Intake / Opportunity Marketplace",
        "placement": "Opportunity Signal -> Marketplace Intake -> Pursuit / Runtime",
        "description": "Routes opportunities through identity alignment, marketplace integrity, stewardship, long-horizon value, capacity fit, lawful gain, and drift detection before pursuit.",
        "compression": "Opportunities enter pursuit only after gain remains lawful.",
    }


if __name__ == "__main__":
    sample = OpportunityMarketplaceInput(
        identity_coordinate="I*",
        opportunity_signal="lawful marketplace opportunity",
        marketplace_context="evaluate offer before pursuit",
        identity_alignment=0.95,
        marketplace_integrity=0.90,
        stewardship_alignment=0.90,
        long_horizon_value=0.85,
        capacity_fit=0.85,
        lawful_gain_value=0.90,
        validation_pressure=0.05,
        greed_pressure=0.05,
        urgency_pressure=0.05,
        shortcut_pressure=0.00,
        reputation_hunger=0.05,
        overextension_pressure=0.05,
    )

    result = opportunity_marketplace_intake_gate(sample)

    print("=== OPPORTUNITY / MARKETPLACE INTAKE GATE ===")
    print("status                  :", result.status.value)
    print("reason                  :", result.reason)
    print("opportunity admitted    :", result.opportunity_admitted)
    print("pursuit authorized      :", result.pursuit_authorized)
    print("recommended path        :", result.recommended_path)
    print("drift detected          :", result.drift_detected)
    print("compression             :", result.compression)
