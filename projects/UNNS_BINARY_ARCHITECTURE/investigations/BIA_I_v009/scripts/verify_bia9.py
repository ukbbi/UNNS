"""BIA-I v009 independent verification (standard library).  Run from the
release root:   python scripts/verify_bia9.py
Writes results/verification.json; exit code 0 iff no check fails."""
import csv
import json
import math
import os
import sys
from collections import Counter
from decimal import Decimal
from fractions import Fraction
from itertools import combinations, permutations
from math import comb

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from bia9_common import (W7, three_smooth_twins, ROOT, load_layers, log2_dec, ctx, ln2, eps, delta, v_p, fuss_catalan,  # noqa
                         sat_count, all_histories, apply_labels, KAPPA, PRESSURE_CONST, SECOND_ORDER,
                         BETA, RHO_STAR, QUAD, PRESS2, rho_tilde, W2_upper, M_alpha, spec_upper2,
                         hoeffding_lower, P_sat, press_lower2, press_upper2, up, down)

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

# V1 constants and exact cubed identities -------------------------------------------------------
ctx()
b3 = BETA() ** 3
tgt = Decimal(144) / 125 * ((Decimal(32) / 27).ln() * 2 / 3).exp()
r5, r6 = rho_tilde(5, BETA()), rho_tilde(6, BETA())
ident = F(16, 81) ** 3 * F(27, 32) ** 4 == F(1, 256)
c1 = SECOND_ORDER()
ok("V1_constants",
   abs(b3 - tgt) < Decimal("1e-45") and abs(r5 - r6) < Decimal("1e-45") and abs(r5 - RHO_STAR()) < Decimal("1e-45")
   and ident and abs(c1 - (6 / ln2() - 16)) < Decimal("1e-40")
   and abs(PRESS2() + KAPPA() ** 2 / (3 * ln2())) < Decimal("1e-45") and abs(KAPPA() ** 3 - Decimal(27) / 4) < Decimal("1e-45"),
   f"beta^3 = (144/125)(32/27)^(2/3); rho~5 = rho~6 = 2^(-8/9) = {RHO_STAR():.12f}; "
   f"rho~5^9 = (16/81)^3 (27/32)^4 = 2^-8 exactly; c1 = 6/ln2 - 16 = {c1:.10f}; -kappa^2/(3 ln2) = {PRESS2():.12f}")

# V2 rational inequalities and efficiency separation ----------------------------------------------
q = F(32, 27)
ineq = [q ** 4 < 3, F(9, 8) ** 12 < 5, 4 ** 6 * 5 ** 6 < 3 ** 6 * 10 ** 5]
cub = []
for d in range(5, 10):
    D3, D5 = delta(d, 3), delta(d, 5)
    val = F(4 * (d - 1), d * d) ** 3 * q ** D3 * F(9, 8) ** (3 * D5)
    cub.append(val < F(27, 125))
a98 = math.log(32 / 27, 3) / 3 + math.log(9 / 8, 5)
ab = (Decimal(32) / 27).ln() / Decimal(3).ln() / 3 + BETA().ln() / Decimal(5).ln()
tail_b = 4 * ((ab - 1) * Decimal(10).ln()).exp()
sup = S["sup_over_d_ge_5_d_le_20000"]
direct = max(rho_tilde(d, BETA()) for d in range(5, 2001))
ok("V2_efficiency_separation",
   all(ineq) and all(cub) and a98 < 1 / 6 and tail_b < RHO_STAR() and abs(direct - RHO_STAR()) < Decimal("1e-40")
   and sup["review (9/8)"]["at_d"] == 6 and sup["optimal (beta)"]["value"] == str(down(RHO_STAR(), 9))
   and Decimal(sup["review (9/8)"]["value"]) < Decimal("0.6"),
   f"(32/27)^4<3, (9/8)^12<5, 4*10^(-5/6)<3/5, rho~_d^3<27/125 for d=5..9 (9/8 weights); "
   f"a_beta = {ab:.6f}, 4*10^(a-1) = {tail_b:.6f} < 2^(-8/9); max_(5<=d<=2000) rho~(beta) = {direct:.9f}")

