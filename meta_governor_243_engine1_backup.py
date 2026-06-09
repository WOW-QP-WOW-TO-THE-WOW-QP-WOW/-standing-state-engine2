# meta_governor_243.py
# Standing State 243-node lattice
# Meta Governor with NSRL-11 Rule 19 invariant gate
#
# NSRL-11:
# Non-Sacrifice Regulatory Law of the Eleven Systems
#
# Runtime order:
# Identity Coordinate -> Rule 19 Invariant -> Meta Governor -> Execution

from dataclasses import dataclass
from enum import Enum
from typing import List

from nsrl11_rule19_invariant import (
    Rule19State,
    rule19_invariant_gate,
    Rule19Action,
)


class MetaAction(Enum):
    CONTINUE = "CONTINUE"
    EARLY_REBALANCE = "EARLY_REBALANCE"
    META_REPAIR = "META_REPAIR"
    HALT_NONESSENTIAL = "HALT_NONESSENTIAL"
    RULE19_RESTORE = "RULE19_RESTORE"
    RULE19_HALT = "RULE19_HALT"
    RULE19_WITNESS = "RULE19_WITNESS"


@dataclass
class OrganState:
    name: str
    risk: float
    essential: bool = False


@dataclass
class MetaDecision:
    action: str
    reason: str
    execution_allowed: bool
    priority_organs: List[str]
    suppressed_organs: List[str]
    repair_organs: List[str]
    rule19_action: str


ESSENTIAL_ORGANS = {
    "NERVOUS",
    "CIRCULATORY",
    "RESPIRATORY",
    "ENDOCRINE",
    "IMMUNE",
    "INTEGUMENTARY",
}


NONESSENTIAL_UNDER_THREAT = {
    "DIGESTIVE",
    "EXCRETORY",
    "MUSCULOSKELETAL",
}


def meta_governor_decision(
    organs: List[OrganState],
    identity_lock: float = 1.0,
    phase_locked: bool = True,
    contradiction: float = 0.0,
    velocity_debt: float = 0.2,
    restoration_capacity: float = 0.8,
    sacrificed: bool = False,
) -> MetaDecision:
    """
    Meta Governor decision layer.

    Rule 19 is evaluated first.
    No organ-system decision can override identity invariance.
    """

    max_risk = max((o.risk for o in organs), default=0.0)
    high_risk = [o.name for o in organs if o.risk >= 0.70]
    critical_risk = [o.name for o in organs if o.risk >= 0.90]
    rising_risk = [o.name for o in organs if 0.45 <= o.risk < 0.70]

    priority_organs = [
        o.name for o in organs
        if o.name in ESSENTIAL_ORGANS and o.risk >= 0.45
    ]

    suppressed_organs = [
        o.name for o in organs
        if o.name in NONESSENTIAL_UNDER_THREAT and max_risk >= 0.70
    ]

    repair_organs = [
        o.name for o in organs
        if o.risk >= 0.70 and o.name not in suppressed_organs
    ]

    integrity = 1.0
    if critical_risk:
        integrity = 0.75
    elif high_risk:
        integrity = 0.85
    elif rising_risk:
        integrity = 0.95

    rule19_state = Rule19State(
        node_id=19,
        system_name="META_GOVERNOR",
        identity_lock=identity_lock,
        integrity=integrity,
        contradiction=contradiction,
        velocity_debt=velocity_debt,
        restoration_capacity=restoration_capacity,
        phase_locked=phase_locked,
        sacrificed=sacrificed,
    )

    rule19 = rule19_invariant_gate(rule19_state)

    if rule19 == Rule19Action.HALT:
        return MetaDecision(
            action=MetaAction.RULE19_HALT.value,
            reason="Rule 19 halt: identity, integrity, non-sacrifice, or velocity-debt invariant failed.",
            execution_allowed=False,
            priority_organs=priority_organs,
            suppressed_organs=suppressed_organs,
            repair_organs=repair_organs,
            rule19_action=rule19.value,
        )

    if rule19 == Rule19Action.RESTORE:
        return MetaDecision(
            action=MetaAction.RULE19_RESTORE.value,
            reason="Rule 19 restore: identity lock or integrity requires restoration before execution.",
            execution_allowed=False,
            priority_organs=priority_organs,
            suppressed_organs=suppressed_organs,
            repair_organs=repair_organs,
            rule19_action=rule19.value,
        )

    if rule19 == Rule19Action.WITNESS:
        return MetaDecision(
            action=MetaAction.RULE19_WITNESS.value,
            reason="Rule 19 witness: contradiction must be observed and resolved, not persuaded away.",
            execution_allowed=False,
            priority_organs=priority_organs,
            suppressed_organs=suppressed_organs,
            repair_organs=repair_organs,
            rule19_action=rule19.value,
        )

    if critical_risk:
        return MetaDecision(
            action=MetaAction.HALT_NONESSENTIAL.value,
            reason="Multiple organs at critical risk. Suspend nonessential execution.",
            execution_allowed=False,
            priority_organs=priority_organs,
            suppressed_organs=suppressed_organs,
            repair_organs=repair_organs,
            rule19_action=rule19.value,
        )

    if high_risk:
        return MetaDecision(
            action=MetaAction.META_REPAIR.value,
            reason="Multiple organs at high risk. Whole-organism repair mode required.",
            execution_allowed=False,
            priority_organs=priority_organs,
            suppressed_organs=suppressed_organs,
            repair_organs=repair_organs,
            rule19_action=rule19.value,
        )

    if rising_risk:
        return MetaDecision(
            action=MetaAction.EARLY_REBALANCE.value,
            reason="Early risk detected. Adjust before debt becomes structural.",
            execution_allowed=True,
            priority_organs=priority_organs,
            suppressed_organs=[],
            repair_organs=[],
            rule19_action=rule19.value,
        )

    return MetaDecision(
        action=MetaAction.CONTINUE.value,
        reason="All organs below rising-risk threshold. Continue lawful execution.",
        execution_allowed=True,
        priority_organs=[],
        suppressed_organs=[],
        repair_organs=[],
        rule19_action=rule19.value,
    )


