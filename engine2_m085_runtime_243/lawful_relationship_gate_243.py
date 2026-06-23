from engine2_common_243 import RuntimeSignal, GateResult, Verdict, LifecycleState, THRESHOLDS, clamp01


def lawful_relationship_gate_243(signal: RuntimeSignal) -> GateResult:
    """
    Determines whether relationship can operate as development.

    A relationship is lawful when it preserves identity, requires no sacrifice
    of kind, maintains coherence, supports mutual participation, and carries
    development potential.
    """
    factors = [
        signal.identity_preservation,
        signal.non_sacrifice,
        signal.coherence,
        signal.mutual_participation,
        signal.development_potential,
    ]
    score = clamp01(sum(factors) / len(factors))
    flags = []

    if signal.identity_preservation < 0.75:
        flags.append("IDENTITY_PRESERVATION_LOW")
    if signal.non_sacrifice < 0.75:
        flags.append("SACRIFICE_OF_KIND_RISK")
    if signal.coherence < 0.70:
        flags.append("COHERENCE_LOW")
    if signal.mutual_participation < 0.70:
        flags.append("PARTICIPATION_ASYMMETRY")
    if signal.development_potential < 0.70:
        flags.append("DEVELOPMENT_POTENTIAL_LOW")

    if score >= THRESHOLDS["lawful_relationship"] and not flags:
        return GateResult(
            module="lawful_relationship_gate_243",
            verdict=Verdict.PASS,
            state=LifecycleState.LAWFUL_RELATIONSHIP,
            score=score,
            message="Lawful relationship admitted as operator of development.",
            route="DEVELOPMENT",
        )

    return GateResult(
        module="lawful_relationship_gate_243",
        verdict=Verdict.BLOCK if "SACRIFICE_OF_KIND_RISK" in flags else Verdict.REVIEW,
        state=LifecycleState.RELATIONSHIP_STRAIN,
        score=score,
        message="Relationship not fully admissible for development.",
        flags=flags,
        route="RESTORATION_REVIEW",
    )
