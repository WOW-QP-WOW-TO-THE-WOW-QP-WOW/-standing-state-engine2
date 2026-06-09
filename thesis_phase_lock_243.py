# thesis_phase_lock_243.py
# Standing State 243 — Thesis Phase Lock V5
#
# Upgrade:
# Memory phase lock
# + Five-Gate geometry lock
# + confidence-weighted provenance
# + authority drift penalty
#
# Rule:
# Memory supports.
# Geometry reveals.
# Provenance witnesses lawful emergence.
# Confidence governs authority.
# Authority may weaken when recurrence stops preserving arrival.
# I* remains the only identity coordinate.

import json
import re
from pathlib import Path


PROVENANCE_FILE = Path("sbp_provenance") / "synthesis_provenance.jsonl"
DRIFT_FILE = Path("sbp_drift") / "authority_drift_report.jsonl"


CORPUS_MEMORY = [
    "A becomes A, because A knows it is A.",
    "I* remains invariant. State does not redefine identity.",
    "Oracle Codex and Jurisdictional Closure precede execution.",
    "Same invariant. Different jurisdictions.",
    "Memory remembers, identity remains, present coherence decides.",
    "Scar memory may warn, but it cannot rule.",
    "K_auto prevents both unconscious repetition and autoimmune over-defense.",
    "The marketplace may test memory. The marketplace may not author memory.",
    "Lawful motion preserves identity under changing conditions.",
    "Coherence is admissible when identity remains closed.",
    "Execution follows admissibility; admissibility follows invariant identity.",
]


LOCK_TERMS = [
    "identity", "invariant", "coherence", "standing state", "i*",
    "a becomes a", "a = a", "a ≡ a", "jurisdiction", "closure",
    "admissibility", "memory", "k_auto", "restore", "marketplace",
    "reentry", "re-entry", "lawful", "no sacrifice", "non-sacrificial",
    "boundary", "coordinate", "integrity", "convergence",
]


DRIFT_TERMS = [
    "identity is created by",
    "identity is produced by",
    "marketplace defines identity",
    "external validation defines",
    "sacrifice is required",
    "must abandon identity",
    "state redefines identity",
    "memory defines identity",
    "scar rules identity",
    "outcome determines identity",
]


STATUS_WEIGHTS = {
    "OBSERVED": 0.20,
    "RESTORE": 0.40,
    "ADMISSIBLE": 0.70,
    "PHASE_LOCKED": 1.00,
    "CANONICAL_CANDIDATE": 1.15,
    "SEALED": 1.35,
}


DRIFT_PENALTIES = {
    "NONE": 0.00,
    "AUTHORITY_STABLE": 0.00,
    "LAWFUL_DETOUR": 0.00,
    "WATCH": 0.05,
    "RESTORE": 0.12,
    "AUTHORITY_DRIFT": 0.25,
    "HALT": 0.40,
}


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
    "feelings": ["feedback", "instrumentation", "orientation signal"],
    "marketplace": ["external field", "testing environment", "non-authoring pressure"],
}


def normalize(text):
    text = text.lower()
    text = text.replace("’", "'")
    text = text.replace("“", '"').replace("”", '"')
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def token_set(text):
    text = normalize(text)
    return set(re.findall(r"[a-zA-Z0-9_*≡=]+", text))


def overlap_score(a, b):
    ta = token_set(a)
    tb = token_set(b)

    if not ta or not tb:
        return 0.0

    return len(ta & tb) / max(1, min(len(ta), len(tb)))


def read_jsonl(path):
    if not path.exists():
        return []

    records = []

    with path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()

            if not line:
                continue

            try:
                records.append(json.loads(line))
            except json.JSONDecodeError:
                continue

    return records


def latest_authority_drift():
    records = read_jsonl(DRIFT_FILE)

    if not records:
        return {
            "drift_class": "NONE",
            "penalty": 0.0,
            "authority_delta": 0.0,
            "current_authority": 0.0,
            "prior_authority": 0.0,
            "action": "NO_DRIFT_RECORD",
            "admitted": True,
            "reason": "no authority drift record found",
        }

    latest = records[-1]
    drift_class = latest.get("drift_class", "WATCH")
    penalty = DRIFT_PENALTIES.get(drift_class, 0.05)

    return {
        "drift_class": drift_class,
        "penalty": penalty,
        "authority_delta": latest.get("authority_delta", 0.0),
        "current_authority": latest.get("current_authority", 0.0),
        "prior_authority": latest.get("prior_authority", 0.0),
        "action": latest.get("action", "UNKNOWN"),
        "admitted": latest.get("admitted", False),
        "reason": latest.get("reason", ""),
    }


def lock_signal(text):
    t = normalize(text)
    hits = []

    for term in LOCK_TERMS:
        if term in t:
            hits.append(term)

    strength = min(1.0, len(hits) / 8.0)
    return round(strength, 4), hits


def drift_signal(text):
    t = normalize(text)
    hits = []

    for term in DRIFT_TERMS:
        if term in t:
            hits.append(term)

    strength = min(1.0, len(hits) / 3.0)
    return round(strength, 4), hits


