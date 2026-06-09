
# five_gate_structural_governance_243.py
# Standing State 243-node lattice
#
# Five-Gate Structural Governance Engine
# Upgraded with Register Translation Layer
#
# Law:
# Different language / different lens / same identity coordinate.
#
# Registers:
# Mathematical
# Biological
# Psychological
# Philosophical
# Spiritual
#
# Purpose:
# Audit essay/thesis structure across five gates:
# 1. Perception
# 2. Interpretation
# 3. Proximity / Coordinate Resolution
# 4. Observational Amplification
# 5. Structural Inference
#
# Then verify whether all registers translate back to the same invariant.

from dataclasses import dataclass
from enum import Enum


class GateAction(Enum):
    CONTINUE = "CONTINUE"
    WAIT = "WAIT"
    HOLD_PROVISIONAL = "HOLD_PROVISIONAL"
    RESTORE = "RESTORE"
    REJECT = "REJECT"
    CANONICAL_ADMIT = "CANONICAL_ADMIT"
    REGISTRY_AND_MIRROR = "REGISTRY_AND_MIRROR"
    REGISTRY_ONLY = "REGISTRY_ONLY"
    MIRROR_ONLY = "MIRROR_ONLY"
    REGISTER_TRANSLATION_REQUIRED = "REGISTER_TRANSLATION_REQUIRED"
    REJECT_REGISTER_SPLIT = "REJECT_REGISTER_SPLIT"


@dataclass
class ThesisState:
    title: str
    text: str

    # Gate 1 — Perception
    signal_clarity: float
    contradiction_level: float
    emotional_projection: float

    # Gate 2 — Interpretation
    evidence_alignment: float
    narrative_projection: float
    false_certainty: float

    # Gate 3 — Proximity / Coordinate Resolution
    coordinate_resolution: float
    memory_support: float
    reviewer_signal: float

    # Gate 4 — Observational Amplification
    cross_reference_support: float
    tooling_quality: float
    contradiction_crosscheck: float

    # Gate 5 — Structural Inference
    identity_preserved: float
    admissibility_preserved: float
    non_sacrifice_preserved: float
    jurisdiction_preserved: float
    coherence_preserved: float
    directionality_preserved: float

    # Register Translation Layer
    mathematical_register: float
    biological_register: float
    psychological_register: float
    philosophical_register: float
    spiritual_register: float

    # Same-coordinate check
    register_alignment: float
    identity_coordinate_integrity: float


@dataclass
class GovernanceDecision:
    title: str
    action: str
    reason: str
    gate_passes: int
    structural_score: float
    register_score: float
    total_score: float
    placement: str
    execution_allowed: bool


def clamp(value: float, low: float, high: float) -> float:
    return max(low, min(value, high))


def compute_structural_score(state: ThesisState) -> float:
    return clamp(
        state.identity_preserved * 0.18
        + state.admissibility_preserved * 0.17
        + state.non_sacrifice_preserved * 0.15
        + state.jurisdiction_preserved * 0.15
        + state.coherence_preserved * 0.18
        + state.directionality_preserved * 0.17,
        0.0,
        1.0,
    )


def compute_register_score(state: ThesisState) -> float:
    """
    Register score checks whether different languages
    still return to the same coordinate.

    Mathematical: convergence / admissibility / invariant
    Biological: repair / homeostasis / restoration
    Psychological: conflict reduction / perception stabilization
    Philosophical: self-consistency / being remains itself
    Spiritual: stillness / I am / absence of interference
    """

    register_average = (
        state.mathematical_register
        + state.biological_register
        + state.psychological_register
        + state.philosophical_register
        + state.spiritual_register
    ) / 5.0

    return clamp(
        register_average * 0.50
        + state.register_alignment * 0.25
        + state.identity_coordinate_integrity * 0.25,
        0.0,
        1.0,
    )


