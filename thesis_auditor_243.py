from dataclasses import dataclass
from enum import Enum
import re


class ThesisStatus(Enum):
    ADMISSIBLE = "ADMISSIBLE"
    RESTORE = "RESTORE"
    HALT = "HALT"


@dataclass
class ThesisInput:
    title: str
    register: str
    symbols: list
    geometry_tags: list
    text: str


@dataclass
class ThesisAudit:
    title: str
    semantic: float
    coherence: float
    register_alignment: float
    identity_alignment: float
    symbolic_consistency: float
    geometry_consistency: float
    contamination: float
    thesis_score: float
    phi: float
    status: ThesisStatus
    recalls: list
    repair_notes: list


CANONICAL_TERMS = [
    "identity", "coherence", "admissibility", "bounded", "boundary",
    "standing state", "invariant", "jurisdiction", "lawful", "integrity",
    "restoration", "phase-lock", "rank-0", "coordinate", "constraint",
]

DYNAMICAL_GEOMETRY_TERMS = [
    "basin", "basin theorem", "manifold", "nullcline", "phase portrait",
    "bounded", "boundedness", "trajectory", "dynamical", "nonlinear",
    "singularity", "finite-time", "recursive", "coupled", "containment",
    "stability", "divergence", "blow-up", "threshold", "catch-up race",
    "expansion", "constraint depth", "governance speed", "admissible basin",
]

SYMBOLIC_PATTERNS = [
    r"\\dot", r"\bd/dt\b", r"R_0", r"M\(", r"W\s*=",
    r"alpha|beta|gamma|delta",
    r"α|β|γ|δ",
    r"Phi|Φ", r"Sigma|Σ", r"K_auto", r"I\*",
    r">=|<=|≤|≥|>|<",
    r"\\frac", r"\^2", r"_\{.*?\}", r"dot R|dot D",
]

CONTAMINATION_TERMS = [
    "identity is rewritten",
    "state defines identity",
    "execution rewrites identity",
    "authority replaces identity",
    "diagonal authority",
]


def clamp(x: float) -> float:
    return max(0.0, min(1.0, x))


def count_hits(text: str, terms: list) -> int:
    t = text.lower()
    return sum(1 for term in terms if term.lower() in t)


def count_patterns(text: str, patterns: list) -> int:
    hits = 0
    for pattern in patterns:
        if re.search(pattern, text, flags=re.IGNORECASE):
            hits += 1
    return hits


