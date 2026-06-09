import numpy as np  
  
# ============================================================  
# M016 — THE OXYGEN PROBLEM: OXYGEN FLOW SIMULATOR v6  
# v5 Base + Narrow Neighbor-Confirmation Lane for Slow Lateral  
# Lawful Flow > Abundance • Advisory Lattice Only  
# ============================================================  
  
N = 243  
T = 700  
FEATURES = 6  
rng = np.random.default_rng(777)  
  
WINDOW = 20  
RECOVERY_WINDOW = 30  
  
# v6 Parameters  
LOCAL_WARN = 5.0  
SLOPE_LIMIT = 0.030  
PERSIST_LIMIT = 10  
LOW_PRESSURE_LIMIT = 0.75  
SPIKE_LIMIT = 8.5  
SPIKE_Z_LIMIT = 6.5  
ADVISORY_HIGH = 6.0  
ADVISORY_BOOST = 0.35  
ORIENTATION_THRESHOLD = 0.82  
CONFIRMATION_WINDOWS = 2  
NEIGHBOR_CONFIRM_THRESHOLD = 3   # Minimum coherent neighbors for lateral lane  
  
# ------------------------------------------------------------  
# Lattice  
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
    if len(values) < WINDOW: return 0.0  
    y = np.array(values[-WINDOW:])  
    x = np.arange(WINDOW)  
    return np.polyfit(x, y, 1)[0]  
  
def recovery(values):  
    if len(values) < RECOVERY_WINDOW: return 0.0  
    old = np.mean(values[-RECOVERY_WINDOW:-WINDOW])  
    recent = np.mean(values[-WINDOW:])  
    return recent - old  
  
# Baselines  
baseline_mean = np.zeros((N, FEATURES))  
baseline_std = np.zeros((N, FEATURES))  
energy_baseline = np.ones(N) * 0.62  
  
for i in range(N):  
    baseline_mean[i] = [rng.normal(100,12), rng.normal(80,10), rng.normal(20,4),  
                        rng.normal(2,0.7), rng.normal(0.2,0.1), rng.normal(4,0.8)]  
    baseline_std[i] = [20, 16, 6, 2, 0.4, 1.2]  
  
def generate_clean():  
    X = np.zeros((T, N, FEATURES))  
    energy = np.zeros((T, N))  
    for t in range(T):  
        wave = 1 + 0.10 * np.sin(2 * np.pi * t / 144)  
        X[t] = baseline_mean * wave + rng.normal(0, baseline_std, size=(N, FEATURES))  
        energy[t] = energy_baseline + rng.normal(0, 0.006, N)  
    return X, energy  
  
def inject_event(X, energy, case):  
    truth = []  
    onset = 300  
    if case == "exfiltration":  
        truth = [40]; X[onset:,40,0] += 350; X[onset:,40,5] += 6  
    elif case == "bruteforce":  
        truth = [40]; X[onset:,40,3] += 18  
    elif case == "privilege":  
        truth = [120]; X[onset:,120,4] += 5  
    elif case == "hard_spike":  
        truth = [40]; X[220:231,40,0] += 450; X[220:231,40,5] += 7  
    elif case == "recovering_spike":  
        truth = []; X[220:231,40,0] += 120; X[220:231,40,5] += 2  
    elif case == "slow_lateral":  
        root = 80; nbrs = np.where(A[root] > 0)[0]  
        truth = [root] + nbrs[:8].tolist()  
        for k, node in enumerate(truth):  
            start = onset + k*12  
            if start < T:  
                ramp = np.linspace(0, 8, T-start)  
                X[start:,node,2] += ramp  
                X[start:,node,0] += ramp*8  
                X[start:,node,5] += ramp*0.8  
    elif case == "cluster_compromise":  
        root = 100; nbrs = np.where(A[root] > 0)[0]  
        truth = [root] + nbrs[:10].tolist()  
        for k, node in enumerate(truth):  
            start = onset + k*5  
            if start < T:  
                X[start:,node,0] += 180 + k*8  
                X[start:,node,3] += 5  
                X[start:,node,4] += 1.8  
                X[start:,node,5] += 3  
    elif case == "energy_drift":  
        truth = [40]; energy[onset:,40] += np.linspace(0, 0.12, T-onset)  
    elif case == "flow_block":  
        truth = [120]; energy[onset:,120] *= 0.4  
    return X, energy, truth  
  
