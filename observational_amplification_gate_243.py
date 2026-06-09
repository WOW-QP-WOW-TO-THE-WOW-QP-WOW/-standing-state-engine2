# observational_amplification_gate_243.py
# Standing State 243-node lattice
# Observational Amplification Gate
#
# Thesis:
# Better tools can increase lawful resolution,
# but tools amplify signal only when perception and interpretation remain admissible.
#
# James Webb / telescope principle:
# Tooling may compensate for distance.
# Tooling must not amplify fantasy, projection, or premature certainty.

from dataclasses import dataclass
from enum import Enum


class AmplificationAction(Enum):
    AMPLIFY_OBSERVATION = "AMPLIFY_OBSERVATION"
    HOLD_TOOL_SUPPORTED_INFERENCE = "HOLD_TOOL_SUPPORTED_INFERENCE"
    WAIT_FOR_BETTER_SIGNAL = "WAIT_FOR_BETTER_SIGNAL"
    REJECT_TOOL_AMPLIFIED_PROJECTION = "REJECT_TOOL_AMPLIFIED_PROJECTION"
    HALT_FALSE_INSTRUMENT_CERTAINTY = "HALT_FALSE_INSTRUMENT_CERTAINTY"
    CALIBRATE_INSTRUMENT = "CALIBRATE_INSTRUMENT"
    WITNESS_SENSOR_CONTRADICTION = "WITNESS_SENSOR_CONTRADICTION"


@dataclass
class ObservationState:
    system_name: str

    perception_admissible: bool
    interpretation_admissible: bool

    baseline_signal: float          # raw observable signal
    proximity: float                # closeness to object/event
    tool_quality: float             # instrument resolution power
    calibration_integrity: float    # instrument trustworthiness
    noise_level: float              # distortion / interference
    projection_risk: float          # story imported into signal
    false_certainty: float          # certainty beyond evidence
    contradiction: float            # unresolved sensor conflict


@dataclass
class AmplificationDecision:
    system_name: str
    action: str
    reason: str
    amplified_resolution: float
    tool_trusted: bool
    observation_admissible: bool
    execution_allowed: bool


def clamp(value: float, low: float, high: float) -> float:
    return max(low, min(value, high))


def amplified_resolution_score(state: ObservationState) -> float:
    """
    Resolution improves with:
    - baseline signal
    - proximity
    - tool quality
    - calibration integrity

    Resolution decreases with:
    - noise
    - contradiction
    """

    raw = (
        state.baseline_signal * 0.25
        + state.proximity * 0.20
        + state.tool_quality * 0.30
        + state.calibration_integrity * 0.25
        - state.noise_level * 0.25
        - state.contradiction * 0.25
    )

    return clamp(raw, 0.0, 1.0)


def observational_amplification_gate(state: ObservationState) -> AmplificationDecision:
    """
    Determines whether tools may lawfully increase confidence.

    Tool power alone is not enough.
    Calibration, perception, interpretation, and low projection are required.
    """

    amplified_resolution = amplified_resolution_score(state)
    tool_trusted = state.tool_quality >= 0.70 and state.calibration_integrity >= 0.80

    if not state.perception_admissible:
        return AmplificationDecision(
            system_name=state.system_name,
            action=AmplificationAction.WAIT_FOR_BETTER_SIGNAL.value,
            reason="Perception is not admissible. Tools cannot correct a distorted observer.",
            amplified_resolution=amplified_resolution,
            tool_trusted=tool_trusted,
            observation_admissible=False,
            execution_allowed=False,
        )

    if not state.interpretation_admissible:
        return AmplificationDecision(
            system_name=state.system_name,
            action=AmplificationAction.WAIT_FOR_BETTER_SIGNAL.value,
            reason="Interpretation is not admissible. Do not amplify unstable meaning.",
            amplified_resolution=amplified_resolution,
            tool_trusted=tool_trusted,
            observation_admissible=False,
            execution_allowed=False,
        )

    if state.contradiction > 0.50:
        return AmplificationDecision(
            system_name=state.system_name,
            action=AmplificationAction.WITNESS_SENSOR_CONTRADICTION.value,
            reason="Sensor contradiction detected. Cross-check before amplification.",
            amplified_resolution=amplified_resolution,
            tool_trusted=tool_trusted,
            observation_admissible=False,
            execution_allowed=False,
        )

    if state.projection_risk > 0.50:
        return AmplificationDecision(
            system_name=state.system_name,
            action=AmplificationAction.REJECT_TOOL_AMPLIFIED_PROJECTION.value,
            reason="Projection risk detected. Tooling must not amplify fantasy.",
            amplified_resolution=amplified_resolution,
            tool_trusted=tool_trusted,
            observation_admissible=False,
            execution_allowed=False,
        )

    if state.false_certainty > 0.50 and amplified_resolution < 0.85:
        return AmplificationDecision(
            system_name=state.system_name,
            action=AmplificationAction.HALT_FALSE_INSTRUMENT_CERTAINTY.value,
            reason="Certainty exceeds instrument-supported resolution.",
            amplified_resolution=amplified_resolution,
            tool_trusted=tool_trusted,
            observation_admissible=False,
            execution_allowed=False,
        )

    if state.calibration_integrity < 0.80:
        return AmplificationDecision(
            system_name=state.system_name,
            action=AmplificationAction.CALIBRATE_INSTRUMENT.value,
            reason="Instrument calibration below trust threshold.",
            amplified_resolution=amplified_resolution,
            tool_trusted=False,
            observation_admissible=False,
            execution_allowed=False,
        )

    if amplified_resolution < 0.55:
        return AmplificationDecision(
            system_name=state.system_name,
            action=AmplificationAction.WAIT_FOR_BETTER_SIGNAL.value,
            reason="Even with tooling, signal resolution remains insufficient.",
            amplified_resolution=amplified_resolution,
            tool_trusted=tool_trusted,
            observation_admissible=False,
            execution_allowed=False,
        )

    if amplified_resolution < 0.85:
        return AmplificationDecision(
            system_name=state.system_name,
            action=AmplificationAction.HOLD_TOOL_SUPPORTED_INFERENCE.value,
            reason="Tooling supports inference, but resolution is not final.",
            amplified_resolution=amplified_resolution,
            tool_trusted=tool_trusted,
            observation_admissible=True,
            execution_allowed=False,
        )

    return AmplificationDecision(
        system_name=state.system_name,
        action=AmplificationAction.AMPLIFY_OBSERVATION.value,
        reason="Tooling lawfully increases resolution. Observation may be amplified.",
        amplified_resolution=amplified_resolution,
        tool_trusted=tool_trusted,
        observation_admissible=True,
        execution_allowed=True,
    )


