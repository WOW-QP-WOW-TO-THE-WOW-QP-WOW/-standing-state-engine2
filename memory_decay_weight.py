import math
import re
from collections import Counter

WEIGHTS = {
    "alpha": 0.40,
    "beta": 0.30,
    "gamma": 0.20,
    "delta": 0.25,
}

VALID_M_IDS = set(range(1, 56))   # M001-M055
VALID_P_IDS = set(range(1, 27))   # P001-P026

REGISTERS = {
    "formal": ["equation", "proof", "theorem", "sdpi", "lyapunov", "fixed point", "contraction"],
    "structural": ["architecture", "system", "operator", "mapping", "register", "topology"],
    "empirical": ["test", "data", "evidence", "hypothesis", "falsify", "measure"],
    "experiential": ["lived", "feels", "qualia", "recognition", "sabbath", "home"],
    "witness": ["stillness", "witness", "presence", "stationary", "recall-only"],
    "biological": ["stress", "repair", "fasting", "autophagy", "insulin", "cortisol", "boundary"],
    "governance": ["admissibility", "gate", "policy", "execution", "apim", "rbac", "bypass"],
    "identity": ["identity", "coherence", "return", "invariant", "standing state"],
    "interpretation": ["meaning", "religion", "science", "ontology", "symbolic", "translation"],
    "memory": ["recall", "session", "chat", "claude", "standing by", "previous", "m051", "p045"],
}

CONTAMINATION_TERMS = [
    "claude",
    "standing by",
    "next turn",
    "same kind of pause",
    "medium url surfaced",
    "p045",
    "m051",
    "chat",
    "conversation",
    "v3 zip",
    "uploaded zip",
    "this turn",
]

def normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text.lower()).strip()

def tokenize(text: str):
    return re.findall(r"[a-zA-Z0-9_*]+", normalize(text))

def cosine_similarity(a: str, b: str) -> float:
    ta = Counter(tokenize(a))
    tb = Counter(tokenize(b))
    if not ta or not tb:
        return 0.0
    common = set(ta) & set(tb)
    dot = sum(ta[x] * tb[x] for x in common)
    norm_a = math.sqrt(sum(v * v for v in ta.values()))
    norm_b = math.sqrt(sum(v * v for v in tb.values()))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot / (norm_a * norm_b)

def semantic_similarity(query: str, memory_text: str) -> float:
    return cosine_similarity(query, memory_text)

def coherence_match(memory_text: str) -> float:
    text = normalize(memory_text)
    coherence_terms = [
        "identity",
        "coherence",
        "invariant",
        "standing state",
        "a becomes a",
        "fixed point",
        "return",
        "admissible",
        "phase-lock",
        "home",
        "sabbath",
    ]
    hits = sum(1 for term in coherence_terms if term in text)
    return min(hits / 5.0, 1.0)

def detect_register(text: str) -> str:
    t = normalize(text)
    scores = {}
    for register, terms in REGISTERS.items():
        scores[register] = sum(1 for term in terms if term in t)
    best = max(scores, key=scores.get)
    if scores[best] == 0:
        return "unknown"
    return best

def register_alignment(query: str, memory_text: str) -> float:
    q_reg = detect_register(query)
    m_reg = detect_register(memory_text)
    if q_reg == "unknown" or m_reg == "unknown":
        return 0.25
    if q_reg == m_reg:
        return 1.0
    related = {
        ("identity", "structural"),
        ("identity", "interpretation"),
        ("structural", "formal"),
        ("biological", "structural"),
        ("governance", "structural"),
        ("experiential", "witness"),
        ("spiritual", "experiential"),
        ("interpretation", "structural"),
    }
    if (q_reg, m_reg) in related or (m_reg, q_reg) in related:
        return 0.60
    return 0.15

def temporal_contamination(memory_text: str) -> float:
    text = normalize(memory_text)
    hits = sum(1 for term in CONTAMINATION_TERMS if term in text)
    if hits == 0:
        return 0.0
    return min(hits / 4.0, 1.0)

def registry_contamination(memory_text: str) -> float:
    text = normalize(memory_text).upper()
    refs = re.findall(r"\b([MP])0*([0-9]{1,3})\b", text)
    penalty = 0.0

    for kind, num in refs:
        n = int(num)
        if kind == "M" and n not in VALID_M_IDS:
            penalty = max(penalty, 1.0)
        if kind == "P" and n not in VALID_P_IDS:
            penalty = max(penalty, 1.0)

    return penalty

def memory_decay_weight(query: str, memory_text: str, weights=None) -> dict:
    if weights is None:
        weights = WEIGHTS

    S = semantic_similarity(query, memory_text)
    C = coherence_match(memory_text)
    R = register_alignment(query, memory_text)
    T = max(
        temporal_contamination(memory_text),
        registry_contamination(memory_text)
    )

    w = (
        weights["alpha"] * S
        + weights["beta"] * C
        + weights["gamma"] * R
        - weights["delta"] * T
    )

    w = max(0.0, min(1.0, w))

    status = "ADMISSIBLE"

    if T >= 0.75 and w < 0.55:
        status = "DRIFT"

    if registry_contamination(memory_text) >= 1.0:
        status = "HALT"

    if w < 0.30:
        status = "HALT"

    return {
        "score": round(w, 4),
        "S_semantic": round(S, 4),
        "C_coherence": round(C, 4),
        "R_register": round(R, 4),
        "T_contamination": round(T, 4),
        "query_register": detect_register(query),
        "memory_register": detect_register(memory_text),
        "status": status,
    }

if __name__ == "__main__":
    query = "audit and placement standingstate.com identity coherence"
    memory = "standing by m051 p045 next turn medium url surfaced"
    result = memory_decay_weight(query, memory)

    print("--- MEMORY DECAY RESULT ---")
    for k, v in result.items():
        print(f"{k}: {v}")