def govern_five_gate(state: ThesisState) -> GovernanceDecision:
    passed = 0

    # ----------------------------------
    # GATE 1 — PERCEPTION
    # ----------------------------------

    if state.signal_clarity < 0.55:
        return GovernanceDecision(
            state.title,
            GateAction.WAIT.value,
            "Signal clarity below threshold. Continue observation before placement.",
            passed,
            0.0,
            0.0,
            0.0,
            "WAIT_FOR_MORE_SIGNAL",
            False,
        )

    if state.emotional_projection > 0.45:
        return GovernanceDecision(
            state.title,
            GateAction.RESTORE.value,
            "Projection contaminates perception. Restore observer before audit.",
            passed,
            0.0,
            0.0,
            0.0,
            "RESTORE_PERCEPTION",
            False,
        )

    if state.contradiction_level > 0.55:
        return GovernanceDecision(
            state.title,
            GateAction.RESTORE.value,
            "Contradiction level too high at perception gate.",
            passed,
            0.0,
            0.0,
            0.0,
            "WITNESS_CONTRADICTION",
            False,
        )

    passed += 1

    # ----------------------------------
    # GATE 2 — INTERPRETATION
    # ----------------------------------

    if state.evidence_alignment < 0.60:
        return GovernanceDecision(
            state.title,
            GateAction.WAIT.value,
            "Evidence alignment insufficient. Hold interpretation provisional.",
            passed,
            0.0,
            0.0,
            0.0,
            "PROVISIONAL_ONLY",
            False,
        )

    if state.narrative_projection > 0.45:
        return GovernanceDecision(
            state.title,
            GateAction.REJECT.value,
            "Narrative projection entered interpretation.",
            passed,
            0.0,
            0.0,
            0.0,
            "REJECT_PROJECTION",
            False,
        )

    if state.false_certainty > 0.50:
        return GovernanceDecision(
            state.title,
            GateAction.REJECT.value,
            "Certainty exceeds evidence.",
            passed,
            0.0,
            0.0,
            0.0,
            "REJECT_PREMATURE_CERTAINTY",
            False,
        )

    passed += 1

    # ----------------------------------
    # GATE 3 — PROXIMITY / COORDINATE RESOLUTION
    # ----------------------------------

    if state.coordinate_resolution < 0.65:
        return GovernanceDecision(
            state.title,
            GateAction.HOLD_PROVISIONAL.value,
            "Coordinate resolution incomplete. Hold placement provisional.",
            passed,
            0.0,
            0.0,
            0.0,
            "PROVISIONAL_COORDINATE",
            False,
        )

    if state.memory_support < 0.50:
        return GovernanceDecision(
            state.title,
            GateAction.HOLD_PROVISIONAL.value,
            "Memory support weak. Placement requires stronger corpus continuity.",
            passed,
            0.0,
            0.0,
            0.0,
            "PROVISIONAL_MEMORY_SUPPORT",
            False,
        )

    passed += 1

    # ----------------------------------
    # GATE 4 — OBSERVATIONAL AMPLIFICATION
    # ----------------------------------

    if state.tooling_quality < 0.60:
        return GovernanceDecision(
            state.title,
            GateAction.WAIT.value,
            "Cross-reference tooling insufficient.",
            passed,
            0.0,
            0.0,
            0.0,
            "WAIT_FOR_MORE_AMPLIFICATION",
            False,
        )

    if state.cross_reference_support < 0.60:
        return GovernanceDecision(
            state.title,
            GateAction.HOLD_PROVISIONAL.value,
            "Cross-reference support incomplete.",
            passed,
            0.0,
            0.0,
            0.0,
            "PROVISIONAL_CROSS_REFERENCE",
            False,
        )

    if state.contradiction_crosscheck > 0.40:
        return GovernanceDecision(
            state.title,
            GateAction.RESTORE.value,
            "Contradiction remains unresolved after cross-check.",
            passed,
            0.0,
            0.0,
            0.0,
            "WITNESS_CONTRADICTION",
            False,
        )

    passed += 1

    # ----------------------------------
    # GATE 5 — STRUCTURAL INFERENCE
    # ----------------------------------

    structural = compute_structural_score(state)

    if structural < 0.70:
        return GovernanceDecision(
            state.title,
            GateAction.RESTORE.value,
            "Geometry preserved weakly. Restore thesis coherence.",
            passed,
            structural,
            0.0,
            structural,
            "RESTORE_BEFORE_PLACEMENT",
            False,
        )

    passed += 1

    # ----------------------------------
    # REGISTER TRANSLATION LAYER
    # ----------------------------------

    register = compute_register_score(state)

    if state.identity_coordinate_integrity < 0.85:
        return GovernanceDecision(
            state.title,
            GateAction.REJECT_REGISTER_SPLIT.value,
            "Registers do not return to the same identity coordinate.",
            passed,
            structural,
            register,
            (structural + register) / 2,
            "REJECT_REGISTER_SPLIT",
            False,
        )

    if state.register_alignment < 0.80:
        return GovernanceDecision(
            state.title,
            GateAction.REGISTER_TRANSLATION_REQUIRED.value,
            "Register language not yet phase-locked. Translate lenses back to one coordinate.",
            passed,
            structural,
            register,
            (structural + register) / 2,
            "REGISTER_TRANSLATION_REQUIRED",
            False,
        )

    if register < 0.75:
        return GovernanceDecision(
            state.title,
            GateAction.REGISTER_TRANSLATION_REQUIRED.value,
            "One or more registers are weak. Strengthen translation layer before canonical placement.",
            passed,
            structural,
            register,
            (structural + register) / 2,
            "REGISTER_TRANSLATION_REQUIRED",
            False,
        )

    total = clamp(structural * 0.60 + register * 0.40, 0.0, 1.0)

    # ----------------------------------
    # FINAL PLACEMENT
    # ----------------------------------

    if total >= 0.92:
        return GovernanceDecision(
            state.title,
            GateAction.CANONICAL_ADMIT.value,
            "Five gates passed and all registers return to the same identity coordinate.",
            passed,
            structural,
            register,
            total,
            "CANONICAL_ADMIT",
            True,
        )

    if total >= 0.84:
        return GovernanceDecision(
            state.title,
            GateAction.REGISTRY_AND_MIRROR.value,
            "Strong thesis geometry. Registry and mirror placement recommended.",
            passed,
            structural,
            register,
            total,
            "REGISTRY_AND_MIRROR",
            True,
        )

    if total >= 0.76:
        return GovernanceDecision(
            state.title,
            GateAction.REGISTRY_ONLY.value,
            "Lawful structure detected, but canonical threshold incomplete.",
            passed,
            structural,
            register,
            total,
            "REGISTRY_ONLY",
            True,
        )

    return GovernanceDecision(
        state.title,
        GateAction.MIRROR_ONLY.value,
        "Correct coordinate, but structure requires more support before registry.",
        passed,
        structural,
        register,
        total,
        "MIRROR_ONLY",
        True,
    )