# V3 multi-prime resource identities on all histories ----------------------------------------------
cw = {3: F(3, 2), 5: F(5, 4), 7: F(7, 6)}
nh = 0
bad = 0
minratio = None
for k in range(1, 25):
    for h in all_histories(k, 1):
        nh += 1
        l = len(h)
        fin = apply_labels(k, 1, h)
        x = (1 << fin[0]) * fin[1]
        prod = F(1)
        for d in h:
            prod *= F(4 * (d - 1), d * d)
        r = k - 2 * l
        if prod != x * F(2) ** (-r):
            bad += 1
        for p in (3, 5, 7):
            if sum(delta(d, p) for d in h) != v_p(x, p):
                bad += 1
        w = prod ** 2
        for p, c in cw.items():
            w *= c ** sum(delta(d, p) for d in h)
        rat = w * F(2) ** (2 * r)          # weight / 2^(-ur), u = 2
        if rat < 1:
            bad += 1
        gf = w / F(2) ** (4 * l) / F(2) ** (-2 * k)   # 2^(-2Pl) prod w_P / 2^(-Pk), P = 2
        if gf < 1:
            bad += 1
        minratio = rat if minratio is None or rat < minratio else minratio
ok("V3_multi_prime_identities", bad == 0 and nh == sum(sum(A[k]) for k in range(1, 25)),
   f"{nh} histories of 2^k, 1<=k<=24: prod 4(d-1)/d^2 = x 2^(-r), sum Delta_p = v_p(x) (p=3,5,7), "
   f"weight >= 2^(-2r) and 2^(-2k) <= 2^(-4l) prod w_2(d) with c3=3/2, c5=5/4, c7=7/6; min ratio {float(minratio):.4f}")

# V4 table bound with the coupled weights ------------------------------------------------------------
u = Decimal(3)
W = W2_upper(u)
ctx()
lw = log2_dec(1 + W)
viol = sum(1 for k in range(65) for l, a in enumerate(A[k]) if a and u * (k - 2 * l) + l * lw < log2_dec(a))
tc = S["coupled_bound_table_check"]
ok("V4_table_bound", viol == 0 and tc["entry_u_pairs"] == 6 * sum(1 for k in range(65) for a in A[k] if a)
   and Decimal(tc["min_log2_slack_k_ge_1"]) > 0,
   f"A_(k,l) <= 2^(ur)(1+W(u;c3(u),beta^u))^l on the frozen table (u = 3, W <= {W:.6f}); "
   f"generator: {tc['entry_u_pairs']} pairs, min slack {tc['min_log2_slack_k_ge_1']}")

# V5 saturated spectrum ----------------------------------------------------------------------------------


def saturated(word):
    """BIA-58 characterisation: every suffix has n4 <= 2 n3 and 2 n2 + 4 n4 - n3 >= 0."""
    n2 = n3 = n4 = 0
    for d in reversed(word):
        n2 += d == 2
        n3 += d == 3
        n4 += d == 4
        if n4 > 2 * n3 or 2 * n2 + 4 * n4 - n3 < 0:
            return False
    return True


def ballot(word):
    """Every suffix of the 3/4 subsequence has n4 <= 2 n3."""
    n3 = n4 = 0
    for d in reversed(word):
        n3 += d == 3
        n4 += d == 4
        if n4 > 2 * n3:
            return False
    return True


def multiset_words(n, r):
    """All words of length n with r letters 3, 2r letters 4 and n - 3r letters 2."""
    for c in combinations(range(n), 3 * r):
        for t in combinations(range(3 * r), r):
            w = [2] * n
            ts = set(t)
            for i, pos in enumerate(c):
                w[pos] = 3 if i in ts else 4
            yield tuple(w)


exh = []
for r, l, B in ((1, 8, 2), (2, 12, 3), (2, 14, 2), (3, 14, 3), (3, 15, 2)):
    ws = list(multiset_words(l - B, r))
    tot = len(ws)
    ball = sum(1 for wd in ws if ballot(wd))
    good = sum(1 for wd in ws if saturated(wd + (2,) * B))
    bad_m = 0
    for wd in ws:
        full = wd + (2,) * B
        for m in range(1, len(wd) + 1):
            suf = full[len(wd) - m:]
            if 2 * suf.count(2) + 4 * suf.count(4) - suf.count(3) < 0:
                bad_m += 1
                break
    hb = sum(math.exp(-2 * (m + 2 * B) ** 2 / (9 * m)) for m in range(1, l))
    exh.append(tot == comb(l - B, 3 * r) * comb(3 * r, r) and F(ball, tot) == F(1, 2 * r + 1)
               and good >= ball - bad_m and bad_m <= tot * hb and good <= sat_count(r, l))
hyp = []
for N, K, B in ((40, 13, 3), (60, 20, 4), (90, 30, 5), (120, 40, 6)):
    for m in range(1, N + 1):
        thr = 2 * (m + B) / 3
        p = sum(F(comb(K, x) * comb(N - K, m - x), comb(N, m)) for x in range(0, min(K, m) + 1) if x > thr)
        hyp.append(p <= math.exp(-2 * (m + 2 * B) ** 2 / (9 * m)) + 1e-15)
