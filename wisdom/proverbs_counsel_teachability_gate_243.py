# wisdom/proverbs_counsel_teachability_gate_243.py
# Standing State 243 — Engine 2
# Proverbs Counsel & Teachability Gate
#
# Placement:
# Diligence & Sloth -> Counsel & Teachability -> Lawful Adjustment
#
# Function:
# Wise counsel restores blind spots before motion hardens.
# Counsel is lawful only when humility, correction receptivity,
# discernment, and I* alignment remain intact.

from dataclasses import dataclass
from enum import Enum


class GateStatus(str, Enum):
    EXECUTE = "EXECUTE"
    RESTORE = "RESTORE"
    HALT = "HALT"


@dataclass
class CounselTeachabilityInput:
    identity_coordinate: str
    counsel_signal: str
    adjustment_context: str

    humility_level: float = 1.0
    teachability_level: float = 1.0
    discernment_alignment: float = 1.0
    correction_receptivity: float = 1.0
    counsel_quality: float = 1.0
    lawful_adjustment_capacity: float = 1.0

    pride_pressure: float = 0.0
    stubbornness_pressure: float = 0.0
    flattery_pressure: float = 0.0
    false_counsel_pressure: float = 0.0
    shame_defense_pressure: float = 0.0
    reaction_pressure: float = 0.0


@dataclass
class CounselTeachabilityResult:
    status: GateStatus
    reason: str
    counsel_authorized: bool
    humility_pass: bool
    teachability_pass: bool
    discernment_pass: bool
    drift_detected: bool
    compression: str


def clamp(value: float) -> float:
    return max(0.0, min(1.0, value))


def proverbs_counsel_teachability_gate(
    state: CounselTeachabilityInput,
    restore_threshold: float = 0.35,
    execute_threshold: float = 0.70,
    halt_threshold: float = 0.65,
) -> CounselTeachabilityResult:
    """
    Proverbs Counsel & Teachability Gate:
    Counsel is treated as blind-spot restoration before hardened motion.

    It must be filtered through:
    - humility
    - teachability
    - discernment
    - correction receptivity
    - counsel quality
    - lawful adjustment capacity

    It halts when counsel is captured by:
    - pride
    - stubbornness
    - flattery
    - false counsel
    - shame defense
    - reaction pressure
    """

    humility = clamp(state.humility_level)
    teachability = clamp(state.teachability_level)
    discernment = clamp(state.discernment_alignment)
    correction = clamp(state.correction_receptivity)
    quality = clamp(state.counsel_quality)
    adjustment = clamp(state.lawful_adjustment_capacity)

    pride = clamp(state.pride_pressure)
    stubbornness = clamp(state.stubbornness_pressure)
    flattery = clamp(state.flattery_pressure)
    false_counsel = clamp(state.false_counsel_pressure)
    shame_defense = clamp(state.shame_defense_pressure)
    reaction = clamp(state.reaction_pressure)

    drift_load = max(
        pride,
        stubbornness,
        flattery,
        false_counsel,
        shame_defense,
        reaction,
    )

    counsel_capacity = min(
        humility,
        teachability,
        discernment,
        correction,
        quality,
        adjustment,
    )

    humility_pass = humility >= restore_threshold
    teachability_pass = teachability >= execute_threshold
    discernment_pass = discernment >= execute_threshold
    drift_detected = drift_load >= restore_threshold

    if not state.identity_coordinate:
        return CounselTeachabilityResult(
            status=GateStatus.HALT,
            reason="missing identity coordinate; counsel cannot execute without I* reference",
            counsel_authorized=False,
            humility_pass=False,
            teachability_pass=False,
            discernment_pass=False,
            drift_detected=True,
            compression="No I*, no lawful counsel.",
        )

    if not state.counsel_signal.strip():
        return CounselTeachabilityResult(
            status=GateStatus.RESTORE,
            reason="no counsel signal present; internal review remains admissible",
            counsel_authorized=False,
            humility_pass=humility_pass,
            teachability_pass=teachability_pass,
            discernment_pass=discernment_pass,
            drift_detected=False,
            compression="Counsel waits until a lawful signal appears.",
        )

    if drift_load >= halt_threshold:
        return CounselTeachabilityResult(
            status=GateStatus.HALT,
            reason="counsel process captured by pride, stubbornness, flattery, false counsel, shame defense, or reaction pressure",
            counsel_authorized=False,
            humility_pass=humility_pass,
            teachability_pass=teachability_pass,
            discernment_pass=discernment_pass,
            drift_detected=True,
            compression="Counsel captured by drift. Halt before blind spots harden.",
        )

    if quality < execute_threshold:
        return CounselTeachabilityResult(
            status=GateStatus.HALT,
            reason="counsel quality below execution threshold",
            counsel_authorized=False,
            humility_pass=humility_pass,
            teachability_pass=teachability_pass,
            discernment_pass=discernment_pass,
            drift_detected=drift_detected,
            compression="False or weak counsel cannot govern adjustment.",
        )

    if discernment < execute_threshold:
        return CounselTeachabilityResult(
            status=GateStatus.RESTORE,
            reason="discernment alignment below execution threshold",
            counsel_authorized=False,
            humility_pass=humility_pass,
            teachability_pass=teachability_pass,
            discernment_pass=False,
            drift_detected=drift_detected,
            compression="Discernment restores before counsel is applied.",
        )

    if counsel_capacity < restore_threshold:
        return CounselTeachabilityResult(
            status=GateStatus.RESTORE,
            reason="counsel requires restoration: humility, teachability, correction, quality, or adjustment capacity is insufficient",
            counsel_authorized=False,
            humility_pass=humility_pass,
            teachability_pass=teachability_pass,
            discernment_pass=discernment_pass,
            drift_detected=drift_detected,
            compression="Counsel waits until teachability can carry it.",
        )

    return CounselTeachabilityResult(
        status=GateStatus.EXECUTE,
        reason="counsel passed humility, teachability, discernment, correction receptivity, counsel quality, adjustment, and drift checks",
        counsel_authorized=True,
        humility_pass=humility_pass,
        teachability_pass=True,
        discernment_pass=True,
        drift_detected=drift_detected,
        compression="Wise counsel restores blind spots before motion hardens.",
    )