def corpus_phase_lock(text):
    scores = []

    for memory in CORPUS_MEMORY:
        scores.append(overlap_score(text, memory))

    if not scores:
        return 0.0, 0

    locked = sum(1 for s in scores if s >= 0.08)
    corpus_score = sum(scores) / len(scores)
    corpus_score = min(1.0, corpus_score * 3.0)

    return round(corpus_score, 4), locked


def count_term_hits(text, terms):
    hits = []

    for term in terms:
        if term.lower() in text:
            hits.append(term)

    return hits


def score_gate(text, gate):
    hits = count_term_hits(text, gate["terms"])
    score = min(1.0, len(hits) / 6.0)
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


def provenance_corpus(record):
    return " ".join([
        record.get("subsystem", ""),
        record.get("jurisdiction", ""),
        record.get("trigger", ""),
        record.get("purpose", ""),
        record.get("invariant", ""),
        record.get("evidence", ""),
        record.get("risks", ""),
        " ".join(record.get("dependencies", [])),
    ])


def dependency_cluster_bonus(hits):
    names = {
        hit["subsystem"]
        for hit in hits
        if hit.get("subsystem")
    }

    bonus = 0.0

    if "Five-Gate Convergence Interpreter" in names and "Master Auditor" in names:
        bonus += 0.10

    if "Master Auditor" in names and "Weekend Synthesis Artifact — Geometry of Home" in names:
        bonus += 0.10

    if "Memory Governance" in names and "Master Auditor" in names:
        bonus += 0.05

    if "Medium Read-Only Integration" in names and "Weekend Synthesis Artifact — Geometry of Home" in names:
        bonus += 0.03

    return round(min(0.25, bonus), 4)


def weighted_provenance_score(text, limit=5):
    records = read_jsonl(PROVENANCE_FILE)
    hits = []

    for record in records:
        overlap = overlap_score(text, provenance_corpus(record))

        if overlap <= 0:
            continue

        status = record.get("status", "OBSERVED")
        weight = STATUS_WEIGHTS.get(status, 0.20)
        score = round(min(1.0, overlap * weight), 4)

        hits.append({
            "subsystem": record.get("subsystem", "Untitled"),
            "status": status,
            "jurisdiction": record.get("jurisdiction", "unknown"),
            "purpose": record.get("purpose", ""),
            "invariant": record.get("invariant", ""),
            "dependencies": record.get("dependencies", []),
            "overlap": round(overlap, 4),
            "weight": weight,
            "score": score,
        })

    hits.sort(key=lambda item: item["score"], reverse=True)
    top_hits = hits[:limit]

    raw_strength = sum(hit["score"] for hit in top_hits)
    cluster_bonus = dependency_cluster_bonus(top_hits)
    provenance_strength = round(min(1.0, raw_strength + cluster_bonus), 4)

    return provenance_strength, cluster_bonus, top_hits


def degrade_status_for_authority_drift(status, authority_drift):
    drift_class = authority_drift.get("drift_class", "NONE")

    if drift_class not in {"AUTHORITY_DRIFT", "HALT"}:
        return status

    if status == "PHASE_LOCKED":
        return "ADMISSIBLE"

    if status == "ADMISSIBLE":
        return "RESTORE"

    if status == "RESTORE":
        return "HALT"

    return status


def classify_phase_lock(
    corpus_score,
    locked_count,
    memory_lock_strength,
    drift_strength,
    gate_report,
    provenance_strength,
    authority_drift,
):
    topology_strength = gate_report["topology_strength"]
    topology_class = gate_report["topology_class"]
    drift_penalty = authority_drift.get("penalty", 0.0)

    raw_strength = round(
        0.38 * corpus_score
        + 0.20 * memory_lock_strength
        + 0.27 * topology_strength
        + 0.15 * provenance_strength,
        4,
    )

    final_strength = round(max(0.0, raw_strength - drift_penalty), 4)

    if drift_strength >= 0.67:
        status = "DRIFT"
        recommendation = "Thesis trajectory conflicts with invariant identity memory."
        return status, raw_strength, final_strength, recommendation

    if (
        corpus_score >= 0.80
        and locked_count >= 8
        and topology_class == "GATE_LOCKED"
        and provenance_strength >= 0.20
        and drift_strength == 0.0
    ):
        status = "PHASE_LOCKED"
        recommendation = "Memory, gate geometry, weighted provenance, and drift check support this thesis trajectory."

    elif (
        corpus_score >= 0.70
        and locked_count >= 6
        and topology_strength >= 0.40
        and drift_strength == 0.0
    ):
        status = "ADMISSIBLE"
        recommendation = "Thesis is structurally admissible through lawful gate geometry."

    elif (
        corpus_score >= 0.55
        or memory_lock_strength >= 0.30
        or topology_strength >= 0.30
        or provenance_strength >= 0.20
    ):
        status = "RESTORE"
        recommendation = "Thesis has partial support but needs stronger anchors, clearer geometry, or stronger lineage."

    else:
        status = "UNLOCKED"
        recommendation = "Thesis does not yet phase-lock with memory, geometry, or provenance."

    degraded_status = degrade_status_for_authority_drift(status, authority_drift)

    if degraded_status != status:
        recommendation = (
            recommendation
            + " Authority drift detected; execution status downgraded until direction reorients to lawful arrival."
        )

    return degraded_status, raw_strength, final_strength, recommendation


