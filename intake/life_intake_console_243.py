# intake/life_intake_console_243.py
# Standing State 243 — Engine 2
# Life Intake Console — The Doorway of Lawful Motion
#
# Core Law:
# Life enters through the console.
# Identity remains the coordinate.
# Only filtered motion reaches the runtime.

from dataclasses import dataclass
from enum import Enum

from decision_intake_gate_243 import DecisionIntakeInput, decision_intake_gate
from event_intake_gate_243 import EventIntakeInput, event_intake_gate
from relationship_intake_gate_243 import RelationshipIntakeInput, relationship_intake_gate
from opportunity_marketplace_intake_gate_243 import (
    OpportunityMarketplaceInput,
    opportunity_marketplace_intake_gate,
)
from health_signal_intake_gate_243 import HealthSignalIntakeInput, health_signal_intake_gate


class GateStatus(str, Enum):
    EXECUTE = "EXECUTE"
    RESTORE = "RESTORE"
    HALT = "HALT"


class InputType(str, Enum):
    DECISION = "DECISION"
    EVENT = "EVENT"
    RELATIONSHIP = "RELATIONSHIP"
    OPPORTUNITY = "OPPORTUNITY"
    HEALTH = "HEALTH"


@dataclass
class LifeIntakeConsoleInput:
    identity_coordinate: str
    input_type: InputType
    life_signal: str
    context: str = ""


@dataclass
class LifeIntakeConsoleResult:
    status: GateStatus
    input_type: str
    admitted: bool
    runtime_authorized: bool
    recommended_path: str
    reason: str
    compression: str


def life_intake_console(state: LifeIntakeConsoleInput) -> LifeIntakeConsoleResult:
    if not state.identity_coordinate:
        return LifeIntakeConsoleResult(
            status=GateStatus.HALT,
            input_type=str(state.input_type),
            admitted=False,
            runtime_authorized=False,
            recommended_path="HALT -> I* Phase Lock Guardian",
            reason="missing identity coordinate; life input cannot enter runtime",
            compression="No I*, no lawful intake.",
        )

    if not state.life_signal.strip():
        return LifeIntakeConsoleResult(
            status=GateStatus.RESTORE,
            input_type=str(state.input_type),
            admitted=False,
            runtime_authorized=False,
            recommended_path="RESTORE -> wait for addressable life signal",
            reason="no life signal present",
            compression="Life intake waits until signal becomes addressable.",
        )

    if state.input_type == InputType.DECISION:
        result = decision_intake_gate(
            DecisionIntakeInput(
                identity_coordinate=state.identity_coordinate,
                decision_question=state.life_signal,
                intended_action=state.context or "lawful next action",
            )
        )

        return LifeIntakeConsoleResult(
            status=GateStatus(result.status.value),
            input_type=state.input_type.value,
            admitted=result.decision_authorized,
            runtime_authorized=result.decision_authorized,
            recommended_path=result.recommended_path,
            reason=result.reason,
            compression=result.compression,
        )

    if state.input_type == InputType.EVENT:
        result = event_intake_gate(
            EventIntakeInput(
                identity_coordinate=state.identity_coordinate,
                event_signal=state.life_signal,
                event_context=state.context or "event requires lawful interpretation",
            )
        )

        return LifeIntakeConsoleResult(
            status=GateStatus(result.status.value),
            input_type=state.input_type.value,
            admitted=result.event_admitted,
            runtime_authorized=result.response_authorized,
            recommended_path=result.recommended_path,
            reason=result.reason,
            compression=result.compression,
        )

    if state.input_type == InputType.RELATIONSHIP:
        result = relationship_intake_gate(
            RelationshipIntakeInput(
                identity_coordinate=state.identity_coordinate,
                relationship_signal=state.life_signal,
                relationship_context=state.context or "relationship requires lawful proximity review",
            )
        )

        return LifeIntakeConsoleResult(
            status=GateStatus(result.status.value),
            input_type=state.input_type.value,
            admitted=result.relationship_admitted,
            runtime_authorized=result.proximity_authorized,
            recommended_path=result.recommended_path,
            reason=result.reason,
            compression=result.compression,
        )

    if state.input_type == InputType.OPPORTUNITY:
        result = opportunity_marketplace_intake_gate(
            OpportunityMarketplaceInput(
                identity_coordinate=state.identity_coordinate,
                opportunity_signal=state.life_signal,
                marketplace_context=state.context or "opportunity requires lawful pursuit review",
            )
        )

        return LifeIntakeConsoleResult(
            status=GateStatus(result.status.value),
            input_type=state.input_type.value,
            admitted=result.opportunity_admitted,
            runtime_authorized=result.pursuit_authorized,
            recommended_path=result.recommended_path,
            reason=result.reason,
            compression=result.compression,
        )

    if state.input_type == InputType.HEALTH:
        result = health_signal_intake_gate(
            HealthSignalIntakeInput(
                identity_coordinate=state.identity_coordinate,
                health_signal=state.life_signal,
                biological_context=state.context or "health signal requires restoration review",
            )
        )

        return LifeIntakeConsoleResult(
            status=GateStatus(result.status.value),
            input_type=state.input_type.value,
            admitted=result.signal_admitted,
            runtime_authorized=result.action_authorized,
            recommended_path=result.recommended_path,
            reason=result.reason,
            compression=result.compression,
        )

    return LifeIntakeConsoleResult(
        status=GateStatus.HALT,
        input_type=str(state.input_type),
        admitted=False,
        runtime_authorized=False,
        recommended_path="HALT -> invalid input type",
        reason="input type not recognized",
        compression="Unrecognized life input cannot enter runtime.",
    )


