"""AXA-I v012 independent verifier.  UNNS Research Collective.
Does not import axa12_common or run_axa12; re-derives each check with its own code and
compares with results/summary.json and the CSV files.  Exit code 0 iff all checks pass."""
import csv, hashlib, json, math, os, random, sys, time
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
REL = os.path.dirname(HERE)
RES = os.path.join(REL, "results")
INV = os.path.dirname(REL)
T0 = time.time()
checks = []
def rec(name, ok, detail=""):
    checks.append({"check": name, "pass": bool(ok), "detail": detail})
    print(("PASS " if ok else "FAIL ") + name + (" -- " + detail if detail else ""), flush=True)

summ = json.load(open(os.path.join(RES, "summary.json")))

# ---------- V0: frozen sibling releases byte-identical ----------
n_sib = 0; bad = []
for d in sorted(os.listdir(INV)) if os.path.isdir(INV) else []:
    if d.startswith("AXA_I_v") and os.path.join(INV, d) != REL and os.path.isfile(os.path.join(INV, d, "MANIFEST.json")):
        mf = json.load(open(os.path.join(INV, d, "MANIFEST.json")))
        n_sib += 1
        for rel, h in mf["sha256"].items():
            p = os.path.join(INV, d, rel)
            if not os.path.isfile(p) or hashlib.sha256(open(p, "rb").read()).hexdigest() != h:
                bad.append(d + "/" + rel)
rec("V0 frozen sibling manifests byte-identical", not bad and (n_sib >= 10 or n_sib == 0),
    f"{n_sib} sibling releases checked" + (f"; mismatches {bad[:3]}" if bad else "") + ("; siblings absent (working copy)" if n_sib == 0 else ""))

# ---------- helpers (own) ----------
def Qpair(a, m):
    B, s = 1, 0
    for j in range(m):
        B *= (1 << a[j]) + 1; s += a[j]
    return B, s
def Qfrac(a, m):
    B, s = Qpair(a, m); return Fraction(B, 1 << s)

# ---------- V1: tail bound (Lemma of T81) on random strictly increasing schedules ----------
rng = random.Random(1201)
fails = 0; trials = 0
for _ in range(300):
    a = [rng.randint(1, 3)]
    for _ in range(70): a.append(a[-1] + rng.randint(1, 5))
    J = 60
    LJ = Qfrac(a, J)
    for m in rng.sample(range(1, 25), 4):
        d = LJ - Qfrac(a, m)
        trials += 1
        lower = d >= Fraction(1, 1 << a[m])
        upper = d + Fraction(4, 1 << a[J]) < 4 * LJ * Fraction(1, 1 << a[m])
        denom_odd = Qpair(a, m)[0] % 2 == 1
        if not (lower and upper and denom_odd): fails += 1
rec("V1 tail bound 2^-a <= L-Q_m < 4L*2^-a and B_m odd (300 random schedules)", fails == 0, f"{trials} (schedule, m) pairs")

# Ridout hypothesis on the exact schedules  N_{m+1}=A_m^c  (c=2,3,4): |L-Q_m| < q_m^{-(1+eps)}, eps=(c-1)/2, once s_m >= 12
ok = True; cnt = 0
for c in (2, 3, 4):
    a = [1]; s = [1]
    for m in range(1, 8):
        a.append(c * s[-1]); s.append(s[-1] + a[-1])
    LJ = Qfrac(a, 7)
    for m in range(1, 5):
        if s[m - 1] >= 12:
            d = LJ - Qfrac(a, m)
            eps = Fraction(c - 1, 2)
            # d < 2^{-s_m (1+eps)}  <=>  d^2 < 2^{-s_m (2+2eps)}  (compare squared to stay rational)
            lhs = d * d; rhs = Fraction(1, 1 << int(s[m - 1] * (2 + 2 * eps)))
            cnt += 1; ok &= lhs < rhs
rec("V1b Ridout-type inequality |L-B_m/2^{s_m}| < 2^{-s_m(1+eps)} on c=2,3,4", ok and cnt >= 4, f"{cnt} stages")

