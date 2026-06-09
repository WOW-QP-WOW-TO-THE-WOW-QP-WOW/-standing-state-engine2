# lattice/thesis_compare_243.py
# Standing State 243-node lattice
# Thesis Compare:
# compares two essays/theses for continuity, lawful translation, or contradiction risk.
# Includes translation bridge for old-register → Rank-0-register language.

from dataclasses import dataclass
from enum import Enum
from typing import List, Set, Dict
import re


class CompareVerdict(Enum):
    SAME_STRUCTURE = "SAME_STRUCTURE"
    LAWFUL_TRANSLATION = "LAWFUL_TRANSLATION"
    PARTIAL_CONTINUITY = "PARTIAL_CONTINUITY"
    CONTRADICTION_RISK = "CONTRADICTION_RISK"
    REJECT_TRANSLATION = "REJECT_TRANSLATION"


@dataclass
class ThesisProfile:
    title: str
    text: str
    register: str
    symbols: List[str]


@dataclass
class CompareResult:
    title_a: str
    title_b: str
    identity_overlap: float
    coherence_overlap: float
    register_divergence: float
    symbol_drift: float
    contradiction_pressure: float
    bridge_score: float
    translation_score: float
    verdict: CompareVerdict
    notes: List[str]


IDENTITY_TERMS = {
    "i am",
    "identity",
    "invariant",
    "source",
    "a becomes a",
    "a knows it is a",
    "coordinate",
    "i*",
    "rank-0",
    "self",
}


COHERENCE_TERMS = {
    "coherence",
    "alignment",
    "law",
    "admissible",
    "harmony",
    "unity",
    "structure",
    "truth",
    "order",
    "return",
    "rest",
}


CONTRADICTION_TERMS = {
    "identity changes",
    "state defines identity",
    "external defines self",
    "no boundary",
    "force identity",
    "all is meaningless",
    "anything can be anything",
}


# Old register → Rank-0 register bridge.
# This lets the engine recognize lawful translation even when vocabulary changed.
TRANSLATION_MAP: Dict[str, List[str]] = {
    "i am": [
        "identity",
        "i*",
        "invariant",
        "coordinate",
        "rank-0",
        "identity coordinate",
    ],
    "source": [
        "center",
        "coordinate",
        "origin",
        "identity",
        "reference",
        "identity coordinate",
    ],
    "duality": [
        "state drift",
        "variance",
        "deviation",
        "entropy",
        "contrast",
        "load",
    ],
    "alignment": [
        "coherence",
        "admissibility",
        "lawful motion",
        "phase-lock",
        "orientation",
    ],
    "manifestation": [
        "execution",
        "trajectory",
        "projection",
        "output",
        "expression",
    ],
    "faith": [
        "certainty",
        "coherence lock",
        "phase-lock",
        "q",
        "knowledge",
    ],
    "law": [
        "constraint",
        "admissibility",
        "boundary",
        "governance",
        "gate",
    ],
    "truth": [
        "invariant",
        "identity",
        "reference",
        "coordinate",
    ],
    "creation": [
        "execution",
        "projection",
        "generation",
        "output",
    ],
    "unity": [
        "coherence",
        "phase-lock",
        "same structure",
        "invariance",
    ],
    "harmony": [
        "coherence",
        "lawful coordination",
        "phase-lock",
    ],
    "polarity": [
        "spectrum",
        "state difference",
        "deviation",
        "contrast",
    ],
    "rhythm": [
        "cycle",
        "return",
        "restoration",
        "k_auto",
        "sabbath",
    ],
    "as within so without": [
        "projection",
        "correspondence",
        "state expression",
        "identity projection",
    ],
}


SYMBOL_TRANSLATION: Dict[str, List[str]] = {
    "eye": ["center", "identity", "reference", "awareness"],
    "light": ["coherence", "truth", "identity", "signal"],
    "flame": ["activation", "identity", "energy", "source"],
    "ring": ["field", "basin", "boundary", "coherence"],
    "center": ["source", "identity", "i am", "i*"],
    "gate": ["admissibility", "law", "boundary"],
    "lock": ["phase-lock", "certainty", "invariant"],
    "crown": ["authority", "authorization", "governance"],
}


def normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text.lower()).strip()


def term_hits(text: str, terms: Set[str]) -> Set[str]:
    return {term for term in terms if term in text}


def direct_overlap(a_hits: Set[str], b_hits: Set[str]) -> float:
    union = a_hits | b_hits
    if not union:
        return 0.0
    return round(len(a_hits & b_hits) / len(union), 4)


