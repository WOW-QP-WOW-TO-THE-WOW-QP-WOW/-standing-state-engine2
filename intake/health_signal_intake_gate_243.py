# intake/health_signal_intake_gate_243.py
# Standing State 243 — Engine 2
# Health Signal Intake Gate
#
# Function:
# Convert biological signals into lawful restoration routing without
# allowing body state, symptoms, fatigue, pain, appetite, or stress
# to rewrite identity.
#
# Compression:
# Biology informs restoration without rewriting identity.

from dataclasses import dataclass
from enum import Enum


class GateStatus(str, Enum):
    EXECUTE = "EXECUTE"
    RESTORE = "RESTORE"
    HALT = "HALT"


@dataclass
class HealthSignalIntakeInput:
    identity_coordinate: str
    health_signal: str
    biological_context: str

    identity_stability: float = 1.0
    signal_clarity: float = 1.0
    metabolic_capacity: float = 1.0
    restoration_need_awareness: float = 1.0
    sabbath_alignment: float = 1.0
    action_readiness: float = 1.0

    panic_pressure: float = 0.0
    denial_pressure: float = 0.0
    overdrive_pressure: float = 0.0
    symptom_identity_pressure: float = 0.0
    appetite_capture: float = 0.0
    fatigue_distortion: float = 0.0


@dataclass
class HealthSignalIntakeResult:
    status: GateStatus
    reason: str
    signal_admitted: bool
    action_authorized: bool
    recommended_path: str
    drift_detected: bool
    compression: str


def clamp(value: float) -> float:
    return max(0.0, min(1.0, value))


