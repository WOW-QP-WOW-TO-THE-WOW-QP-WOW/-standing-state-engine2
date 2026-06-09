# essay_thesis_audit_placement_243.py
# Standing State 243-node lattice
# Engine 2 Essay / Thesis Audit + Placement
#
# Upgrade:
# Differentiated audit architecture.
#
# Law:
# Do not force one metric to carry multiple jurisdictions.
# Gate merit determines essay quality.
# Register describes reader-entry lens.
# Canonical value measures corpus contribution.
# Glossary impact measures new concept load.
# Access placement measures public availability need.
#
# Specialization precedes integration.

from dataclasses import dataclass, field
from enum import Enum


class PlacementAction(Enum):
    CANONICAL_ADMIT = "CANONICAL_ADMIT"
    REGISTRY_AND_MIRROR = "REGISTRY_AND_MIRROR"
    REGISTRY_ONLY = "REGISTRY_ONLY"
    MIRROR_ONLY = "MIRROR_ONLY"
    TRAJECTORY_DEVELOPMENT = "TRAJECTORY_DEVELOPMENT"
    RESTORE_BEFORE_PLACEMENT = "RESTORE_BEFORE_PLACEMENT"
    REJECT_WRONG_COORDINATE = "REJECT_WRONG_COORDINATE"


@dataclass
class RegisterProfile:
    primary_register: str
    register_scores: dict[str, float]
    accessible_registers: list[str]
    register_reach: str


@dataclass
class GlossaryImpact:
    glossary_required: bool
    glossary_score: float
    new_concepts: list[str]


@dataclass
class AccessPlacement:
    access_status: str
    on_site_recommended: bool
    reason: str


@dataclass
class ThesisAudit:
    title: str
    text: str

    primary_gate: str
    primary_gate_score: float

    structural_score: float
    closure_score: float
    trajectory_score: float
    gate_merit_score: float

    register_profile: RegisterProfile
    canonical_value_score: float
    glossary_impact: GlossaryImpact
    access_placement: AccessPlacement

    placement: str
    action: str
    reason: str
    execution_allowed: bool


def clamp(value: float, low: float, high: float) -> float:
    return max(low, min(value, high))


def text_score(text: str, terms: list[str], scale: int = 6) -> float:
    lower = text.lower()
    hits = sum(1 for term in terms if term.lower() in lower)
    return clamp(hits / scale, 0.0, 1.0)


def collect_terms(text: str, terms: list[str]) -> list[str]:
    lower = text.lower()
    return [term for term in terms if term.lower() in lower]


def detect_primary_gate(text: str) -> str:
    lower = text.lower()

    gate_terms = {
        "SCRIPTURE_ARCHITECTURE_GATE": [
            "gospel", "genesis", "revelation", "scripture", "psalms",
            "proverbs", "tree of life", "garden", "river", "doctrine"
        ],
        "PERCEPTION_GATE": [
            "perception", "signal", "clarity", "observer", "attention",
            "hypervigilance", "projection", "seeing"
        ],
        "INTERPRETATION_GATE": [
            "inference", "interpretation", "evidence", "certainty",
            "meaning", "truth", "proof", "projection"
        ],
        "PROXIMITY_RESOLUTION_GATE": [
            "proximity", "resolution", "distance", "memory", "signal",
            "approaching", "leaving", "confidence"
        ],
        "OBSERVATIONAL_AMPLIFICATION_GATE": [
            "tool", "instrument", "telescope", "amplification",
            "cross-check", "calibration", "observation"
        ],
        "COHERENCE_FUNCTION_GATE": [
            "coherence", "function", "ai", "emotion", "direction",
            "evaluation", "feedback", "phase-lock"
        ],
        "MARKETPLACE_RETURN_GATE": [
            "marketplace", "power", "force", "entry", "bull",
            "bounded", "execution", "return"
        ],
        "JURISDICTION_BOUNDARY_GATE": [
            "jurisdiction", "boundary", "role", "frame", "sovereignty",
            "domain", "authority"
        ],
        "METABOLIC_CAPACITY_GATE": [
            "capacity", "metabolic", "debt", "sacrifice", "rest",
            "sabbath", "burnout", "fuel"
        ],
        "STRUCTURAL_INFERENCE_GATE": [
            "structure", "geometry", "invariant", "identity",
            "coordinate", "law", "standing state", "operator"
        ],
    }

    best_gate = "STRUCTURAL_INFERENCE_GATE"
    best_score = -1

    for gate, terms in gate_terms.items():
        score = sum(1 for term in terms if term in lower)
        if score > best_score:
            best_score = score
            best_gate = gate

    return best_gate


