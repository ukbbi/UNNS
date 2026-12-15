"""AXA-I v012 generator (seed 12).  UNNS Research Collective.
Writes results/*.csv and results/summary.json.  Checks are exact identities, explicit
finite stages and witness certificates; they do not prove limit statements."""
import csv, json, math, os, random, sys, time
from fractions import Fraction
from decimal import Decimal, getcontext
from axa12_common import *

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(os.path.dirname(HERE), "results")
os.makedirs(RES, exist_ok=True)
T0 = time.time()
S = {"seed": 12}

def wcsv(name, header, rows):
    with open(os.path.join(RES, name), "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)

# ================= T81 / T82: threshold rows and growth coordinate =================
print("T81 / T82: threshold rows and ", round(time.time()-T0,1), file=sys.stderr, flush=True)
scheds = {
    "c=2":  sched_c(lambda m: 2, 9),
    "c=3":  sched_c(lambda m: 3, 9),
    "c=4":  sched_c(lambda m: 4, 9),
    "c=m+3": sched_c(lambda m: m + 3, 8),
    "a_j=j": (list(range(1, 130)), None),
    "a_j=3j": (list(range(3, 400, 3)), None),
}
rows81 = []; ok81 = True; ok82 = True
for name, (a, _) in scheds.items():
    ms = [1, 2, 3, 4, 5] if name.startswith("c=") else [5, 10, 20, 40, 80]
    for m in ms:
        J = m + 2 if name.startswith("c=") else m + 40
        if J + 1 > len(a): continue
        Bm, sm = partial(a, m)
        num, sJ = diff_pair(a, m, J)
        LJ = Fraction(partial(a, J)[0], 1 << partial(a, J)[1])
        C = 4 * LJ
        am1 = a[m]                                    # a_{m+1}
        lower = Fraction(num, 1 << sJ) >= Fraction(1, 1 << am1)
        upper = Fraction(num, 1 << sJ) + Fraction(4, 1 << a[J]) < C * Fraction(1, 1 << am1)
        theta = am1 / sm
        e_m = neglog2(num, sJ) / sm
        within = (theta - math.log2(float(C)) / sm - 1e-9 < e_m <= theta + 1e-9)
        ratio = float(Fraction(num, 1 << (sJ - am1))) if sJ >= am1 else float("nan")
        okrow = (Bm % 2 == 1) and lower and upper and within
        ok81 &= okrow; ok82 &= within
        rows81.append([name, m, am1, sm, f"{theta:.6f}", f"{e_m:.6f}", f"{ratio:.5f}", int(Bm % 2 == 1), int(lower), int(upper), int(within)])
wcsv("t81_t82_threshold_growth.csv",
     ["schedule", "m", "a_{m+1}", "s_m", "Theta_m", "-log2(L-Q_m)/s_m", "(L-Q_m)*2^{a_{m+1}}", "B_m odd", "lower", "upper(C=4L)", "|e-Theta|<log2C/s"], rows81)
S["T81_rows_ok"] = ok81; S["T82_rows_ok"] = ok82

# ================= T83 dichotomy for N_{m+1}=A_m^{c_m} =================
def cfun_eventually1(prefix):
    return lambda m: prefix[m - 1] if m <= len(prefix) else 1
cases = {
    "c=1": (lambda m: 1, "rational"),
    "c=(2,1,1,...)": (cfun_eventually1([2]), "rational"),
    "c=(3,2,1,1,...)": (cfun_eventually1([3, 2]), "rational"),
    "c=(1,1,2,1,1,...)": (cfun_eventually1([1, 1, 2]), "rational"),
    "c=2": (lambda m: 2, "transcendental"),
    "c=3": (lambda m: 3, "transcendental"),
    "c=2 at powers of 2": (lambda m: 2 if (m & (m - 1)) == 0 else 1, "transcendental"),
    "c=m+3": (lambda m: m + 3, "transcendental"),
}
rows83 = []; ok83 = True
for name, (cf, kind) in cases.items():
    M = 13 if kind == "rational" else 10
    a, s = sched_c(cf, M)
    # eventually-1: exact rational limit
    if kind == "rational":
        Mstar = next(m for m in range(1, M) if all(cf(j) == 1 for j in range(m, M)))
        Bm, sm = partial(a, Mstar)
        Lexact = Fraction(Bm, 1 << sm) * Fraction(1 << sm, (1 << sm) - 1)   # Q_M * 2^{s_M}/(2^{s_M}-1)
        # exact finite identity: Q_J = Q_M (1-x^{2^{J-M}})/(1-x), x=2^{-s_M}
        J = M
        BJ, sJ = partial(a, J)
        x = Fraction(1, 1 << sm)
        ident = Fraction(BJ, 1 << sJ) == Fraction(Bm, 1 << sm) * (1 - x ** (2 ** (J - Mstar))) / (1 - x)
        gapF = Lexact - Fraction(BJ, 1 << sJ)
        okrow = ident and gapF > 0 and gapF < Fraction(1, 1 << (sm * 2 ** (J - Mstar - 1)))
        rows83.append([name, kind, Mstar, str(Lexact) if Lexact.denominator < 10**12 else "big", int(ident), f"< 2^-{sm * 2 ** (J - Mstar - 1)}", ""])
    else:
        thetas = [Fraction(a[m], s[m - 1]) for m in range(1, M)]   # a_{m+1}/s_m = c_m
        sup = max(thetas); big = [m for m in range(1, M) if thetas[m - 1] >= 2]
        strict = all(a[j + 1] > a[j] for j in range(1, M - 1))
        okrow = (sup >= 2) and len(big) >= 3 and strict and all(thetas[m - 1] == cf(m) for m in range(1, M))
        rows83.append([name, kind, "", "", "", "", f"Theta>=2 at m={big}; strictly increasing from j=2: {strict}"])
    ok83 &= okrow
wcsv("t83_dichotomy.csv", ["recurrence", "predicted_limit", "M*", "L_exact", "identity", "L-Q_J", "note"], rows83)
S["T83_ok"] = ok83

# ================= T84 modular identity and constants =================
print("T84 modular identity and const", round(time.time()-T0,1), file=sys.stderr, flush=True)
n = 60
P = prod_series(+1, n)                 # prod (1+q^i)
Dp = prod_series(-1, n)                # prod (1-q^i)
D24 = spow(Dp, 24, n)                  # Delta/q
w = sinv(spow(P, 24, n), n)            # q*t = prod (1+q^i)^{-24}
E4 = [1] + [240 * sigma3(i) for i in range(1, n + 1)]
E43 = smul(smul(E4, E4, n), E4, n)
# q*j = E4^3 / D24 ;   q*j = (w+256q)^3 / w^2     <=>   E4^3 * w^2 = (w+256 q)^3 * D24
lhs = smul(E43, smul(w, w, n), n)
wq = list(w); wq[1] += 256
rhs = smul(spow(wq, 3, n), D24, n)
ident84 = (lhs == rhs)
qj = smul(E43, sinv(D24, n), n)
j_coeffs = qj[:4]                       # 1, 744, 196884, 21493760
getcontext().prec = 60
def dec_prod(q, terms=400):
    p = Decimal(1)
    for i in range(1, terms): p *= (1 + q ** i)
    return p
L2 = dec_prod(Decimal(1) / 2); L3 = dec_prod(Decimal(1) / 3)
S["T84"] = {"series_identity_order": n, "identity_holds": ident84, "j_coeffs": j_coeffs,
            "L_b2": str(L2)[:42], "L_b3": str(L3)[:42]}
wcsv("t84_modular.csv", ["quantity", "value"],
     [["series_identity_E4^3*w^2=(w+256q)^3*Delta/q, order", n], ["holds", int(ident84)],
      ["q*j coefficients (1,744,196884,21493760)", " ".join(map(str, j_coeffs))],
      ["prod(1+2^-j)", str(L2)[:42]], ["prod(1+3^-j)", str(L3)[:42]]])

# ================= T85 divisibility preparation =================
print("T85 divisibility preparation", round(time.time()-T0,1), file=sys.stderr, flush=True)
rows85 = []; ok85 = True
Ds = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 15, 16, 18, 24, 25, 27, 30, 36, 49, 60]
for k in (2, 3, 4):
    for D in Ds:
        if k == 4 and D > 36: continue
        for x0 in (1, 7, 100):
            x1, lab = prep(k, x0, D)
            # independent re-simulation
            y = x0; fine = True
            for N in lab:
                if y % N ** (k - 1): fine = False; break
                y = y // N ** (k - 1) * (N + 1) ** k
            ok = fine and y == x1 and y % D == 0 and max(lab, default=1) < 2 * max(factorize(D), default=2) + 1
            ok85 &= ok
            rows85.append([k, x0, D, len(lab), max(lab, default=0), int(ok)])
