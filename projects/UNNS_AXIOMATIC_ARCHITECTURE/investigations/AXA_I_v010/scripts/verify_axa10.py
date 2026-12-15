"""AXA-I v010 independent verifier (does not import axa10_common; different algorithms where possible).
    python scripts/verify_axa10.py      (standard library only; well under a minute)"""
import hashlib, itertools, json, math, os, random
from fractions import Fraction as F

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, "results")
S = json.load(open(os.path.join(RES, "summary.json")))
out = []
random.seed(41)


def check(name, ok, note=""):
    out.append({"check": name, "pass": bool(ok), "note": note})
    print(("PASS " if ok else "FAIL ") + name + (" - " + note if note else ""))


# ---------- V0 frozen siblings ----------
base = os.path.dirname(ROOT)
seen, bad = 0, []
for nm in sorted(os.listdir(base)) if os.path.isdir(base) else []:
    mf = os.path.join(base, nm, "MANIFEST.json")
    if nm.startswith("AXA_I_v0") and nm != "AXA_I_v010" and os.path.exists(mf):
        m = json.load(open(mf))
        if "sha256" not in m:
            continue
        seen += 1
        for f_, h in m["sha256"].items():
            p = os.path.join(base, nm, f_)
            if not os.path.exists(p) or hashlib.sha256(open(p, "rb").read()).hexdigest() != h:
                bad.append((nm, f_))
check("V0 frozen sibling releases with a manifest are byte-identical to their manifests", not bad, f"{seen} manifests checked" + (f"; {bad[:3]}" if bad else ""))