def module_status():
    return {
        "module": "intake/life_intake_console_243.py",
        "status": "PASS",
        "family": "Intake / Life Console",
        "placement": "World -> Life Intake Console -> Intake Gates -> Wisdom Governance -> Runtime",
        "description": "Receives life inputs, preserves I*, routes decision/event/relationship/opportunity/health signals through lawful intake, and allows only filtered motion to reach runtime.",
        "compression": "Life enters through the console. Identity remains the coordinate. Only filtered motion reaches the runtime.",
    }


if __name__ == "__main__":
    print("=== LIFE INTAKE CONSOLE — THE DOORWAY OF LAWFUL MOTION ===")
    print()
    print("Input Types:")
    print("1. Decision")
    print("2. Event")
    print("3. Relationship")
    print("4. Opportunity")
    print("5. Health Signal")
    print()

    choice = input("Select input type: ").strip()

    mapping = {
        "1": InputType.DECISION,
        "decision": InputType.DECISION,
        "2": InputType.EVENT,
        "event": InputType.EVENT,
        "3": InputType.RELATIONSHIP,
        "relationship": InputType.RELATIONSHIP,
        "4": InputType.OPPORTUNITY,
        "opportunity": InputType.OPPORTUNITY,
        "5": InputType.HEALTH,
        "health": InputType.HEALTH,
        "health signal": InputType.HEALTH,
    }

    input_type = mapping.get(choice.lower())

    if input_type is None:
        print()
        print("status          : HALT")
        print("reason          : invalid input type")
        print("compression     : Unrecognized life input cannot enter runtime.")
        raise SystemExit(1)

    print()
    life_signal = input("Paste life input: ").strip()
    context = input("Optional context: ").strip()

    result = life_intake_console(
        LifeIntakeConsoleInput(
            identity_coordinate="I*",
            input_type=input_type,
            life_signal=life_signal,
            context=context,
        )
    )

    print()
    print("--- LIFE INTAKE RESULT ---")
    print("status              :", result.status.value)
    print("input type          :", result.input_type)
    print("admitted            :", result.admitted)
    print("runtime authorized  :", result.runtime_authorized)
    print("recommended path    :", result.recommended_path)
    print("reason              :", result.reason)
    print("compression         :", result.compression)
    print()
    print("--- FINAL COMPRESSION ---")
    print("Life enters through the console.")
    print("Identity remains the coordinate.")
    print("Only filtered motion reaches the runtime.")