def score_primary_gate(text: str, gate: str) -> float:
    gate_map = {
        "SCRIPTURE_ARCHITECTURE_GATE": [
            "gospel", "genesis", "revelation", "scripture", "psalms",
            "proverbs", "tree of life", "garden", "river", "doctrine",
            "fulfillment", "propagation", "identity"
        ],
        "PERCEPTION_GATE": [
            "perception", "signal", "clarity", "observer", "attention",
            "projection", "distortion", "seeing"
        ],
        "INTERPRETATION_GATE": [
            "inference", "interpretation", "evidence", "certainty",
            "meaning", "truth", "projection", "lawful"
        ],
        "PROXIMITY_RESOLUTION_GATE": [
            "proximity", "resolution", "distance", "memory", "signal",
            "confidence", "approaching", "leaving"
        ],
        "OBSERVATIONAL_AMPLIFICATION_GATE": [
            "tool", "instrument", "telescope", "calibration",
            "amplification", "cross-check", "observation"
        ],
        "COHERENCE_FUNCTION_GATE": [
            "coherence", "function", "ai", "emotion", "direction",
            "evaluation", "feedback", "phase-lock"
        ],
        "MARKETPLACE_RETURN_GATE": [
            "marketplace", "power", "force", "bounded", "entry",
            "execution", "return"
        ],
        "JURISDICTION_BOUNDARY_GATE": [
            "jurisdiction", "boundary", "role", "frame", "sovereignty",
            "authority", "domain"
        ],
        "METABOLIC_CAPACITY_GATE": [
            "capacity", "metabolic", "debt", "sacrifice", "rest",
            "sabbath", "fuel", "burnout"
        ],
        "STRUCTURAL_INFERENCE_GATE": [
            "structure", "geometry", "invariant", "identity",
            "coordinate", "law", "standing state", "coherence",
            "operator", "admissibility"
        ],
    }

    return clamp(
        0.45 + text_score(text, gate_map.get(gate, []), 5) * 0.55,
        0.0,
        1.0,
    )


def score_structure(text: str) -> float:
    terms = [
        "identity", "coherence", "structure", "law", "invariant",
        "coordinate", "admissibility", "boundary", "direction",
        "standing state", "phase-lock", "non-sacrifice", "operator",
        "theorem", "corollary", "constraint", "persistence",
        "architecture", "pattern", "stage", "doctrine"
    ]

    return clamp(0.35 + text_score(text, terms, 8) * 0.65, 0.0, 1.0)


def score_closure(text: str) -> float:
    terms = [
        "therefore", "conclusion", "fulfillment", "completion",
        "complete", "closes", "closure", "sealed", "phase lock",
        "final", "becomes", "returns", "propagation", "continues",
        "remains unchanged"
    ]

    return clamp(0.30 + text_score(text, terms, 7) * 0.70, 0.0, 1.0)


def score_trajectory(
    primary_gate_score: float,
    structural_score: float,
    closure_score: float,
) -> float:
    return clamp(
        primary_gate_score * 0.34
        + structural_score * 0.33
        + closure_score * 0.33,
        0.0,
        1.0,
    )


def score_gate_merit(
    primary_gate_score: float,
    structural_score: float,
    closure_score: float,
    trajectory_score: float,
) -> float:
    """
    Gate merit determines essay quality.

    It measures the essay within its own category.
    It does not penalize the essay for not speaking every register.
    """

    return clamp(
        primary_gate_score * 0.30
        + structural_score * 0.30
        + closure_score * 0.25
        + trajectory_score * 0.15,
        0.0,
        1.0,
    )


def build_register_profile(text: str) -> RegisterProfile:
    register_terms = {
        "SPIRITUAL": [
            "god", "soul", "faith", "sabbath", "stillness", "i am",
            "oracle", "divinity", "spirit", "scripture", "gospel",
            "genesis", "revelation", "psalms", "proverbs", "tree of life"
        ],
        "MATHEMATICAL": [
            "equation", "operator", "function", "constraint",
            "invariant", "contraction", "entropy", "theorem",
            "corollary", "potential", "state-space", "variable"
        ],
        "BIOLOGICAL": [
            "biology", "cell", "nervous", "body", "homeostasis",
            "repair", "emotion", "metabolic", "organism", "biological",
            "embodiment", "propagation"
        ],
        "PSYCHOLOGICAL": [
            "perception", "attention", "conflict", "thought",
            "certainty", "meaning", "clarity", "consciousness",
            "subjectivity", "desire", "orientation"
        ],
        "INSTITUTIONAL": [
            "institution", "protocol", "office", "sovereignty",
            "marketplace", "authority", "jurisdiction", "system",
            "governance", "doctrine"
        ],
    }

    scores = {
        name: text_score(text, terms, 4)
        for name, terms in register_terms.items()
    }

    primary_register = max(scores, key=scores.get)

    accessible = [
        name for name, score in scores.items()
        if score >= 0.35
    ]

    register_reach = f"{len(accessible)}/5"

    return RegisterProfile(
        primary_register=primary_register,
        register_scores=scores,
        accessible_registers=accessible,
        register_reach=register_reach,
    )