def module_status():
    return {
        "module": "wisdom/proverbs_counsel_teachability_gate_243.py",
        "status": "PASS",
        "family": "Wisdom / Counsel & Teachability",
        "placement": "Diligence & Sloth -> Counsel & Teachability -> Lawful Adjustment",
        "description": "Filters counsel through humility, teachability, discernment, correction receptivity, counsel quality, lawful adjustment capacity, and drift detection.",
        "compression": "Wise counsel restores blind spots before motion hardens.",
    }


if __name__ == "__main__":
    sample = CounselTeachabilityInput(
        identity_coordinate="I*",
        counsel_signal="receive lawful counsel",
        adjustment_context="restore blind spot before motion hardens",
        humility_level=0.90,
        teachability_level=0.90,
        discernment_alignment=0.85,
        correction_receptivity=0.90,
        counsel_quality=0.95,
        lawful_adjustment_capacity=0.85,
        pride_pressure=0.05,
        stubbornness_pressure=0.05,
        flattery_pressure=0.00,
        false_counsel_pressure=0.00,
        shame_defense_pressure=0.05,
        reaction_pressure=0.05,
    )

    result = proverbs_counsel_teachability_gate(sample)

    print("=== PROVERBS COUNSEL & TEACHABILITY GATE ===")
    print("status                 :", result.status.value)
    print("reason                 :", result.reason)
    print("counsel authorized     :", result.counsel_authorized)
    print("humility pass          :", result.humility_pass)
    print("teachability pass      :", result.teachability_pass)
    print("discernment pass       :", result.discernment_pass)
    print("drift detected         :", result.drift_detected)
    print("compression            :", result.compression)