def print_decision(decision: GovernanceDecision) -> None:
    print("\n=== FIVE-GATE STRUCTURAL GOVERNANCE ===")
    print(f"title                 : {decision.title}")
    print(f"action                : {decision.action}")
    print(f"reason                : {decision.reason}")
    print(f"gate passes           : {decision.gate_passes}/5")
    print(f"structural score      : {decision.structural_score:.3f}")
    print(f"register score        : {decision.register_score:.3f}")
    print(f"total score           : {decision.total_score:.3f}")
    print(f"placement             : {decision.placement}")
    print(f"execution allowed     : {decision.execution_allowed}")


def text_score(text: str, terms: list[str], scale: int = 6) -> float:
    lower = text.lower()
    hits = sum(1 for term in terms if term.lower() in lower)
    return clamp(hits / scale, 0.0, 1.0)


def build_thesis_state_from_text(title: str, text: str) -> ThesisState:
    lower = text.lower()

    identity_terms = ["identity", "invariant", "coordinate", "a becomes a", "i am"]
    admissibility_terms = ["admissibility", "gate", "constraint", "allowed", "threshold"]
    coherence_terms = ["coherence", "structure", "stable", "direction", "phase-lock"]
    boundary_terms = ["boundary", "jurisdiction", "frame", "sovereignty", "role"]
    non_sacrifice_terms = ["non-sacrifice", "without sacrifice", "not sacrifice", "no sacrifice", "self-liquidation"]
    register_math = ["equation", "operator", "matrix", "lyapunov", "dynamics", "constraint", "function"]
    register_bio = ["biology", "cell", "nervous", "emotion", "body", "repair", "homeostasis"]
    register_psych = ["perception", "conflict", "attention", "emotion", "thought", "clarity"]
    register_phil = ["being", "self", "identity", "truth", "law", "coherence"]
    register_spirit = ["god", "soul", "faith", "sabbath", "stillness", "i am", "oracle"]

    contradiction_words = ["contradiction", "drift", "collapse", "distortion", "sacrifice required"]
    projection_words = ["fantasy", "projection", "assumption", "desperation", "false certainty"]

    identity = text_score(text, identity_terms, 4)
    admissibility = text_score(text, admissibility_terms, 4)
    coherence = text_score(text, coherence_terms, 4)
    jurisdiction = text_score(text, boundary_terms, 4)
    non_sacrifice = max(0.72, text_score(text, non_sacrifice_terms, 3)) if "sacrifice" not in lower else text_score(text, non_sacrifice_terms, 3)

    mathematical = text_score(text, register_math, 4)
    biological = text_score(text, register_bio, 4)
    psychological = text_score(text, register_psych, 4)
    philosophical = text_score(text, register_phil, 4)
    spiritual = text_score(text, register_spirit, 4)

    register_values = [mathematical, biological, psychological, philosophical, spiritual]
    active_registers = sum(1 for v in register_values if v >= 0.20)

    register_alignment = clamp((identity + coherence + active_registers / 5) / 3, 0.0, 1.0)
    identity_coordinate_integrity = clamp((identity * 0.60 + coherence * 0.40), 0.0, 1.0)

    return ThesisState(
        title=title,
        text=text,

        signal_clarity=clamp(0.65 + coherence * 0.30, 0.0, 1.0),
        contradiction_level=clamp(text_score(text, contradiction_words, 5) * 0.40, 0.0, 1.0),
        emotional_projection=clamp(text_score(text, projection_words, 4) * 0.30, 0.0, 1.0),

        evidence_alignment=clamp(0.55 + coherence * 0.35 + admissibility * 0.10, 0.0, 1.0),
        narrative_projection=clamp(text_score(text, projection_words, 4) * 0.30, 0.0, 1.0),
        false_certainty=0.12,

        coordinate_resolution=clamp(0.50 + identity * 0.30 + coherence * 0.20, 0.0, 1.0),
        memory_support=clamp(0.55 + identity * 0.20 + coherence * 0.20, 0.0, 1.0),
        reviewer_signal=0.88,

        cross_reference_support=clamp(0.50 + active_registers * 0.08, 0.0, 1.0),
        tooling_quality=0.90,
        contradiction_crosscheck=clamp(text_score(text, contradiction_words, 5) * 0.25, 0.0, 1.0),

        identity_preserved=identity,
        admissibility_preserved=max(0.70, admissibility),
        non_sacrifice_preserved=max(0.70, non_sacrifice),
        jurisdiction_preserved=max(0.70, jurisdiction),
        coherence_preserved=coherence,
        directionality_preserved=clamp(0.55 + text_score(text, ["direction", "preserve", "hold", "stability", "execution"], 4) * 0.40, 0.0, 1.0),

        mathematical_register=max(0.20, mathematical),
        biological_register=max(0.20, biological),
        psychological_register=max(0.20, psychological),
        philosophical_register=max(0.20, philosophical),
        spiritual_register=max(0.20, spiritual),

        register_alignment=register_alignment,
        identity_coordinate_integrity=identity_coordinate_integrity,
    )


if __name__ == "__main__":
    print("\nPaste essay/thesis text below.")
    print("When finished, type END on its own line.\n")

    title = input("TITLE > ").strip()

    lines = []
    while True:
        line = input()
        if line.strip() == "END":
            break
        lines.append(line)

    text = "\n".join(lines)

    thesis = build_thesis_state_from_text(title, text)
    print_decision(govern_five_gate(thesis))
