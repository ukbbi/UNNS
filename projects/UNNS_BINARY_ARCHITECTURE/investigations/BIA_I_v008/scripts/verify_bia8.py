"""BIA-I v008 independent verification (standard library).  Run from the
release root:   python scripts/verify_bia8.py
Writes results/verification.json; exit code 0 iff no check fails."""
import csv
import json
import os
import random
import sys
from collections import Counter
from decimal import Decimal
from fractions import Fraction
from itertools import product
from math import comb, factorial

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from bia8_common import (ROOT, V7, V6, load_layers, log2_dec, ctx, fuss_catalan, eps, delta3,  # noqa
                         sat_count, fc_lower, ballot_words, reserved_placements, exc_multisets,
                         label_multisets, entropy_bits, dist, cnt, rank_len, unrank_len,
                         all_histories, apply_labels, W_upper, c_opt, KAPPA, PRESSURE_CONST,
                         SECOND_ORDER, REMAINDER_EXP, spec_lower, spec_upper, press_upper,
                         press_lower, ln2, up, down, steps)

RES = os.path.join(ROOT, "results")
checks = {}


def ok(name, cond, detail):
    checks[name] = {"status": "PASS" if cond else "FAIL", "detail": detail}
    print(f"{checks[name]['status']} {name}: {detail}", flush=True)


def rows(name):
    return list(csv.DictReader(open(os.path.join(RES, name))))


A = load_layers()
S = json.load(open(os.path.join(RES, "summary.json")))

# all histories of 2^k, k <= 24, with defect data
HIST = []
for k in range(1, 25):
    for h in all_histories(k, 1):
        HIST.append((k, h))

# V1 constants and the label-efficiency inequality --------------------------------------
ctx()
kap = KAPPA()
c1 = abs(kap ** 3 - Decimal(27) / 4) < Decimal("1e-45")
c2 = abs(PRESSURE_CONST() - 6 / (((Decimal(8) / 3) * ln2()).exp() * ln2())) < Decimal("1e-45")
c3 = abs(SECOND_ORDER() - Decimal("-7.3438297546662")) < Decimal("1e-12")
c4 = abs(REMAINDER_EXP() - 3 * log2_dec(Fraction(25, 16))) < Decimal("1e-45")
q = (Decimal(32) / 27)


def rho(d):
    return Decimal(4 * (d - 1)) / Decimal(d * d) * (q.ln() * Decimal(delta3(d)) / 3).exp()


r3, r4, r5 = rho(3), rho(4), rho(5)
two = ((-Decimal(1) / 3) * ln2()).exp()
c5 = abs(r3 - two) < Decimal("1e-45") and abs(r4 - two) < Decimal("1e-45") and r5 == Decimal(16) / 25
mx = max(rho(d) for d in range(6, 20001))
c6 = mx < Decimal(16) / 25
# for d > 20000: rho(d) <= 4 d^(-1 + log3(32/27)/3) < 0.001
c7 = 4 * ((-1 + q.ln() / Decimal(3).ln() / 3) * Decimal(20000).ln()).exp() < Decimal("0.001")
ok("V1 constants and label efficiencies (BIA-59 to BIA-61)", c1 and c2 and c3 and c4 and c5 and c6 and c7,
   f"kappa^3 = 27/4; 6/(2^(8/3) ln2) = kappa/(2 ln2) = {PRESSURE_CONST():.12f}; "
   f"6 log2 e - 16 = {SECOND_ORDER():.10f}; rho_3 = rho_4 = 2^(-1/3), rho_5 = 16/25, "
   f"max rho_d over 6 <= d <= 20000 = {mx:.6f} < 0.64, analytic bound beyond")

# V2 saturated histories: characterisation and counts ------------------------------------


def suffix_ok(h):
    f = t = s3 = 0
    for d in reversed(h):
        if d == 2:
            t += 1
        elif d == 4:
            f += 1
        elif d == 3:
            s3 += 1
        else:
            return False
        if f > 2 * s3 or 2 * t + 4 * f - s3 < 0:
            return False
    return True