def compute_orientation(i, score_hist, advisory):  
    if len(score_hist) < WINDOW: return 1.0  
    stability = 1.0 - np.std(score_hist[-WINDOW:]) / (np.mean(score_hist[-WINDOW:]) + 1e-6)  
    coherence = 1.0 if advisory[i] < ADVISORY_HIGH else 0.65  
    return max(0.0, min(1.0, (stability + coherence)/2))  
  
# ------------------------------------------------------------  
# Main Detector v6 - v5 Base + Narrow Lateral Lane  
# ------------------------------------------------------------  
def run_case(case):  
    X, energy = generate_clean()  
    if case not in ["clean", "noise"]:  
        X, energy, truth = inject_event(X, energy, case)  
    else:  
        truth = []  
  
    if case == "noise":  
        X += rng.normal(0, baseline_std * 1.7, size=X.shape)  
  
    score_hist = [[] for _ in range(N)]  
    persist = np.zeros(N, dtype=int)  
    latch = np.zeros(N, dtype=bool)  
    confirmation = np.zeros(N, dtype=int)  
    energy_degraded = np.zeros(N, dtype=bool)  
    lateral_degraded = np.zeros(N, dtype=bool)   # New: Narrow slow lateral lane  
    state = np.array(["NORMAL"] * N, dtype=object)  
    first_event = np.full(N, np.inf)  
    flow_score = np.zeros(N)  
  
    for t in range(T):  
        z = (X[t] - baseline_mean) / (baseline_std + 1e-6)  
        local_score = np.max(np.abs(z), axis=1)  
        energy_dev = np.abs(energy[t] - energy_baseline)  
  
        med = np.median(local_score)  
        mad = np.median(np.abs(local_score - med)) + 1e-6  
        score_z = (local_score - med) / (1.4826 * mad)  
  
        advisory = np.zeros(N)  
        for i in range(N):  
            nbrs = np.where(A[i] > 0)[0]  
            nbr_score = local_score[nbrs]  
            nbr_med = np.median(nbr_score)  
            nbr_mad = np.median(np.abs(nbr_score - nbr_med)) + 1e-6  
            advisory[i] = (local_score[i] - nbr_med) / (1.4826 * nbr_mad)  
  
        for i in range(N):  
            score_hist[i].append(local_score[i])  
            s = slope(score_hist[i])  
            rec = recovery(score_hist[i])  
            orientation = compute_orientation(i, score_hist[i], advisory)  
  
            deviation_score = max(0.0, local_score[i] - LOCAL_WARN)  
            drift_score = max(0.0, s - SLOPE_LIMIT) * 3.0  
            integration_penalty = max(0.0, energy_dev[i] - 0.08) * 2.0  
            noise_tolerance = 1.5 if score_z[i] < 4.5 else 0.0  
  
            phi = deviation_score + drift_score + integration_penalty - noise_tolerance  
            if advisory[i] > ADVISORY_HIGH:  
                phi += ADVISORY_BOOST  
  
            fast_event = (local_score[i] > SPIKE_LIMIT and score_z[i] > SPIKE_Z_LIMIT)  
            recovering_now = rec < -0.05  
            k_auto = recovering_now and phi < LOW_PRESSURE_LIMIT and orientation > ORIENTATION_THRESHOLD  
  
            if fast_event and not recovering_now:  
                latch[i] = True  
                state[i] = "SOVEREIGNTY_LATCH"  
                persist[i] = PERSIST_LIMIT + 2  
                confirmation[i] = CONFIRMATION_WINDOWS  
            elif phi <= 0 and orientation > ORIENTATION_THRESHOLD:  
                state[i] = "NORMAL"  
                persist[i] = 0  
                confirmation[i] = 0  
            else:  
                persist[i] += 1  
                if k_auto:  
                    state[i] = "RECOVERING"  
                    confirmation[i] = 0  
                elif persist[i] < PERSIST_LIMIT:  
                    state[i] = "MONITOR"  
                elif s > SLOPE_LIMIT or energy_dev[i] > 0.1 or orientation < ORIENTATION_THRESHOLD * 0.9:  
                    state[i] = "FLOW_FAULT"  
                    confirmation[i] += 1  
                else:  
                    state[i] = "WARNING"  
                    confirmation[i] = 0  
  
            # Targeted Energy Lane  
            if confirmation[i] >= CONFIRMATION_WINDOWS and energy_dev[i] > 0.10:  
                energy_degraded[i] = True  
  
            # Narrow Lateral Neighbor-Confirmation Lane (slow spread only)  
            if confirmation[i] >= CONFIRMATION_WINDOWS and s > SLOPE_LIMIT * 0.6:  
                nbrs = np.where(A[i] > 0)[0]  
                nbr_slope_count = sum(1 for n in nbrs if slope(score_hist[n]) > SLOPE_LIMIT * 0.5)  
                if nbr_slope_count >= NEIGHBOR_CONFIRM_THRESHOLD:  
                    lateral_degraded[i] = True  
  
            if (state[i] in ["FLOW_FAULT", "SOVEREIGNTY_LATCH"] or latch[i]) and first_event[i] == np.inf:  
                first_event[i] = t  
  
            flow_score[i] = orientation * (1.0 - min(1.0, phi / 10.0))  
  
    # v6 Detection: v5 lanes + narrow lateral lane  
    detected = [  
        i for i in range(N)  
        if latch[i] or   
           (state[i] == "FLOW_FAULT" and confirmation[i] >= CONFIRMATION_WINDOWS) or   
           energy_degraded[i] or   
           lateral_degraded[i]  
    ]  
  
    truth_set = set(truth)  
    detected_set = set(detected)  
    tp = len(truth_set & detected_set)  
    fp = len(detected_set - truth_set)  
    fn = len(truth_set - detected_set)  
    tn = N - tp - fp - fn  
  
    avg_flow = np.mean(flow_score)  
  
    return {  
        "case": case, "truth": truth, "detected": detected,  
        "tp": tp, "fn": fn, "fp": fp, "tn": tn,  
        "first_event": first_event, "latch": latch,  
        "avg_lawful_flow": avg_flow  
    }  
  
