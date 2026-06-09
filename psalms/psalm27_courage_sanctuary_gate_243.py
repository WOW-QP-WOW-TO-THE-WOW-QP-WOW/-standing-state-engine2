# psalms/psalm27_courage_sanctuary_gate_243.py
# Standing State 243 — Engine 2
# Psalm 27 — Courage & Sanctuary Orientation Gate
#
# Function:
# Restores courage, refuge, and identity-light before fear, threat,
# abandonment, delay, or opposition can govern interpretation.
#
# Compression:
# Courage is identity remembering its light before fear assigns meaning.

from dataclasses import dataclass
from enum import Enum


class GateStatus(str, Enum):
    EXECUTE = "EXECUTE"
    RESTORE = "RESTORE"
    HALT = "HALT"


@dataclass
class Psalm27CourageSanctuaryInput:
    identity_coordinate: str
    threat_signal: str

    light_remembrance: float = 1.0
    salvation_coherence: float = 1.0
    heart_courage: float = 1.0
    sanctuary_access: float = 1.0
    plain_path_clarity: float = 1.0
    wait_strength: float = 1.0

    fear_pressure: float = 0.0
    enemy_pressure: float = 0.0
    abandonment_pressure: float = 0.0
    false_witness_pressure: float = 0.0
    delay_pressure: float = 0.0
    identity_drift_pressure: float = 0.0


@dataclass
class Psalm27CourageSanctuaryResult:
    status: GateStatus
    courage_restored: bool
    sanctuary_stable: bool
    intake_authorized: bool
    recommended_path: str
    reason: str
    drift_detected: bool
    compression: str


def clamp(value: float) -> float:
    return max(0.0, min(1.0, value))


def psalm27_courage_sanctuary_gate(
    state: Psalm27CourageSanctuaryInput,
    restore_threshold: float = 0.35,
    execute_threshold: float = 0.70,
    halt_threshold: float = 0.65,
) -> Psalm27CourageSanctuaryResult:

    if not state.identity_coordinate:
        return Psalm27CourageSanctuaryResult(
            status=GateStatus.HALT,
            courage_restored=False,
            sanctuary_stable=False,
            intake_authorized=False,
            recommended_path="HALT -> I* Phase Lock Guardian",
            reason="missing identity coordinate; courage cannot stabilize without I*",
            drift_detected=True,
            compression="No I*, no sanctuary.",
        )

    if not state.threat_signal.strip():
        return Psalm27CourageSanctuaryResult(
            status=GateStatus.RESTORE,
            courage_restored=False,
            sanctuary_stable=False,
            intake_authorized=False,
            recommended_path="RESTORE -> wait for addressable threat signal",
            reason="no threat signal present",
            drift_detected=False,
            compression="Psalm 27 waits until fear becomes addressable.",
        )

    light = clamp(state.light_remembrance)
    salvation = clamp(state.salvation_coherence)
    courage = clamp(state.heart_courage)
    sanctuary = clamp(state.sanctuary_access)
    path = clamp(state.plain_path_clarity)
    waiting = clamp(state.wait_strength)

    fear = clamp(state.fear_pressure)
    enemy = clamp(state.enemy_pressure)
    abandonment = clamp(state.abandonment_pressure)
    false_witness = clamp(state.false_witness_pressure)
    delay = clamp(state.delay_pressure)
    drift = clamp(state.identity_drift_pressure)

    courage_strength = min(light, salvation, courage, sanctuary, path, waiting)
    pressure_load = max(fear, enemy, abandonment, false_witness, delay, drift)

    if drift >= halt_threshold:
        return Psalm27CourageSanctuaryResult(
            status=GateStatus.HALT,
            courage_restored=False,
            sanctuary_stable=False,
            intake_authorized=False,
            recommended_path="HALT -> I* Guardian / Psalm 27 Sanctuary",
            reason="identity drift pressure attempting to rewrite the coordinate through fear or opposition",
            drift_detected=True,
            compression="Fear cannot become the author of identity.",
        )

    if pressure_load >= halt_threshold:
        return Psalm27CourageSanctuaryResult(
            status=GateStatus.HALT,
            courage_restored=False,
            sanctuary_stable=False,
            intake_authorized=False,
            recommended_path="HALT -> Psalm 27 Sanctuary / Sabbath Restoration",
            reason="fear, opposition, abandonment, false witness, or delay captured the frame",
            drift_detected=True,
            compression="When fear owns the frame, motion must halt.",
        )

    if courage_strength < restore_threshold:
        return Psalm27CourageSanctuaryResult(
            status=GateStatus.RESTORE,
            courage_restored=False,
            sanctuary_stable=False,
            intake_authorized=False,
            recommended_path="RESTORE -> Psalm 27 Light / Sanctuary / Wait Strength",
            reason="light remembrance, salvation coherence, courage, sanctuary, plain path, or wait strength below restoration threshold",
            drift_detected=pressure_load >= restore_threshold,
            compression="Restore sanctuary before threat becomes meaning.",
        )

    if courage_strength < execute_threshold or pressure_load >= restore_threshold:
        return Psalm27CourageSanctuaryResult(
            status=GateStatus.RESTORE,
            courage_restored=True,
            sanctuary_stable=True,
            intake_authorized=False,
            recommended_path="RESTORE -> stabilize courage before Life Intake",
            reason="courage is returning, but fear pressure still requires stabilization before intake",
            drift_detected=pressure_load >= restore_threshold,
            compression="Be of good courage before motion hardens.",
        )

    return Psalm27CourageSanctuaryResult(
        status=GateStatus.EXECUTE,
        courage_restored=True,
        sanctuary_stable=True,
        intake_authorized=True,
        recommended_path="EXECUTE -> Life Intake Console / Wisdom Governance",
        reason="Psalm 27 passed light, salvation, courage, sanctuary, plain path, waiting, fear, opposition, abandonment, false witness, delay, and identity drift checks",
        drift_detected=False,
        compression="Courage is identity remembering its light before fear assigns meaning.",
    )


def module_status():
    return {
        "module": "psalms/psalm27_courage_sanctuary_gate_243.py",
        "status": "PASS",
        "family": "Psalm Runtime / Courage & Sanctuary",
        "placement": "I* -> Psalm 27 Sanctuary -> Life Intake Console -> Wisdom Governance -> Runtime",
        "description": "Restores courage, sanctuary, light remembrance, and plain-path clarity before fear, opposition, abandonment, false witness, or delay can govern interpretation.",
        "compression": "Courage is identity remembering its light before fear assigns meaning.",
    }


if __name__ == "__main__":
    sample = Psalm27CourageSanctuaryInput(
        identity_coordinate="I*",
        threat_signal="opposition, delay, uncertainty, and fear pressure are present",
        light_remembrance=0.95,
        salvation_coherence=0.95,
        heart_courage=0.95,
        sanctuary_access=0.95,
        plain_path_clarity=0.95,
        wait_strength=0.95,
        fear_pressure=0.05,
        enemy_pressure=0.05,
        abandonment_pressure=0.00,
        false_witness_pressure=0.00,
        delay_pressure=0.05,
        identity_drift_pressure=0.00,
    )

    result = psalm27_courage_sanctuary_gate(sample)

    print("=== PSALM 27 COURAGE & SANCTUARY GATE ===")
    print("status              :", result.status.value)
    print("courage restored    :", result.courage_restored)
    print("sanctuary stable    :", result.sanctuary_stable)
    print("intake authorized   :", result.intake_authorized)
    print("recommended path    :", result.recommended_path)
    print("reason              :", result.reason)
    print("drift detected      :", result.drift_detected)
    print("compression         :", result.compression)
