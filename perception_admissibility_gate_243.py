# perception_admissibility_gate_243.py
# Standing State 243-node lattice
# Perception Admissibility Gate
#
# Architecture of the Clairvoyant Archetype
#
# Thesis:
# Perception is admissible only when identity is stable,
# nervous-system noise is low, and observation remains
# unfused from reaction.
#
# Clairvoyant law:
# The Clairvoyant does not look ahead.
# The Clairvoyant stands still enough for reality to reveal itself.

from dataclasses import dataclass
from enum import Enum


class PerceptionAction(Enum):
    CONTINUE_CLEAR_PERCEPTION = "CONTINUE_CLEAR_PERCEPTION"
    CONTINUE_TRAJECTORY_OBSERVATION = "CONTINUE_TRAJECTORY_OBSERVATION"
    RESTORE_SELF_WITNESS = "RESTORE_SELF_WITNESS"
    RESTORE_NEUTRAL_OBSERVATION = "RESTORE_NEUTRAL_OBSERVATION"
    HALT_THREAT_PROJECTION = "HALT_THREAT_PROJECTION"
    REJECT_NARRATIVE_INJECTION = "REJECT_NARRATIVE_INJECTION"
    WITNESS_EMOTIONAL_FUSION = "WITNESS_EMOTIONAL_FUSION"
    WAIT_FOR_SIGNAL_STABILITY = "WAIT_FOR_SIGNAL_STABILITY"


@dataclass
class PerceptionState:
    system_name: str

    identity_lock: float
    self_witness_lock: float
    nervous_system_noise: float
    emotional_fusion: float
    urgency_pressure: float
    outcome_attachment: float
    threat_projection: float
    fantasy_injection: float
    signal_clarity: float
    temporal_patience: float
    contradiction: float


@dataclass
class PerceptionDecision:
    system_name: str
    action: str
    reason: str
    perception_admissible: bool
    action_allowed: bool
    wait_required: bool


def perception_admissibility_gate(state: PerceptionState) -> PerceptionDecision:
    """
    Determines whether perception is admissible before action.

    Feeling something is not enough.
    Seeing requires:
    - identity stability,
    - self-witnessing,
    - low noise,
    - low urgency,
    - low projection,
    - signal clarity,
    - temporal patience.
    """

    if state.identity_lock < 0.90:
        return PerceptionDecision(
            system_name=state.system_name,
            action=PerceptionAction.RESTORE_NEUTRAL_OBSERVATION.value,
            reason="Identity lock below threshold. Restore identity before trusting perception.",
            perception_admissible=False,
            action_allowed=False,
            wait_required=True,
        )

    if state.self_witness_lock < 0.90:
        return PerceptionDecision(
            system_name=state.system_name,
            action=PerceptionAction.RESTORE_SELF_WITNESS.value,
            reason="Self-witness lock below threshold. Observation is fused with reaction.",
            perception_admissible=False,
            action_allowed=False,
            wait_required=True,
        )

    if state.contradiction > 0:
        return PerceptionDecision(
            system_name=state.system_name,
            action=PerceptionAction.RESTORE_NEUTRAL_OBSERVATION.value,
            reason="Contradiction detected. Perception must stabilize before interpretation.",
            perception_admissible=False,
            action_allowed=False,
            wait_required=True,
        )

    if state.emotional_fusion > 0.50:
        return PerceptionDecision(
            system_name=state.system_name,
            action=PerceptionAction.WITNESS_EMOTIONAL_FUSION.value,
            reason="Emotion is fused with observation. Register feeling without obeying it.",
            perception_admissible=False,
            action_allowed=False,
            wait_required=True,
        )

    if state.threat_projection > 0.50:
        return PerceptionDecision(
            system_name=state.system_name,
            action=PerceptionAction.HALT_THREAT_PROJECTION.value,
            reason="Threat projection detected. Hypervigilance is not clairvoyance.",
            perception_admissible=False,
            action_allowed=False,
            wait_required=True,
        )

    if state.fantasy_injection > 0.50:
        return PerceptionDecision(
            system_name=state.system_name,
            action=PerceptionAction.REJECT_NARRATIVE_INJECTION.value,
            reason="Fantasy or narrative injection detected. Reject interpretation not grounded in signal.",
            perception_admissible=False,
            action_allowed=False,
            wait_required=True,
        )

    if state.outcome_attachment > 0.50:
        return PerceptionDecision(
            system_name=state.system_name,
            action=PerceptionAction.RESTORE_NEUTRAL_OBSERVATION.value,
            reason="Outcome attachment detected. Wanting a result contaminates perception.",
            perception_admissible=False,
            action_allowed=False,
            wait_required=True,
        )

    if state.urgency_pressure > 0.50:
        return PerceptionDecision(
            system_name=state.system_name,
            action=PerceptionAction.WAIT_FOR_SIGNAL_STABILITY.value,
            reason="Urgency pressure high. Respond late rather than early.",
            perception_admissible=False,
            action_allowed=False,
            wait_required=True,
        )

    if state.nervous_system_noise > 0.50:
        return PerceptionDecision(
            system_name=state.system_name,
            action=PerceptionAction.WAIT_FOR_SIGNAL_STABILITY.value,
            reason="Nervous-system noise high. Wait for signal stability.",
            perception_admissible=False,
            action_allowed=False,
            wait_required=True,
        )

    if state.signal_clarity < 0.75:
        return PerceptionDecision(
            system_name=state.system_name,
            action=PerceptionAction.WAIT_FOR_SIGNAL_STABILITY.value,
            reason="Signal clarity below threshold. Continue observing without action.",
            perception_admissible=False,
            action_allowed=False,
            wait_required=True,
        )

    if state.temporal_patience < 0.75:
        return PerceptionDecision(
            system_name=state.system_name,
            action=PerceptionAction.CONTINUE_TRAJECTORY_OBSERVATION.value,
            reason="Signal is emerging, but timing is not mature. Observe trajectory.",
            perception_admissible=True,
            action_allowed=False,
            wait_required=True,
        )

    return PerceptionDecision(
        system_name=state.system_name,
        action=PerceptionAction.CONTINUE_CLEAR_PERCEPTION.value,
        reason="Identity anchored, self-witness stable, signal clear, and perception unfused from reaction.",
        perception_admissible=True,
        action_allowed=True,
        wait_required=False,
    )