def translated_overlap(text_a: str, text_b: str, terms: Set[str]) -> float:
    """
    Counts direct overlap plus lawful translation overlap.
    A term counts if:
    1. both texts contain it directly, or
    2. one text contains the old-register term and the other contains one of its translations.
    """
    if not terms:
        return 0.0

    matched = 0

    for term in terms:
        a_has = term in text_a
        b_has = term in text_b

        direct = a_has and b_has

        bridge = False
        translations = TRANSLATION_MAP.get(term, [])

        for mapped in translations:
            a_mapped = mapped in text_a
            b_mapped = mapped in text_b

            if (a_has and b_mapped) or (b_has and a_mapped):
                bridge = True
                break

        if direct or bridge:
            matched += 1

    return round(matched / len(terms), 4)


def bridge_score(text_a: str, text_b: str) -> float:
    """
    Measures how much old-register language lawfully bridges into Rank-0 language.
    """
    possible = 0
    matched = 0

    for old_term, translations in TRANSLATION_MAP.items():
        old_in_a = old_term in text_a
        old_in_b = old_term in text_b

        if old_in_a or old_in_b:
            possible += 1

            other_text = text_b if old_in_a else text_a

            if any(t in other_text for t in translations):
                matched += 1

    if possible == 0:
        return 0.0

    return round(matched / possible, 4)


def register_divergence(register_a: str, register_b: str) -> float:
    a = register_a.lower()
    b = register_b.lower()

    if a == b:
        return 0.0

    compatible = {
        ("spiritual", "identity"),
        ("identity", "spiritual"),
        ("coherence", "identity"),
        ("identity", "coherence"),
        ("mixed", "spiritual"),
        ("spiritual", "mixed"),
        ("mixed", "identity"),
        ("identity", "mixed"),
        ("mixed", "coherence"),
        ("coherence", "mixed"),
        ("spiritual", "coherence"),
        ("coherence", "spiritual"),
    }

    if (a, b) in compatible:
        return 0.35

    return 0.70


def symbol_drift(symbols_a: List[str], symbols_b: List[str]) -> float:
    set_a = {s.lower() for s in symbols_a}
    set_b = {s.lower() for s in symbols_b}

    if not set_a and not set_b:
        return 0.0

    union = set_a | set_b
    direct_overlap_symbols = set_a & set_b

    translated_matches = 0

    for s in set_a:
        translations = SYMBOL_TRANSLATION.get(s, [])
        if any(t in set_b for t in translations):
            translated_matches += 1

    for s in set_b:
        translations = SYMBOL_TRANSLATION.get(s, [])
        if any(t in set_a for t in translations):
            translated_matches += 1

    match_count = len(direct_overlap_symbols) + translated_matches
    match_ratio = min(1.0, match_count / max(1, len(union)))

    return round(1.0 - match_ratio, 4)


def contradiction_pressure(text_a: str, text_b: str) -> float:
    hits_a = term_hits(text_a, CONTRADICTION_TERMS)
    hits_b = term_hits(text_b, CONTRADICTION_TERMS)
    hits = len(hits_a | hits_b)
    return round(min(1.0, hits / 3), 4)


def compare_theses(a: ThesisProfile, b: ThesisProfile) -> CompareResult:
    text_a = normalize(a.text)
    text_b = normalize(b.text)

    id_a = term_hits(text_a, IDENTITY_TERMS)
    id_b = term_hits(text_b, IDENTITY_TERMS)

    coh_a = term_hits(text_a, COHERENCE_TERMS)
    coh_b = term_hits(text_b, COHERENCE_TERMS)

    direct_identity = direct_overlap(id_a, id_b)
    direct_coherence = direct_overlap(coh_a, coh_b)

    translated_identity = translated_overlap(text_a, text_b, IDENTITY_TERMS)
    translated_coherence = translated_overlap(text_a, text_b, COHERENCE_TERMS)

    identity_overlap = round(max(direct_identity, translated_identity), 4)
    coherence_overlap = round(max(direct_coherence, translated_coherence), 4)

    bridge = bridge_score(text_a, text_b)
    reg_div = register_divergence(a.register, b.register)
    sym_drift = symbol_drift(a.symbols, b.symbols)
    contradiction = contradiction_pressure(text_a, text_b)

    translation_score = round(
        (0.30 * identity_overlap)
        + (0.25 * coherence_overlap)
        + (0.18 * bridge)
        + (0.12 * (1.0 - reg_div))
        + (0.10 * (1.0 - sym_drift))
        - (0.25 * contradiction),
        4,
    )

    verdict = decide_verdict(
        identity_overlap,
        coherence_overlap,
        bridge,
        reg_div,
        sym_drift,
        contradiction,
        translation_score,
    )

    notes = build_notes(
        identity_overlap,
        coherence_overlap,
        bridge,
        reg_div,
        sym_drift,
        contradiction,
        verdict,
    )

    return CompareResult(
        title_a=a.title,
        title_b=b.title,
        identity_overlap=identity_overlap,
        coherence_overlap=coherence_overlap,
        register_divergence=reg_div,
        symbol_drift=sym_drift,
        contradiction_pressure=contradiction,
        bridge_score=bridge,
        translation_score=translation_score,
        verdict=verdict,
        notes=notes,
    )