def print_decision(decision: MetaDecision) -> None:
    print("\n=== META GOVERNOR DECISION ===")
    print(f"action            : {decision.action}")
    print(f"reason            : {decision.reason}")
    print(f"execution allowed : {decision.execution_allowed}")
    print(f"rule 19 action    : {decision.rule19_action}")
    print(f"priority organs   : {decision.priority_organs}")
    print(f"suppressed organs : {decision.suppressed_organs}")
    print(f"repair organs     : {decision.repair_organs}")


if __name__ == "__main__":
    tests = {
        "DRIVING_X8": [
            OrganState("NERVOUS", 0.82, True),
            OrganState("CIRCULATORY", 0.76, True),
            OrganState("RESPIRATORY", 0.74, True),
            OrganState("DIGESTIVE", 0.20),
            OrganState("EXCRETORY", 0.25),
            OrganState("MUSCULOSKELETAL", 0.65),
        ],
        "UNDER_THREAT_X6": [
            OrganState("NERVOUS", 0.96, True),
            OrganState("ENDOCRINE", 0.91, True),
            OrganState("IMMUNE", 0.93, True),
            OrganState("CIRCULATORY", 0.92, True),
            OrganState("INTEGUMENTARY", 0.90, True),
            OrganState("DIGESTIVE", 0.40),
            OrganState("EXCRETORY", 0.44),
            OrganState("MUSCULOSKELETAL", 0.70),
        ],
        "DEEP_WORK_X10": [
            OrganState("NERVOUS", 0.58, True),
            OrganState("CIRCULATORY", 0.48, True),
            OrganState("RESPIRATORY", 0.46, True),
            OrganState("DIGESTIVE", 0.25),
        ],
        "SLEEPING_X6": [
            OrganState("NERVOUS", 0.20, True),
            OrganState("CIRCULATORY", 0.18, True),
            OrganState("RESPIRATORY", 0.16, True),
            OrganState("DIGESTIVE", 0.12),
        ],
        "RULE19_CONTRADICTION_TEST": [
            OrganState("NERVOUS", 0.20, True),
            OrganState("CIRCULATORY", 0.20, True),
        ],
    }

    for name, organs in tests.items():
        print(f"\n--- TEST: {name} ---")

        if name == "RULE19_CONTRADICTION_TEST":
            decision = meta_governor_decision(
                organs,
                contradiction=1.0,
            )
        else:
            decision = meta_governor_decision(organs)

        print_decision(decision)