# ---------- V2: dichotomy ----------
def build(cf, M):
    a = [1]; s = [1]
    for m in range(1, M): a.append(cf(m) * s[-1]); s.append(s[-1] + a[-1])
    return a, s
ok = True
for name, cf, Mstar in (("c=1", lambda m: 1, 1), ("(2,1,..)", lambda m: 2 if m == 1 else 1, 2),
                        ("(3,2,1,..)", lambda m: {1: 3, 2: 2}.get(m, 1), 3), ("(1,1,2,1,..)", lambda m: 2 if m == 3 else 1, 4)):
    a, s = build(cf, 14)
    # actual labels: N_{m+1} = A_m^{c_m} for m <= 5 (integers)
    N = [1 << x for x in a]; A = 1
    for m in range(1, 6):
        A *= N[m - 1]
        ok &= (N[m] == A ** cf(m))
    Lex = Qfrac(a, Mstar) * Fraction(1 << s[Mstar - 1], (1 << s[Mstar - 1]) - 1)
    g = Lex - Qfrac(a, 14)
    ok &= (g > 0) and (g < Fraction(1, 1 << (s[Mstar - 1] * 2 ** (13 - Mstar))))
rec("V2 eventually-1 recurrences have the exact rational limit Q_M*2^{s_M}/(2^{s_M}-1)", ok)
a, s = build(lambda m: 2 if (m & (m - 1)) == 0 else 1, 40)
big = [m for m in range(1, 39) if a[m] >= 2 * s[m - 1]]
rec("V2b c_m=2 at m=2^i: Theta_m=2 infinitely often (m<=38), exponents strictly increasing from j=2",
    big == [1, 2, 4, 8, 16, 32] and all(a[j + 1] > a[j] for j in range(1, 39)), f"indices {big}")
# squaring: also a limsup-1 schedule with rational limit 2
a = [2 ** j for j in range(12)]; Q = Qfrac(a, 12)
rec("V2c squaring schedule: Theta_m -> 1 and Q_m -> 2", 2 - Q < Fraction(1, 1 << 2000) and a[11] / sum(a[:11]) < 1.001)

# ---------- V3: modular identity  E4^3 * w^2 = (w+256 q)^3 * Delta/q  and j coefficients ----------
n = 50
def mul(A, B):
    C = [0] * (n + 1)
    for i in range(n + 1):
        if A[i]:
            for j in range(n + 1 - i): C[i + j] += A[i] * B[j]
    return C
def pw(A, e):
    R = [1] + [0] * n
    for _ in range(e): R = mul(R, A)
    return R
def euler(sign):     # prod (1 + sign q^i)
    R = [1] + [0] * n
    for i in range(1, n + 1):
        F = [0] * (n + 1); F[0] = 1; F[i] += sign; R = mul(R, F)
    return R
def div(A, B):       # A / B, B[0] = 1
    R = [0] * (n + 1)
    for i in range(n + 1): R[i] = A[i] - sum(B[j] * R[i - j] for j in range(1, i + 1))
    return R