geo = math.exp(-2 / 9) / (1 - math.exp(-2 / 9))
sr = rows("saturated_spectrum.csv")
rec = all(int(x["S_r(l)"]) == sat_count(int(x["r"]), int(x["l"])) for x in sr[::9])
mono = True
for a in sorted({x["alpha"] for x in sr}):
    v = [Decimal(x["(1/k) log2 S"]) for x in sr if x["alpha"] == a]
    mono &= all(v[i] < v[i + 1] for i in range(len(v) - 1)) and v[-1] < Decimal(
        [x["M(eta)"] for x in sr if x["alpha"] == a][0])
hl_ok = all(Decimal(x["(1/k) log2 Hoeffding lower bound"]) <= Decimal(x["(1/k) log2 S"])
            for x in sr if x["(1/k) log2 Hoeffding lower bound"])
ok("V5_saturated_spectrum", all(exh) and all(hyp) and geo < 5 and rec and mono and hl_ok,
   f"exhaustive reserved-block construction on 5 cases (ballot share exactly 1/(2r+1), failures within the "
   f"Hoeffding sum); {len(hyp)} exact hypergeometric tails <= exp(-2(m+2B)^2/(9m)); "
   f"sum_m e^(-2m/9) = {geo:.4f} < 5; {len(sr)} ray rows increasing towards M")

# V6 endpoint spectrum ----------------------------------------------------------------------------------
es = rows("endpoint_spectrum.csv")
mono6 = all(Decimal(x["v009_lower"]) >= Decimal(x["v008_lower"]) and Decimal(x["v009_upper"]) <= Decimal(x["v008_upper"])
            and Decimal(x["v009_lower"]) <= Decimal(x["v009_upper"]) for x in es)
rc = True
for x in es[::12]:
    a = F(x["alpha"])
    rc &= str(down(M_alpha(a), 6)) == x["v009_lower"]
    hi, _ = spec_upper2(a)
    rc &= up(hi, 6) <= Decimal(x["v009_upper"]) + Decimal("1e-6")
ok("V6_endpoint_spectrum", mono6 and rc and len(es) == 47,
   f"47 rays: v009 interval inside v008 interval; width at 6/13 {es[0]['v009_width']} (v008 {es[0]['v008_width']}), "
   f"at 31/63 {es[-1]['v009_width']} (v008 {es[-1]['v008_width']}); 4 rows recomputed")

# V7 quadratic law ----------------------------------------------------------------------------------------
ea = rows("endpoint_asymptotics.csv")
lo30 = Decimal(ea[-1]["(s_lower - 6eta log2(1/eta) - c1 eta)/eta^2"])
hi30 = Decimal(ea[-1]["(s_upper - ...)/eta^2"])
gap = [Decimal(x["(s_upper - s_lower)/eta^(8/3)"]) for x in ea]
eta = Decimal(1) / 2 ** 30
ctx()
lo_re = (M_alpha(F(1, 2) - F(1, 2 ** 30)) - 6 * eta * 30 - c1 * eta) / eta ** 2
ok("V7_quadratic_law", abs(lo30 - QUAD()) < Decimal("1e-5") and abs(hi30 - QUAD()) < Decimal("1e-3")
   and all(gap[i + 1] < gap[i] for i in range(len(gap) - 1)) and gap[-1] < 200 and abs(lo_re - lo30) < Decimal("1e-5"),
   f"eta = 2^-30: normalised lower {lo30}, upper {hi30}, -48/ln2 = {QUAD():.6f}; "
   f"(s_upper - M)/eta^(8/3) decreasing, {gap[0]} -> {gap[-1]}")

# V8 pressure ---------------------------------------------------------------------------------------------
pb = rows("pressure_bounds.csv")
ordr = all(Decimal(x["Psi_lower"]) <= Decimal(x["Psi_upper"]) for x in pb)
impr = all(Decimal(x["Psi_lower"]) >= Decimal(x["v008_Psi_lower"]) - Decimal("1e-6")
           and Decimal(x["Psi_upper"]) <= Decimal(x["v008_Psi_upper"]) + Decimal("1e-6") for x in pb if x["v008_Psi_lower"])
rate = []
for x in pb:
    th = Decimal(x["theta"])
    if 20 <= th <= 150:
        rate.append(Decimal(x["width"]) * ((4 * th / 9) * ln2()).exp())