def read_multiline(prompt):
    print(prompt)
    print("Type END on a new line when finished.")

    lines = []

    while True:
        try:
            line = input()
        except EOFError:
            break

        if line.strip() == "END":
            break

        lines.append(line)

    return "\n".join(lines).strip()


def main():
    print("\n=== 243 THESIS PHASE LOCK V5 ===")
    print("mode: memory + geometry + weighted provenance + authority drift")

    query_title = input("Thesis title / ID: ").strip()
    thesis_text = read_multiline("\nPaste thesis text or thesis summary.")

    if not thesis_text:
        thesis_text = query_title

    combined = f"{query_title}\n{thesis_text}"

    corpus_score, locked_count = corpus_phase_lock(combined)
    memory_lock_strength, lock_hits = lock_signal(combined)
    drift_strength, drift_hits = drift_signal(combined)
    gate_report = interpret_five_gates(combined)
    provenance_strength, cluster_bonus, provenance_hits = weighted_provenance_score(combined)
    authority_drift = latest_authority_drift()

    status, raw_strength, final_strength, recommendation = classify_phase_lock(
        corpus_score,
        locked_count,
        memory_lock_strength,
        drift_strength,
        gate_report,
        provenance_strength,
        authority_drift,
    )

    print("\n=== 243 THESIS PHASE LOCK V5 ===")
    print("query title          :", query_title)
    print("corpus score         :", corpus_score)
    print("memory count         :", len(CORPUS_MEMORY))
    print("locked count         :", locked_count)
    print("memory lock hits     :", len(lock_hits))
    print("memory lock terms    :", ", ".join(lock_hits) or "none")
    print("memory strength      :", memory_lock_strength)
    print("drift strength       :", drift_strength)
    print("provenance strength  :", provenance_strength)
    print("cluster bonus        :", cluster_bonus)
    print("raw strength         :", raw_strength)
    print("drift penalty        :", authority_drift.get("penalty", 0.0))
    print("final strength       :", final_strength)

    print("\n--- FIVE-GATE GEOMETRY ---")
    print("primary gate         :", gate_report["primary_gate"]["gate"])
    print("primary score        :", gate_report["primary_gate"]["score"])
    print("secondary gate       :", gate_report["secondary_gate"]["gate"])
    print("secondary score      :", gate_report["secondary_gate"]["score"])
    print("gate strength        :", gate_report["topology_strength"])
    print("gate class           :", gate_report["topology_class"])

    print("\n--- STRUCTURAL EQUIVALENCE ---")
    if gate_report["equivalence"]:
        for source, equivalents in gate_report["equivalence"].items():
            print(source, "=>", ", ".join(equivalents))
    else:
        print("none detected")

    print("\n--- WEIGHTED PROVENANCE RECALL ---")
    if provenance_hits:
        for hit in provenance_hits:
            print("subsystem:", hit["subsystem"])
            print("status:", hit["status"])
            print("jurisdiction:", hit["jurisdiction"])
            print("score:", hit["score"])
            print("overlap:", hit["overlap"])
            print("weight:", hit["weight"])
            print("purpose:", hit["purpose"][:180])
            print("invariant:", hit["invariant"][:180])
            print("dependencies:", ", ".join(hit["dependencies"]) or "none")
            print("---")
    else:
        print("none detected")

    print("\n--- AUTHORITY DRIFT CHECK ---")
    print("drift class          :", authority_drift.get("drift_class", "NONE"))
    print("penalty              :", authority_drift.get("penalty", 0.0))
    print("prior authority      :", authority_drift.get("prior_authority", 0.0))
    print("current authority    :", authority_drift.get("current_authority", 0.0))
    print("authority delta      :", authority_drift.get("authority_delta", 0.0))
    print("action               :", authority_drift.get("action", "UNKNOWN"))
    print("admitted             :", authority_drift.get("admitted", False))
    print("reason               :", authority_drift.get("reason", ""))

    if drift_hits:
        print("\n--- DRIFT HITS ---")
        for hit in drift_hits:
            print("-", hit)

    print("\nstatus               :", status)
    print("recommendation       :", recommendation)

    print("\n--- PHASE LOCK LAW ---")
    print("I* remains invariant.")
    print("Memory may support the thesis, but memory does not redefine identity.")
    print("Gate geometry may reveal lawful jurisdiction.")
    print("Provenance records becoming without replacing identity.")
    print("Confidence governs authority.")
    print("Authority weakens when recurrence stops preserving arrival.")
    print("Same invariant. Different jurisdictions.")


if __name__ == "__main__":
    main()