P = euler(+1); Dl = pw(euler(-1), 24)
w = div([1] + [0] * n, pw(P, 24))
E4 = [1] + [240 * sum(d ** 3 for d in range(1, m + 1) if m % d == 0) for m in range(1, n + 1)]
E43 = pw(E4, 3)
qj1 = div(E43, Dl)
w256 = list(w); w256[1] += 256
qj2 = div(pw(w256, 3), mul(w, w))
rec("V3 j via E4^3/Delta equals j via (t+256)^3/t^2, t=(eta(tau)/eta(2tau))^24, to order 50", qj1 == qj2)
rec("V3b j = q^-1 + 744 + 196884 q + 21493760 q^2", qj1[:4] == [1, 744, 196884, 21493760])
getc = summ["T84"]
def euler_even():     # prod (1 - q^{2i})
    R = [1] + [0] * n
    for i in range(1, n // 2 + 1):
        F = [0] * (n + 1); F[0] = 1; F[2 * i] -= 1; R = mul(R, F)
    return R
rec("V3c eta quotient: prod(1-q^{2n})/prod(1-q^n) = prod(1+q^n) (series, order 50)", div(euler_even(), euler(-1)) == P)

# ---------- V4: divisibility preparation, own algorithm, extra cases ----------
def vp(x, p):
    c = 0
    while x % p == 0: x //= p; c += 1
    return c
def pf(n):
    f = {}; d = 2
    while d * d <= n:
        while n % d == 0: f[d] = f.get(d, 0) + 1; n //= d
        d += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
def lift(k, x, goal):
    """returns (x', word) with goal | x'.  goal is processed prime by prime, largest first."""
    word = []
    f = pf(goal)
    for p in sorted(f, reverse=True):
        b = f[p]
        while vp(x, p) < b:
            t = -(-(b - vp(x, p)) // k)
            if p > 2:
                x, w2 = lift(k, x, (p - 1) ** ((k - 1) * t)); word += w2
            for _ in range(t):
                assert x % (p - 1) ** (k - 1) == 0
                x = x // (p - 1) ** (k - 1) * p ** k; word.append(p - 1)
    return x, word
rng = random.Random(1204); okc = 0; badc = 0
for k in (2, 3, 4, 5):
    for D in [1, 2, 3, 5, 7, 11, 13, 17, 14, 21, 35, 20, 45, 63, 64, 81, 100, 121]:
        if k >= 4 and D > 64: continue
        for x0 in (1, rng.randint(2, 500)):
            x1, wd = lift(k, x0, D)
            y = x0; fine = True
            for N in wd:
                if y % N ** (k - 1): fine = False; break
                y = y // N ** (k - 1) * (N + 1) ** k
            if fine and y == x1 and y % D == 0: okc += 1
            else: badc += 1
rec("V4 divisibility preparation: every word admissible, endpoint divisible by D", badc == 0, f"{okc} cases (k=2..5)")
# the generator's CSV agrees on the case count
rows = list(csv.reader(open(os.path.join(RES, "t85_divisibility.csv"))))[1:]
rec("V4b generator table: all rows ok and count matches summary", all(r[5] == "1" for r in rows) and len(rows) == summ["T85_cases"], f"{len(rows)} rows")

# ---------- V5: schedule embedding with arbitrary labels ----------
def embed(k, labels):
    x = 1; Pf = Fraction(1); A = 1; Q = Fraction(1)
    for N in labels:
        x2, wd = lift(k, x, N ** (k - 1)) if N > 1 else (x, [])
        Pf *= Fraction(x2, x); x = x2
        assert x % N ** (k - 1) == 0
        x = x // N ** (k - 1) * (N + 1) ** k; A *= N; Q *= Fraction(N + 1, N)
        if x != Pf * A * Q ** k: return False
        if x != int(x): return False
    return True
rng = random.Random(1205); ok = True; cnt = 0
for k in (2, 3):
    for labs in ([j * j for j in range(1, 9)], [3 ** j for j in range(1, 6)], [rng.randint(1, 40) for _ in range(7)] , [rng.randint(1, 60) for _ in range(6)]):
        ok &= embed(k, labs); cnt += 1
rec("V5 arbitrary label sequences embed; state = P*A*Q^k exactly", ok, f"{cnt} schedules")
# sinh(pi)/pi: tail bound for the j^2 schedule, with pi,e from independent series
def atan_inv(n, one):
    x = one // n; s = x; k = 1; sg = -1
    while x:
        x //= n * n; k += 2; s += sg * (x // k); sg = -sg
    return s
one = 1 << 220
pi_num = 4 * (4 * atan_inv(5, one) - atan_inv(239, one))
pi_f = Fraction(pi_num, one)
e_f = sum(Fraction(1, math.factorial(i)) for i in range(0, 60))
ex = e_f ** 3 if False else None
# e^pi via exp series on Fraction
def expF(x):
    s = Fraction(0); t = Fraction(1); i = 0
    while t > Fraction(1, 1 << 200): s += t; i += 1; t = t * x / i
    return s
val = (expF(pi_f) - 1 / expF(pi_f)) / (2 * pi_f)
Qm = Fraction(1)
for j in range(1, 61): Qm *= Fraction(j * j + 1, j * j)
rec("V5b prod_{j<=60}(1+1/j^2) < sinh(pi)/pi < prod/(1-1/60)", Qm < val < Qm / (1 - Fraction(1, 60)), f"{float(val):.12f}")

# ---------- V6: two-degree reconstruction in Q, Q(i), Q(sqrt2): own implementation ----------
class E:
    def __init__(s, x, y, d): s.x, s.y, s.d = Fraction(x), Fraction(y), d
    def __add__(s, o): return E(s.x + o.x, s.y + o.y, s.d)
    def __mul__(s, o): return E(s.x * o.x + s.d * s.y * o.y, s.x * o.y + s.y * o.x, s.d)
    def inv(s):
        nm = s.x * s.x - s.d * s.y * s.y; return E(s.x / nm, -s.y / nm, s.d)
    def neg(s): return E(-s.x, -s.y, s.d)
    def __eq__(s, o): return s.x == o.x and s.y == o.y
    def zero(s): return s.x == 0 and s.y == 0
def epow(a, n):
    r = E(1, 0, a.d)
    for _ in range(n): r = r * a
    return r
rng = random.Random(1206); ok = True; cnt = 0
for d in (0, -1, 2):
    for k in (2, 3, 5):
        one_ = E(1, 0, d); zero_ = E(0, 0, d)
        def rnd():
            return E(Fraction(rng.randint(-8, 8), rng.randint(1, 5)), Fraction(rng.randint(-8, 8), rng.randint(1, 5)) if d else 0, d)
        def legal():
            while True:
                z = rnd()
                if not z.zero() and not (z + one_).zero(): return z
        for _ in range(40):
            N = legal(); x = rnd(); y = rnd()
            # permutations of F^x, as black boxes
            T = lambda kk, v: v * epow(N + one_, kk) * epow(N, kk - 1).inv()
            Ti = lambda kk, v: v * epow(N, kk - 1) * epow(N + one_, kk).inv()
            Sn = lambda v: T(k + 1, Ti(k, v))
            Si = lambda v: T(k, Ti(k + 1, v))
            def Mn(v):
                for _ in range(k): v = Si(v)
                return T(k, v)
            ok &= (Sn(x) == x * (N + one_) * N.inv()) if not x.zero() else True
            ok &= (Mn(x) == N * x) if not x.zero() else True
            ok &= (Sn(N) == N + one_)
            cnt += 1
rec("V6 S_N(x)=x(N+1)/N, M_N(x)=Nx, S_N(N)=N+1 from two consecutive degrees (Q, Q(i), Q(sqrt2); k=2,3,5)", ok, f"{cnt} cases")
rows = list(csv.reader(open(os.path.join(RES, "t87_two_degree.csv"))))[1:]
rec("V6b generator reconstruction of + and x (incl. label -1): zero failures", all(r[3] == "0" for r in rows) and summ["T87_ok"], f"{sum(int(r[2]) for r in rows)} tests")

# ---------- V7: finite-family blindness ----------
def liou(K, M):
    a = [1]; s = [1]
    for m in range(1, M):
        lo = max(a[-1] + 1, (m + 1) * s[-1])
        t = (2 ** (m + 1) - 1 - s[-1]) % K
        c = lo
        while c % K != t: c += 1
        a.append(c); s.append(s[-1] + c)
    return a, s
def class_hist(k, a):
    x = 1; B = 1; out = []
    for aj in a:
        N = 1 << aj
        steps = 0
        while x % N ** (k - 1):           # explicit label-1 steps (own padding loop); small cases only
            x *= 2 ** k; steps += 1
        x = x // N ** (k - 1) * (N + 1) ** k; B *= N + 1
        v = vp(x, 2)
        out.append((v % k, (x >> v) == B ** k))
    return out
ok = True; cnt = 0
for ks in ((2, 3), (4, 6), (2, 3, 5), (3, 4)):
    K = math.lcm(*ks); a, s = liou(K, 8)
    ok &= all((s[m] - (2 ** (m + 1) - 1)) % K == 0 for m in range(8))
    ok &= all(a[j + 1] > a[j] for j in range(7)) and all(a[m] >= (m + 1) * s[m - 1] for m in range(1, 8))
    for k in ks:
        h1 = class_hist(k, a[:4]); h2 = class_hist(k, [2 ** j for j in range(4)])
        ok &= (h1 == h2) and all(o for _, o in h1); cnt += 1
rec("V7 Liouville-type schedule has the same classes in G_k as the squaring schedule for every k in the family", ok, f"{cnt} (family, k) pairs")
rows = list(csv.reader(open(os.path.join(RES, "t89_complete_family.csv"))))[1:]
ok = True
for r in rows:
    dlt = int(r[3])
    if dlt: ok &= (dlt % int(r[4]) != 0) and all(dlt % k == 0 for k in range(2, int(r[4])))
rec("V7b every differing stage is separated by some degree; differences never divisible by all k", ok)

# ---------- V8: greedy expansions and the algebraic-number consequence ----------
def isqrt_frac(nn, bits): return Fraction(math.isqrt(nn << (2 * bits)), 1 << bits)
def greedy2(x, nterms, cap):
    r = x; a = []
    for _ in range(nterms):
        if r <= 1: break
        aj = 1
        while Fraction(1, 1 << aj) > r - 1: aj += 1          # linear search: own method
        if aj > cap: break
        a.append(aj); r = r / (1 + Fraction(1, 1 << aj))
    return a
bits = 2500
res = {}
for nm, x in (("sqrt2", isqrt_frac(2, bits)), ("phi", (1 + isqrt_frac(5, bits)) / 2)):
    a = greedy2(x, 60, bits // 2 - 100)
    ss = [sum(a[:m]) for m in range(1, len(a) + 1)]
    th = [a[m] / ss[m - 1] for m in range(1, len(a))]
    res[nm] = (max(th[7:]), a[:6], all(a[j + 1] > a[j] for j in range(1, len(a) - 1)))
g = {r[0]: r for r in csv.reader(open(os.path.join(RES, "greedy_theta.csv")))}
agree = all(abs(float(g[nm][3]) - res[nm][0]) < 5e-4 for nm in res)
rec("V8 greedy dyadic expansions of sqrt2, phi: independent recomputation agrees; Theta_m<=1 (m>=8)",
    agree and all(v[0] <= 1.0 and v[2] for v in res.values()), "max Theta: " + ", ".join(f"{k}={v[0]:.4f}" for k, v in res.items()))
# x=2: Fermat schedule, Theta_m = 2^m/(2^m-1) -> 1
a2 = greedy2(Fraction(2), 14, 5000)
rec("V8b greedy expansion of 2 is a_j=2^{j-1}", a2 == [2 ** j for j in range(len(a2))] and len(a2) >= 12)

# ---------- V9: summary consistency ----------
rec("V9 generator summary: all_ok true and every T-flag true",
    summ["all_ok"] and all(summ[k] for k in ("T81_rows_ok", "T82_rows_ok", "T83_ok", "T85_ok", "T86_ok", "T87_ok", "T88_ok", "T89_ok")) and summ["T84"]["identity_holds"])

npass = sum(c["pass"] for c in checks)
out = {"release": "AXA_I_v012", "checks": checks, "passed": npass, "total": len(checks), "seconds": round(time.time() - T0, 1)}
json.dump(out, open(os.path.join(RES, "verification.json"), "w"), indent=1)
print(f"\n{npass}/{len(checks)} PASS  ({out['seconds']} s)")
sys.exit(0 if npass == len(checks) else 1)
