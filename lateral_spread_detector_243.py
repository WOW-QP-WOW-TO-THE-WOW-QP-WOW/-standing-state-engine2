import numpy as np

# ============================================================
# LATERAL SPREAD DETECTOR 243
# Dedicated Module for Slow Neighbor Propagation
# M016 Architecture Complement: Spread Geometry Only
# ============================================================

N = 243
T = 700
rng = np.random.default_rng(777)

WINDOW = 20
CONFIRMATION_WINDOWS = 3
SLOPE_THRESHOLD = 0.018
NEIGHBOR_CONFIRM_THRESHOLD = 3   # Coherent neighbors required

# ------------------------------------------------------------
# 243-node advisory lattice
# ------------------------------------------------------------
def build_lattice(power=5):
    C3 = np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]], dtype=float)
    A = C3.copy()
    for _ in range(power - 1):
        n = A.shape[0]
        A = np.kron(A, np.eye(3)) + np.kron(np.eye(n), C3)
    return A

A = build_lattice(5)

def slope(values):
    if len(values) < WINDOW:
        return 0.0
    y = np.array(values[-WINDOW:])
    x = np.arange(WINDOW)
    return np.polyfit(x, y, 1)[0]

def run_lateral_case(case):
    score_hist = [[] for _ in range(N)]
    confirmation = np.zeros(N, dtype=int)
    lateral_detected = np.zeros(N, dtype=bool)
    first_event = np.full(N, np.inf)
    truth = []

    # Generate baseline + inject slow lateral if requested
    if case == "slow_lateral":
        root = 80
        nbrs = np.where(A[root] > 0)[0]
        truth = [root] + nbrs[:8].tolist()

    for t in range(T):
        # Simulate telemetry score (local anomaly level)
        local_score = rng.normal(0.8, 0.3, N)

        if case == "slow_lateral" and t > 280:
            for k, node in enumerate(truth):
                start = 300 + k * 12
                if t >= start:
                    local_score[node] += 0.8 + k * 0.12

        for i in range(N):
            score_hist[i].append(local_score[i])
            s = slope(score_hist[i])

            # Persistent slope pressure
            if s > SLOPE_THRESHOLD:
                confirmation[i] += 1
            else:
                confirmation[i] = max(0, confirmation[i] - 1)

            # Neighbor coherence check
            if confirmation[i] >= CONFIRMATION_WINDOWS:
                nbrs = np.where(A[i] > 0)[0]
                nbr_active = sum(1 for n in nbrs if slope(score_hist[n]) > SLOPE_THRESHOLD * 0.7)
                if nbr_active >= NEIGHBOR_CONFIRM_THRESHOLD:
                    lateral_detected[i] = True
                    if first_event[i] == np.inf:
                        first_event[i] = t

    detected = [i for i in range(N) if lateral_detected[i]]

    truth_set = set(truth)
    detected_set = set(detected)
    tp = len(truth_set & detected_set)
    fp = len(detected_set - truth_set)
    fn = len(truth_set - detected_set)

    return {
        "case": case,
        "truth": truth,
        "detected": detected,
        "tp": tp, "fn": fn, "fp": fp,
        "first_event": first_event
    }

# ================================================================
cases = ["clean", "slow_lateral"]

print("=" * 80)
print("LATERAL SPREAD DETECTOR 243")
print("Dedicated Slow Propagation Module • M016 Complement")
print("=" * 80)

for case in cases:
    r = run_lateral_case(case)
    print("\n" + "-" * 80)
    print(f"CASE: {case.upper()}")
    print("-" * 80)
    print("Truth nodes:    ", r["truth"])
    print("Detected nodes: ", r["detected"][:20], "..." if len(r["detected"]) > 20 else "")
    print("TP:", r["tp"], "FN:", r["fn"], "FP:", r["fp"])
    det_rate = r["tp"] / max(len(r["truth"]), 1) if r["truth"] else 0.0
    fpr = r["fp"] / max(N - len(r["truth"]), 1)
    print(f"Detection rate:      {det_rate:.2%}")
    print(f"False positive rate: {fpr:.2%}")

    for node in r["truth"][:8]:
        print(f"First detection node {node}: {r['first_event'][node]}")

print("\n" + "=" * 80)
print("LATERAL SPREAD MODULE COMPLETE")
print("Use alongside M016 Oxygen Flow Simulator v5")
print("=" * 80)