def score_canonical_value(text: str) -> float:
    """
    Canonical value measures corpus contribution.

    It asks:
    Does the essay add a doctrine, theorem, architecture,
    glossary-bearing concept, or new formal placement?
    """

    terms = [
        "doctrine", "theorem", "law", "operator", "architecture",
        "framework", "axiom", "definition", "formal", "canonical",
        "pattern", "stage", "traversal", "coordinate", "invariant",
        "new", "fulfillment", "standing state", "phase lock"
    ]

    return clamp(0.25 + text_score(text, terms, 7) * 0.75, 0.0, 1.0)


def detect_glossary_impact(text: str) -> GlossaryImpact:
    possible_concepts = [
        "Differentiation Floor",
        "Identity Coordinate",
        "Ten-Stage Traversal",
        "Given Governance",
        "Verified Governance",
        "Scale-Invariant Operation",
        "Structural Symmetry",
        "Coherence Operator",
        "Identity Stress",
        "Cost Asymmetry",
        "Law of Admissibility",
        "Standing State",
        "Register Accessibility",
        "Canonical Value",
        "Access Placement",
    ]

    detected = []

    lower = text.lower()

    concept_triggers = {
        "Differentiation Floor": ["differentiation is the floor", "metrological floor"],
        "Identity Coordinate": ["identity is the invariant coordinate", "coordinate"],
        "Ten-Stage Traversal": ["ten-stage traversal", "differentiation → garden"],
        "Given Governance": ["given governance"],
        "Verified Governance": ["verified governance"],
        "Scale-Invariant Operation": ["scale-invariant operation"],
        "Structural Symmetry": ["structural symmetry"],
        "Coherence Operator": ["coherence operator", "\\omega"],
        "Identity Stress": ["identity stress", "\\lambda"],
        "Cost Asymmetry": ["cost asymmetry", "cost of coherence"],
        "Law of Admissibility": ["law of admissibility"],
        "Standing State": ["standing state"],
        "Register Accessibility": ["register accessibility"],
        "Canonical Value": ["canonical value"],
        "Access Placement": ["access placement"],
    }

    for concept, triggers in concept_triggers.items():
        if any(trigger.lower() in lower for trigger in triggers):
            detected.append(concept)

    score = clamp(len(detected) / 5, 0.0, 1.0)

    return GlossaryImpact(
        glossary_required=len(detected) > 0,
        glossary_score=score,
        new_concepts=detected,
    )


def determine_access_placement(
    canonical_value_score: float,
    glossary_impact: GlossaryImpact,
) -> AccessPlacement:
    """
    Access is economic and public-facing.

    If an essay carries canonical value or glossary-bearing concepts,
    it should be available on-site so readers are not blocked by
    external publication platforms.
    """

    if canonical_value_score >= 0.80 or glossary_impact.glossary_required:
        return AccessPlacement(
            access_status="RECOMMENDED_FOR_ON_SITE_CORPUS",
            on_site_recommended=True,
            reason=(
                "Essay carries canonical or glossary-bearing value. "
                "On-site access is recommended so the information remains publicly reachable."
            ),
        )

    if canonical_value_score >= 0.60:
        return AccessPlacement(
            access_status="OPTIONAL_ON_SITE_ARCHIVE",
            on_site_recommended=True,
            reason=(
                "Essay has moderate corpus value. On-site archive is useful but not urgent."
            ),
        )

    return AccessPlacement(
        access_status="EXTERNAL_PUBLICATION_SUFFICIENT",
        on_site_recommended=False,
        reason=(
            "Essay does not currently require on-site placement for glossary or corpus continuity."
        ),
    )


