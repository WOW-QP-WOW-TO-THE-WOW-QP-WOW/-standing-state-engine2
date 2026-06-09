# validation_dependency_gate_243.py
# Standing State 243-node lattice
# Validation Dependency Gate
#
# Thesis:
# External validation must never become identity authority.
#
# Runtime law:
# Praise does not inflate identity.
# Criticism does not collapse identity.
# Status does not define worth.
# Identity precedes visibility.

from dataclasses import dataclass
from enum import Enum


class ValidationAction(Enum):
    CONTINUE_AUTHENTIC_EXPRESSION = "CONTINUE_AUTHENTIC_EXPRESSION"
    HALT_VALIDATION_ATTACHMENT = "HALT_VALIDATION_ATTACHMENT"
    RESTORE_SELF_RESPECT_LOCK = "RESTORE_SELF_RESPECT_LOCK"
    REJECT_EXTERNAL_AXIS = "REJECT_EXTERNAL_AXIS"
    WITNESS_INSECURITY_COMPENSATION = "WITNESS_INSECURITY_COMPENSATION"
    DISCARD_ENVIRONMENTAL_NOISE = "DISCARD_ENVIRONMENTAL_NOISE"


@dataclass
class ValidationState:
    system_name: str

    identity_lock: float
    self_respect_lock: float
    praise_dependency: float
    criticism_collapse: float
    status_attachment: float
    money_as_identity: float
    follower_dependency: float
    superiority_compensation: float
    useful_feedback: float
    contradiction: float


@dataclass
class ValidationDecision:
    system_name: str
    action: str
    reason: str
    identity_authority_externalized: bool
    feedback_usable: bool
    execution_allowed: bool


def validation_dependency_gate(state: ValidationState) -> ValidationDecision:
    """
    Prevents external validation from becoming identity authority.

    External signals may inform behavior.
    They may not define identity.
    """

    if state.identity_lock < 0.90:
        return ValidationDecision(
            system_name=state.system_name,
            action=ValidationAction.RESTORE_SELF_RESPECT_LOCK.value,
            reason="Identity lock below threshold. Restore before processing external signals.",
            identity_authority_externalized=True,
            feedback_usable=False,
            execution_allowed=False,
        )

    if state.self_respect_lock < 0.90:
        return ValidationDecision(
            system_name=state.system_name,
            action=ValidationAction.RESTORE_SELF_RESPECT_LOCK.value,
            reason="Self-respect lock below threshold. Restore internal authority.",
            identity_authority_externalized=True,
            feedback_usable=False,
            execution_allowed=False,
        )

    if state.contradiction > 0:
        return ValidationDecision(
            system_name=state.system_name,
            action=ValidationAction.WITNESS_INSECURITY_COMPENSATION.value,
            reason="Contradiction detected in self-worth field. Witness before expression.",
            identity_authority_externalized=True,
            feedback_usable=False,
            execution_allowed=False,
        )

    if state.praise_dependency > 0.50:
        return ValidationDecision(
            system_name=state.system_name,
            action=ValidationAction.HALT_VALIDATION_ATTACHMENT.value,
            reason="Praise dependency detected. Approval cannot inflate identity.",
            identity_authority_externalized=True,
            feedback_usable=False,
            execution_allowed=False,
        )

    if state.criticism_collapse > 0.50:
        return ValidationDecision(
            system_name=state.system_name,
            action=ValidationAction.RESTORE_SELF_RESPECT_LOCK.value,
            reason="Criticism collapse detected. External judgment cannot erase identity.",
            identity_authority_externalized=True,
            feedback_usable=False,
            execution_allowed=False,
        )

    if (
        state.status_attachment > 0.50
        or state.money_as_identity > 0.50
        or state.follower_dependency > 0.50
    ):
        return ValidationDecision(
            system_name=state.system_name,
            action=ValidationAction.REJECT_EXTERNAL_AXIS.value,
            reason="External metric attempting to become identity axis. Reject external authority.",
            identity_authority_externalized=True,
            feedback_usable=False,
            execution_allowed=False,
        )

    if state.superiority_compensation > 0.50:
        return ValidationDecision(
            system_name=state.system_name,
            action=ValidationAction.WITNESS_INSECURITY_COMPENSATION.value,
            reason="Superiority compensation detected. Witness insecurity before action.",
            identity_authority_externalized=True,
            feedback_usable=False,
            execution_allowed=False,
        )

    if state.useful_feedback < 0.20:
        return ValidationDecision(
            system_name=state.system_name,
            action=ValidationAction.DISCARD_ENVIRONMENTAL_NOISE.value,
            reason="External signal contains little useful feedback. Discard noise.",
            identity_authority_externalized=False,
            feedback_usable=False,
            execution_allowed=True,
        )

    return ValidationDecision(
        system_name=state.system_name,
        action=ValidationAction.CONTINUE_AUTHENTIC_EXPRESSION.value,
        reason="Identity remains internal. Feedback may inform behavior without defining worth.",
        identity_authority_externalized=False,
        feedback_usable=True,
        execution_allowed=True,
    )