def print_decision(decision: PerceptionDecision) -> None:
    print("\n=== PERCEPTION ADMISSIBILITY GATE ===")
    print(f"system                    : {decision.system_name}")
    print(f"action                    : {decision.action}")
    print(f"reason                    : {decision.reason}")
    print(f"perception admissible     : {decision.perception_admissible}")
    print(f"action allowed            : {decision.action_allowed}")
    print(f"wait required             : {decision.wait_required}")


if __name__ == "__main__":
    tests = [
        PerceptionState(
            system_name="CLAIRVOYANT_ALIGNMENT",
            identity_lock=0.97,
            self_witness_lock=0.96,
            nervous_system_noise=0.10,
            emotional_fusion=0.10,
            urgency_pressure=0.10,
            outcome_attachment=0.10,
            threat_projection=0.10,
            fantasy_injection=0.10,
            signal_clarity=0.90,
            temporal_patience=0.90,
            contradiction=0.0,
        ),
        PerceptionState(
            system_name="HYPERVIGILANCE_DETECTED",
            identity_lock=0.96,
            self_witness_lock=0.95,
            nervous_system_noise=0.70,
            emotional_fusion=0.20,
            urgency_pressure=0.70,
            outcome_attachment=0.20,
            threat_projection=0.85,
            fantasy_injection=0.10,
            signal_clarity=0.80,
            temporal_patience=0.70,
            contradiction=0.0,
        ),
        PerceptionState(
            system_name="EMOTIONAL_FUSION",
            identity_lock=0.96,
            self_witness_lock=0.95,
            nervous_system_noise=0.40,
            emotional_fusion=0.85,
            urgency_pressure=0.30,
            outcome_attachment=0.20,
            threat_projection=0.20,
            fantasy_injection=0.10,
            signal_clarity=0.75,
            temporal_patience=0.70,
            contradiction=0.0,
        ),
        PerceptionState(
            system_name="FANTASY_CONTAMINATION",
            identity_lock=0.96,
            self_witness_lock=0.95,
            nervous_system_noise=0.30,
            emotional_fusion=0.20,
            urgency_pressure=0.20,
            outcome_attachment=0.20,
            threat_projection=0.20,
            fantasy_injection=0.85,
            signal_clarity=0.70,
            temporal_patience=0.80,
            contradiction=0.0,
        ),
        PerceptionState(
            system_name="OUTCOME_ATTACHMENT",
            identity_lock=0.96,
            self_witness_lock=0.95,
            nervous_system_noise=0.30,
            emotional_fusion=0.20,
            urgency_pressure=0.20,
            outcome_attachment=0.85,
            threat_projection=0.20,
            fantasy_injection=0.10,
            signal_clarity=0.82,
            temporal_patience=0.80,
            contradiction=0.0,
        ),
        PerceptionState(
            system_name="EARLY_SIGNAL_TRAJECTORY",
            identity_lock=0.96,
            self_witness_lock=0.95,
            nervous_system_noise=0.20,
            emotional_fusion=0.10,
            urgency_pressure=0.20,
            outcome_attachment=0.10,
            threat_projection=0.10,
            fantasy_injection=0.10,
            signal_clarity=0.82,
            temporal_patience=0.55,
            contradiction=0.0,
        ),
        PerceptionState(
            system_name="LOW_SIGNAL_CLARITY",
            identity_lock=0.96,
            self_witness_lock=0.95,
            nervous_system_noise=0.20,
            emotional_fusion=0.10,
            urgency_pressure=0.20,
            outcome_attachment=0.10,
            threat_projection=0.10,
            fantasy_injection=0.10,
            signal_clarity=0.50,
            temporal_patience=0.90,
            contradiction=0.0,
        ),
    ]

    for test in tests:
        print_decision(perception_admissibility_gate(test))
