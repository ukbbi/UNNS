"""BIA-I v010 independent verification (standard library).  Run from the release root:
    python scripts/verify_bia10.py
Writes results/verification.json; exit code 0 iff no check fails."""
import csv
import json
import math
import os
import random
import sys
from collections import Counter
from decimal import Decimal
from fractions import Fraction

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from bia10_common import (ROOT, V8, ctx, ln2, log2_dec, down, up, delta, v_p, sat_count, all_histories,  # noqa
                          apply_labels, load_layers, GAMMA, KAPPA, KAPPA5, COEF_SPEC, COEF_PRESS, BETA,
                          RHO_STAR, rho_tilde, multiplicities, U_count, G_rate, xi_opt, M_alpha, W3_upper,
                          count_five, spec_upper3, split_label, transduce, reachable_residuals, label_from_pair, steps)

RES = os.path.join(ROOT, "results")
checks = {}


def ok(name, cond, detail):
    checks[name] = {"status": "PASS" if cond else "FAIL", "detail": detail}
    print(f"{checks[name]['status']} {name}: {detail}", flush=True)


def rows(name):
    return list(csv.DictReader(open(os.path.join(RES, name))))


A = load_layers()
S = json.load(open(os.path.join(RES, "summary.json")))
F = Fraction

# V1 constants and exact identities -------------------------------------------------------------------
ctx(60)
g, k5, kap = GAMMA(), KAPPA5(), KAPPA()
TOL = Decimal("1e-40")
l23 = (-Decimal(2) / 3 * ln2()).exp()
min_ok = abs(g ** 3 - (Decimal(5) / 3 * ln2()).exp()) < TOL
f_sum = abs(g ** -2 + l23 * g - k5) < TOL
# gamma minimises f(c) = c^-2 + 2^(-2/3) c over c > 0: f'(gamma) = 0 and f'' > 0
fp = abs(-2 * g ** -3 + l23) < TOL
cs = abs(k5 / 2 * (12 / kap) ** (Decimal(8) / 3) - 96) < TOL
cp = abs(COEF_PRESS() - 3 / ((Decimal(19) / 9 * ln2()).exp() * ln2())) < TOL
ok("V1_constants", min_ok and f_sum and fp and cs and cp and abs(COEF_SPEC() - 96 / ln2()) < TOL,
   f"gamma^3 = 2^(5/3) minimises c^-2 + 2^(-2/3)c, value kappa5 = 3*2^(-10/9) = {k5:.12f}; "
   f"(kappa5/2)(12/kappa)^(8/3) = 96 to 40 digits; 96/ln2 = {COEF_SPEC():.10f}; "
   f"3/(2^(19/9) ln2) = {COEF_PRESS():.12f}")

