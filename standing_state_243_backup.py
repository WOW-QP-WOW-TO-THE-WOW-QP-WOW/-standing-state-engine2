import os
import json
import time
import math
import hashlib

ROOT = "/storage/emulated/0/standing_memory"
SESSIONS = os.path.join(ROOT, "sessions")
os.makedirs(SESSIONS, exist_ok=True)

GRID_SIZE = 243

IDENTITY = {
    "I_star": "A becomes A, because A knows it is A.",
    "dI_dt": 0,
    "standing_state": True
}

DOMAINS = ["identity", "coherence", "interpretation", "governance", "execution", "memory"]

RINGS = {
    0: {"name": "CENTER", "weight": 1.00, "meaning": "Invariant coordinate"},
    1: {"name": "INNER", "weight": 0.85, "meaning": "Identity and coherence"},
    2: {"name": "MIDDLE", "weight": 0.65, "meaning": "Interpretation and governance"},
    3: {"name": "OUTER", "weight": 0.45, "meaning": "Execution and memory"}
}

FIELD = []
for i in range(GRID_SIZE):
    if i == 0:
        ring = 0
    elif i < 27:
        ring = 1
    elif i < 108:
        ring = 2
    else:
        ring = 3
    FIELD.append({"node": i, "ring": ring, "domain": DOMAINS[i % len(DOMAINS)], "coherence": 1.0, "hits": 0})

STRUCTURAL_TERMS = [
    "identity", "coherence", "invariant", "admissibility", "governance",
    "standing", "recursive", "topology", "convergence", "stability",
    "alignment", "witness", "geometry", "coordinate", "execution",
    "closure", "memory", "continuity", "orientation", "sabbath",
    "rest", "home", "field", "signal", "repair", "return"
]

DOMAIN_KEYWORDS = {
    "identity": ["identity", "i*", "axiom", "self", "coordinate", "a becomes a"],
    "coherence": ["coherence", "alignment", "stability", "standing", "closure"],
    "interpretation": ["interpretation", "meaning", "symbol", "language", "perception"],
    "governance": ["governance", "admissibility", "gate", "authority", "constraint"],
    "execution": ["execution", "action", "propagation", "output", "trajectory"],
    "memory": ["memory", "continuity", "recall", "recursive", "session"]
}

def clean_text(text):
    banned = ["--- RECALL ---", "--- RESULT ---", "NODE", "COHERENCE", "AVG FIELD", "ACTIVE"]
    out = text
    for b in banned:
        out = out.replace(b, "")
    return out.strip()

def coherence_metric(text):
    if not text.strip():
        return 0.0
    text_lower = text.lower()
    words = text_lower.split()
    unique_words = len(set(words)) + 1
    matches = sum(1 for term in STRUCTURAL_TERMS if term in text_lower)
    score = (matches + 1) / math.log(unique_words + 2)
    return round(score, 4)

def detect_domain(text):
    text_lower = text.lower()
    scores = {}
    for domain, keys in DOMAIN_KEYWORDS.items():
        scores[domain] = sum(1 for k in keys if k in text_lower)
    best = max(scores, key=scores.get)
    if scores[best] == 0:
        return "memory"
    return best

def radial_ring(text, coherence):
    text_lower = text.lower()
    if "identity" in text_lower or "i*" in text_lower or "a becomes a" in text_lower:
        return 1
    if "admissibility" in text_lower or "governance" in text_lower or "gate" in text_lower:
        return 2
    if "execution" in text_lower or "output" in text_lower or "action" in text_lower:
        return 3
    if coherence >= 1.8:
        return 1
    if coherence >= 1.0:
        return 2
    return 3

def ring_nodes(ring):
    return [n for n in FIELD if n["ring"] == ring]

def route(text):
    coherence = coherence_metric(text)
    domain = detect_domain(text)
    ring = radial_ring(text, coherence)
    candidates = [n for n in FIELD if n["ring"] == ring and n["domain"] == domain]
    if not candidates:
        candidates = ring_nodes(ring)
    h = hashlib.sha256(text.encode()).hexdigest()
    idx = int(h, 16) % len(candidates)
    selected = candidates[idx]
    node_id = selected["node"]
    weighted = coherence * RINGS[ring]["weight"]
    FIELD[node_id]["coherence"] = round(weighted, 4)
    FIELD[node_id]["hits"] += 1
    return {
        "node": node_id,
        "ring": ring,
        "ring_name": RINGS[ring]["name"],
        "domain": domain,
        "coherence": round(coherence, 4),
        "weighted": round(weighted, 4)
    }

def save_session(text, result):
    stamp = int(time.time())
    path = os.path.join(SESSIONS, f"session_{stamp}.json")
    payload = {
        "timestamp": stamp,
        "input": clean_text(text),
        "node": result["node"],
        "ring": result["ring"],
        "ring_name": result["ring_name"],
        "domain": result["domain"],
        "coherence": result["coherence"],
        "weighted": result["weighted"],
        "identity": IDENTITY
    }
    with open(path, "w") as f:
        json.dump(payload, f, indent=2)
    return path

def recall(text, top_k=3):
    recalls = []
    query_words = set(text.lower().split())
    for sf in os.listdir(SESSIONS):
        if not sf.endswith(".json"):
            continue
        path = os.path.join(SESSIONS, sf)
        try:
            with open(path, "r") as fp:
                old = json.load(fp)
            old_text = clean_text(old.get("input", ""))
            old_words = set(old_text.lower().split())
            overlap = len(query_words & old_words)
            if overlap >= 2:
                candidate = old_text
                if candidate not in [r[1] for r in recalls]:
                    recalls.append((overlap, candidate))
        except Exception:
            pass
    recalls.sort(reverse=True, key=lambda x: x[0])
    return [r[1] for r in recalls[:top_k]]

def field_average():
    values = [n["coherence"] for n in FIELD]
    return round(sum(values) / GRID_SIZE, 4)

def ring_summary():
    summary = {}
    for ring_id in RINGS:
        nodes = ring_nodes(ring_id)
        avg = sum(n["coherence"] for n in nodes) / len(nodes)
        hits = sum(n["hits"] for n in nodes)
        summary[RINGS[ring_id]["name"]] = {"nodes": len(nodes), "avg": round(avg, 4), "hits": hits}
    return summary

def print_ring_summary():
    print("\n--- RADIAL FIELD ---")
    summary = ring_summary()
    for name, data in summary.items():
        print(f"{name:<7} nodes={data['nodes']:<3} avg={data['avg']:<6} hits={data['hits']}")

def interactive():
    print("\n=== Standing State 243-Node Radial Engine ===")
    print("P026 dartboard topology active.")
    print("Type 'exit' to stop.\n")
    while True:
        text = input("INPUT > ").strip()
        if text.lower() == "exit":
            print("\n=== ENGINE CLOSED ===\n")
            break
        if not text:
            continue
        result = route(text)
        saved_path = save_session(text, result)
        recalled = recall(text)
        print("\n--- RESULT ---")
        print("NODE       :", result["node"])
        print("RING       :", result["ring_name"])
        print("DOMAIN     :", result["domain"])
        print("COHERENCE  :", result["coherence"])
        print("WEIGHTED   :", result["weighted"])
        print("SAVED      :", saved_path)
        print("AVG FIELD  :", field_average())
        print("ACTIVE     :", GRID_SIZE)
        print_ring_summary()
        if recalled:
            print("\n--- RECALL ---")
            for r in recalled:
                print("-", r)
        print("------------------\n")

if __name__ == "__main__":
    interactive()
