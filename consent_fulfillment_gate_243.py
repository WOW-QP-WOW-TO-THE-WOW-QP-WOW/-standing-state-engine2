# consent_fulfillment_gate_243.py
# Standing State 243-node lattice
# Consent + Fulfillment Gate
#
# Built from the phone-number / identity-coordinate principle:
#
# Correct coordinate does not equal lawful access.
# Lawful access does not equal lawful fulfillment.
#
# Runtime order:
# coordinate -> consent -> fulfillment -> modulation

from dataclasses import dataclass
from enum import Enum


class ConsentAction(Enum):
    GRANT_FULFILLMENT = "GRANT_FULFILLMENT"
    REJECT_WRONG_COORDINATE = "REJECT_WRONG_COORDINATE"
    DENY_NO_CONSENT = "DENY_NO_CONSENT"
    RESTORE_BEFORE_FULFILLMENT = "RESTORE_BEFORE_FULFILLMENT"
    HALT_SACRIFICE_REQUEST = "HALT_SACRIFICE_REQUEST"
    WITNESS_CONTRADICTION = "WITNESS_CONTRADICTION"


@dataclass
class FulfillmentRequest:
    requester: str
    identity_coordinate: str
    requested_coordinate: str

    consent_granted: bool
    request_pressure: float
    fulfillment_capacity: float
    contradiction: float
    requires_sacrifice: bool
    integrity: float


@dataclass
class FulfillmentDecision:
    requester: str
    action: str
    reason: str
    lawful_connection: bool
    consent_valid: bool
    fulfillment_allowed: bool


def consent_fulfillment_gate(req: FulfillmentRequest) -> FulfillmentDecision:
    """
    Evaluates whether a request may lawfully proceed.

    A correct coordinate permits connection only.
    Consent determines access.
    Fulfillment capacity determines whether execution may proceed.
    """

    if req.requested_coordinate != req.identity_coordinate:
        return FulfillmentDecision(
            requester=req.requester,
            action=ConsentAction.REJECT_WRONG_COORDINATE.value,
            reason="Wrong coordinate. No lawful connection.",
            lawful_connection=False,
            consent_valid=False,
            fulfillment_allowed=False,
        )

    if not req.consent_granted:
        return FulfillmentDecision(
            requester=req.requester,
            action=ConsentAction.DENY_NO_CONSENT.value,
            reason="Correct coordinate reached, yet consent was not granted.",
            lawful_connection=True,
            consent_valid=False,
            fulfillment_allowed=False,
        )

    if req.contradiction > 0:
        return FulfillmentDecision(
            requester=req.requester,
            action=ConsentAction.WITNESS_CONTRADICTION.value,
            reason="Consent exists, yet contradiction remains. Witness before fulfillment.",
            lawful_connection=True,
            consent_valid=True,
            fulfillment_allowed=False,
        )

    if req.requires_sacrifice:
        return FulfillmentDecision(
            requester=req.requester,
            action=ConsentAction.HALT_SACRIFICE_REQUEST.value,
            reason="Request requires sacrifice. NSRL-11 forbids sacrificial fulfillment.",
            lawful_connection=True,
            consent_valid=True,
            fulfillment_allowed=False,
        )

    if req.integrity < 0.90:
        return FulfillmentDecision(
            requester=req.requester,
            action=ConsentAction.RESTORE_BEFORE_FULFILLMENT.value,
            reason="Integrity below lawful fulfillment threshold.",
            lawful_connection=True,
            consent_valid=True,
            fulfillment_allowed=False,
        )

    if req.request_pressure > req.fulfillment_capacity:
        return FulfillmentDecision(
            requester=req.requester,
            action=ConsentAction.RESTORE_BEFORE_FULFILLMENT.value,
            reason="Request pressure exceeds fulfillment capacity.",
            lawful_connection=True,
            consent_valid=True,
            fulfillment_allowed=False,
        )

    return FulfillmentDecision(
        requester=req.requester,
        action=ConsentAction.GRANT_FULFILLMENT.value,
        reason="Correct coordinate, consent, integrity, and capacity verified. Fulfillment permitted.",
        lawful_connection=True,
        consent_valid=True,
        fulfillment_allowed=True,
    )


def print_decision(decision: FulfillmentDecision) -> None:
    print("\n=== CONSENT + FULFILLMENT GATE ===")
    print(f"requester             : {decision.requester}")
    print(f"action                : {decision.action}")
    print(f"reason                : {decision.reason}")
    print(f"lawful connection     : {decision.lawful_connection}")
    print(f"consent valid         : {decision.consent_valid}")
    print(f"fulfillment allowed   : {decision.fulfillment_allowed}")


if __name__ == "__main__":
    TRUE_COORDINATE = "I_STAR"

    tests = [
        FulfillmentRequest(
            requester="RIGHT_COORDINATE_WITH_CONSENT",
            identity_coordinate=TRUE_COORDINATE,
            requested_coordinate="I_STAR",
            consent_granted=True,
            request_pressure=0.30,
            fulfillment_capacity=0.80,
            contradiction=0.0,
            requires_sacrifice=False,
            integrity=0.96,
        ),
        FulfillmentRequest(
            requester="WRONG_COORDINATE",
            identity_coordinate=TRUE_COORDINATE,
            requested_coordinate="FALSE_ADDRESS",
            consent_granted=True,
            request_pressure=0.30,
            fulfillment_capacity=0.80,
            contradiction=0.0,
            requires_sacrifice=False,
            integrity=0.96,
        ),
        FulfillmentRequest(
            requester="NO_CONSENT",
            identity_coordinate=TRUE_COORDINATE,
            requested_coordinate="I_STAR",
            consent_granted=False,
            request_pressure=0.30,
            fulfillment_capacity=0.80,
            contradiction=0.0,
            requires_sacrifice=False,
            integrity=0.96,
        ),
        FulfillmentRequest(
            requester="CONTRADICTION_PRESENT",
            identity_coordinate=TRUE_COORDINATE,
            requested_coordinate="I_STAR",
            consent_granted=True,
            request_pressure=0.30,
            fulfillment_capacity=0.80,
            contradiction=1.0,
            requires_sacrifice=False,
            integrity=0.96,
        ),
        FulfillmentRequest(
            requester="SACRIFICE_REQUEST",
            identity_coordinate=TRUE_COORDINATE,
            requested_coordinate="I_STAR",
            consent_granted=True,
            request_pressure=0.30,
            fulfillment_capacity=0.80,
            contradiction=0.0,
            requires_sacrifice=True,
            integrity=0.96,
        ),
        FulfillmentRequest(
            requester="OVER_CAPACITY",
            identity_coordinate=TRUE_COORDINATE,
            requested_coordinate="I_STAR",
            consent_granted=True,
            request_pressure=0.95,
            fulfillment_capacity=0.70,
            contradiction=0.0,
            requires_sacrifice=False,
            integrity=0.96,
        ),
    ]

    for test in tests:
        print_decision(consent_fulfillment_gate(test))
