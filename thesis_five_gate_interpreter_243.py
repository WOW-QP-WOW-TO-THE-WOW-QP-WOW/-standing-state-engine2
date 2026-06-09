# thesis_five_gate_interpreter_243.py
# Standing State 243 — Five-Gate Convergence Interpreter
#
# Purpose:
# Detect which convergence gate geometry a thesis is using.
#
# Rule:
# Different language. Same structure.
# A thesis may phase-lock through desire, orientation, admissibility,
# execution, or resolution without using identical vocabulary.
#
# Gates:
# I   Desire
# II  Orientation
# III Admissibility
# IV  Execution
# V   Resolution

import re


GATES = {
    "I_DESIRE": {
        "name": "Gate I — Desire",
        "principle": "longing creates the vector",
        "terms": [
            "desire", "longing", "hunger", "thirst", "want", "aspiration",
            "calling", "seeking", "need", "drawn", "attraction", "motivation",
            "yearning", "pull", "direction begins",
        ],
    },
    "II_ORIENTATION": {
        "name": "Gate II — Orientation",
        "principle": "awareness creates direction",
        "terms": [
            "orientation", "position", "relative", "reference", "coordinate",
            "alignment", "misalignment", "where am i", "awareness",
            "truth reference", "comparison", "displacement", "map",
            "direction", "feedback", "relationship to truth",
        ],
    },
    "III_ADMISSIBILITY": {
        "name": "Gate III — Admissibility",
        "principle": "law and boundary determine traversal",
        "terms": [
            "admissibility", "admissible", "boundary", "constraint", "permission",
            "lawful", "integrity", "contamination", "compromise", "standard",
            "sacred standard", "may enter", "lawful entry", "nourishment",
            "what enters", "body", "temple", "sanctity", "erosion",
            "violation", "refusal", "void", "gate", "phi", "φ",
        ],
    },
    "IV_EXECUTION": {
        "name": "Gate IV — Execution",
        "principle": "coherent action propagates convergence",
        "terms": [
            "execution", "action", "practice", "embodiment", "habit",
            "discipline", "walking", "movement", "propagation", "repeat",
            "repetition", "conduct", "operate", "implementation",
            "motion", "trajectory", "sustainable movement",
        ],
    },
    "V_RESOLUTION": {
        "name": "Gate V — Resolution",
        "principle": "alignment creates home",
        "terms": [
            "resolution", "convergence", "return", "home", "wholeness",
            "integration", "restoration", "restore", "reconcile", "union",
            "sabbath", "arrival", "arrive", "complete", "completion",
            "closure", "standing state", "becomes one", "identity resolution",
        ],
    },
}


STRUCTURAL_EQUIVALENCE = {
    "wholeness": ["coherence", "resolution", "home"],
    "integrity": ["admissibility", "lawful boundary", "non-compromise"],
    "compromise": ["drift", "contamination", "boundary violation"],
    "nourishment": ["lawful input", "admissible entry", "body gate"],
    "temple": ["containment", "sanctity", "boundary"],
    "body": ["organism", "container", "biological field"],
    "erosion": ["drift", "loss of coherence", "identity weakening"],
    "sacred standard": ["invariant boundary", "admissibility law"],
    "after its kind": ["source closure", "identity reproduces identity"],
    "home": ["resolved identity", "coordinate alignment", "standing state"],
}


def normalize(text):
    text = text.lower()
    text = text.replace("’", "'")
    text = text.replace("“", '"').replace("”", '"')
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def count_term_hits(text, terms):
    hits = []

    for term in terms:
        if term.lower() in text:
            hits.append(term)

    return hits


def score_gate(text, gate):
    hits = count_term_hits(text, gate["terms"])

    raw = len(hits)
    score = min(1.0, raw / 6.0)

    return round(score, 4), hits


def detect_equivalence(text):
    found = {}

    for source, equivalents in STRUCTURAL_EQUIVALENCE.items():
        if source in text:
            found[source] = equivalents

    return found


def interpret_five_gates(thesis_text):
    text = normalize(thesis_text)

    gate_reports = {}

    for gate_id, gate in GATES.items():
        score, hits = score_gate(text, gate)

        gate_reports[gate_id] = {
            "gate": gate["name"],
            "principle": gate["principle"],
            "score": score,
            "hits": hits,
        }

    equivalence = detect_equivalence(text)

    ranked = sorted(
        gate_reports.items(),
        key=lambda item: item[1]["score"],
        reverse=True,
    )

    primary_gate_id, primary_gate = ranked[0]
    secondary_gate_id, secondary_gate = ranked[1]

    total_gate_score = round(
        sum(report["score"] for report in gate_reports.values()) / len(gate_reports),
        4,
    )

    topology_strength = round(
        min(1.0, primary_gate["score"] * 0.65 + secondary_gate["score"] * 0.35),
        4,
    )

    if topology_strength >= 0.65:
        topology_class = "GATE_LOCKED"
    elif topology_strength >= 0.40:
        topology_class = "GATE_ADMISSIBLE"
    elif topology_strength >= 0.20:
        topology_class = "GATE_RESTORE"
    else:
        topology_class = "GATE_UNCLEAR"

    return {
        "primary_gate_id": primary_gate_id,
        "primary_gate": primary_gate,
        "secondary_gate_id": secondary_gate_id,
        "secondary_gate": secondary_gate,
        "all_gates": gate_reports,
        "equivalence": equivalence,
        "total_gate_score": total_gate_score,
        "topology_strength": topology_strength,
        "topology_class": topology_class,
    }


def read_multiline():
    print("Paste thesis text.")
    print("Type END on a new line when finished.")

    lines = []

    while True:
        line = input()

        if line.strip() == "END":
            break

        lines.append(line)

    return "\n".join(lines)


def print_report(report):
    print("\n=== FIVE-GATE CONVERGENCE INTERPRETER ===")
    print("primary gate:", report["primary_gate"]["gate"])
    print("primary score:", report["primary_gate"]["score"])
    print("primary principle:", report["primary_gate"]["principle"])
    print("primary hits:", ", ".join(report["primary_gate"]["hits"]) or "none")

    print("\nsecondary gate:", report["secondary_gate"]["gate"])
    print("secondary score:", report["secondary_gate"]["score"])
    print("secondary principle:", report["secondary_gate"]["principle"])
    print("secondary hits:", ", ".join(report["secondary_gate"]["hits"]) or "none")

    print("\ntotal gate score:", report["total_gate_score"])
    print("topology strength:", report["topology_strength"])
    print("topology class:", report["topology_class"])

    print("\n--- STRUCTURAL EQUIVALENCE ---")
    if report["equivalence"]:
        for source, equivalents in report["equivalence"].items():
            print(source, "=>", ", ".join(equivalents))
    else:
        print("none detected")

    print("\n--- ALL GATE SCORES ---")
    for gate_id, gate_report in report["all_gates"].items():
        print(gate_report["gate"], ":", gate_report["score"])

    print("\nCURRENT VERDICT:")
    if report["topology_class"] == "GATE_LOCKED":
        print("Thesis has clear convergence geometry.")
    elif report["topology_class"] == "GATE_ADMISSIBLE":
        print("Thesis has admissible gate geometry.")
    elif report["topology_class"] == "GATE_RESTORE":
        print("Thesis has partial gate geometry and needs clearer anchors.")
    else:
        print("Gate geometry unclear; thesis needs stronger structure.")


def main():
    text = read_multiline()
    report = interpret_five_gates(text)
    print_report(report)


if __name__ == "__main__":
    main()
