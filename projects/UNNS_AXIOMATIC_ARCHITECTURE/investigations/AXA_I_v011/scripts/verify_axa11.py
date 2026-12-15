"""AXA-I v011 independent verifier (does not import axa11_common; separate algorithms where possible).
    python scripts/verify_axa11.py      (standard library only)"""
import cmath, csv, hashlib, itertools, json, math, os, random
from fractions import Fraction as F

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, "results")
S = json.load(open(os.path.join(RES, "summary.json")))
out = []
random.seed(77)


def check(name, ok, note=""):
    out.append({"check": name, "pass": bool(ok), "note": note})
    print(("PASS " if ok else "FAIL ") + name + (" - " + note if note else ""))


def ipow_root(n, k):          # floor k-th root by bisection on bit length (independent of generator's Newton)
    lo, hi = 0, 1 << (n.bit_length() // k + 1)
    while lo < hi:
        mid = (lo + hi + 1) >> 1
        if mid ** k <= n:
            lo = mid
        else:
            hi = mid - 1
    return lo


def v2(n):
    c = 0
    while n % 2 == 0:
        n //= 2
        c += 1
    return c


# ---------- V0 frozen siblings ----------
base = os.path.dirname(ROOT)
seen, bad = 0, []
for nm in sorted(os.listdir(base)) if os.path.isdir(base) else []:
    mf = os.path.join(base, nm, "MANIFEST.json")
    if nm.startswith("AXA_I_v0") and nm != "AXA_I_v011" and os.path.exists(mf):
        m = json.load(open(mf))
        if "sha256" not in m:
            continue
        seen += 1
        for f_, h in m["sha256"].items():
            p = os.path.join(base, nm, f_)
            if not os.path.exists(p) or hashlib.sha256(open(p, "rb").read()).hexdigest() != h:
                bad.append((nm, f_))
check("V0 frozen sibling releases with a manifest are byte-identical to their manifests", not bad, f"{seen} manifests checked" + (f"; {bad[:3]}" if bad else ""))

# ---------- V1 Liouville schedule (own recurrence with explicit integers) ----------
N = [2]
A = [2]
for m in range(1, 6):
    N.append(A[m - 1] ** (m + 3))
    A.append(A[m - 1] * N[m])
exps = [n.bit_length() - 1 for n in N]
ok = exps[:4] == [1, 4, 25, 180] and exps[4] == 1470 and exps[5] == 13440 and all(1 << e == n for e, n in zip(exps, N))
review_list = [1, 8, 45, 324]
check("V1 recursion N_{m+1}=A_m^{m+3}, N_1=2 gives exponents 1,4,25,180,1470,13440 (the review's list 2,256,2^45,2^324 is inconsistent with it)", ok and exps[:4] != review_list, str(exps))
B = [1]
for n in N:
    B.append(B[-1] * (n + 1))
Aall = [1] + A
cop = all(math.gcd(B[m], Aall[m]) == 1 for m in range(1, 7))
dbl = all(N[j + 1] >= 2 * N[j] for j in range(5))
Qs = [F(B[m], Aall[m]) for m in range(1, 7)]
inc = all(Qs[i + 1] > Qs[i] for i in range(5))
sumrecip = sum(F(1, n) for n in N)
# rigorous chain for m<=5: 0 < L-Q_m <= 3 * sum_{j>m} 1/N_j <= 6/N_{m+1} < A_m^{-m}   (L<e<3, tail<=2/N_{m+1})
chain = all(6 * Aall[m] ** m < N[m] for m in range(1, 6)) and sumrecip < 1
check("V1 B_m, A_m coprime; N_{j+1}>=2N_j; Q_m increasing; 6 A_m^m < N_{m+1}=A_m^{m+3}; sum 1/N_j<1 (so L<e<3 and 0<L-Q_m<A_m^{-m})", cop and dbl and inc and chain, "m<=5")
# s_m = (m+3)!/24
s_m = [math.factorial(m + 3) // 24 for m in range(1, 7)]
check("V1b s_m = log2 A_m = (m+3)!/24 and s_{m+1}=(m+4)s_m", [a.bit_length() - 1 for a in A] == s_m and all(s_m[i + 1] == (i + 5) * s_m[i] for i in range(5)), str(s_m))
# general Lemma on random dyadic schedules: reduced denominator 2^{s_m}, tail <= 2/N_{m+1}, 0<Q_{m+1}-Q_m
lem = True
for _ in range(300):
    a = sorted(random.sample(range(1, 60), 6))
    Ns = [1 << x for x in a]
    for m in range(1, 5):
        Bm, Am = 1, 1
        for n in Ns[:m]:
            Bm *= n + 1
            Am *= n
        tail = sum(F(1, n) for n in Ns[m:])
        lem &= math.gcd(Bm, Am) == 1 and tail <= F(2, Ns[m]) and v2(Am) == sum(a[:m])
check("V1c lemma (random strictly increasing dyadic schedules): B_m odd so Q_m=B_m/2^{s_m} is reduced; tail sum <= 2/N_{m+1}", lem, "300 schedules x 4 prefixes")
# Liouville criterion: approximation exponent from actual difference
expo = []
for m in range(1, 5):
    d = Qs[m] - Qs[m - 1]
    expo.append((d.denominator.bit_length() - d.numerator.bit_length()) / s_m[m - 1])
check("V1d actual approximation exponent log(1/(Q_{m+1}-Q_m))/log A_m is about m+3 (m=1..4)", all(m + 2.9 < expo[m - 1] < m + 3.1 for m in range(1, 5)), str([round(e, 2) for e in expo]))

# ---------- V2 history realization (own padding rule, explicit divisibility, minimality) ----------
def hist(k, es):
    x, s, res = 1, 0, []
    for a in es:
        need = (k - 1) * a
        extra = max(0, -(-(need - v2(x)) // k))
        x <<= k * extra
        s += extra
        Nn = 1 << a
        assert x % (Nn ** (k - 1)) == 0
        if extra:
            assert (x >> k) % (Nn ** (k - 1)) != 0          # minimality of padding
        x = x * (Nn + 1) ** k // Nn ** (k - 1)
        res.append((s, x))
    return res


h_ok = True
for k, mm in [(2, 5), (3, 5), (4, 4), (5, 4)]:
    for m, (s, x) in enumerate(hist(k, exps[:mm]), 1):
        Am = Aall[m]
        h_ok &= F(x, (1 << (k * s)) * Am) == Qs[m - 1] ** k
        h_ok &= v2(x) % k == s_m[m - 1] % k and (x >> v2(x)) == B[m] ** k
check("V2 admissible positive-integer histories (k=2..5): x_m/(2^{ks_m}A_m)=Q_m^k exactly; class of x_m in G_k is (s_m mod k) e_2 (odd part = B_m^k)", h_ok)
check("V2b generator history-realization table agrees (all rows ok)", S["T77_history_realization_ok"] and all(r[5] == "1" and r[6] == "1" for r in list(csv.reader(open(os.path.join(RES, "t77_history_realization.csv"))))[1:]))

# ---------- V3 greedy dyadic expansions ----------
PI = "3.14159265358979323846264338327950288419716939937510"
E = "2.71828182845904523536028747135266249775724709369995"
R2 = "1.41421356237309504880168872420969807856967187537694"


def frac(sd):
    a, b = sd.split(".")
    return F(int(a + b), 10 ** len(b))


def greedy2(x, n):
    num, den = x.numerator, x.denominator           # r = num/den
    out = []
    for _ in range(n):
        a = 1
        while (2 ** a + 1) * den > 2 ** a * num:     # 1+2^-a > r
            a += 1
        out.append(a)
        num, den = num * 2 ** a, den * (2 ** a + 1)
    return out


gen = {}
for r in list(csv.reader(open(os.path.join(RES, "t78_greedy_expansions.csv"))))[1:]:
    gen.setdefault(r[0], []).append(int(r[2]))
g_ok = True
for nm, ds in [("pi", PI), ("e", E), ("sqrt2", R2)]:
    mine = greedy2(frac(ds), 30)
    g_ok &= mine == gen[nm][:30]
    g_ok &= all(mine[j + 1] > mine[j] for j in range(29) if mine[j] >= 2)
g_ok &= greedy2(F(7, 3), 30) == gen["7/3"][:30] and greedy2(F(10), 30) == gen["10"][:30]
check("V3 greedy dyadic product expansions of pi, e, sqrt2 (from 50-digit strings), 7/3, 10: first 30 terms equal the generator's; strictly increasing once a_j>=2", g_ok)
# realized histories for pi,e,10 with own builder
rh = True
for nm, x in [("pi", frac(PI)), ("e", frac(E)), ("10", F(10))]:
    a = greedy2(x, 20)
    for k in (2, 3):
        H = hist(k, a)
        Am, Qm = 1, F(1)
        for j in range(20):
            Am *= 1 << a[j]
            Qm *= 1 + F(1, 1 << a[j])
            s, st = H[j]
            rh &= F(st, (1 << (k * s)) * Am) == Qm ** k
        rh &= abs(Qm - x) < x * F(1, 1 << a[-1])
check("V3b the expansions are realized by admissible histories: normalized state = Q_m^k and Q_m -> x (|Q_20-x| < x 2^{-a_20}), x in {pi,e,10}, k=2,3", rh)

# ---------- V4 exact schedules ----------
ex_ok = True
for x in (F(1, 2), F(1, 3), F(1, 5), F(2, 7), F(1, 10)):
    q = F(1)
    for m in range(1, 9):
        q *= 1 + x ** (1 << (m - 1))
        ex_ok &= q == (1 - x ** (1 << m)) / (1 - x)
check("V4 prod_{j<m}(1+x^{2^j}) = (1-x^{2^m})/(1-x) (x in {1/2,1/3,1/5,2/7,1/10}, m<=8): squaring recurrence N_{j+1}=N_j^2 has limit N/(N-1)", ex_ok)
fm = [3, 5, 17, 257, 65537]
ex2 = all(math.prod(fm[:j]) == fm[j] - 2 for j in range(1, 5))
q, Nn, Ap = F(1), 2, 1
a_ok = True
for m in range(1, 8):
    Ap *= Nn
    q *= 1 + F(1, Nn)
    a_ok &= q == 3 * (1 - F(1, 1 << (1 << (m - 1))))
    Nn = Ap
check("V4b Fermat identity prod_{j<m}F_j = F_m-2 (m<=4) and N_1=2, N_{j+1}=A_j gives Q_m = 3(1-2^{-2^{m-1}}) -> 3 (m<=7)", ex2 and a_ok)
check("V4c generator exact-schedule identities agree", S["T78_squaring_identity_m<=10"] and S["T78_Aj_recurrence_identity_m<=8"] and S["T78_general_square_recurrence_N0_2_3_5_7"] and S["T78_squaring_history_realized_k2_3"])

# ---------- V5 Euler ----------
from decimal import Decimal, getcontext
getcontext().prec = 60
e5 = Decimal(1).exp()
eul = True
for k in range(2, 5):
    prev = Decimal(0)
    for Nn in range(1, 61):
        x0 = Nn ** ((k - 1) * Nn)
        x, ok_ = x0, True
        for _ in range(Nn):
            ok_ &= x % Nn ** (k - 1) == 0
            x = x * (Nn + 1) ** k // Nn ** (k - 1)
        val = (Decimal(Nn + 1) / Decimal(Nn)) ** (k * Nn)
        eul &= ok_ and x == (Nn + 1) ** (k * Nn) and val > prev and 0 < e5 ** k - val < k * e5 ** k / Nn
        prev = val
check("V5 repeated-label words (N copies of label N from N^{(k-1)N}) are admissible; rho/N^N=(1+1/N)^{kN} increases to e^k with gap < k e^k / N (k=2..4, N<=60)", eul)

# ---------- V6 polynomial independence: witness certificates ----------
irr = [lambda n: n, lambda n: n + 1, lambda n: n - 1, lambda n: n * n + 1, lambda n: n * n - 2, lambda n: n * n - n + 1]
pw = True
tot = 0
for k, nirr in [(2, 6), (3, 5), (4, 4), (5, 4), (6, 3)]:
    for ex in itertools.product(range(k), repeat=nirr):
        if not any(ex):
            continue
        found = False
        for n in range(2, 400):
            v = 1
            for f_, e_ in zip(irr[:nirr], ex):
                v *= f_(n) ** e_
            if ipow_root(v, k) ** k != v:
                found = True
                break
        pw &= found
        tot += 1
check("V6 T75: every nonzero exponent vector in [0,k)^m gives a polynomial that is not a k-th power (explicit integer witness n<400): classes of t, t+1, t-1, t^2+1 (, t^2-2, t^2-t+1) independent of order k", pw, f"{tot} vectors")

# ---------- V7 real multipliers and closed fields ----------
def rr(Nx, k):
    return (Nx + 1) ** k / Nx ** (k - 1)


rv = True
for k in range(2, 10):
    # AM-GM: (N+1)^k >= k^k N^{k-1}/(k-1)^{k-1} for N>0 with equality at N=k-1 (exact on rationals)
    mn = F(k ** k, (k - 1) ** (k - 1))
    for Nx in [F(1, 7), F(1, 2), F(1), F(3, 2), F(k - 1), F(k), F(10 * k), F(1, 100)]:
        val = F((Nx + 1) ** k) / Nx ** (k - 1) if True else None
        rv &= val >= mn and (val == mn) == (Nx == k - 1)
    # IVT certificates (exact signs) for negative multipliers on (-1,0): r(-1+eps)<y<... for y<0 (even k) or y>0/<0 (odd k)
    def exact_r(Nx):
        return F((Nx + 1) ** k) / Nx ** (k - 1)

    def ivt(y, lo, hi):
        f_lo, f_hi = exact_r(lo) - y, exact_r(hi) - y
        return (f_lo > 0) != (f_hi > 0)

    for y in (F(-1, 10 ** 6), F(-1, 100), F(-1), F(-50), F(-10 ** 6)):
        rv &= ivt(y, F(-1) + F(1, 10 ** 12), F(-1, 10 ** 12)) if k % 2 == 0 else ivt(y, F(-10 ** 9), F(-1) - F(1, 10 ** 12))
    if k % 2:
        for y in (F(1, 10 ** 6), F(1, 100), F(1, 2), F(1), F(50), F(10 ** 6)):
            rv &= ivt(y, F(-1) + F(1, 10 ** 12), F(-1, 10 ** 12))
    else:
        # even k: no negative-N value is positive, no positive N below the minimum: r_N<0 for N<0
        rv &= all(exact_r(F(-i, 50)) < 0 for i in range(1, 100) if i != 50)
check("V7 real field: r_N >= k^k/(k-1)^{k-1} for N>0 (AM-GM, equality only at N=k-1); even k: r_N<0 for N<0, odd k: negative and positive multipliers cover all of R^x (exact IVT sign certificates), k=2..9", rv)
cl = True
cnt = 0
for k in range(2, 8):
    for _ in range(15):
        c = complex(random.uniform(-4, 4), random.uniform(-4, 4))
        found = 0
        for _ in range(40):
            z = complex(random.uniform(-3, 3), random.uniform(-3, 3))
            for _ in range(200):
                p = (z + 1) ** k - c * z ** (k - 1)
                dp = k * (z + 1) ** (k - 1) - c * (k - 1) * z ** (k - 2)
                if dp == 0:
                    break
                z -= p / dp
            if abs(z) > 1e-6 and abs(z + 1) > 1e-6 and abs((z + 1) ** k / z ** (k - 1) - c) < 1e-9 * max(1, abs(c)):
                found += 1
        cl &= found > 0
        cnt += 1
check("V7b C: for random c != 0 a root N (N!=0,-1) of (N+1)^k = c N^{k-1} exists (Newton certificates), so every state reaches every state in one step", cl, f"{cnt} (k,c) pairs")
check("V7c exact: k=2, c=2: N=i gives (i+1)^2/i = 2", (lambda z: z == 2)((1 + 1j) ** 2 / 1j) or abs((1 + 1j) ** 2 / 1j - 2) < 1e-12)

# ---------- V8 class formula ----------
ok8 = True
for k in range(2, 201):
    mm0 = max(k - 3, 5)
    ok8 &= all((math.factorial(m + 3) // 24) % k == 0 for m in range(mm0, mm0 + 6))
ok8 &= all(S["T80_class_eventually_zero_from_m"][str(k)] <= max(k - 3, 5) for k in range(2, 61))
check("V8 T80: s_m=(m+3)!/24 is divisible by k for m >= max(k-3,5) (k<=200); so the G_k-class of x_m is eventually 0", ok8)

# ---------- V8b indistinguishability ----------
ib = True
for k in range(2, 9):
    sq = [1 << j for j in range(8)]
    ssq = [sum(sq[:m]) for m in range(1, 9)]
    a, s_ = [1], [1]
    for m in range(1, 7):
        want = ssq[m] % k
        nxt = (m + 3) * s_[-1] + k
        nxt += (want - (s_[-1] + nxt)) % k
        a.append(nxt)
        s_.append(s_[-1] + nxt)
    ib &= all(s_[m] % k == ssq[m] % k for m in range(7)) and all(a[m + 1] >= (m + 3) * s_[m] for m in range(6))
    if k <= 4:
        for (sx, xs), (sy, xy) in zip(hist(k, sq[:6]), hist(k, a[:6])):
            ib &= v2(xs) % k == v2(xy) % k and ipow_root(xs >> v2(xs), k) ** k == xs >> v2(xs) and ipow_root(xy >> v2(xy), k) ** k == xy >> v2(xy)
check("V8b T80: for k=2..8 a Liouville-type schedule (a_{m+1} >= (m+3)s_m, transcendental limit by T77) has the same G_k-classes of x_m as the squaring schedule (limit 2, rational): s_m mod k agree for m<=7", ib)

# ---------- V9 summary consistency ----------
check("V9 generator summary: all_ok and no violation", S["all_ok"] and S["T77_schedule"]["s_m_equals_(m+3)!/24_m<=9"] and S["T80_indistinguishable_k2_8_ok"])

json.dump({"checks": out, "all_pass": all(o["pass"] for o in out)}, open(os.path.join(RES, "verification.json"), "w"), indent=1)
print(f"{sum(o['pass'] for o in out)}/{len(out)} checks passed")
