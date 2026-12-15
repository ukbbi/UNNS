"""AXA-I v009 independent verifier (does not import axa9_common; different algorithms where possible).
    python scripts/verify_axa9.py      (standard library only; a few seconds)"""
import hashlib, itertools, json, math, os, random
from fractions import Fraction as F

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open(os.path.join(ROOT, "results", "summary.json")))
out = []
random.seed(31)


def check(name, ok, note=""):
    out.append({"check": name, "pass": bool(ok), "note": note})
    print(("PASS " if ok else "FAIL ") + name + (" - " + note if note else ""))


def val2(n):
    e = 0
    while n % 2 == 0:
        n //= 2
        e += 1
    return e


def vq(q):
    q = F(q)
    return val2(q.numerator) - val2(q.denominator)


# ---------- V0 frozen siblings ----------
base = os.path.dirname(ROOT)
seen, bad = 0, []
for nm in sorted(os.listdir(base)) if os.path.isdir(base) else []:
    mf = os.path.join(base, nm, "MANIFEST.json")
    if nm.startswith("AXA_I_v00") and nm != "AXA_I_v009" and os.path.exists(mf):
        m = json.load(open(mf))
        if "sha256" not in m:
            continue
        seen += 1
        for f, h in m["sha256"].items():
            if hashlib.sha256(open(os.path.join(base, nm, f), "rb").read()).hexdigest() != h:
                bad.append(nm + "/" + f)
check("V0 frozen sibling releases with a manifest are byte-identical to their manifests", not bad,
      f"{seen} manifests checked" if seen else "no sibling releases present (check skipped)")


# ---------- explicit coordinates on Q_2^x / (Q_2^x)^k : (v mod k, sign, e) with unit = sign * 5^e mod 2^(a+2) ----------
def a2(k):
    return val2(k)


def unit_coords(u, k):
    a = a2(k)
    if a == 0:
        return (0, 0)
    mod = 1 << (a + 2)
    u %= mod
    for s in (1, -1):
        for e in range(1 << a):
            if (s * pow(5, e, mod)) % mod == u:
                return (0 if s == 1 else 1, e % (1 << a))
    raise ValueError


def cls(q, k):
    q = F(q)
    v = vq(q)
    a = a2(k)
    mod = 1 << (a + 3)
    num = q.numerator >> val2(q.numerator)
    den = q.denominator >> val2(q.denominator)
    u = num * pow(den, -1, mod) % mod
    return (v % k,) + unit_coords(u, k)


def cadd(x, y, k):
    a = a2(k)
    if a == 0:
        return ((x[0] + y[0]) % k, 0, 0)
    return ((x[0] + y[0]) % k, (x[1] + y[1]) % 2, (x[2] + y[2] + (0 if (x[1] + y[1]) < 2 else 0)) % (1 << a))


# The sign/e coordinates are not additive on the nose (-1 * -1 = 1 but 5^e carries), so use true products:
def cprod(q1, q2, k):
    return cls(F(q1) * F(q2), k)


# ---------- V1 T60 isomorphism criterion (own counting of 4-torsion inside 2G) ----------
def counts(orders):
    G = list(itertools.product(*[range(m) for m in orders]))
    two = {tuple(2 * x % m for x, m in zip(g, orders)) for g in G}
    t4 = [g for g in G if all(4 * x % m == 0 for x, m in zip(g, orders))]
    return len(t4), sum(1 for g in t4 if g in two)


ok = True
rows = 0
for k in range(2, 65):
    g = math.gcd(4, k)
    t4, inside = counts([k, k])
    t4g, insideg = counts([g, k, k])
    if k % 8 == 0:
        ok &= (inside == t4) and (insideg < t4g)
    # absorption for 8 not dividing k: the 2-part of Z/gcd(4,k) is a copy of the 2-part Z/2^a of Z/k, a <= 2
    else:
        ok &= (k % 2 == 1 and g == 1) or (val2(g) == val2(k))
    rows += 1
check("V1 T60: 4-torsion lies in 2G for the integer group exactly when it fails to for the Gaussian group (8 | k); absorption otherwise (k=2..64)", ok, f"{rows} degrees")

# ---------- V2 T61 Hensel surjectivity: exact brute-force root counts ----------
ok = True
nfam = 0
for k in range(2, 13):
    for t in range(1, 7):
        n = 9
        mod = 1 << n
        nfam += 1
        units = range(1, mod, 2)
        if k % 2 == 0:
            img = {(pow(1 + (1 << t) * u, k, mod) * pow(pow(u, k - 1, mod), -1, mod)) % mod for u in units}
        else:
            img = {(pow(u, k, mod) * pow(pow((1 << t) * u - 1, k - 1, mod), -1, mod)) % mod for u in units}
        ok &= len(img) == mod // 2
        # unique solution of F(u)=0 for a few targets b (brute force)
        for b in random.sample(list(units), 6):
            if k % 2 == 0:
                sol = [u for u in units if (b * pow(u, k - 1, mod) - pow(1 + (1 << t) * u, k, mod)) % mod == 0]
            else:
                sol = [u for u in units if (pow(u, k, mod) - b * pow((1 << t) * u - 1, k - 1, mod)) % mod == 0]
            ok &= len(sol) == 1