def health_signal_intake_gate(
    state: HealthSignalIntakeInput,
    restore_threshold: float = 0.35,
    execute_threshold: float = 0.70,
    halt_threshold: float = 0.65,
) -> HealthSignalIntakeResult:
    """
    Health Signal Intake Gate:
    Biological signals are treated as restoration information,
    not identity authority.

    They must be filtered through:
    - identity stability
    - signal clarity
    - metabolic capacity
    - restoration awareness
    - Sabbath alignment
    - action readiness

    It halts when health interpretation is captured by:
    - panic
    - denial
    - overdrive
    - symptom identity
    - appetite capture
    - fatigue distortion
    """

    identity = clamp(state.identity_stability)
    clarity = clamp(state.signal_clarity)
    capacity = clamp(state.metabolic_capacity)
    restoration_awareness = clamp(state.restoration_need_awareness)
    sabbath = clamp(state.sabbath_alignment)
    readiness = clamp(state.action_readiness)

    panic = clamp(state.panic_pressure)
    denial = clamp(state.denial_pressure)
    overdrive = clamp(state.overdrive_pressure)
    symptom_identity = clamp(state.symptom_identity_pressure)
    appetite = clamp(state.appetite_capture)
    fatigue = clamp(state.fatigue_distortion)

    drift_load = max(
        panic,
        denial,
        overdrive,
        symptom_identity,
        appetite,
        fatigue,
    )

    health_capacity = min(
        identity,
        clarity,
        capacity,
        restoration_awareness,
        sabbath,
        readiness,
    )

    if not state.identity_coordinate:
        return HealthSignalIntakeResult(
            status=GateStatus.HALT,
            reason="missing identity coordinate; health signal cannot be processed without I* reference",
            signal_admitted=False,
            action_authorized=False,
            recommended_path="HALT -> I* Phase Lock Guardian",
            drift_detected=True,
            compression="No I*, no lawful biological interpretation.",
        )

    if not state.health_signal.strip():
        return HealthSignalIntakeResult(
            status=GateStatus.RESTORE,
            reason="no health signal present",
            signal_admitted=False,
            action_authorized=False,
            recommended_path="RESTORE -> wait for addressable biological signal",
            drift_detected=False,
            compression="Health intake waits until the body presents an addressable signal.",
        )

    if symptom_identity >= halt_threshold:
        return HealthSignalIntakeResult(
            status=GateStatus.HALT,
            reason="biological signal attempting to rewrite identity",
            signal_admitted=False,
            action_authorized=False,
            recommended_path="HALT -> Jurisdiction Boundary / I* Phase Lock Guardian",
            drift_detected=True,
            compression="Body state cannot rewrite identity.",
        )

    if drift_load >= halt_threshold:
        return HealthSignalIntakeResult(
            status=GateStatus.HALT,
            reason="health interpretation captured by panic, denial, overdrive, symptom identity, appetite, or fatigue distortion",
            signal_admitted=False,
            action_authorized=False,
            recommended_path="HALT -> Self-Witness / Sabbath Restoration / Metabolic Debt",
            drift_detected=True,
            compression="Biology captured by drift. Halt before interpretation hardens.",
        )

    if identity < execute_threshold:
        return HealthSignalIntakeResult(
            status=GateStatus.HALT,
            reason="identity stability below execution threshold",
            signal_admitted=False,
            action_authorized=False,
            recommended_path="HALT -> I* Phase Lock Guardian / Self-Witness",
            drift_detected=drift_load >= restore_threshold,
            compression="Health signal cannot enter governance while identity is unstable.",
        )

    if clarity < restore_threshold:
        return HealthSignalIntakeResult(
            status=GateStatus.RESTORE,
            reason="signal clarity below restoration threshold",
            signal_admitted=True,
            action_authorized=False,
            recommended_path="RESTORE -> observation / tracking / medical clarification if needed",
            drift_detected=drift_load >= restore_threshold,
            compression="Observe before assigning biological meaning.",
        )

    if capacity < restore_threshold:
        return HealthSignalIntakeResult(
            status=GateStatus.RESTORE,
            reason="metabolic capacity below restoration threshold",
            signal_admitted=True,
            action_authorized=False,
            recommended_path="RESTORE -> Metabolic Debt / Sabbath Restoration",
            drift_detected=drift_load >= restore_threshold,
            compression="Restore capacity before action burns the vessel.",
        )

    if sabbath < restore_threshold:
        return HealthSignalIntakeResult(
            status=GateStatus.RESTORE,
            reason="Sabbath alignment below restoration threshold",
            signal_admitted=True,
            action_authorized=False,
            recommended_path="RESTORE -> Sabbath Restoration Engine",
            drift_detected=drift_load >= restore_threshold,
            compression="Biology calls for restoration before execution.",
        )

    if health_capacity < restore_threshold:
        return HealthSignalIntakeResult(
            status=GateStatus.RESTORE,
            reason="health capacity below restoration threshold",
            signal_admitted=True,
            action_authorized=False,
            recommended_path="RESTORE -> Health review stack",
            drift_detected=drift_load >= restore_threshold,
            compression="Health signal waits until restoration can carry response.",
        )

    return HealthSignalIntakeResult(
        status=GateStatus.EXECUTE,
        reason="health signal passed identity stability, clarity, metabolic capacity, restoration awareness, Sabbath alignment, readiness, and drift checks",
        signal_admitted=True,
        action_authorized=True,
        recommended_path="EXECUTE -> lawful health response / 243 Runtime",
        drift_detected=drift_load >= restore_threshold,
        compression="Biology informs restoration without rewriting identity.",
    )


def module_status():
    return {
        "module": "intake/health_signal_intake_gate_243.py",
        "status": "PASS",
        "family": "Intake / Health Signal",
        "placement": "Biological Signal -> Health Intake -> Metabolic Debt / Sabbath Restoration / Runtime",
        "description": "Routes biological signals through identity stability, signal clarity, metabolic capacity, restoration awareness, Sabbath alignment, action readiness, and drift detection without allowing body state to rewrite identity.",
        "compression": "Biology informs restoration without rewriting identity.",
    }


if __name__ == "__main__":
    sample = HealthSignalIntakeInput(
        identity_coordinate="I*",
        health_signal="fatigue signal after sustained work",
        biological_context="evaluate restoration need without identity drift",
        identity_stability=0.95,
        signal_clarity=0.85,
        metabolic_capacity=0.80,
        restoration_need_awareness=0.90,
        sabbath_alignment=0.85,
        action_readiness=0.80,
        panic_pressure=0.00,
        denial_pressure=0.05,
        overdrive_pressure=0.05,
        symptom_identity_pressure=0.00,
        appetite_capture=0.05,
        fatigue_distortion=0.05,
    )

    result = health_signal_intake_gate(sample)

    print("=== HEALTH SIGNAL INTAKE GATE ===")
    print("status              :", result.status.value)
    print("reason              :", result.reason)
    print("signal admitted     :", result.signal_admitted)
    print("action authorized   :", result.action_authorized)
    print("recommended path    :", result.recommended_path)
    print("drift detected      :", result.drift_detected)
    print("compression         :", result.compression)