sat_hist = Counter()
good = True
for k, h in HIST:
    r = k - 2 * len(h)
    J = sum(d != 2 for d in h)
    if r > 0 and J == 3 * r:
        sat_hist[(r, len(h))] += 1
        good &= suffix_ok(h) and h.count(4) == 2 * r and h.count(3) == r
        good &= apply_labels(k, 1, h) == (0, 1)
cnt_ok = all(sat_count(r, l) == c for (r, l), c in sat_hist.items())
cnt_ok &= all(sat_count(r, l) == 0 for r in range(1, 9) for l in range(0, 13)
              if 2 * l + r <= 24 and (r, l) not in sat_hist)
brute = True
nb = 0
for r in range(1, 4):
    for l in range(3 * r, 11):
        c = 0
        for w in product((2, 3, 4), repeat=l):
            if w.count(4) == 2 * r and w.count(3) == r:
                adm = apply_labels(2 * l + r, 1, w) == (0, 1)
                brute &= adm == suffix_ok(w)
                c += adm
                nb += 1
        brute &= c == sat_count(r, l)
ok("V2 saturated histories (BIA-58 a)", good and cnt_ok and brute,
   f"all {sum(sat_hist.values())} saturating histories with k <= 24 use labels 2, 3, 4, satisfy "
   f"the suffix conditions and end at 1; sat_count matches every (r, l); {nb} words in "
   f"{{2,3,4}}^l (r <= 3, l <= 10) are admissible iff the suffix conditions hold")

# V3 Fuss-Catalan lower bound and explicit construction ---------------------------------
sat = rows("fixed_defect_saturation.csv")
lb = all(int(x["saturated S_r(l)"]) >= int(x["FC(r) C(l-ceil(r/2),3r)"]) for x in sat)
lb &= all(int(x["saturated S_r(l)"]) == sat_count(int(x["r"]), int(x["l"])) for x in sat
          if int(x["l"]) % 11 == 0)
