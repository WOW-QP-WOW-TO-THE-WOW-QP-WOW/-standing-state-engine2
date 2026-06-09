# intake/run_intake_suite_243.py
# Standing State 243 — Engine 2
# Intake Suite Runner
#
# Function:
# Runs the real-world intake perimeter:
# Decision, Event, Relationship, Opportunity, Health Signal.
#
# Compression:
# Life enters through intake before motion hardens.

from decision_intake_gate_243 import DecisionIntakeInput, decision_intake_gate
from event_intake_gate_243 import EventIntakeInput, event_intake_gate
from relationship_intake_gate_243 import RelationshipIntakeInput, relationship_intake_gate
from opportunity_marketplace_intake_gate_243 import (
    OpportunityMarketplaceInput,
    opportunity_marketplace_intake_gate,
)
from health_signal_intake_gate_243 import HealthSignalIntakeInput, health_signal_intake_gate


def run_intake_suite():
    results = []

    decision = decision_intake_gate(
        DecisionIntakeInput(
            identity_coordinate="I*",
            decision_question="Should this action execute?",
            intended_action="execute lawful next step",
            clarity_level=0.90,
            prudence_alignment=0.90,
            counsel_alignment=0.85,
            desire_alignment=0.90,
            marketplace_integrity=0.90,
            first_principle_alignment=0.95,
        )
    )
    results.append(("Decision Intake", decision.status.value, decision.compression))

    event = event_intake_gate(
        EventIntakeInput(
            identity_coordinate="I*",
            event_signal="unexpected external event",
            event_context="respond without identity drift",
            identity_stability=0.95,
            perception_admissibility=0.90,
            interpretation_clarity=0.85,
            jurisdiction_alignment=0.95,
            restoration_capacity=0.85,
            response_readiness=0.90,
        )
    )
    results.append(("Event Intake", event.status.value, event.compression))

    relationship = relationship_intake_gate(
        RelationshipIntakeInput(
            identity_coordinate="I*",
            relationship_signal="potential lawful companion or collaborator",
            relationship_context="evaluate proximity before deeper influence",
            integrity_alignment=0.95,
            mutual_restoration_value=0.85,
            boundary_respect=0.90,
            correction_receptivity=0.85,
            lawful_direction_alignment=0.90,
            peace_after_projection=0.85,
        )
    )
    results.append(("Relationship Intake", relationship.status.value, relationship.compression))

    opportunity = opportunity_marketplace_intake_gate(
        OpportunityMarketplaceInput(
            identity_coordinate="I*",
            opportunity_signal="lawful marketplace opportunity",
            marketplace_context="evaluate offer before pursuit",
            identity_alignment=0.95,
            marketplace_integrity=0.90,
            stewardship_alignment=0.90,
            long_horizon_value=0.85,
            capacity_fit=0.85,
            lawful_gain_value=0.90,
        )
    )
    results.append(("Opportunity Intake", opportunity.status.value, opportunity.compression))

    health = health_signal_intake_gate(
        HealthSignalIntakeInput(
            identity_coordinate="I*",
            health_signal="fatigue signal after sustained work",
            biological_context="evaluate restoration need without identity drift",
            identity_stability=0.95,
            signal_clarity=0.85,
            metabolic_capacity=0.80,
            restoration_need_awareness=0.90,
            sabbath_alignment=0.85,
            action_readiness=0.80,
        )
    )
    results.append(("Health Signal Intake", health.status.value, health.compression))

    all_execute = all(status == "EXECUTE" for _, status, _ in results)

    print("=== ENGINE 2 INTAKE SUITE ===")
    print("suite status       :", "INTAKE_SUITE_PASS" if all_execute else "INTAKE_SUITE_REVIEW")
    print("intake operational :", all_execute)
    print()

    for name, status, compression in results:
        print(f"{name:28} {status:8} {compression}")

    print()
    print("--- COMPRESSION ---")
    print("Life enters through intake before motion hardens.")
    print("Decision, event, relationship, opportunity, and health signals are routed before execution.")
    print("Identity remains the coordinate. Runtime receives only filtered motion.")


if __name__ == "__main__":
    run_intake_suite()