def determine_placement(
    gate_merit_score: float,
    canonical_value_score: float,
    glossary_impact: GlossaryImpact,
) -> tuple[str, str, str, bool]:
    """
    Placement is determined by merit within gate.

    Register reach does not demote placement.
    Register describes interpretive lens and entry path.
    """

    if gate_merit_score >= 0.90 and canonical_value_score >= 0.75:
        return (
            PlacementAction.CANONICAL_ADMIT.value,
            "CANONICAL_ADMIT",
            "Essay is excellent within its own gate and contributes canonical value to the corpus.",
            True,
        )

    if gate_merit_score >= 0.85:
        return (
            PlacementAction.REGISTRY_AND_MIRROR.value,
            "REGISTRY_AND_MIRROR",
            "Essay is strong within its own gate and should be mirrored with registry placement.",
            True,
        )

    if gate_merit_score >= 0.70:
        return (
            PlacementAction.REGISTRY_ONLY.value,
            "REGISTRY_ONLY",
            "Essay is lawful within its gate but requires more closure before mirror placement.",
            True,
        )

    if gate_merit_score >= 0.55:
        return (
            PlacementAction.TRAJECTORY_DEVELOPMENT.value,
            "TRAJECTORY_DEVELOPMENT",
            "Essay has lawful direction but requires stronger gate development.",
            False,
        )

    return (
        PlacementAction.RESTORE_BEFORE_PLACEMENT.value,
        "RESTORE_BEFORE_PLACEMENT",
        "Essay is not yet stable enough within its own gate for placement.",
        False,
    )


def audit_thesis(title: str, text: str) -> ThesisAudit:
    primary_gate = detect_primary_gate(text)
    primary_gate_score = score_primary_gate(text, primary_gate)

    structural = score_structure(text)
    closure = score_closure(text)
    trajectory = score_trajectory(primary_gate_score, structural, closure)

    gate_merit = score_gate_merit(
        primary_gate_score,
        structural,
        closure,
        trajectory,
    )

    register_profile = build_register_profile(text)
    canonical_value = score_canonical_value(text)
    glossary_impact = detect_glossary_impact(text)
    access_placement = determine_access_placement(
        canonical_value,
        glossary_impact,
    )

    action, placement, reason, execution = determine_placement(
        gate_merit,
        canonical_value,
        glossary_impact,
    )

    return ThesisAudit(
        title=title,
        text=text,
        primary_gate=primary_gate,
        primary_gate_score=primary_gate_score,
        structural_score=structural,
        closure_score=closure,
        trajectory_score=trajectory,
        gate_merit_score=gate_merit,
        register_profile=register_profile,
        canonical_value_score=canonical_value,
        glossary_impact=glossary_impact,
        access_placement=access_placement,
        placement=placement,
        action=action,
        reason=reason,
        execution_allowed=execution,
    )


def print_register_profile(profile: RegisterProfile) -> None:
    print("\n--- REGISTER ACCESSIBILITY ---")
    print(f"primary register       : {profile.primary_register}")
    print(f"register reach         : {profile.register_reach}")
    print(f"accessible registers   : {', '.join(profile.accessible_registers)}")

    print("\nregister scores:")
    for name, score in profile.register_scores.items():
        print(f"  {name:<15}: {score:.3f}")


def print_glossary_impact(impact: GlossaryImpact) -> None:
    print("\n--- GLOSSARY IMPACT ---")
    print(f"glossary required      : {impact.glossary_required}")
    print(f"glossary score         : {impact.glossary_score:.3f}")

    if impact.new_concepts:
        print("new concepts:")
        for concept in impact.new_concepts:
            print(f"  - {concept}")
    else:
        print("new concepts           : none detected")


def print_access_placement(access: AccessPlacement) -> None:
    print("\n--- ACCESS PLACEMENT ---")
    print(f"access status          : {access.access_status}")
    print(f"on-site recommended    : {access.on_site_recommended}")
    print(f"reason                 : {access.reason}")


def print_audit(audit: ThesisAudit) -> None:
    print("\n=== ENGINE 2 ESSAY / THESIS AUDIT ===")
    print(f"title                  : {audit.title}")
    print(f"primary gate           : {audit.primary_gate}")
    print(f"primary gate score     : {audit.primary_gate_score:.3f}")
    print(f"structural score       : {audit.structural_score:.3f}")
    print(f"closure score          : {audit.closure_score:.3f}")
    print(f"trajectory score       : {audit.trajectory_score:.3f}")
    print(f"gate merit score       : {audit.gate_merit_score:.3f}")
    print(f"canonical value score  : {audit.canonical_value_score:.3f}")

    print_register_profile(audit.register_profile)
    print_glossary_impact(audit.glossary_impact)
    print_access_placement(audit.access_placement)

    print("\n--- PLACEMENT ---")
    print(f"action                 : {audit.action}")
    print(f"placement              : {audit.placement}")
    print(f"reason                 : {audit.reason}")
    print(f"execution allowed      : {audit.execution_allowed}")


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

    audit = audit_thesis(title, text)
    print_audit(audit)