sec = Decimal(pb[-1]["(Psi_lower - theta/2 - a1 2^(-theta/6)) 2^(theta/3)"])
rc8 = True
for th in ("10", "40"):
    lo, af, P0 = press_lower2(Decimal(th))
    hi, R = press_upper2(Decimal(th))
    rr = [x for x in pb if x["theta"] == th][0]
    rc8 &= abs(lo - Decimal(rr["Psi_lower"])) < Decimal("1e-14") and abs(hi - Decimal(rr["Psi_upper"])) < Decimal("1e-14")
ok("V8_pressure", ordr and impr and max(rate) < 3 and abs(sec - PRESS2()) < Decimal("1e-4") and rc8,
   f"lower <= upper on {len(pb)} theta; inside v008 bounds; width*2^(4theta/9) <= {max(rate):.3f} for 20<=theta<=150; "
   f"second coefficient at theta=200: {sec} vs {PRESS2():.6f}; theta=10, 40 recomputed")

# V9 prime cycles -------------------------------------------------------------------------------------------
pcy = rows("prime_cycles.csv")
exact9 = {3: F(1, 2 ** 3), 5: F(1, 2 ** 8), 7: F(1, 2 ** 10), 17: F(1, 2 ** 22)}
cy = True
for p, val in exact9.items():
    cyc = (p + 1, p + 1, p)
    e = F(1)
    for d in cyc:
        e *= F(4 * (d - 1), d * d)
    d3 = sum(delta(d, 3) for d in cyc)
    cy &= e ** 3 * q ** d3 == val and sum(delta(d, p) for d in cyc) == 0
    cy &= all(sum(delta(d, pp) for d in cyc) == 0 for pp in (5, 7, 11, 13, 17) if pp != p)
cw7 = (4, 4, 4, 4, 6, 6, 5)
orders = {k: sorted(pm for pm in set(permutations(cw7)) if apply_labels(k, 1, pm) == (k - 18, 1)) for k in range(18, 31)}
lv7 = S["prime7_level"]
ctx()
r7, r8 = rho_tilde(7, BETA(), W7()), rho_tilde(8, BETA(), W7())
lev = (abs(r7 - r8) < Decimal("1e-45") and abs(r7 - ((-Decimal(10) / 9) * ln2()).exp()) < Decimal("1e-45")
       and max(rho_tilde(d, BETA(), W7()) for d in range(9, 2001)) == max(rho_tilde(d, BETA(), W7()) for d in (11,))
       and lv7["sup_over_9_le_d_le_20000"]["at_d"] == 11 and S["three_smooth_twin_centres_below_1e30"] == [2, 3, 5, 7, 17]
       and three_smooth_twins(10 ** 12) == [2, 3, 5, 7, 17])
real = lev and (not orders[18] and not orders[19] and all(len(orders[k]) == 3 for k in range(20, 31))
        and orders[20] == [(4, 4, 4, 4, 6, 6, 5), (4, 4, 4, 6, 4, 6, 5), (4, 4, 6, 4, 4, 6, 5)])
ok("V9_prime_cycles", cy and real and len(pcy) == 14 and pcy[1]["efficiency (rho_c)^(1/3) with c3 weights"] == "0.540030",
   "cycles (p+1,p+1,p) with every other prime balanced: rho^9 = 2^-3, 2^-8, 2^-10, 2^-22 for p = 3, 5, 7, 17 "
   "(exact); the 5-cycle multiset {4^4,6^2,5} takes 2^k to 2^(k-18) exactly for 20<=k<=30, in exactly 3 orders, "
   "and is inadmissible from 2^18, 2^19; with the prime-7 weight rho~7 = rho~8 = 2^(-10/9), next rho~11 = "
   f"{lv7['sup_over_9_le_d_le_20000']['value']}; 3-smooth twin centres below 10^30: 2, 3, 5, 7, 17")

# V10 summary consistency -----------------------------------------------------------------------------------
ok("V10_summary", S["release"] == "BIA-I v009" and S["constants"]["quadratic=-48/ln2"] == str(down(QUAD(), 12))
   and S["constants"]["beta=(144/125)^(1/3)(32/27)^(2/9)"] == str(down(BETA(), 15))
   and S["sup_over_d_ge_5_d_le_20000"]["v008 (c5=1)"]["value"] == "0.640000000",
   "summary.json constants and suprema agree with recomputation")

json.dump(checks, open(os.path.join(RES, "verification.json"), "w"), indent=2)
n = sum(c["status"] == "PASS" for c in checks.values())
print(f"{n}/{len(checks)} PASS")
sys.exit(0 if n == len(checks) else 1)