def print_decision(decision: AmplificationDecision) -> None:
    print("\n=== OBSERVATIONAL AMPLIFICATION GATE ===")
    print(f"system                    : {decision.system_name}")
    print(f"action                    : {decision.action}")
    print(f"reason                    : {decision.reason}")
    print(f"amplified resolution      : {decision.amplified_resolution}")
    print(f"tool trusted              : {decision.tool_trusted}")
    print(f"observation admissible    : {decision.observation_admissible}")
    print(f"execution allowed         : {decision.execution_allowed}")


if __name__ == "__main__":
    tests = [
        ObservationState(
            system_name="JAMES_WEBB_LAWFUL_AMPLIFICATION",
            perception_admissible=True,
            interpretation_admissible=True,
            baseline_signal=0.60,
            proximity=0.25,
            tool_quality=0.98,
            calibration_integrity=0.96,
            noise_level=0.10,
            projection_risk=0.05,
            false_certainty=0.05,
            contradiction=0.0,
        ),
        ObservationState(
            system_name="NAKED_EYE_LOW_SIGNAL",
            perception_admissible=True,
            interpretation_admissible=True,
            baseline_signal=0.30,
            proximity=0.20,
            tool_quality=0.10,
            calibration_integrity=0.90,
            noise_level=0.30,
            projection_risk=0.10,
            false_certainty=0.10,
            contradiction=0.0,
        ),
        ObservationState(
            system_name="UNCALIBRATED_TELESCOPE",
            perception_admissible=True,
            interpretation_admissible=True,
            baseline_signal=0.60,
            proximity=0.25,
            tool_quality=0.90,
            calibration_integrity=0.40,
            noise_level=0.20,
            projection_risk=0.10,
            false_certainty=0.10,
            contradiction=0.0,
        ),
        ObservationState(
            system_name="TOOL_AMPLIFIED_PROJECTION",
            perception_admissible=True,
            interpretation_admissible=True,
            baseline_signal=0.70,
            proximity=0.30,
            tool_quality=0.90,
            calibration_integrity=0.90,
            noise_level=0.10,
            projection_risk=0.90,
            false_certainty=0.10,
            contradiction=0.0,
        ),
        ObservationState(
            system_name="FALSE_INSTRUMENT_CERTAINTY",
            perception_admissible=True,
            interpretation_admissible=True,
            baseline_signal=0.40,
            proximity=0.25,
            tool_quality=0.70,
            calibration_integrity=0.85,
            noise_level=0.20,
            projection_risk=0.10,
            false_certainty=0.90,
            contradiction=0.0,
        ),
        ObservationState(
            system_name="SENSOR_CONTRADICTION",
            perception_admissible=True,
            interpretation_admissible=True,
            baseline_signal=0.70,
            proximity=0.40,
            tool_quality=0.90,
            calibration_integrity=0.90,
            noise_level=0.10,
            projection_risk=0.10,
            false_certainty=0.10,
            contradiction=0.80,
        ),
    ]

    for test in tests:
        print_decision(observational_amplification_gate(test))