wcsv("t85_divisibility.csv", ["k", "x0", "D", "steps", "max_label", "ok"], rows85)
S["T85_ok"] = ok85; S["T85_cases"] = len(rows85)

# ================= T86 universal schedule embedding =================
print("T86 universal schedule embeddi", round(time.time()-T0,1), file=sys.stderr, flush=True)
def embed(k, labels):
    x = 1; Pf = Fraction(1); A = 1; Q = Fraction(1); rows = []
    for N in labels:
        x2, w = prep(k, x, N ** (k - 1))
        Pf *= Fraction(x2, x); x = x2
        x = apply_label(k, x, N); A *= N; Q *= Fraction(N + 1, N)
        rows.append((len(w), x == Pf * A * Q ** k))
    return x, Pf, A, Q, rows
rows86 = []; ok86 = True
getcontext().prec = 40
pi = Decimal(pi_fixed(200).numerator) / Decimal(pi_fixed(200).denominator)
sinhpi_over_pi = (pi.exp() - (-pi).exp()) / 2 / pi
for name, labs in (("N_j=j^2", [j * j for j in range(1, 9)]), ("N_j=3^j", [3 ** j for j in range(1, 7)]),
                   ("N_j=2^j", [2 ** j for j in range(1, 8)]), ("mixed 6,10,15,35", [6, 10, 15, 35, 49])):
    for k in (2, 3):
        x, Pf, A, Q, rr = embed(k, labs)
        ok = all(t[1] for t in rr) and x == Pf * A * Q ** k and Q == math.prod(Fraction(N + 1, N) for N in labs)
        ok86 &= ok
        rows86.append([name, k, len(labs), sum(t[0] for t in rr), str(Q) if Q.denominator < 10**9 else "big", int(ok)])