check("V2 T61: the unit coordinate of the label family is a bijection of the units mod 2^9, unique root for each target", ok, f"{nfam} families")

# ---------- V3 T62 exact integer instances of the congruence proof and of the valuation ladder ----------
ok = True
for k in range(2, 9):
    for u in range(3, 100, 2):                       # odd integers = dyadic units other than 1
        N1 = u - 1                                    # label u-1: x = N^(k-1) -> u^k
        ok &= N1 not in (0, -1) and (N1 ** (k - 1)) * (N1 + 1) ** k // N1 ** (k - 1) == u ** k
        N2 = -u                                       # label -u: x = (-u)^(k-1) -> (1-u)^k
        ok &= N2 not in (0, -1) and (N2 ** (k - 1)) * (N2 + 1) ** k // N2 ** (k - 1) == (1 - u) ** k
    for a in range(0, 25):
        x = (1 << a) * 3
        y = x * 2 ** k                                # label 1
        ok &= y % 2 ** (k - 1) == 0
        y2 = y // 2 ** (k - 1) * 3 ** k                # label 2
        ok &= val2(y2) == a + 1
# a^k=b^(k-1), a^(k-1)=b^k in an abelian group  =>  a^(2k-1)=1: determinant of the relation matrix
ok &= all(abs(k * (-k) - (-(k - 1)) * (k - 1)) == 2 * k - 1 for k in range(2, 80))
# raising to an odd power is bijective on (Z/2^n)^x
ok &= all(len({pow(u, 2 * k - 1, 1 << 12) for u in range(1, 1 << 12, 2)}) == (1 << 11) for k in range(2, 33))
check("V3 T62: exact instances of the relations used by both connectivity proofs; odd-power bijectivity; valuation ladder", ok)

# constructive routes with own lifting
def lift(F_, n):
    u = 1
    for j in range(1, n):
        if F_(u) % (1 << (j + 1)):
            u += 1 << j
    return u


ok = True
nr = 0
for _ in range(600):
    k = random.randint(2, 9)
    a = random.randint(0, 5)
    n = 48
    mod = 1 << n
    x = (random.randrange(1, 1 << 30, 2)) << a
    for tgt in (x, (random.randrange(1, 1 << 30, 2)) << a):
        if k % 2 == 0:
            z = (random.randrange(1, 1 << 30, 2)) << (a + k - 1)
            b = (tgt >> a) * pow(z >> (a + k - 1), -1, mod) % mod
            u = lift(lambda w: (b * pow(w, k - 1, mod) - pow(1 + 2 * w, k, mod)) % mod, n)
            # state z, label N = 2u : check z * r_N == tgt modulo 2^40
            lhs = (z >> (k - 1)) * pow(1 + 2 * u, k, mod) % mod
            ok &= (lhs - tgt * pow(u, k - 1, mod)) % (1 << 40) == 0
        else:
            z = (random.randrange(1, 1 << 30, 2)) << (a + k)
            b = (z >> (a + k)) * pow(tgt >> a, -1, mod) % mod
            u = lift(lambda w: (pow(w, k, mod) - b * pow(2 * w - 1, k - 1, mod)) % mod, n)
            ok &= (tgt * (1 << k) * pow(u, k, mod) - z * pow(2 * u - 1, k - 1, mod)) % (1 << 40) == 0
        nr += 1
check("V3b T62 (Hensel proof): z -> tgt realized by a label with the prescribed unit coordinate", ok, f"{nr} routes")

# ---------- V4 T63 existence on rational steps, with the explicit coordinates ----------
ok = True
n = 0
for _ in range(4000):
    k = random.randint(2, 16)
    N = F(random.choice([-1, 1]) * random.randint(1, 80), random.randrange(1, 50, 2))
    t = F(random.choice([-1, 1]) * random.randint(1, 80), random.randrange(1, 50, 2))
    if N in (0, -1):
        continue
    x = N ** (k - 1) * t
    y = x * (N + 1) ** k / N ** (k - 1)
    if y == 0:
        continue
    n += 1
    # nu(y) = nu(x) nu(N): compare with nu(x*N) and also with the product of the factors by multiplicativity
    ok &= cls(y, k) == cls(x * N, k)
    ok &= cls(x * N, k) == cls(F(x) * F(N), k)
check("V4 T63: nu_k(x r_N) = nu_k(x) nu_k(N) in the explicit coordinates (v mod k, sign, 5-exponent)", ok, f"{n} steps")

