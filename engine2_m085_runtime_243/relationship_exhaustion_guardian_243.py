from engine2_common_243 import RuntimeSignal, GateResult, Verdict, LifecycleState, THRESHOLDS, clamp01


def relationship_exhaustion_guardian_243(signal: RuntimeSignal) -> GateResult:
    """
    Detects the pre-fragmentation basin.

    Strain is pressure with remaining capacity.
    Exhaustion is strain exceeding available capacity/restoration.
    Fragmentation is not allowed to be treated as growth.
    """
    capacity_gap = clamp01(signal.strain - signal.capacity)
    restoration_gap = clamp01(signal.strain - signal.restoration)
    reversibility_loss = clamp01(1.0 - signal.reversibility)
    exhaustion_score = clamp01((capacity_gap + restoration_gap + reversibility_loss + signal.fragmentation_pressure) / 4)

    if exhaustion_score >= THRESHOLDS["exhaustion_review"]:
        return GateResult(
            module="relationship_exhaustion_guardian_243",
            verdict=Verdict.RESTORE,
            state=LifecycleState.RELATIONSHIP_EXHAUSTION,
            score=exhaustion_score,
            message="Relationship exhaustion detected. Route to restoration before fragmentation.",
            flags=["PRE_FRAGMENTATION_BASIN", "RESTORATION_REQUIRED"],
            route="RESTORATION_FIELDS",
        )

    if signal.strain >= THRESHOLDS["strain_monitor"]:
        return GateResult(
            module="relationship_exhaustion_guardian_243",
            verdict=Verdict.MONITOR,
            state=LifecycleState.RELATIONSHIP_STRAIN,
            score=exhaustion_score,
            message="Relationship strain detected. Monitor before exhaustion.",
            flags=["STRAIN_VISIBLE"],
            route="ATTENTION_REST_GUARDIANS",
        )

    return GateResult(
        module="relationship_exhaustion_guardian_243",
        verdict=Verdict.PASS,
        state=LifecycleState.DEVELOPMENT,
        score=exhaustion_score,
        message="No exhaustion detected.",
        route="CONTINUE_DEVELOPMENT",
    )