def print_decision(decision: ValidationDecision) -> None:
    print("\n=== VALIDATION DEPENDENCY GATE ===")
    print(f"system                          : {decision.system_name}")
    print(f"action                          : {decision.action}")
    print(f"reason                          : {decision.reason}")
    print(f"identity authority externalized : {decision.identity_authority_externalized}")
    print(f"feedback usable                 : {decision.feedback_usable}")
    print(f"execution allowed               : {decision.execution_allowed}")


if __name__ == "__main__":
    tests = [
        ValidationState(
            system_name="AUTHENTIC_SELF_WORTH",
            identity_lock=0.97,
            self_respect_lock=0.96,
            praise_dependency=0.10,
            criticism_collapse=0.10,
            status_attachment=0.10,
            money_as_identity=0.10,
            follower_dependency=0.10,
            superiority_compensation=0.10,
            useful_feedback=0.80,
            contradiction=0.0,
        ),
        ValidationState(
            system_name="PRAISE_DEPENDENCY",
            identity_lock=0.96,
            self_respect_lock=0.95,
            praise_dependency=0.80,
            criticism_collapse=0.10,
            status_attachment=0.20,
            money_as_identity=0.10,
            follower_dependency=0.20,
            superiority_compensation=0.10,
            useful_feedback=0.50,
            contradiction=0.0,
        ),
        ValidationState(
            system_name="CRITICISM_COLLAPSE",
            identity_lock=0.96,
            self_respect_lock=0.95,
            praise_dependency=0.10,
            criticism_collapse=0.85,
            status_attachment=0.10,
            money_as_identity=0.10,
            follower_dependency=0.10,
            superiority_compensation=0.10,
            useful_feedback=0.50,
            contradiction=0.0,
        ),
        ValidationState(
            system_name="STATUS_AS_IDENTITY",
            identity_lock=0.96,
            self_respect_lock=0.95,
            praise_dependency=0.20,
            criticism_collapse=0.10,
            status_attachment=0.90,
            money_as_identity=0.85,
            follower_dependency=0.80,
            superiority_compensation=0.20,
            useful_feedback=0.40,
            contradiction=0.0,
        ),
        ValidationState(
            system_name="SUPERIORITY_COMPENSATION",
            identity_lock=0.96,
            self_respect_lock=0.95,
            praise_dependency=0.20,
            criticism_collapse=0.10,
            status_attachment=0.20,
            money_as_identity=0.20,
            follower_dependency=0.20,
            superiority_compensation=0.90,
            useful_feedback=0.40,
            contradiction=0.0,
        ),
        ValidationState(
            system_name="ENVIRONMENTAL_NOISE",
            identity_lock=0.96,
            self_respect_lock=0.95,
            praise_dependency=0.10,
            criticism_collapse=0.10,
            status_attachment=0.10,
            money_as_identity=0.10,
            follower_dependency=0.10,
            superiority_compensation=0.10,
            useful_feedback=0.05,
            contradiction=0.0,
        ),
    ]

    for test in tests:
        print_decision(validation_dependency_gate(test))
