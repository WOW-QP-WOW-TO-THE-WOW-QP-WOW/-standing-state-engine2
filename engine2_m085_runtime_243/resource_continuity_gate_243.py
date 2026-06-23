from engine2_common_243 import RuntimeSignal, GateResult, Verdict, LifecycleState, clamp01


def resource_continuity_gate_243(signal: RuntimeSignal) -> GateResult:
    """
    Separates identity continuity from resource continuity.

    Identity continuity: what remains itself according to kind.
    Resource continuity: what remains useful for future participation.
    """
    identity_continuity = clamp01(signal.identity_fingerprint_match)
    resource_continuity = clamp01(signal.resource_usefulness)

    if identity_continuity >= 0.82:
        return GateResult(
            module="resource_continuity_gate_243",
            verdict=Verdict.PASS,
            state=LifecycleState.I_STAR_VERIFICATION,
            score=identity_continuity,
            message="Identity continuity persists according to kind.",
            flags=["IDENTITY_CONTINUITY"],
            route="I_STAR_VERIFICATION",
        )

    if resource_continuity >= 0.20:
        return GateResult(
            module="resource_continuity_gate_243",
            verdict=Verdict.RELEASE_ONLY,
            state=LifecycleState.RESOURCE_AVAILABILITY,
            score=resource_continuity,
            message="Resource continuity persists without identity continuity.",
            flags=["RESOURCE_CONTINUITY_ONLY", "NOT_IDENTITY_CONTINUITY"],
            route="RESOURCE_AVAILABILITY_GATE",
        )

    return GateResult(
        module="resource_continuity_gate_243",
        verdict=Verdict.BLOCK,
        state=LifecycleState.FRAGMENTATION_RISK,
        score=max(identity_continuity, resource_continuity),
        message="Neither identity continuity nor useful resource continuity is sufficient.",
        flags=["CONTINUITY_LOW"],
        route="HALT",
    )