def decide_verdict(
    identity_overlap: float,
    coherence_overlap: float,
    bridge: float,
    register_divergence: float,
    symbol_drift_value: float,
    contradiction: float,
    score: float,
) -> CompareVerdict:
    if contradiction >= 0.70:
        return CompareVerdict.REJECT_TRANSLATION

    if identity_overlap >= 0.75 and coherence_overlap >= 0.70 and score >= 0.70:
        return CompareVerdict.SAME_STRUCTURE

    if (
        identity_overlap >= 0.50
        and coherence_overlap >= 0.40
        and bridge >= 0.40
        and score >= 0.50
    ):
        return CompareVerdict.LAWFUL_TRANSLATION

    if score >= 0.35 and contradiction < 0.50:
        return CompareVerdict.PARTIAL_CONTINUITY

    return CompareVerdict.CONTRADICTION_RISK


def build_notes(
    identity_overlap: float,
    coherence_overlap: float,
    bridge: float,
    register_divergence: float,
    symbol_drift_value: float,
    contradiction: float,
    verdict: CompareVerdict,
) -> List[str]:
    notes = []

    if identity_overlap < 0.45:
        notes.append("Identity continuity is weak. Add explicit invariant bridge.")
    else:
        notes.append("Identity continuity holds across registers.")

    if coherence_overlap < 0.40:
        notes.append("Coherence continuity is weak. Clarify shared governing law.")
    else:
        notes.append("Coherence continuity is structurally present.")

    if bridge < 0.40:
        notes.append("Translation bridge is weak. Map old-register terms to Rank-0 terms.")
    else:
        notes.append("Translation bridge detected between symbolic and Rank-0 language.")

    if register_divergence >= 0.60:
        notes.append("Register divergence is high. Translation requires a bridge paragraph.")

    if symbol_drift_value >= 0.60:
        notes.append("Symbol drift is high. Explain changed symbolic language.")
    elif symbol_drift_value >= 0.35:
        notes.append("Symbol drift is moderate. Symbols changed, but bridge may hold.")

    if contradiction >= 0.30:
        notes.append("Contradiction pressure detected. Check for state rewriting identity.")
    else:
        notes.append("No direct contradiction pressure detected.")

    if verdict == CompareVerdict.LAWFUL_TRANSLATION:
        notes.append("Verdict: lawful translation. Same invariant expressed through different registers.")

    if verdict == CompareVerdict.SAME_STRUCTURE:
        notes.append("Verdict: same structure. Identity and coherence remain strongly aligned.")

    if verdict == CompareVerdict.PARTIAL_CONTINUITY:
        notes.append("Verdict: partial continuity. Add bridge language before canonical use.")

    if verdict == CompareVerdict.CONTRADICTION_RISK:
        notes.append("Verdict: contradiction risk. The bridge is insufficient for lawful translation.")

    return notes


def print_compare(result: CompareResult) -> None:
    print("\n=== 243 THESIS COMPARE ===")
    print("A                  :", result.title_a)
    print("B                  :", result.title_b)
    print("identity overlap   :", result.identity_overlap)
    print("coherence overlap  :", result.coherence_overlap)
    print("register divergence:", result.register_divergence)
    print("symbol drift       :", result.symbol_drift)
    print("contradiction      :", result.contradiction_pressure)
    print("bridge score       :", result.bridge_score)
    print("translation score  :", result.translation_score)
    print("verdict            :", result.verdict.value)

    print("\n--- NOTES ---")
    for note in result.notes:
        print("-", note)


def test_compare() -> None:
    old_essay = ThesisProfile(
        title="2025 — The I Am",
        register="spiritual",
        symbols=["eye", "light", "flame", "ring"],
        text="""
        The I Am is the source of identity and creation.
        Duality is not separation from the source but a reflection of creative contrast.
        Alignment within reflects alignment without.
        Rhythm moves through biological cycles of renewal.
        Faith transforms duality into unity.
        Manifestation is the I Am expressing itself in form.
        The Objective Moral Law of Life grounds this process in truth.
        A becomes A, because A knows it is A.
        """,
    )

    new_essay = ThesisProfile(
        title="2026 — Lawful Motion Under Invariant Identity",
        register="identity",
        symbols=["center", "ring", "gate", "lock"],
        text="""
        Identity is the invariant coordinate I*.
        State does not redefine identity.
        Coherence is lawful motion within the admissible basin.
        Alignment becomes phase-lock under the identity coordinate.
        Manifestation becomes execution within lawful projection.
        Duality is translated as state drift under load.
        The system remains oriented to the coordinate under load.
        A becomes A, because A knows it is A.
        """,
    )

    result = compare_theses(old_essay, new_essay)
    print_compare(result)


if __name__ == "__main__":
    test_compare()