# V2 five-label resource conservation (BIA-73) --------------------------------------------------------------
lab_ok = {2: (-2, 0, 0), 3: (1, -2, 0), 4: (-4, 1, 0), 5: (2, 0, -2), 6: (-2, -2, 1)}
tab = all((v_p(d - 1, 2) - 2 * v_p(d, 2), delta(d, 3), delta(d, 5)) == lab_ok[d] for d in lab_ok)
ident = True
for k in range(1, 400, 7):
    for l in range(0, k // 2 + 1):
        r = k - 2 * l
        for b in range(0, r // 4 + 1):
            n = multiplicities(k, l, b)
            if min(n) < 0:
                continue
            ident &= sum(n) == l
            ident &= sum(nd * lab_ok[d][1] for nd, d in zip(n, (2, 3, 4, 5, 6))) == 0
            ident &= sum(nd * lab_ok[d][2] for nd, d in zip(n, (2, 3, 4, 5, 6))) == 0
            ident &= sum(nd * lab_ok[d][0] for nd, d in zip(n, (2, 3, 4, 5, 6))) == -k
nh = bad = 0
seen = Counter()
for k in range(1, 25):
    for h in all_histories(k, 1):
        if set(h) <= {2, 3, 4, 5, 6} and apply_labels(k, 1, h) == (0, 1):
            nh += 1
            c = Counter(h)
            b = c[5]
            if tuple(c[d] for d in (2, 3, 4, 5, 6)) != multiplicities(k, len(h), b):
                bad += 1
            seen[(k, len(h), b)] += 1


def smooth5(n):
    for p in (2, 3, 5):
        while n % p == 0:
            n //= p
    return n == 1


lab5 = [d for d in range(2, 2 * 10 ** 6) if smooth5(d) and smooth5(d - 1)]
ok("V2_conservation", tab and ident and bad == 0 and nh > 100 and lab5 == [2, 3, 4, 5, 6, 9, 10, 16, 25, 81],
   f"label table of (Delta2, Delta3, Delta5) exact; identities for every (k, l, b) with k < 400 (step 7); "
   f"all {nh} five-label histories of 2^k to 1 with k <= 24 have multiplicities (l-3r+5b, r-4b, 2r-4b, b, 2b); "
   f"labels d < 2*10^6 with d and d-1 both 5-smooth: {lab5}")

# V3 exact counts: DP against brute force, against the unrestricted count, against S_r ------------------------
bad3 = 0
n3 = 0
for k in range(2, 25):
    for l in range(1, k // 2 + 1):
        dp = count_five(k, l)
        for b, c in dp.items():
            n3 += 1
            bad3 += (seen[(k, l, b)] != c) or (c > U_count(k, l, b))
        for (kk, ll, b), c in seen.items():
            if kk == k and ll == l and dp.get(b, 0) != c:
                bad3 += 1
sat = all(count_five(k, l).get(0, 0) == sat_count(k - 2 * l, l) for k, l in ((60, 27), (80, 36), (100, 46), (120, 55), (90, 40)))
cf = rows("five_label_counts.csv")
rc = all(sum(count_five(int(r["k"]), int(r["l"])).values()) == int(r["N5 (all five-label histories to 1)"])
         for r in cf[::5])
ok("V3_exact_counts", bad3 == 0 and sat and rc and n3 > 20,
   f"DP = brute force on {n3} (k, l, b) cells with k <= 24, each <= the multinomial U; b = 0 part equals "
   f"the saturated count S_r on 5 cases; {len(cf)} ray rows, 4 recomputed")

# V4 buffer construction (BIA-74) -------------------------------------------------------------------------------
blk = True
for B in range(1, 11):
    word = [4] * (6 * B) + [6] * (2 * B) + [5] * B + [3] * B + [2] * (10 * B)
    x = 1 << (45 * B)
    for d in word:
        if x % (d * d):
            blk = False
            break
        x = x * (d - 1) // (d * d)
    blk &= x == 1
    st = [45 * B, 0, 0]
    for d in [4] * (6 * B) + [6] * (2 * B):
        for i, dd in enumerate(lab_ok[d]):
            st[i] += dd
    blk &= st == [17 * B, 2 * B, 2 * B]


def simulate(k, n, B, trials, seed):
    """Fraction of uniform arrangements of the middle multiset that are admissible, with reserved
    blocks 4^(6B) 6^(2B) in front and 5^B 3^B 2^(10B) behind (B = 0: no reserve)."""
    rnd = random.Random(seed)
    n2, n3, n4, n5, n6 = n
    mid = [2] * (n2 - 10 * B) + [3] * (n3 - B) + [4] * (n4 - 6 * B) + [5] * (n5 - B) + [6] * (n6 - 2 * B)
    first = [4] * (6 * B) + [6] * (2 * B)
    last = [5] * B + [3] * B + [2] * (10 * B)
    good = 0
    for _ in range(trials):
        rnd.shuffle(mid)
        v2, v3, v5 = k, 0, 0
        fine = True
        for d in first + mid + last:
            if d == 2:
                fine = v2 >= 2
            elif d == 3:
                fine = v3 >= 2
            elif d == 4:
                fine = v2 >= 4
            elif d == 5:
                fine = v5 >= 2
            else:
                fine = v2 >= 2 and v3 >= 2
            if not fine:
                break
            a, b, c = lab_ok[d]
            v2, v3, v5 = v2 + a, v3 + b, v5 + c
        good += fine and (v2, v3, v5) == (0, 0, 0)
    return good / trials


nn = (1200, 360, 960, 60, 120)          # k = 6000: alpha = 0.45, xi = 0.01
l_sim = sum(nn)
r_sim = nn[1] + 4 * nn[3]                # n3 = r - 4b
k_sim = 2 * l_sim + r_sim
mult_ok = multiplicities(k_sim, l_sim, nn[3]) == nn
p_res = simulate(k_sim, nn, 30, 400, 1)
p_none = simulate(k_sim, nn, 0, 400, 1)
ok("V4_buffer_construction", blk and mult_ok and p_res >= 0.9 and p_none <= 0.1,
   f"blocks 4^(6B)6^(2B) | 5^B3^B2^(10B) are admissible, reach (17B, 2B, 2B) and end at 1 for B = 1..10 on "
   f"integers; k = {k_sim}, l = {l_sim}, multiplicities {nn}: 400 random middles give admissible fraction "
   f"{p_res:.3f} with B = 30 reserves against {p_none:.3f} with none")

# V5 weighted bound on the frozen table; the 5/6 terms of W (BIA-77) ------------------------------------------------
viol = 0
npairs = 0
for u in (3, 4, 6, 12):
    W = W3_upper(Decimal(u))
    ctx()
    lw = log2_dec(1 + W)
    for k in range(65):
        for l, a in enumerate(A[k]):
            if a:
                npairs += 1
                viol += u * (k - 2 * l) + l * lw < log2_dec(a)
ratios = []
for u in (40, 80, 120):
    ctx(60)
    uu = Decimal(u)
    x = ((-uu / 3) * ln2()).exp()
    y = ((-8 * uu / 9) * ln2()).exp()
    W = W3_upper(uu)
    ratios.append((W - kap * x) / (k5 * y))
ok("V5_weighted_bound", viol == 0 and all(Decimal(1) <= r < Decimal("1.5") for r in ratios) and ratios[0] > ratios[1] > ratios[2] > 1,
   f"A_(k,l) <= 2^(ur)(1 + W3(u))^l on {npairs} (entry, u) pairs; (W3 - kappa 2^(-u/3))/(kappa5 2^(-8u/9)) = "
   f"{float(ratios[0]):.4f}, {float(ratios[1]):.4f}, {float(ratios[2]):.4f} at u = 40, 80, 120 (-> 1 from above)")

# V6 optimal density and entropy gain (BIA-76, BIA-77) -------------------------------------------------------------
od = rows("optimal_density.csv")
res_ok = True
for j in (4, 7, 12, 20):
    a = F(1, 2) - F(1, 2 ** j)
    x = xi_opt(a)
    ctx(80)
    eta = Decimal(1) / Decimal(2 ** j)
    ad = Decimal(a.numerator) / Decimal(a.denominator)
    m2, m3, m4 = ad - 6 * eta + 5 * x, 2 * eta - 4 * x, 4 * eta - 4 * x
    res_ok &= abs(x ** 3 - m3 ** 4 * m4 ** 4 / (4 * m2 ** 5)) < Decimal("1e-60") * x ** 3
    # concavity: G at xi* beats G at perturbed densities
    res_ok &= G_rate(a, x) > G_rate(a, x * Decimal("1.01")) and G_rate(a, x) > G_rate(a, x * Decimal("0.99"))
ratio_ok = all(abs(Decimal(r["xi*/(32 eta^(8/3))"]) - Decimal(r["1 + 70 eta/3"])) < 200 * (Decimal(1) / 2 ** int(r["eta"].split("^-")[1])) ** (Decimal(5) / 3)
               for r in od if int(r["eta"].split("^-")[1]) >= 12)
gap = [Decimal(r["(G(xi*) - M)/eta^(8/3)"]) for r in od]
dec = all(gap[i] > gap[i + 1] for i in range(len(gap) - 1))
last = gap[-1]
ok("V6_density_and_gain", res_ok and ratio_ok and dec and abs(last - COEF_SPEC()) < Decimal("1e-7"),
   f"xi*^3 = m3^4 m4^4/(4 m2^5) holds to 60 digits at 4 values of eta; xi*/(32 eta^(8/3)) = 1 + 70eta/3 + O(eta^(5/3)); "
   f"(G(xi*) - M)/eta^(8/3) decreases to {last:.8f} at eta = 2^-40 (96/ln2 = {COEF_SPEC():.8f})")

# V7 squeeze (BIA-77) -------------------------------------------------------------------------------------------------
sq = rows("eta83_squeeze.csv")
lo = [Decimal(r["(G(xi*) - M)/eta^(8/3)  [lower]"]) for r in sq]
hi = [Decimal(r["(rigorous upper - M)/eta^(8/3)"]) for r in sq]
cc = [Decimal(r["(upper - 96/ln2)/eta^(e7 - 8/3), e7 = 3 log2(1/rho~7)"]) for r in sq]
e7 = 3 * log2_dec(1 / rho_tilde(7, BETA()))
chk = True
for r in (sq[3], sq[-1]):
    j = int(r["eta"].split("^-")[1])
    a = F(1, 2) - F(1, 2 ** j)
    from bia10_common import spec_upper3
    h, _ = spec_upper3(a)
    ctx(60)
    eta = Decimal(1) / Decimal(2 ** j)
    chk &= abs((h - M_alpha(a)) / eta ** (Decimal(8) / 3) - Decimal(r["(rigorous upper - M)/eta^(8/3)"])) < Decimal("1e-6")
ok("V7_squeeze", all(l <= h for l, h in zip(lo, hi)) and all(hi[i] > hi[i + 1] for i in range(len(hi) - 1))
   and all(lo[i] > lo[i + 1] for i in range(len(lo) - 1)) and abs(lo[-1] - COEF_SPEC()) < Decimal("1e-7")
   and hi[-1] - COEF_SPEC() < Decimal("1.5") and abs(cc[-1] - cc[-2]) < Decimal("0.01") and chk,
   f"lower <= rigorous upper at 11 values of eta; both decrease to 96/ln2: at 2^-40 lower {lo[-1]:.8f}, "
   f"upper {hi[-1]:.6f}; (upper - 96/ln2)/eta^(e7 - 8/3) -> {cc[-1]:.3f} with e7 = {e7:.5f}")

# V8 third pressure correction (BIA-78) ---------------------------------------------------------------------------------
pt = rows("pressure_third.csv")
lo8 = [Decimal(r["(Psi_lower - P0) 2^(4theta/9)"]) for r in pt]
hi8 = [Decimal(r["(Psi_upper - P0) 2^(4theta/9)"]) for r in pt]
lim = COEF_PRESS()
ok("V8_pressure_third", all(a <= b for a, b in zip(lo8, hi8)) and all(lo8[i] < lo8[i + 1] for i in range(len(lo8) - 1))
   and all(hi8[i] > hi8[i + 1] for i in range(1, len(hi8) - 1)) and lo8[-1] < lim < hi8[-1] and lim - lo8[-1] < Decimal("0.003"),
   f"(Psi - P0) 2^(4 theta/9) is bracketed at 6 values of theta from 20 to 120: lower rises to {lo8[-1]:.6f}, upper falls (from theta = 40) to "
   f"{hi8[-1]:.4f}; limit 3/(2^(19/9) ln2) = {lim:.9f}")

# V9 content by label class (BIA-79) -----------------------------------------------------------------------------------------
cb = rows("content_by_class.csv")
v8c = {int(r["k"]): r for r in csv.DictReader(open(os.path.join(V8, "results", "label_content.csv")))}
same = all(abs(Decimal(r["H(M)"]) - Decimal(v8c[int(r["k"])]["H(M) content"])) < Decimal("1e-5") and
           int(r["label multisets"]) == int(v8c[int(r["k"])]["label multisets"]) for r in cb if int(r["k"]) in v8c)
bnd = all(Decimal(r["H(C)"]) <= Decimal(r["bound 5 log2(k/2+1) on H(C)"]) + Decimal("1e-6") for r in cb)
chain = all(abs(Decimal(r["H(C)"]) + Decimal(r["H(M|C)"]) - Decimal(r["H(M)"])) < Decimal("1e-5") for r in cb)
tail = [Decimal(r["H(M|C)/H(W)"]) for r in cb if int(r["k"]) >= 8]
coarse = [Decimal(r["H(C)/H(W)"]) for r in cb if int(r["k"]) >= 8]
ok("V9_content_by_class", same and bnd and chain and all(coarse[i] > coarse[i + 1] for i in range(len(coarse) - 1))
   and max(tail) - min(tail) < Decimal("0.01"),
   f"H(M) and multiset counts equal v008 at k = 4..40 (step 4, where tabulated); H(C) <= 5 log2(k/2+1); chain rule exact; "
   f"coarse share falls {coarse[0]:.3f} -> {coarse[-1]:.3f}, tail share H(M|C)/H(W) stays in [{min(tail):.3f}, {max(tail):.3f}]")

# V10 transducer model (BIA-80) -----------------------------------------------------------------------------------------------
badt = 0
nst = 0
for k in range(1, 21):
    for h in all_histories(k, 1):
        x = 1 << k
        for d in h:
            y = x * (d - 1) // (d * d)
            r = transduce(d, x)
            nst += 1
            if r is None or r[0] != y or label_from_pair(x, y) != d:
                badt += 1
            x = y
rnd = random.Random(7)
neg = 0
for d in range(2, 61):
    for _ in range(100):
        x = rnd.randrange(1, 1 << 48)
        if x % (d * d) and transduce(d, x) is not None:
            neg += 1
        if not x % (d * d) and transduce(d, x)[0] != x * (d - 1) // (d * d):
            neg += 1
interval = all(reachable_residuals(d) == set(range(-split_label(d)[1] ** 2 + 1, d - 1)) for d in range(2, 61))
ok("V10_transducer", badt == 0 and neg == 0 and interval,
   f"LSB-first Mealy transducer reproduces {nst} steps of all histories with k <= 20; label recovered from the binary pair by "
   f"the quadratic root each time; inadmissible inputs rejected (5,900 random tests); reachable residuals = integers in "
   f"(-t^2, d-1), i.e. t^2 + d - 2 states, for 2 <= d <= 60")

# V12 five-label lower bounds against the rigorous weighted upper bounds ---------------------------------------------------
fs = rows("five_label_spectrum.csv")
cons = []
for r in fs:
    a = F(r["alpha"])
    if a > F(3, 7):
        res = spec_upper3(a)
        if res is not None:
            cons.append((a, Decimal(r["sup_xi G (lower bound for s)"]) <= res[0], Decimal(r["sup_xi G (lower bound for s)"]) >= Decimal(r["M(eta)"])))
below = [r for r in fs if F(r["alpha"]) <= F(3, 7)]
mono12 = all(Decimal(r["gain G - M"]) >= 0 for r in fs if r["gain G - M"])
ok("V12_spectrum_consistency", len(cons) >= 5 and all(c[1] and c[2] for c in cons) and mono12 and len(below) >= 3,
   f"sup_xi G lies between M(eta) and the rigorous weighted upper bound at {len(cons)} rationals above 3/7; "
   f"the five-label system gives new lower bounds at {len(below)} rationals in (7/18, 3/7], e.g. s(2/5) >= "
   f"{[r for r in fs if r['alpha'] == '2/5'][0]['sup_xi G (lower bound for s)']}")

# V11 summary ----------------------------------------------------------------------------------------------------------------------
ok("V11_summary", S["release"] == "BIA-I v010" and S["constants"]["96/ln2"] == str(down(COEF_SPEC(), 12))
   and S["constants"]["gamma=2^(5/9)"] == str(down(GAMMA(), 15)),
   "summary.json constants agree with recomputation")

json.dump(checks, open(os.path.join(RES, "verification.json"), "w"), indent=2)
n = sum(c["status"] == "PASS" for c in checks.values())
print(f"{n}/{len(checks)} PASS")
sys.exit(0 if n == len(checks) else 1)