# numeric: partial products of j^2 versus sinh(pi)/pi
Qm = Fraction(1); gap_ok = True
for j in range(1, 41):
    Qm *= Fraction(j * j + 1, j * j)
val = Decimal(Qm.numerator) / Decimal(Qm.denominator)
gap = sinhpi_over_pi - val
gap_ok = (gap > 0) and (gap < sinhpi_over_pi / 40)
ok86 &= gap_ok
S["T86_ok"] = ok86; S["T86_sinh_pi_over_pi"] = str(sinhpi_over_pi)[:30]
wcsv("t86_embedding.csv", ["schedule", "k", "active_steps", "padding_steps", "Q_m", "x_m=P*A*Q^k"], rows86)

# ================= T87 two-degree reconstruction =================
print("T87 two-degree reconstruction", round(time.time()-T0,1), file=sys.stderr, flush=True)
# The architecture is the family of permutations T_{k,N}, T_{k+1,N} of F^x indexed by labels N.
# Everything below is built from these permutations, their inverses and composition only.
rng = random.Random(12)
def make_arch(k, d):
    one = QF(1, 0, d)
    def T(kk, N, x): return x * (N + one).pw(kk) / N.pw(kk - 1)
    def Tinv(kk, N, y): return y * N.pw(kk - 1) / (N + one).pw(kk)
    def Sop(N, x): return T(k + 1, N, Tinv(k, N, x))
    def Sinv(N, x): return T(k, N, Tinv(k + 1, N, x))
    def M(N, x):                       # M_N = T_{k,N} o S_N^{-k}
        for _ in range(k): x = Sinv(N, x)
        return T(k, N, x)
    def Minv(N, y):                    # inverse permutation of M_N
        z = Tinv(k, N, y)
        for _ in range(k): z = Sop(N, z)
        return z
    return one, Sop, M, Minv