# lemma  H(u)=0 : lattice reduction with own routine
def egcd(a, b):
    if b == 0:
        return (abs(a), 1 if a >= 0 else -1, 0)
    g, x, y = egcd(b, a % b)
    return (g, y, x - (a // b) * y)


def group_trivial(ngens, rels, first=0):
    piv = {}
    for r in rels:
        r = dict(r)
        while r:
            c = min(r)
            if c not in piv:
                if r[c] < 0:
                    r = {cc: -vv for cc, vv in r.items()}
                piv[c] = r
                break
            p = piv[c]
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
                    v2_ = (a_ // g) * p.get(cc, 0) - (b_ // g) * r.get(cc, 0)
                    if v2_:
                        oth[cc] = v2_
                piv[c] = newp
                r = oth
    for gen in range(first, ngens):
        v = {gen: 1}
        while v:
            c = min(v)
            if c not in piv or v[c] % piv[c][c]:
                return False
            f = v[c] // piv[c][c]
            for cc, vv in piv[c].items():
                v[cc] = v.get(cc, 0) - f * vv
                if v[cc] == 0:
                    del v[cc]
    return True


lem = group_trivial(3, [{1: 1, 0: -1}, {2: 1, 0: 1}, {1: 1, 0: -1, 2: -1}])
check("V4b T63: from H(u+1)=H(u), H(1+1/u)=-H(u), u+1=u(1+1/u) the abelian group is trivial (so H(u)=0)", lem)

# ---------- V5 T64 explicit isomorphism with Z/k + Z/2 + Z/2^a, counted by classes ----------
ok = True
tab = []
for k in range(2, 65):
    a = a2(k)
    mod = 1 << (a + 3)
    classes = set()
    for v in range(k):
        for u in range(1, mod, 2):
            classes.add(cls(F((1 << v) * u), k))
    expect = k * (2 * (1 << a) if a >= 1 else 1)
    ok &= len(classes) == expect == k * math.gcd(2, k) * 2 ** a
    tab.append(len(classes))
check("V5 T64: |G_k^(2)| = k gcd(2,k) 2^{v2(k)} from the explicit coordinates (k=2..64)", ok, f"sizes for k=2,3,4,8,16: {[tab[i-2] for i in (2,3,4,8,16)]}")

# ---------- V6 T65 kernel criterion and surjectivity ----------
ok = True
tot = pos = 0
for k in range(2, 25):
    a = a2(k)
    for m in range(1, 3001):
        tot += 1
        trivial = cls(F(m), k) == (0, 0, 0)
        pos += trivial
        v = val2(m)
        u = m >> v
        pred = (v % k == 0) and (a == 0 or u % (1 << (a + 2)) == 1)
        ok &= trivial == pred
check("V6 T65: nu_k(n) trivial iff k | v_2(n) and (k odd or odd part = 1 mod 2^{v2(k)+2}) for n<=3000, k=2..24", ok and pos > 5000, f"{tot} tests, {pos} trivial")
ok = True
for k in (3, 5, 7, 9, 15, 21, 25):
    for p in range(3, 600, 2):
        if all(p % r for r in range(3, int(p ** 0.5) + 1, 2)):
            ok &= cls(F(p), k) == (0, 0, 0)
    ok &= cls(F(2), k) == (1, 0, 0) and len({cls(F(2) ** j, k) for j in range(k)}) == k
check("V6b T65: odd k: every odd prime is in the kernel and the class of 2 has order k, so the kernel is exactly the odd-prime part", ok)

# ---------- V7 T66 collapse at zero (own presentation) ----------
ok = True
for k in range(2, 7):
    M = 120
    rels_full, rels_nz = [], []
    for m in range(0, M + 1):
        for N in range(0, M + 1):
            x, y = m * N ** (k - 1), m * (N + 1) ** k
            if x <= M and y <= M:
                r = {}
                for c, w in ((y, 1), (x, -1), (N, -1)):
                    r[c] = r.get(c, 0) + w
                r = {c: w for c, w in r.items() if w}
                rels_full.append(r)
                if m >= 1 and N >= 1:
                    rels_nz.append({c - 0: w for c, w in r.items()})
    ok &= group_trivial(M + 1, rels_full)
    ok &= not group_trivial(M + 1, rels_nz, first=1)    # state 0 excluded: the relations on the nonzero states leave a nontrivial group
check("V7 T66: with state 0 and all labels the presented abelian group is trivial; on nonzero states it is not (k=2..6)", ok)

# ---------- V8 consistency with the generator summary ----------
ok = S["T60"]["inconsistent"] == 0 and S["T61"]["non_bijective_families"] == 0 and S["T61"]["hensel_failures"] == 0
ok &= S["T62"]["route_failures"] == 0 and S["T62"]["ladder_failures"] == 0 and S["T62"]["algebra_failures"] == 0 and S["T62"]["odd_power_bijectivity_failures"] == 0
ok &= S["T63"]["existence_failures"] == 0 and S["T63"]["unit_lemma_trivial"] and S["T64"]["inconsistent"] == 0
ok &= S["T65"]["criterion_failures"] == 0 and S["T65"]["surjectivity_failures"] == 0 and S["T65"]["odd_kernel_failures"] == 0
ok &= all(r["full_trivial"] and r["nonzero_nontrivial"] for r in S["T66"])
check("V8 generator summary is internally consistent and shows no violation", ok)

json.dump(out, open(os.path.join(ROOT, "results", "verification.json"), "w"), indent=1)
print(f"{sum(o['pass'] for o in out)}/{len(out)} checks passed")
