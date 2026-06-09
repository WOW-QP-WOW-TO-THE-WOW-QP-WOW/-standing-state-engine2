# lattice/thesis_bridge_243.py
# Standing State 243-node lattice
# Thesis Bridge:
# generates explicit bridge language between old-register and Rank-0-register theses.

from dataclasses import dataclass
from typing import Dict, List


@dataclass
class BridgeTerm:
    old_term: str
    new_term: str
    explanation: str


@dataclass
class ThesisBridge:
    old_title: str
    new_title: str
    bridge_terms: List[BridgeTerm]
    bridge_paragraph: str
    canonical_note: str


TERM_BRIDGES: Dict[str, BridgeTerm] = {
    "i am": BridgeTerm(
        old_term="I Am",
        new_term="I* / invariant identity coordinate",
        explanation="The earlier spiritual identity language becomes the fixed reference coordinate in the Rank-0 architecture.",
    ),
    "source": BridgeTerm(
        old_term="source",
        new_term="identity reference / coordinate",
        explanation="Source language becomes the non-derivable reference from which admissibility is measured.",
    ),
    "alignment": BridgeTerm(
        old_term="alignment",
        new_term="coherence / phase-lock",
        explanation="Alignment becomes measurable coherence: the state remains oriented to I* without drift.",
    ),
    "duality": BridgeTerm(
        old_term="duality",
        new_term="state contrast / deviation under load",
        explanation="Duality becomes the observable difference between state and identity, not separation from identity.",
    ),
    "manifestation": BridgeTerm(
        old_term="manifestation",
        new_term="lawful execution / projection",
        explanation="Manifestation becomes execution within an admissible trajectory.",
    ),
    "faith": BridgeTerm(
        old_term="faith",
        new_term="knowledge / coherence lock",
        explanation="Faith becomes identity-certainty: knowing replaces unstable belief.",
    ),
    "unity": BridgeTerm(
        old_term="unity",
        new_term="phase-locked coherence",
        explanation="Unity becomes lawful coherence across registers without collapsing their jurisdictions.",
    ),
    "rhythm": BridgeTerm(
        old_term="rhythm",
        new_term="restoration cycle / K_auto",
        explanation="Rhythm becomes the lawful return process by which load falls and restoration rises.",
    ),
    "law": BridgeTerm(
        old_term="law",
        new_term="admissibility constraint",
        explanation="Law becomes the boundary condition that determines whether execution may proceed.",
    ),
}


def detect_terms(text: str) -> List[BridgeTerm]:
    text_l = text.lower()
    found = []

    for key, bridge in TERM_BRIDGES.items():
        if key in text_l:
            found.append(bridge)

    return found


def build_bridge_paragraph(old_title: str, new_title: str, terms: List[BridgeTerm]) -> str:
    if not terms:
        return (
            f"{old_title} and {new_title} require an explicit invariant bridge. "
            "The earlier register must be mapped to Rank-0 language before comparison."
        )

    return (
        f"{old_title} and {new_title} are best read as two registers of the same invariant. "
        "The earlier language names identity through spiritual and symbolic terms; the later language "
        "formalizes that same identity as I*, the invariant coordinate. "
        "What was called alignment becomes coherence and phase-lock. "
        "What was called manifestation becomes lawful execution within an admissible trajectory. "
        "What was called duality becomes state contrast under load, not separation from the source. "
        "The bridge is therefore not replacement. It is lawful translation: same identity, different jurisdiction, "
        "clearer governing mechanics."
    )


def build_canonical_note(terms: List[BridgeTerm]) -> str:
    if not terms:
        return "No bridge terms detected. Add explicit shared invariant language before canonical use."

    return (
        "Canonical bridge: the old-register thesis is admissible when translated through I*. "
        "Identity remains invariant; symbolic language is treated as projection, not replacement. "
        "The Rank-0 form clarifies jurisdiction, admissibility, and execution without denying the original register."
    )


def build_thesis_bridge(old_title: str, old_text: str, new_title: str) -> ThesisBridge:
    terms = detect_terms(old_text)
    paragraph = build_bridge_paragraph(old_title, new_title, terms)
    note = build_canonical_note(terms)

    return ThesisBridge(
        old_title=old_title,
        new_title=new_title,
        bridge_terms=terms,
        bridge_paragraph=paragraph,
        canonical_note=note,
    )


def print_bridge(bridge: ThesisBridge) -> None:
    print("\n=== 243 THESIS BRIDGE ===")
    print("old thesis :", bridge.old_title)
    print("new thesis :", bridge.new_title)

    print("\n--- TERM BRIDGES ---")
    if not bridge.bridge_terms:
        print("- NONE")
    else:
        for term in bridge.bridge_terms:
            print(f"- {term.old_term} -> {term.new_term}")
            print(f"  {term.explanation}")

    print("\n--- BRIDGE PARAGRAPH ---")
    print(bridge.bridge_paragraph)

    print("\n--- CANONICAL NOTE ---")
    print(bridge.canonical_note)


def test_bridge() -> None:
    old_text = """
    The I Am is the source of identity and creation.
    Duality is not separation from the source but a reflection of creative contrast.
    Alignment within reflects alignment without.
    Rhythm moves through biological cycles of renewal.
    Faith transforms duality into unity.
    Manifestation is the I Am expressing itself in form.
    The Objective Moral Law of Life grounds this process in truth.
    A becomes A, because A knows it is A.
    """

    bridge = build_thesis_bridge(
        old_title="2025 — The I Am",
        old_text=old_text,
        new_title="2026 — Lawful Motion Under Invariant Identity",
    )

    print_bridge(bridge)


if __name__ == "__main__":
    test_bridge()