rows87 = []; ok87 = True
for d, fname in ((1, "Q"), (-1, "Q(i)"), (2, "Q(sqrt2)")):
    zero = QF(0, 0, d); tests = 0; bad = 0
    for k in (2, 3, 4):
        one, Sop, M, Minv = make_arch(k, d)
        minus1 = zero - one
        def legal():
            while True:
                z = rand_elt(rng, d)
                if not z.iszero() and not (z + one).iszero(): return z
        def succ(z):                                   # z+1 from S_z(z); exceptional 0+1, (-1)+1
            if z.iszero(): return one
            if (z + one).iszero(): return zero
            return Sop(z, z)
        def mult(x, y):                                # x*y from M
            if x.iszero() or y.iszero(): return zero
            if (x + one).iszero():                     # label -1 excluded: use (-1) = 2 * (-1/2)
                two = one + one; half_neg = minus1 * two.inv()
                return M(two, M(half_neg, y))
            return M(x, y)
        def add(x, y):
            if x.iszero(): return y
            if y.iszero(): return x
            ratio = Minv(x, y) if not (x + one).iszero() else mult(minus1, y) * minus1   # y/x ; for x=-1: y/x = -y
            if (x + one).iszero(): ratio = mult(minus1, y)
            return mult(x, succ(ratio))
        for _ in range(60):
            N = legal(); x = rand_elt(rng, d); y = rand_elt(rng, d)
            tests += 1
            c1 = Sop(N, x) == x * (N + one) / N
            c2 = M(N, x) == N * x
            c3 = Sop(N, N) == N + one
            c4 = Minv(N, N) == one
            c5 = add(x, y) == x + y
            c6 = mult(x, y) == x * y
            c7 = mult(minus1, x) == minus1 * x
            bad += not (c1 and c2 and c3 and c4 and c5 and c6 and c7)
    rows87.append([fname, "k=2,3,4 (with k+1)", tests, bad])
    ok87 &= (bad == 0)
wcsv("t87_two_degree.csv", ["field", "degrees", "random tests", "failures"], rows87)
S["T87_ok"] = ok87

# ================= T88 / T89 blindness =================
print("T88 / T89 blindness", round(time.time()-T0,1), file=sys.stderr, flush=True)
def liouville_like(K, M):
    """a'_1=1; a'_{m+1} minimal, > a'_m, >= (m+1)*s'_m, with s'_{m+1} = 2^{m+1}-1 (mod K)."""
    a = [1]; s = [1]
    for m in range(1, M):
        target = (2 ** (m + 1) - 1 - s[-1]) % K
        lo = max(a[-1] + 1, (m + 1) * s[-1])
        aa = lo + ((target - lo) % K)
        a.append(aa); s.append(s[-1] + aa)
    return a, s