# ================================================================  
cases = ["clean", "noise", "exfiltration", "bruteforce", "privilege",  
         "hard_spike", "recovering_spike", "slow_lateral", "cluster_compromise",  
         "energy_drift", "flow_block"]  
  
print("=" * 88)  
print("M016 — THE OXYGEN PROBLEM: OXYGEN FLOW SIMULATOR v6")  
print("v5 Base + Narrow Neighbor-Confirmation for Slow Lateral")  
print("=" * 88)  
  
all_passed = True  
for case in cases:  
    r = run_case(case)  
    print("\n" + "-" * 88)  
    print(f"CASE: {case.upper()}")  
    print("-" * 88)  
    print("Truth nodes:    ", r["truth"])  
    print("Detected nodes: ", r["detected"][:20], "..." if len(r["detected"]) > 20 else "")  
    print("TP:", r["tp"], "FN:", r["fn"], "FP:", r["fp"], "TN:", r["tn"])  
    det_rate = r["tp"] / max(len(r["truth"]), 1) if r["truth"] else 0.0  
    fpr = r["fp"] / max(N - len(r["truth"]), 1)  
    print(f"Detection rate:      {det_rate:.2%}")  
    print(f"False positive rate: {fpr:.2%}")  
    print(f"Avg Lawful Flow:     {r['avg_lawful_flow']:.3f}")  
  
    for node in r["truth"][:8]:  
        print(f"First event node {node}: {r['first_event'][node]}")  
  
    if case in ["hard_spike", "recovering_spike"]:  
        print(f"Sovereignty Latch @ node 40: {r['latch'][40]}")  
  
    # Validation  
    if case in ["clean", "noise", "recovering_spike"]:  
        if r["fp"] != 0 or len(r["detected"]) != 0:  
            all_passed = False  
    if case == "hard_spike":  
        if 40 not in r["detected"] or not r["latch"][40]:  
            all_passed = False  
    if case in ["exfiltration", "bruteforce", "privilege", "slow_lateral",  
                "cluster_compromise", "energy_drift", "flow_block"]:  
        if r["fn"] != 0 or r["fp"] != 0:  
            all_passed = False  
  
print("\n" + "=" * 88)  
print("FINAL VERDICT:", "ALL TEST CASES PASSED" if all_passed else "READY FOR FINAL TUNING")  
print("M016 Principle: Hard + Energy + Confirmed Lateral Coherence")  
print("=" * 88)