cons = True
ncon = 0
for r in range(1, 4):
    for l in range(3 * r + (r + 1) // 2, 3 * r + (r + 1) // 2 + 3):
        seen = set()
        for h in reserved_placements(r, l):
            cons &= apply_labels(2 * l + r, 1, h) == (0, 1)
            seen.add(h)
        cons &= len(seen) == fc_lower(r, l)
        ncon += len(seen)
bw = [len(ballot_words(r)) for r in range(7)] == [fuss_catalan(r) for r in range(7)] == \
    [1, 1, 3, 12, 55, 273, 1428]
ok("V3 all-word Fuss-Catalan lower bound (BIA-58 b)", lb and cons and bw,
   f"S_r(l) >= FC(r) C(l - ceil(r/2), 3r) for r <= 4, l <= 110; {ncon} reserved placements "
   f"(r <= 3) built and all reach 1; ballot words number 1, 1, 3, 12, 55, 273, 1428")

# V4 review examples --------------------------------------------------------------------
ex = [(4, 4, 3, 4, 4, 3, 2), (4, 4, 4, 3, 4, 3, 2), (4, 4, 4, 4, 3, 3, 2)]
exo = all(apply_labels(16, 1, h) == (0, 1) for h in ex)
allsat = sorted(h for h in all_histories(16, 1) if len(h) == 7 and sum(d != 2 for d in h) == 6)
ok("V4 example histories of 2^16", exo and allsat == sorted(ex) and A[16][7] == 46,
   "the three words of the review are admissible from 2^16 and end at 1; they are all the "
   "saturated histories at (k, l) = (16, 7); A_(16,7) = 46")

# V5 resource-weighted bound --------------------------------------------------------------
u, c = 2, Fraction(3, 2)
wt = True
for k, h in HIST:
    r = k - 2 * len(h)
    p = Fraction(1)
    for d in h:
        p *= Fraction(4 * (d - 1), d * d) ** u * c ** delta3(d)
    wt &= p >= Fraction(1, 2 ** (u * r))
tab = True
ntab = 0
for uu in ("2", "4", "8"):
    W = W_upper(uu, Decimal(repr(c_opt(float(uu)))))
    ctx()
    lw = log2_dec(1 + W)
    for k in range(65):
        for l, a in enumerate(A[k]):
            if a:
                ntab += 1
                tab &= Decimal(uu) * (k - 2 * l) + l * lw >= log2_dec(a)
chk = S["weighted_bound_table_check"]
ok("V5 resource-weighted bound (BIA-59)", wt and tab and chk["entries"] == 6 * ntab // 3,
   f"every history with k <= 24 has weight prod (4(d-1)/d^2)^2 (3/2)^Delta >= 2^(-2r) "
   f"(exact); A_(k,l) <= 2^(ur) (1+W)^l on {ntab} table entries for u = 2, 4, 8 "
   f"(generator: {chk['entries']} entries, six u)")

# V6 gap J <= 3r - 3 and saturated dominance --------------------------------------------
gap = all(sum(d != 2 for d in h) in ([3 * (k - 2 * len(h))] +
                                      list(range(0, 3 * (k - 2 * len(h)) - 2)))
          for k, h in HIST)
for r in range(1, 6):
    Js = {len(m) for m in exc_multisets(2 * 40 + r, 1, 40)}
    gap &= Js <= {3 * r} | set(range(3 * r - 2))
ctx()


def g(d):
    return eps(d) - Decimal(1) / 3 - (Decimal(1) / 3 - eps(3)) / 2 * delta3(d)


gs = {d: g(d) for d in range(3, 20001)}
small = sorted(d for d in gs if gs[d] <= Decimal(2) / 3 + Decimal("1e-40"))
sums = [gs[5], gs[7], 2 * gs[5]]
sep = small == [3, 4, 5, 7] and min(abs(x - Decimal(j) / 3) for x in sums for j in (1, 2)) > Decimal("0.01")
one = sorted(d for d in gs if gs[d] <= 1)
comb1 = []
for m in range(1, 4):
    def go(start, acc, n):
        if n == 0:
            comb1.append(acc)
            return
        for d in [x for x in one if x >= start and x not in (3, 4)]:
            if acc + gs[d] <= 1:
                go(d, acc + gs[d], n - 1)
    go(5, Decimal(0), m)
sep1 = min(abs(x - 1) for x in comb1) > Decimal("0.01")
sp = S["saturated_polynomials"]
pol = all(p["deg(P_r-S_r)"] == 3 * p["r"] - 3 and
          Fraction(p["lead(P_r-S_r)"]) == Fraction(fuss_catalan(p["r"] - 1), factorial(3 * p["r"] - 3)) and
          Fraction(p["lim l^3(1-P(J=3r))"]) == Fraction(fuss_catalan(p["r"] - 1) * factorial(3 * p["r"]),
                                                       fuss_catalan(p["r"]) * factorial(3 * p["r"] - 3))
          for p in sp)
ok("V6 exceptional-count gap and saturated dominance (BIA-63)", gap and sep and sep1 and pol,
   f"J = 3r or J <= 3r - 3 on all histories with k <= 24 and at l = 40 for r <= 5; labels with "
   f"slack g <= 2/3 are exactly 3, 4, 5, 7 (d <= 20000) and no slack sum equals 1/3, 2/3 or 1; "
   f"P_r - S_r has degree 3r - 3 and leading coefficient FC(r-1)/(3r-3)! for r <= 4")

# V7 endpoint spectrum -----------------------------------------------------------------------
es = rows("endpoint_spectrum.csv")
order = all(Decimal(x["v008_lower"]) <= Decimal(x["v008_upper"]) and
            Decimal(x["v008_lower"]) <= Decimal(x["v007_best_upper"]) and
            Decimal(x["v008_upper"]) >= Decimal(x["v007_best_lower"]) and
            Decimal(x["v008_width"]) < Decimal(x["v007_width"]) for x in es)
rec = True
for x in [es[0], es[len(es) // 2], es[-1]] + [y for y in es if y["alpha"] == "31/64"]:
    a = Fraction(x["alpha"])
    rec &= down(spec_lower(a), 6) == Decimal(x["v008_lower"])
    hi, uu = spec_upper(a)
    rec &= up(hi, 6) == Decimal(x["v008_upper"])
ok("V7 endpoint spectrum bounds (BIA-58, BIA-59)", order and rec and len(es) == 47,
   f"47 rationals in [6/13, 1/2): lower <= upper, consistent with v007, every interval narrower "
   f"than in v007; four rows recomputed")

# V8 second-order asymptotics -------------------------------------------------------------
ea = rows("endpoint_asymptotics.csv")
c2v = SECOND_ORDER()
last = ea[-1]
conv = abs(Decimal(last["(s_lower-6eta log2(1/eta))/eta"]) - c2v) < Decimal("2e-6") and \
    abs(Decimal(last["(s_upper-6eta log2(1/eta))/eta"]) - c2v) < Decimal("2e-6")
brack = all(Decimal(x["s_lower"]) <= Decimal(x["M(eta)"]) <= Decimal(x["s_upper"]) for x in ea)
bnd = all(Decimal(x["(s_upper-M)/eta^(6log2 5-12)"]) < 50 and Decimal(x["(M-s_lower)/eta^2"]) < 25
          for x in ea)
ok("V8 second-order endpoint law (BIA-60)", conv and brack and bnd,
   f"for eta = 2^-5 .. 2^-30 the bounds bracket M(eta); at eta = 2^-30 both "
   f"(s - 6 eta log2(1/eta))/eta lie within 2e-6 of 6 log2 e - 16 = {c2v:.6f}; "
   f"(upper - M)/eta^1.9316 < 50 and (M - lower)/eta^2 < 25 throughout")

# V9 pressure ------------------------------------------------------------------------------------
pb = rows("pressure_bounds.csv")
K = PRESSURE_CONST()
po = all(Decimal(x["Psi_lower"]) <= Decimal(x["Psi_upper"]) for x in pb)
po &= all(Decimal(x["Psi_lower"]) <= Decimal(x["v006_Psi_upper"]) and
          Decimal(x["Psi_upper"]) >= Decimal(x["v006_Psi_lower"]) for x in pb if x["v006_Psi_lower"])
rc = True
for th in ("4", "40", "100"):
    x = [y for y in pb if y["theta"] == th][0]
    lo, _ = press_lower(Decimal(th))
    rc &= f"{down(lo, 12):.12f}" == x["Psi_lower"]
    rc &= f"{up(press_upper(Decimal(th)), 12):.12f}" == x["Psi_upper"]
t200 = [y for y in pb if y["theta"] == "200"][0]
lim = abs(Decimal(t200["2^(theta/6)(Psi_lower-theta/2)"]) - K) < Decimal("1e-8") and \
    abs(Decimal(t200["2^(theta/6)(Psi_upper-theta/2)"]) - K) < Decimal("1e-8")
ok("V9 pressure bounds and the limit constant (BIA-61)", po and rc and lim,
   f"lower <= upper at all 17 theta, consistent with v006 at theta <= 4; three rows recomputed; "
   f"at theta = 200 both normalised bounds are within 1e-8 of {K:.12f}")

# V10 coarse observations ----------------------------------------------------------------------
co = rows("coarse_observations.csv")
dd = all(dist(k, 1) == list(A[k][:len(dist(k, 1))]) for k in range(1, 41))
cb = all(Decimal(x["H(L,D1)"]) <= Decimal(x["2 log2(floor(k/2)+1)"]) and
         Decimal(x["H(L,D1)"]) <= Decimal(x["H(L)"]) + Decimal(x["H(D1)"]) + Decimal("1e-6")
         for x in co)
dec = all(Decimal(a["H(L,D1)/log2 F"]) > Decimal(b["H(L,D1)/log2 F"]) for a, b in zip(co[1:], co[2:]))
ok("V10 information from coarse observations (BIA-62)", dd and cb and dec,
   f"depth-resolved recursion reproduces the v005 rows for k <= 40; H(L,D1) <= 2 log2(floor(k/2)+1) "
   f"and <= H(L) + H(D1) for k = 4..64; H(L,D1)/log2 F decreases from k = 8 to "
   f"{co[-1]['H(L,D1)/log2 F']} at k = 64")

# V11 conditional code given depth -----------------------------------------------------------------
bij = True
for k in range(1, 19):
    by = {}
    for h in all_histories(k, 1):
        by.setdefault(len(h), []).append(h)
    for l, hs in by.items():
        rk = sorted(rank_len(k, 1, h) for h in hs)
        bij &= rk == list(range(len(hs))) and cnt(k, 1, l) == len(hs)
        bij &= all(unrank_len(k, 1, l, rank_len(k, 1, h)) == h for h in hs)
rng = random.Random(88)
rt = True
cc = rows("conditional_code.csv")
for _ in range(60):
    k = rng.randrange(20, 41)
    D = dist(k, 1)
    l = rng.choices(range(len(D)), weights=D)[0]
    i = rng.randrange(D[l])
    h = unrank_len(k, 1, l, i)
    rt &= apply_labels(k, 1, h) is not None and len(h) == l and rank_len(k, 1, h) == i
cs = S["conditional_code_2^64"]
ok("V11 conditional enumerative code given depth (BIA-65 a)",
   bij and rt and Decimal(cs["E[ceil(log2 A_(64,L))]"]) >= Decimal(cs["H(W|L)"]),
   f"rank_len is a bijection onto [0, A_(k,l)) with inverse unrank_len for every k <= 18 and l; "
   f"60 random round trips for 20 <= k <= 40; at 2^64 the depth-conditional code averages "
   f"{cs['E[ceil(log2 A_(64,L))]']} bits against H(W|L) = {cs['H(W|L)']}")

# V12 label content ------------------------------------------------------------------------------------
lc = rows("label_content.csv")
bf = True
for k in range(1, 23):
    C = Counter(tuple(sorted(h)) for h in all_histories(k, 1))
    bf &= dict(C) == label_multisets(k, 1)
re_ = True
for x in lc:
    k = int(x["k"])
    if k <= 30:
        ms = label_multisets(k, 1)
        ctx()
        re_ &= f"{abs(entropy_bits(list(ms.values()))):.6f}" == x["H(M) content"]
mono = all(Decimal(a["H(M)/H(W)"]) >= Decimal(b["H(M)/H(W)"]) for a, b in zip(lc[2:], lc[3:]))
ge = all(Decimal(x["H(M) content"]) >= Decimal(c["H(L)"]) - Decimal("1e-6")
         for x in lc for c in co if c["k"] == x["k"])
ok("V12 label content versus arrangement (BIA-65 b)", bf and re_ and mono and ge,
   f"multiset counts equal brute force for k <= 22; H(M) recomputed for k <= 30; H(M) >= H(L); "
   f"H(M)/H(W) is nonincreasing from k = 6 and equals {lc[-1]['H(M)/H(W)']} at k = 40")

passed = sum(c["status"] == "PASS" for c in checks.values())
json.dump({"release": "BIA-I v008", "checks": checks, "passed": passed, "total": len(checks)},
          open(os.path.join(RES, "verification.json"), "w"), indent=2)
print(f"{passed}/{len(checks)} PASS")
sys.exit(0 if passed == len(checks) else 1)
