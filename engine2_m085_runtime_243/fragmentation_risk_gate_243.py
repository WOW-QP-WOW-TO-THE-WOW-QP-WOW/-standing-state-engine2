from engine2_common_243 import RuntimeSignal, GateResult, Verdict, LifecycleState, THRESHOLDS, clamp01


def fragmentation_risk_gate_243(signal: RuntimeSignal) -> GateResult:
    """
    Detects proximity to fragmentation and prevents misclassification.

    Fragmentation can release availability.
    Fragmentation cannot be called growth.
    """
    risk = clamp01((signal.fragmentation_pressure + signal.strain + (1.0 - signal.restoration)) / 3)

    if risk >= THRESHOLDS["fragmentation_risk"]:
        return GateResult(
            module="fragmentation_risk_gate_243",
            verdict=Verdict.RELEASE_ONLY,
            state=LifecycleState.FRAGMENTATION_RISK,
            score=risk,
            message="Fragmentation risk high. Classify as release-only, never growth.",
            flags=["FRAGMENTATION_NOT_DEVELOPMENT"],
            route="RESOURCE_AVAILABILITY_GATE",
        )

    return GateResult(
        module="fragmentation_risk_gate_243",
        verdict=Verdict.PASS,
        state=LifecycleState.RELATIONSHIP_EXHAUSTION if signal.strain > 0.5 else LifecycleState.DEVELOPMENT,
        score=risk,
        message="Fragmentation risk below release threshold.",
        route="CONTINUE_OR_RESTORE",
    )
