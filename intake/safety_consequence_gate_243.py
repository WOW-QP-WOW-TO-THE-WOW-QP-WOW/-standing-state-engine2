# intake/safety_consequence_gate_243.py
# Standing State 243 — Engine 2
# Safety & Consequence Gate
#
# Function:
# Determines whether an admitted real-world action is safe to do.
#
# Compression:
# Admissible is not enough. Safe action must preserve lawful arrival.

from dataclasses import dataclass
from enum import Enum


class GateStatus(str, Enum):
    EXECUTE = "EXECUTE"
    RESTORE = "RESTORE"
    HALT = "HALT"


@dataclass
class SafetyConsequenceInput:
    identity_coordinate: str
    action_signal: str
    action_context: str

    visibility_clear: bool
    controls_clear: bool
    airbags_clear: bool
    object_secured: bool
    stable_under_braking: bool
    emergency_exit_clear: bool = True

    urgency_pressure: float = 0.0
    shortcut_pressure: float = 0.0
    overconfidence_pressure: float = 0.0
    fatigue_pressure: float = 0.0


@dataclass
class SafetyConsequenceResult:
    status: GateStatus
    safe_to_do: bool
    execution_authorized: bool
    reason: str
    failed_checks: list
    compression: str


def clamp(value: float) -> float:
    return max(0.0, min(1.0, value))


def safety_consequence_gate(
    state: SafetyConsequenceInput,
    restore_threshold: float = 0.35,
    halt_threshold: float = 0.65,
) -> SafetyConsequenceResult:
    failed = []

    if not state.identity_coordinate:
        return SafetyConsequenceResult(
            status=GateStatus.HALT,
            safe_to_do=False,
            execution_authorized=False,
            reason="missing identity coordinate; safety cannot execute without I* reference",
            failed_checks=["identity_coordinate"],
            compression="No I*, no lawful execution.",
        )

    if not state.action_signal.strip():
        return SafetyConsequenceResult(
            status=GateStatus.RESTORE,
            safe_to_do=False,
            execution_authorized=False,
            reason="no action signal present",
            failed_checks=["action_signal"],
            compression="Action waits until the task is addressable.",
        )

    if not state.visibility_clear:
        failed.append("visibility_clear")

    if not state.controls_clear:
        failed.append("controls_clear")

    if not state.airbags_clear:
        failed.append("airbags_clear")

    if not state.object_secured:
        failed.append("object_secured")

    if not state.stable_under_braking:
        failed.append("stable_under_braking")

    if not state.emergency_exit_clear:
        failed.append("emergency_exit_clear")

    urgency = clamp(state.urgency_pressure)
    shortcut = clamp(state.shortcut_pressure)
    overconfidence = clamp(state.overconfidence_pressure)
    fatigue = clamp(state.fatigue_pressure)

    drift_load = max(urgency, shortcut, overconfidence, fatigue)

    if failed:
        return SafetyConsequenceResult(
            status=GateStatus.HALT,
            safe_to_do=False,
            execution_authorized=False,
            reason="action failed one or more safety constraints",
            failed_checks=failed,
            compression="Unsafe motion cannot preserve lawful arrival.",
        )

    if drift_load >= halt_threshold:
        return SafetyConsequenceResult(
            status=GateStatus.HALT,
            safe_to_do=False,
            execution_authorized=False,
            reason="safety judgment captured by urgency, shortcut pressure, overconfidence, or fatigue",
            failed_checks=["drift_load"],
            compression="Drift captured the safety frame. Halt before execution.",
        )

    if drift_load >= restore_threshold:
        return SafetyConsequenceResult(
            status=GateStatus.RESTORE,
            safe_to_do=False,
            execution_authorized=False,
            reason="safety conditions pass, yet drift pressure requires restoration before execution",
            failed_checks=["drift_pressure_review"],
            compression="Safety passes; restore state before motion.",
        )

    return SafetyConsequenceResult(
        status=GateStatus.EXECUTE,
        safe_to_do=True,
        execution_authorized=True,
        reason="action passed visibility, controls, airbags, securement, braking stability, exit clearance, and drift checks",
        failed_checks=[],
        compression="Safe action preserves lawful arrival.",
    )


def module_status():
    return {
        "module": "intake/safety_consequence_gate_243.py",
        "status": "PASS",
        "family": "Intake / Safety Consequence",
        "placement": "Life Intake Console -> Safety & Consequence -> Runtime",
        "description": "Determines whether an admitted real-world action is safe to do by checking visibility, controls, airbags, securement, braking stability, exit clearance, and drift pressure before execution.",
        "compression": "Admissible is not enough. Safe action must preserve lawful arrival.",
    }


if __name__ == "__main__":
    sample = SafetyConsequenceInput(
        identity_coordinate="I*",
        action_signal="transport office chair behind driver",
        action_context="chair is being moved to another apartment",
        visibility_clear=True,
        controls_clear=True,
        airbags_clear=True,
        object_secured=True,
        stable_under_braking=True,
        emergency_exit_clear=True,
        urgency_pressure=0.05,
        shortcut_pressure=0.00,
        overconfidence_pressure=0.05,
        fatigue_pressure=0.05,
    )

    result = safety_consequence_gate(sample)

    print("=== SAFETY & CONSEQUENCE GATE ===")
    print("status               :", result.status.value)
    print("safe to do           :", result.safe_to_do)
    print("execution authorized :", result.execution_authorized)
    print("reason               :", result.reason)
    print("failed checks        :", result.failed_checks)
    print("compression          :", result.compression)