def dyadic_history(k, a):
    """label-1 padding; returns list of (s_m, v2(x_m), odd part is a k-th power) and verifies admissibility."""
    x = 1; out = []; s = 0; B = 1
    for aj in a:
        N = 1 << aj
        need = aj * (k - 1) - ((x & -x).bit_length() - 1)
        if need > 0:
            t = -(-need // k)                       # t label-1 steps, each multiplying by 2^k (always admissible)
            x <<= k * t
        assert x % N ** (k - 1) == 0
        x = apply_label(k, x, N); s += aj; B *= N + 1
        v = (x & -x).bit_length() - 1; odd = x >> v
        out.append((s, v, odd == B ** k))
    return out
sq_a = [2 ** j for j in range(14)]; sq_s = [2 ** (m + 1) - 1 for m in range(14)]
rows88 = []; ok88 = True
for ks in ((2, 3), (2, 3, 5), (4, 6), (2, 3, 4, 5, 6, 7, 8), (12, 8)):
    K = math.lcm(*ks)
    a, s = liouville_like(K, 12)
    cong = all((s[m] - sq_s[m]) % K == 0 for m in range(12))
    strict = all(a[j + 1] > a[j] for j in range(11))
    ratio_ok = all(a[m] >= (m + 1) * s[m - 1] for m in range(1, 12))
    hist_ok = True
    for k in ks:
        h1 = dyadic_history(k, a[:5]); h2 = dyadic_history(k, sq_a[:5])
        cls1 = [(v % k, o) for (_, v, o) in h1]; cls2 = [(v % k, o) for (_, v, o) in h2]
        hist_ok &= (cls1 == cls2) and all(o for (_, o) in cls1)
    ok = cong and strict and ratio_ok and hist_ok
    ok88 &= ok
    rows88.append([str(ks), K, int(cong), int(strict), int(ratio_ok), int(hist_ok), min(a[m] / s[m - 1] for m in range(1, 12)) >= 2])
wcsv("t88_finite_blindness.csv", ["degrees", "K=lcm", "s'_m = 2^m-1 mod K (m<=12)", "strictly increasing", "a'_{m+1}>=(m+1)s'_m", "classes in G_k equal (m<=5)", "ratio>=2"], rows88)
S["T88_ok"] = ok88
# T89: smallest separating degree
a6, s6 = liouville_like(6, 12)
rows89 = []; ok89 = True
for m in range(12):
    dlt = s6[m] - sq_s[m]
    if dlt == 0:
        rows89.append([m + 1, s6[m], sq_s[m], 0, "agree"]); continue
    k0 = next(k for k in range(2, abs(dlt) + 3) if dlt % k)
    ok89 &= (k0 >= 2) and (dlt % k0 != 0) and all(dlt % k == 0 for k in range(2, k0))
    rows89.append([m + 1, s6[m], sq_s[m], dlt, k0])
# also all k below k0 for the first differing stage need not divide; certificate is k0 itself
S["T89_ok"] = ok89
wcsv("t89_complete_family.csv", ["m", "s'_m (K=6 Liouville-like)", "s_m (squaring)", "difference", "smallest separating degree"], rows89)

# ================= greedy Theta table =================
print("greedy Theta table", round(time.time()-T0,1), file=sys.stderr, flush=True)
P_BITS = 6000
xs = {"2": Fraction(2), "3": Fraction(3), "sqrt2": sqrt_fixed(2, P_BITS), "phi": (1 + sqrt_fixed(5, P_BITS)) / 2,
      "e": e_fixed(P_BITS), "pi": pi_fixed(P_BITS)}
rowsg = []; thetas_alg = {}
for nm, x in xs.items():
    a = greedy(x, 90, P_BITS // 2 - 200)
    ssum = [sum(a[:m]) for m in range(1, len(a) + 1)]
    th = [(m, a[m] / ssum[m - 1]) for m in range(1, len(a))]
    tail = [t for (m, t) in th if m >= 8]
    rowsg.append([nm, len(a), a[:12] and " ".join(map(str, a[:12])), f"{max(tail):.4f}" if tail else "", f"{th[-1][1]:.4f}" if th else ""])
    thetas_alg[nm] = max(tail) if tail else None
wcsv("greedy_theta.csv", ["x", "terms", "first a_j", "max Theta_m (m>=8)", "last Theta_m"], rowsg)
S["greedy_max_theta"] = {k: (round(v, 4) if v else v) for k, v in thetas_alg.items()}
S["greedy_algebraic_le_1"] = all(thetas_alg[k] <= 1.01 for k in ("2", "3", "sqrt2", "phi"))

S["all_ok"] = all(S[k] for k in ("T81_rows_ok", "T82_rows_ok", "T83_ok", "T85_ok", "T86_ok", "T87_ok", "T88_ok", "T89_ok", "greedy_algebraic_le_1")) and S["T84"]["identity_holds"]
S["seconds"] = round(time.time() - T0, 1)
json.dump(S, open(os.path.join(RES, "summary.json"), "w"), indent=1, default=str)
print(json.dumps(S, indent=1, default=str))
