"""AXA-I v006 generator: axiomatic congruences.   python scripts/run_axa6.py   (about 1-2 minutes)"""
import csv, itertools, json, math, os, random, sys, time
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from axa6_common import *

ROOT = os.path.dirname(HERE)
RES = os.path.join(ROOT, "results")
os.makedirs(RES, exist_ok=True)
S = {"release": "AXA-I v006"}
T0 = time.time()


def write_csv(name, header, rows):
    with open(os.path.join(RES, name), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def fstr(x):
    return str(x)


# ---- 0. the composition law of v005 T36 in the coordinates (K,E) of ANS-T47 (provenance check) ----
rng = random.Random(20261214)
bad = 0
for _ in range(20000):
    k = rng.choice([2, 3, 4, 5])
    u = tuple(rng.randint(1, 40) for _ in range(rng.randint(0, 4)))
    v = tuple(rng.randint(1, 40) for _ in range(rng.randint(0, 4)))
    Ku, Eu = dom(u, k), dom(u, k) * rho(u, k)
    Kv, Ev = dom(v, k), dom(v, k) * rho(v, k)
    d = math.gcd(int(Eu), Kv)
    uv = u + v
    bad += not (dom(uv, k) == Fraction(Ku * Kv, d) and dom(uv, k) * rho(uv, k) == Fraction(int(Eu) * int(Ev), d))
S["ANS_T47_equivalence"] = {"random_word_pairs": 20000, "mismatches": bad}

# ---- 1. certificates at k = 2 (T40) ----
cert = {}
rows = []
for target in (Fraction(288), Fraction(1400, 3), Fraction(225, 2)):
    cs = fibre(target, 2)
    tab = {c: spectrum(c, 2) for c in cs}
    comps = components(tab)
    cert[str(target)] = {"contents": [list(c) for c in cs], "spectra": {str(list(c)): sorted(tab[c]) for c in cs},
                         "classes": len(comps)}
    for c in cs:
        for p in sorted(set(itertools.permutations(c))):
            rows.append((fstr(target), str(c), str(p), dom(p, 2)))
write_csv("certificates_k2_orderings.csv", ["multiplier", "content", "ordering", "D (least admissible source)"], rows)
S["T40_certificates_k2"] = cert

# ---- 2. census of multiplier fibres for k = 2..6 (T39 applied; O28 to O30 data) ----
R = {2: 40000, 3: 40000, 4: 40000, 5: 40000, 6: 40000}
cen_rows, multi_rows, sample = [], [], {}
for k, Rk in R.items():
    groups = census(k, Rk)
    n_cont = sum(len(v) for v in groups.values())
    multi = {r: cs for r, cs in groups.items() if len(cs) > 1}
    sep = []
    maxclass = 1
    for r, cs in multi.items():
        tab = {c: spectrum(c, k) for c in cs}
        comps = components(tab)
        if len(comps) > 1:
            sep.append((r, cs, comps))
            maxclass = max(maxclass, len(comps))
    sep.sort(key=lambda x: x[0])
    ab = 0
    for r, cs, comps in sep:
        # contents with equal prod N and equal prod (N+1) have equal multiplier for every degree
        if len({(math.prod(c), math.prod(n + 1 for n in c)) for c in cs}) == 1:
            ab += 1
    cen_rows.append((k, Rk, n_cont, len(groups), len(multi), len(sep), maxclass, max(len(v) for v in groups.values()), ab))
    sample[k] = [[fstr(r), [list(c) for c in cs], len(comps)] for r, cs, comps in sep[:8]]
    for r, cs, comps in sep:
        multi_rows.append((k, fstr(r), len(cs), len(comps), "; ".join(str(c) for c in cs)))
write_csv("census_fibres.csv", ["k", "multiplier bound R", "contents with multiplier <= R", "distinct multipliers",
                                "multipliers with >=2 contents", "multipliers with >=2 commutative classes",
                                "max classes in one fibre", "max contents in one fibre",
                                "separated fibres whose contents share prod N and prod(N+1)"], cen_rows)
write_csv("separated_fibres.csv", ["k", "multiplier", "contents", "commutative classes", "contents list"], multi_rows)
S["census"] = [dict(zip(["k", "R", "contents", "multipliers", "multi_content", "multi_class", "max_classes", "max_fibre", "share_AB"], r)) for r in cen_rows]
S["census_first_separated"] = sample

# ---- 3. the family (4,14,15) / (5,7,24): equal multiplier for every degree (T43) ----
Af, Bf = (4, 14, 15), (5, 7, 24)
fam_rows = []
ok_formula = True
all_sep = True
for k in range(2, 41):
    assert rho(Af, k) == rho(Bf, k)
    sa, sb = spectrum(Af, k), spectrum(Bf, k)
    d = k - 1
    form_A = {2 ** (3 * d) * 7 ** d, 2 ** (2 * d) * 3 ** d * 7 ** d, 2 ** d * 7 ** d, 3 ** d * 5 ** d * 7 ** d}
    form_B = {5 ** d * 7 ** d, 2 ** (2 * k - 3) * 5 ** d * 7 ** d, 3 ** d * 7 ** d, 2 ** (3 * d) * 3 ** d * 7 ** d}
    ok_formula &= (set(sa) == form_A and set(sb) == form_B)
    disjoint = not (sa & sb)
    all_sep &= disjoint
    if k <= 20:
        cs = fibre(rho(Af, k), k)
        tab = {c: spectrum(c, k) for c in cs}
        ncomp = len(components(tab))
        fam_rows.append((k, fstr(rho(Af, k)), len(cs), ncomp, disjoint))
    else:
        fam_rows.append((k, fstr(rho(Af, k)), "not enumerated", "not enumerated", disjoint))
write_csv("family_4_14_15.csv", ["k", "multiplier", "contents in complete fibre", "commutative classes", "spectra disjoint"], fam_rows)
S["T43_family"] = {"multiplier_equal_k2_40": True, "spectrum_formulas_match_k2_40": ok_formula,
                   "spectra_disjoint_k2_40": all_sep,
                   "complete_fibre_k2_20": [list(r) for r in fam_rows if isinstance(r[2], int)]}

# ---- 4. growth of fibre size with the multiplier (finite-search facts) ----
S["seconds_total"] = round(time.time() - T0)
json.dump(S, open(os.path.join(RES, "summary.json"), "w"), indent=1, default=str)
print(json.dumps({k: S[k] for k in S if k not in ("census_first_separated",)}, indent=1, default=str)[:5000])
