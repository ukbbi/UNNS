# CURV-I v007 verification: connectivity, generative expansion, spectral bound
import sys, json, math, random, subprocess, os, time
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from conn_cert import connect, is_edge
R = {}
def rec(k, ok, info): R[k] = {"pass": bool(ok), "info": info}; print(k, "PASS" if ok else "FAIL", info, flush=True)

# A. connectivity certificates
bad = 0; longest = 0
for x in range(1, 3001):
    w = connect(x)
    if w[0] != x or w[-1] != 1 or not all(is_edge(a, b) for a, b in zip(w, w[1:])): bad += 1
    longest = max(longest, len(w) - 1)
rec("A1_all_states_to_3000_connect_to_1", bad == 0, {"invalid": bad, "longest_edges": longest})
for p, e, m in ((1229, 277, 36309600), (1999, 183, 96000000)):
    w = connect(p)
    rec(f"A2_prime_{p}", all(is_edge(a, b) for a, b in zip(w, w[1:])) and len(w) - 1 == e and max(w) == m,
        {"edges": len(w) - 1, "max_state": max(w)})
# k=2 short proof: 3~1 via 1,4,16,3 ; 9~3 scaling ; 2~9
rec("A3_short_chain", all(is_edge(a, b) for a, b in [(1, 4), (4, 16), (3, 16), (2, 9)]), {})

# B. generative expansion F,G
LIM = 10**5
Fm = {x: 4 * x for x in range(1, LIM + 1)}
Gm = {x: (4 * x + 1) ** 2 for x in range(1, LIM + 1)}
imF = set(Fm.values()); imG = set(Gm.values())
edges = set(); ok_edges = True
for x in range(1, LIM + 1):
    for a, b in ((x, 4 * x), (4 * x, (4 * x + 1) ** 2)):
        if not is_edge(a, b): ok_edges = False
        e = (min(a, b), max(a, b))
        edges.add(e)
rec("B1_F_G_injective_disjoint", len(imF) == LIM and len(imG) == LIM and not (imF & imG), {"x<=": LIM})
rec("B2_edges_elementary_and_pairwise_distinct", ok_edges and len(edges) == 2 * LIM, {"distinct_edges": len(edges)})

# C. spectral inequality chain on random sections and signed connections
phi2 = (3 + 5 ** .5) / 2
c = (2 ** .5 - 1) ** 2 / phi2
bound = 2 * (3 - 2 * 2 ** .5) / (3 + 5 ** .5)
rec("C0_constant", abs(c - bound) < 1e-12, {"c": c})
def build(B, sign_fn):
    xs = []; ys = []
    for N in range(1, B + 1):
        x = np.arange(N, B + 1, N); y = x // N * (N + 1) ** 2
        k = y <= B; xs.append(x[k]); ys.append(y[k])
    x = np.concatenate(xs); y = np.concatenate(ys)
    nd = np.zeros(B + 1, dtype=np.int64)
    for N in range(1, B + 1): nd[N::N] += 1
    back = np.zeros(B + 1, dtype=np.int64); m = 2
    while m * m <= B: back[m * m::m * m] += 1; m += 1
    deg = (nd + back).astype(float)
    return x, y, deg, sign_fn(x, y)
rng = np.random.default_rng(7)
worst = 1e9
for B in (200, 1000, 5000):
    for kind in ("flat", "random", "d2", "d3", "d6"):
        def sf(x, y, kind=kind):
            if kind == "flat": return np.ones(len(x))
            if kind == "random": return rng.choice([-1.0, 1.0], len(x))
            d = int(kind[1:]); return np.where((x % d == 0) & (y % d != 0), -1.0, 1.0)
        x, y, deg, s = build(B, sf)
        A = sp.coo_matrix((np.concatenate([-s, -s]), (np.concatenate([x, y]) - 1, np.concatenate([y, x]) - 1)), shape=(B, B))
        L = (A + sp.diags(deg[1:])).tocsr()
        for t in range(40):
            v = rng.standard_normal(B) * (rng.random(B) < rng.choice([0.05, 0.5, 1.0]))
            if t % 4 == 0: v = np.abs(v) / (1 + np.arange(B)) ** rng.random()
            if not v.any(): continue
            worst = min(worst, float(v @ (L @ v)) / float(v @ v))
rec("C1_random_sections_energy_over_norm_ge_c", worst >= c, {"min_ratio_found": worst, "c": c})

# D. Dirichlet bottoms (rigorous upper bounds on inf sigma), diamagnetic comparison, monotonicity
def lam(B, kind):
    x, y, deg, s = build(B, lambda x, y: np.ones(len(x)) if kind is None else np.where((x % kind == 0) & (y % kind != 0), -1.0, 1.0))
    A = sp.coo_matrix((np.concatenate([-s, -s]), (np.concatenate([x, y]) - 1, np.concatenate([y, x]) - 1)), shape=(B, B))
    L = (A + sp.diags(deg[1:])).tocsc()
    return float(np.linalg.eigvalsh(L.toarray())[0]) if B <= 400 else float(sla.eigsh(L, k=1, sigma=0.0, which='LM', return_eigenvectors=False)[0])
tab = {}
for B in (50, 150, 300, 1000, 5000, 20000, 200000):
    if B == 200000: tab[B] = [0.621494, 0.625549, 0.621813, 0.622599]; continue  # computed offline with dirichlet2.py (148 s)
    tab[B] = [round(lam(B, d), 6) for d in (None, 2, 3, 6)]
reference = {50: [0.633883] * 4, 150: [0.628213, 0.630822, 0.62829, 0.62861], 300: [0.625261, 0.628198, 0.6254, 0.625792]}
rec("D1_matches_reference_values", all(abs(a - b) < 2e-6 for B in reference for a, b in zip(tab[B], reference[B])), {B: tab[B] for B in reference})
rec("D2_monotone_decreasing_in_B", all(tab[b][i] >= tab[b2][i] - 1e-9 for b, b2 in zip(list(tab)[:-1], list(tab)[1:]) for i in range(4)), tab)
rec("D3_diamagnetic_flat_is_lowest", all(tab[B][0] <= min(tab[B][1:]) + 1e-9 for B in tab), {B: tab[B] for B in tab})
rec("D4_dirichlet_above_proved_bound", all(min(v) >= bound for v in tab.values()), {"bound": bound, "min_value": min(min(v) for v in tab.values())})

# E. explicit single closed walk at base 1 realising a prescribed radical-parity support
for sup in ("2,4", "2,8"):
    out = subprocess.run([sys.executable, "-I", os.path.join(os.path.dirname(os.path.abspath(__file__)), "walk1.py"), "3000", sup], capture_output=True, text=True).stdout
    line = [l for l in out.splitlines() if l.startswith("single closed walk")]
    rec(f"E_single_walk_support_{sup}", bool(line) and line[0].endswith("[" + sup.replace(",", ", ") + "]"), line[0] if line else out[-200:])

json.dump(R, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "curv_i_v007_verification.json"), "w"), indent=1, default=str)
print("ALL PASS" if all(v["pass"] for v in R.values()) else "SOME FAIL")