def audit_thesis(thesis: ThesisInput) -> ThesisAudit:
    text = thesis.text
    lower = text.lower()

    canonical_hits = count_hits(text, CANONICAL_TERMS)
    geometry_hits = count_hits(text, DYNAMICAL_GEOMETRY_TERMS)
    symbolic_hits = count_patterns(text, SYMBOLIC_PATTERNS)

    user_symbol_hits = sum(
        1 for s in thesis.symbols
        if s and s.lower() in lower
    )

    user_geometry_hits = sum(
        1 for g in thesis.geometry_tags
        if g and g.lower() in lower
    )

    contamination_hits = count_hits(text, CONTAMINATION_TERMS)

    semantic = clamp(0.55 + canonical_hits * 0.07)
    coherence = clamp(0.55 + count_hits(text, ["therefore", "thus", "because", "if", "then", "condition", "theorem"]) * 0.06)

    register_alignment = 0.75
    if thesis.register.lower() in ["struct", "structural", "academic", "mixed"]:
        register_alignment = 0.90

    identity_alignment = clamp(0.60 + count_hits(text, ["identity", "invariant", "coordinate", "standing state", "rank-0"]) * 0.08)

    symbolic_consistency = clamp(
        0.25
        + symbolic_hits * 0.08
        + user_symbol_hits * 0.05
    )

    geometry_consistency = clamp(
        0.25
        + geometry_hits * 0.06
        + user_geometry_hits * 0.05
    )

    contamination = clamp(contamination_hits * 0.25)

    thesis_score = round(
        (
            semantic * 0.18
            + coherence * 0.18
            + register_alignment * 0.10
            + identity_alignment * 0.18
            + symbolic_consistency * 0.16
            + geometry_consistency * 0.16
            + (1.0 - contamination) * 0.04
        ),
        4,
    )

    phi = round(thesis_score - 1.04 - contamination, 4)

    if contamination >= 0.50:
        status = ThesisStatus.HALT
    elif thesis_score >= 0.72 and phi <= 0:
        status = ThesisStatus.ADMISSIBLE
    else:
        status = ThesisStatus.RESTORE

    recalls = []
    if "rank-0" in lower or "identity" in lower:
        recalls.append("Plate XI — Rank-0 Architecture")
    if "admiss" in lower or "bounded" in lower:
        recalls.append("Plate X — Admissibility & Execution")
    if "coherence" in lower:
        recalls.append("Plate XIII — Coherence Function")
    if "basin" in lower or "nonlinear" in lower or "governance" in lower:
        recalls.append("Jurisdictional Geometry — Basin Governance")
    if "standing state" in lower:
        recalls.append("Standing State — Lawful Motion Under Identity")

    repair_notes = []
    if status == ThesisStatus.ADMISSIBLE:
        repair_notes.append("No major repair required. Thesis remains structurally admissible.")
    if symbolic_consistency < 0.65:
        repair_notes.append("Symbolic layer may need stronger explicit notation or repeated formal anchors.")
    if geometry_consistency < 0.65:
        repair_notes.append("Geometry layer may need clearer basin, boundary, manifold, or trajectory language.")
    if contamination > 0:
        repair_notes.append("Contamination detected. Verify that state, pressure, or execution does not redefine identity.")

    return ThesisAudit(
        title=thesis.title,
        semantic=round(semantic, 4),
        coherence=round(coherence, 4),
        register_alignment=round(register_alignment, 4),
        identity_alignment=round(identity_alignment, 4),
        symbolic_consistency=round(symbolic_consistency, 4),
        geometry_consistency=round(geometry_consistency, 4),
        contamination=round(contamination, 4),
        thesis_score=thesis_score,
        phi=phi,
        status=status,
        recalls=recalls,
        repair_notes=repair_notes,
    )


def print_audit(audit: ThesisAudit) -> None:
    print("\n=== 243 THESIS AUDIT ===")
    print("title                :", audit.title)
    print("semantic             :", audit.semantic)
    print("coherence            :", audit.coherence)
    print("register alignment   :", audit.register_alignment)
    print("identity alignment   :", audit.identity_alignment)
    print("symbolic consistency :", audit.symbolic_consistency)
    print("geometry consistency :", audit.geometry_consistency)
    print("contamination        :", audit.contamination)
    print("A_thesis             :", audit.thesis_score)
    print("PHI                  :", audit.phi)
    print("status               :", audit.status.value)

    print("\n--- RECALL LINKS ---")
    for r in audit.recalls:
        print("-", r)

    print("\n--- REPAIR NOTES ---")
    for n in audit.repair_notes:
        print("-", n)


def run_live_thesis_auditor() -> None:
    print("\n=== LIVE THESIS AUDITOR 243 ===")

    title = input("Essay title: ")
    register = input("Register (mixed/struct/academic/etc): ")

    symbols_raw = input("Symbols (comma separated): ")
    geometry_raw = input("Geometry tags (comma separated): ")

    print("\nPaste essay text.")
    print("Type END on a new line when finished.\n")

    lines = []
    while True:
        line = input()
        if line.strip() == "END":
            break
        lines.append(line)

    essay_text = "\n".join(lines)

    thesis = ThesisInput(
        title=title,
        register=register,
        symbols=[s.strip() for s in symbols_raw.split(",") if s.strip()],
        geometry_tags=[g.strip() for g in geometry_raw.split(",") if g.strip()],
        text=essay_text,
    )

    audit = audit_thesis(thesis)
    print_audit(audit)


if __name__ == "__main__":
    run_live_thesis_auditor()