# ---------- own integer-lattice routine ----------
def egcd(a, b):
    if b == 0:
        return (abs(a), 1 if a >= 0 else -1, 0)
    g, x, y = egcd(b, a % b)
    return (g, y, x - (a // b) * y)


class Rel:
    def __init__(self):
        self.piv = {}

    def add(self, r):
        r = {c: v for c, v in r.items() if v}
        while r:
            c = min(r)
            if c not in self.piv:
                if r[c] < 0:
                    r = {cc: -vv for cc, vv in r.items()}
                self.piv[c] = r
                return
            p = self.piv[c]
            a_, b_ = r[c], p[c]
            if a_ % b_ == 0:
                f = a_ // b_
                for cc, vv in p.items():
                    r[cc] = r.get(cc, 0) - f * vv
                    if r[cc] == 0:
                        del r[cc]
            else:
                g, xx, yy = egcd(b_, a_)
                newp, oth = {}, {}
                for cc in set(p) | set(r):
                    v1 = xx * p.get(cc, 0) + yy * r.get(cc, 0)
                    if v1:
                        newp[cc] = v1
                    v2 = (a_ // g) * p.get(cc, 0) - (b_ // g) * r.get(cc, 0)
                    if v2:
                        oth[cc] = v2
                self.piv[c] = newp
                r = oth

    def has(self, v):
        v = {c: x for c, x in v.items() if x}
        while v:
            c = min(v)
            if c not in self.piv or v[c] % self.piv[c][c]:
                return False
            f = v[c] // self.piv[c][c]
            for cc, vv in self.piv[c].items():
                v[cc] = v.get(cc, 0) - f * vv
                if v[cc] == 0:
                    del v[cc]
        return True


def factor(n):
    f, d = {}, 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


# ---------- V1 T67/T68: signed integers ----------
ok, n = True, 0
for k in range(2, 10):
    for _ in range(600):
        N = random.choice([q for q in range(-80, 81) if q not in (0, -1)])
        m = random.choice([q for q in range(-40, 41) if q])
        x = m * N ** (k - 1)
        y = F(x * (N + 1) ** k, N ** (k - 1))
        assert y.denominator == 1
        y = int(y)
        if y == 0:
            continue
        def cl(z):
            return (z > 0, {p: e % k for p, e in factor(abs(z)).items() if e % k})
        cx, cn, cy = cl(x), cl(N), cl(y)
        prod = {}
        for d_ in (cx[1], cn[1]):
            for p, e in d_.items():
                prod[p] = (prod.get(p, 0) + e) % k
        prod = {p: e for p, e in prod.items() if e}
        n += 1
        ok &= (cx[0] == cn[0]) == cy[0] and prod == cy[1]
check("V1 T67/T68: the class (sign, v_p mod k for all p) multiplies along every nesting edge, negative states and labels included", ok, f"{n} edges")

ok = all(F(N + 1, N) > 0 for N in range(-1500, 1501) if N not in (0, -1))
ok &= all(F(n_) == math.prod(F(j + 1, j) for j in range(1, n_)) for n_ in range(1, 300))
ok &= all(F(2 ** (k - 1) * (-1 + 1) ** 0 * (-1) ** k, (-2) ** (k - 1)) == -1 for k in range(2, 30))
check("V1b T68: (N+1)/N > 0 for all admissible integer labels; telescoping gives every positive integer; 2^(k-1) |_k (-2) = -1", ok)

ok = True
note = []
for row in S["T68_windows"]:
    k, M = row["k"], row["M"]
    L = Rel()
    sign_ok = True
    for N in range(-M, M + 1):
        if N in (0, -1) or abs(N) ** (k - 1) > M:
            continue
        for m in range(-(M // abs(N) ** (k - 1)), M // abs(N) ** (k - 1) + 1):
            if m == 0:
                continue
            x, y = m * N ** (k - 1), m * (N + 1) ** k
            if abs(x) <= M and abs(y) <= M and y != 0:
                L.add({y: 1, x: -1, N: -1})
                sx, sn, sy = int(x < 0), int(N < 0), int(y < 0)
                sign_ok &= (sx + sn - sy) % 2 == 0
    n0 = row["n0"]
    ok &= all(L.has({q: k}) for q in range(2, n0 + 1))
    ok &= L.has({-1: 2}) and sign_ok
    ok &= all(L.has({-q: 1, q: -1, -1: -1}) for q in range(2, row["n1"] + 1))
    note.append(f"k={k}:n0={n0}")
check("V1c T68 windows (own lattice): k*e_n=0 up to n0, 2*e_{-1}=0, e_{-n}=e_n+e_{-1} up to n1; the sign character satisfies every window relation", ok, ", ".join(note))

# ---------- V2 T69 certificate, own relation list ----------
cert = json.load(open(os.path.join(RES, "t69_certificates.json")))
ok = True
for k in range(2, 61):
    # generators: a=[N] b=[N+1] c=[2N] d=[2N+1] e=[2N+2] f=[-N-1] g=[-N] h=[-2N-1] i=[-2N] j=[-2N-2] t=[2] m=[-1]
    G = dict(zip("abcdefghijtm", range(12)))
    R = []
    for (lab, nxt) in (("a", "b"), ("f", "g"), ("c", "d"), ("h", "i"), ("d", "e"), ("j", "h")):
        R.append({G[lab]: k - 1, G[nxt]: -k})
    for (lhs, s1, s2) in (("c", "t", "a"), ("e", "t", "b"), ("f", "m", "b"), ("g", "m", "a"), ("h", "m", "d"), ("i", "m", "c"), ("j", "m", "e")):
        R.append({G[lhs]: 1, G[s1]: -1, G[s2]: -1})
    R.append({G["t"]: 1})
    R.append({G["m"]: 1})
    tot = {}
    for i, c in cert[str(k)].items():
        for g_, v in R[int(i)].items():
            tot[g_] = tot.get(g_, 0) + c * v
    ok &= {g_: v for g_, v in tot.items() if v} == {G["a"]: 1}
check("V2 T69: for k=2..60 the explicit integer combination of the proof's relations equals [N] (so [N]=0 once all classes are invertible)", ok)

# lemma H(u)=0 (units) with own lattice: generators H(u), H(u+1), H(1+1/u)
L = Rel()
L.add({1: 1, 0: -1})          # H(u+1) = H(u)
L.add({2: 1, 0: 1})           # H(1+1/u) = H(1/u) = -H(u)
L.add({1: 1, 0: -1, 2: -1})   # H(u+1) = H(u) + H(1+1/u)
check("V2b T69: the unit lemma H(u+1)=H(u), H(1+1/u)=-H(u), u+1=u(1+1/u) forces H(u)=0 (lattice)", L.has({0: 1}) and L.has({1: 1}) and L.has({2: 1}))

# ---------- V3 T70 exhaustive surjectivity of the unit equation ----------
ok, tot = True, 0
for p, n in ((2, 6), (3, 4), (5, 3), (7, 2), (11, 2), (13, 2)):
    P = p ** n
    U = [u for u in range(P) if u % p]
    for k in range(2, 8):
        for (t, s) in ((1, 1), (2, 1), (1, 3)):
            vals = set()
            for u in U:
                A = (p ** t * u - 1) % P
                Ai = pow(A, -(k - 1), P)
                num_u = pow(u, k, P)
                for w in U:
                    vals.add(num_u * pow(1 + p ** s * w, k, P) * Ai * pow(w, -(k - 1), P) % P)
            tot += 1
            ok &= vals == set(U)
check("V3 T70: u^k(1+p^s w)^k / ((p^t u-1)^(k-1) w^(k-1)) attains every unit modulo p^n (exhaustive over unit pairs)", ok, f"{tot} (p,k,t,s) cases")

# ramified quadratic rings, exhaustive modulo p^M, own arithmetic
def ring(p, s, t, M):
    P = p ** M
    def mul(x, y):
        return ((x[0] * y[0] + t * x[1] * y[1]) % P, (x[0] * y[1] + x[1] * y[0] + s * x[1] * y[1]) % P)
    def pw(x, e):
        r = (1, 0)
        for _ in range(e):
            r = mul(r, x)
        return r
    def nrm(x):
        return x[0] * x[0] + s * x[0] * x[1] - t * x[1] * x[1]
    def inv(x):
        ni = pow(nrm(x) % P, -1, P)
        return (((x[0] + s * x[1]) * ni) % P, (-x[1] * ni) % P)
    return P, mul, pw, nrm, inv


ok, tot = True, 0
for (p, s_, t_, pi, M) in ((2, 0, -1, (1, 1), 3), (2, 0, 2, (0, 1), 3), (2, 0, -2, (0, 1), 3), (3, 0, 3, (0, 1), 2), (3, -1, -1, (1, -1), 2), (5, 0, 5, (0, 1), 1)):
    P, mul, pw, nrm, inv = ring(p, s_, t_, M)
    U = [(a, b) for a in range(P) for b in range(P) if nrm((a, b)) % p]
    Uset = set(U)
    for k in (2, 3, 4, 5):
        for (t, s) in ((1, 1), (2, 1)):
            vals = set()
            for u in U:
                A = mul(pw(pi, t), u)
                A = ((A[0] - 1) % P, A[1])
                Ai = pw(inv(A), k - 1)
                nu = pw(u, k)
                for w in U:
                    ps = pw(pi, s)
                    pw_ = mul(ps, w)
                    onepw = ((1 + pw_[0]) % P, pw_[1])
                    vals.add(mul(mul(nu, pw(onepw, k)), mul(Ai, pw(inv(w), k - 1))))
            tot += 1
            ok &= vals == Uset
check("V3b T70: the unit equation is onto the units of Z_2[i], Z_2[sqrt2], Z_2[sqrt-2], Z_3[sqrt3], Z_3[zeta3], Z_5[sqrt5] modulo p^M (exhaustive)", ok, f"{tot} cases")

ok = True
for p in (2, 3, 5, 7):
    for k in range(2, 10):
        for N in range(1, 300):
            def v(z):
                e = 0
                while z % p == 0:
                    z //= p
                    e += 1
                return e
            r = F((N + 1) ** k, N ** (k - 1))
            real = v(r.numerator) - v(r.denominator)
            ok &= (real >= 0 and real % k == 0) or (real < 0 and real % (k - 1) == 0)
            ok &= not (0 < real < k)
check("V3c T70: a single step changes the valuation by 0, k, 2k, ... or by a negative multiple of k-1; an increment of exactly 1 is impossible (exact)", ok)

# ---------- V4 T71 index of k-th powers, own brute force with a larger modulus ----------
def index_for(p, s, t, M, k):
    P, mul, pw, nrm, inv = ring(p, s, t, M)
    U = [(a, b) for a in range(P) for b in range(P) if nrm((a, b)) % p]
    return len(U) // len({pw(u, k) for u in U})


QF = {"Q_2(i)": (2, 0, -1, 4), "Q_2(sqrt2)": (2, 0, 2, 2), "Q_2(sqrt-2)": (2, 0, -2, 2), "Q_2(zeta3)": (2, -1, -1, 6),
      "Q_3(sqrt3)": (3, 0, 3, 2), "Q_3(zeta3)": (3, -1, -1, 6), "Q_5(sqrt5)": (5, 0, 5, 4), "Q_7(sqrt7)": (7, 0, 7, 6)}
ok, nrows = True, 0
idx2 = {}
for nm, (p, s_, t_, m) in QF.items():
    for k in (2, 3, 4, 5, 6, 8, 9, 12, 16):
        a = 0
        while k % p ** (a + 1) == 0:
            a += 1
        if p ** (2 * (a + 3)) > 30000:
            continue
        ix = index_for(p, s_, t_, a + 3, k)
        ok &= ix == math.gcd(k, m) * p ** (2 * a)
        idx2[(nm, k)] = ix
        nrows += 1
for p in (3, 5, 7, 11, 13):
    for k in range(2, 25):
        a = 0
        while k % p ** (a + 1) == 0:
            a += 1
        P = p ** (a + 3)
        U = [u for u in range(P) if u % p]
        ok &= len(U) // len({pow(u, k, P) for u in U}) == math.gcd(k, p - 1) * p ** a
        nrows += 1
for k in range(2, 25):
    a = 0
    while k % 2 ** (a + 1) == 0:
        a += 1
    P = 2 ** (a + 4)
    U = [u for u in range(P) if u % 2]
    ok &= len(U) // len({pow(u, k, P) for u in U}) == math.gcd(k, 2) * 2 ** a
    nrows += 1
check("V4 T71: [U:U^k] = gcd(k,|mu|) p^(a d) from a second brute-force with a larger modulus (quadratic fields, Q_2, odd Q_p)", ok, f"{nrows} (field, k) cases")

ok = True
for k in (2, 3, 4, 5, 6, 8, 12, 16):
    if ("Q_2(i)", k) in idx2 and ("Q_2(sqrt2)", k) in idx2:
        ratio = idx2[("Q_2(i)", k)] // idx2[("Q_2(sqrt2)", k)]
        ok &= (ratio == 2) == (k % 4 == 0) and (ratio in (1, 2))
        ok &= idx2[("Q_2(sqrt2)", k)] == idx2[("Q_2(sqrt-2)", k)]
check("V4b T72: |G_k(Q_2(i))| = 2 |G_k(Q_2(sqrt2))| exactly when 4 | k; Q_2(sqrt2) and Q_2(sqrt-2) always agree", ok)

# ---------- V5 Gaussian determinant certificate (own factorization over exact complex division) ----------
cj = json.load(open(os.path.join(RES, "gaussian_determinant_certificate.json")))
PR = [tuple(p) for p in cj["primes"]]


def cdiv(z, w):
    n = w[0] ** 2 + w[1] ** 2
    re, im = z[0] * w[0] + z[1] * w[1], z[1] * w[0] - z[0] * w[1]
    return (re // n, im // n) if re % n == 0 and im % n == 0 else None


def coords(z):
    e = []
    for pr in PR:
        c = 0
        while True:
            q = cdiv(z, pr)
            if q is None:
                break
            z, c = q, c + 1
        e.append(c)
    units = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    return e + [units.index(z)] if z in units else None


def det(M):
    n = len(M)
    A = [[F(x) for x in r] for r in M]
    d = F(1)
    for i in range(n):
        piv = next((r for r in range(i, n) if A[r][i] != 0), None)
        if piv is None:
            return 0
        if piv != i:
            A[i], A[piv] = A[piv], A[i]
            d = -d
        d *= A[i][i]
        for r in range(i + 1, n):
            f = A[r][i] / A[i][i]
            for c in range(i, n):
                A[r][c] -= f * A[i][c]
    return int(d)


ok, g = True, 0
for mino in cj["minors"]:
    rows = []
    for N in mino["labels"]:
        N = tuple(N)
        ok &= N not in ((0, 0), (-1, 0))
        c1, c0 = coords((N[0] + 1, N[1])), coords(N)
        ok &= c1 is not None and c0 is not None
        rows.append([c1[i] - c0[i] for i in range(len(PR) + 1)])
        rows[-1][-1] %= 4
    d = abs(det(rows))
    ok &= d == mino["det"]
    g = math.gcd(g, d)
check("V5 Gaussian: the subgroup generated by (N+1)/N and 4*e_i contains every listed Gaussian prime and i (gcd of certified 19x19 minors = 1)", ok and g == 1, f"{len(cj['minors'])} minors, gcd {g}, {len(PR)} primes + unit")

# ---------- V6 T73 collapse with own presentation ----------
ok = True
for n in (6, 7, 8, 9, 10, 12):
    for k in range(2, 6):
        L = Rel()
        zero = set()
        for m in range(n):
            for N in range(n):
                x, y = m * pow(N, k - 1) % n, m * pow(N + 1, k) % n
                rr = {}
                for c_, w_ in ((y, 1), (x, -1), (N, -1)):
                    rr[c_] = rr.get(c_, 0) + w_
                L.add(rr)
                if x == 0 and N == 0:
                    zero.add(y)
        ok &= all(L.has({g_: 1}) for g_ in range(n)) and zero == set(range(n))
check("V6 T73: for Z/n, n in 6..12 and k=2..5: abelian presentation trivial, and the relations (0,0,m) (e_m = e_0 e_0 for every state m) are present", ok)

# ---------- V7 summary consistency ----------
ok = S["T67_T68_edges"]["failures"] == 0 and S["T68_J_Z"] == {"nonpositive_ratios": 0, "telescoping_failures": 0, "minus_one_edge_failures": 0}
ok &= S["T69"]["certificate_failures"] == 0 and S["T70"]["Zp_failures"] == 0 and S["T70"]["ramified_failures"] == 0 and S["T70"]["increment_failures"] == 0
ok &= S["T71"]["mismatches"] == 0 and S["T72"]["criterion_failures"] == 0 and S["Gaussian_J"]["gcd"] == 1 and S["T73"]["all_ok"] and S["T73"]["control_without_zero_nontrivial"]
check("V7 generator summary is internally consistent and shows no violation", ok)

json.dump(out, open(os.path.join(RES, "verification.json"), "w"), indent=1)
print(f"{sum(o['pass'] for o in out)}/{len(out)} checks passed")
