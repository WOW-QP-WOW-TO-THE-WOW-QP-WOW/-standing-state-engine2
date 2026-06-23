from engine2_common_243 import RuntimeSignal, GateResult, Verdict, LifecycleState, THRESHOLDS, clamp01


def resource_availability_gate_243(signal: RuntimeSignal) -> GateResult:
    """
    Classifies released participation capacity.

    Availability is passive until lawfully reorganized.
    Availability is not growth.
    """
    score = clamp01(signal.released_capacity)

    if score >= THRESHOLDS["availability_min"]:
        return GateResult(
            module="resource_availability_gate_243",
            verdict=Verdict.RELEASE_ONLY,
            state=LifecycleState.RESOURCE_AVAILABILITY,
            score=score,
            message="Released capacity is available. It is not development.",
            flags=["AVAILABILITY_NOT_GROWTH"],
            route="REORGANIZATION_I_STAR_VERIFICATION",
        )

    return GateResult(
        module="resource_availability_gate_243",
        verdict=Verdict.BLOCK,
        state=LifecycleState.FRAGMENTATION_RISK,
        score=score,
        message="No meaningful availability released.",
        flags=["AVAILABILITY_LOW"],
        route="HALT",
    )
