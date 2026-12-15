"""AXA-I v007 independent verifier (does not import axa7_common; different algorithms where possible).
    python scripts/verify_axa7.py      (standard library only; about 1-2 minutes)"""
import csv, hashlib, json, math, os, random, sys
from fractions import Fraction as F
from functools import lru_cache

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open(os.path.join(ROOT, "results", "summary.json")))
out = []
random.seed(11)


def check(name, ok, note=""):
    out.append({"check": name, "pass": bool(ok), "note": note})
    print(("PASS " if ok else "FAIL ") + name + (" - " + note if note else ""))


def r(n, k):
    return F((n + 1) ** k, n ** (k - 1))


def vp(m, p):
    e = 0
    while m % p == 0:
        m //= p
        e += 1
    return e


def primes_of(m):
    ps, p = [], 2
    while p * p <= m:
        if m % p == 0:
            ps.append(p)
            while m % p == 0:
                m //= p
        p += 1
    if m > 1:
        ps.append(m)
    return ps


# ---------- V0 frozen siblings ----------
base = os.path.dirname(ROOT)
seen, bad = 0, []
for nm in sorted(os.listdir(base)) if os.path.isdir(base) else []:
    mf = os.path.join(base, nm, "MANIFEST.json")
    if nm.startswith("AXA_I_v00") and nm != "AXA_I_v007" and os.path.exists(mf):
        m = json.load(open(mf))
        if "sha256" not in m:
            continue
        seen += 1
        for f, h in m["sha256"].items():
            if hashlib.sha256(open(os.path.join(base, nm, f), "rb").read()).hexdigest() != h:
                bad.append(nm + "/" + f)
check("V0 frozen sibling releases with a manifest are byte-identical to their manifests", not bad,
      f"{seen} manifests checked" if seen else "no sibling releases present (check skipped)")


# ---------- V1 T44 (independent census and independent factorization routine) ----------
def contents_up_to(k, bound):
    groups = {}
    stack = [(F(1), 1, ())]
    while stack:
        prod, lo, pref = stack.pop()
        if pref:
            groups.setdefault(prod, []).append(pref)
        for n in range(lo, int(bound / prod) + 2):
            p = prod * r(n, k)
            if p <= bound:
                stack.append((p, n, pref + (n,)))
    return groups


@lru_cache(maxsize=None)
def factorizations(n, lo):
    """sorted tuples of factors >= max(lo,2) with product n, by divisor recursion"""
    res = []
    if n == 1:
        return [()]
    for d in range(max(lo, 2), n + 1):
        if d * d > n:
            res.append((n,)) if n >= max(lo, 2) else None
            break
        if n % d == 0:
            res += [(d,) + t for t in factorizations(n // d, d)]
    return res


def product_fibre(A, B):
    res = []
    for t in factorizations(A, 2):
        b = 1
        for x in t:
            b *= x + 1
        if B % b == 0:
            m = B // b
            if m & (m - 1) == 0:
                res.append((1,) * (m.bit_length() - 1) + t)
    return sorted(res)


def hmax(n):
    best = 0
    for p in primes_of(n) if n > 1 else []:
        best = max(best, vp(n, p))
    return best


tot_applied = tot_viol = tot_q2 = 0
off_total = 0
for k in range(2, 7):
    g = contents_up_to(k, 20000)
    for rh, cs in g.items():
        if len(cs) < 2:
            continue
        for c in cs:
            A0 = math.prod(c)
            B0 = math.prod(n + 1 for n in c)
            if k <= hmax(A0):
                continue
            tot_applied += 1
            Q0 = F(B0, A0)
            for d in cs:
                A, B = math.prod(d), math.prod(n + 1 for n in d)
                a = Q0 / F(B, A)
                if not (a.denominator == 1 and a >= 1 and A == A0 * a ** k and (a == 1 or a < Q0)):
                    tot_viol += 1
                if a > 1:
                    off_total += 1
            if 1 < Q0 < 2:
                tot_q2 += 1
                if sorted(cs) != product_fibre(A0, B0):
                    tot_viol += 1
check("V1 T44: on every census fibre (k=2..6, multiplier<=20000) with k>h(A0) the other members satisfy A=A0 a^k, Q=Q0/a "
      "(a=1 when 1<Q0<2), and the fibre equals the product fibre",
      tot_viol == 0 and tot_applied > 1500, f"{tot_applied} contents tested, {tot_q2} with 1<Q0<2, {off_total} off-product members (Q0>=2), {tot_viol} violations")

# ---------- V2 product fibres and T45 ----------
pf = {(A, B): (len(factorizations(A, 2)), product_fibre(A, B)) for (A, B) in [(840, 1200), (210, 600), (105, 300)]}
check("V2a multiplicative partitions of 840, 210, 105 number 74, 15, 5; product fibres (840,1200)={(4,14,15),(5,7,24)}, (210,600) and (105,300) empty",
      [pf[x][0] for x in pf] == [74, 15, 5] and pf[(840, 1200)][1] == [(4, 14, 15), (5, 7, 24)]
      and pf[(210, 600)][1] == [] and pf[(105, 300)][1] == [], str({k: v[0] for k, v in pf.items()}))


def brute_fibre(target, k):
    res = []

    def go(rem, lo, pref):
        if rem == 1:
            res.append(pref)
            return
        for n in range(lo, int(rem) + 1):
            q = rem / r(n, k)
            if q >= 1 and (q == 1 or q >= 4):
                go(q, n, pref + (n,))

    go(target, 1, ())
    return sorted(res)


okf = True
for k in range(2, 10):
    okf &= brute_fibre(r(4, k) * r(14, k) * r(15, k), k) == [(4, 14, 15), (5, 7, 24)]
check("V2b complete fibre of the family multiplier is {(4,14,15),(5,7,24)} by direct enumeration for k=2..9", okf)


def spectrum_exponents(c, k):
    """domain of every ordering computed prime by prime: e_p = max(0, -min prefix sum of s_p)"""
    import itertools
    ps = sorted(set(q for n in c for q in primes_of(n) + primes_of(n + 1)))
    out = set()
    for w in set(itertools.permutations(c)):
        d = 1
        for p in ps:
            s, m = 0, 0
            for n in w:
                s += k * vp(n + 1, p) - (k - 1) * vp(n, p)
                m = min(m, s)
            d *= p ** (-m)
        out.add(d)
    return out


dis = all(not (spectrum_exponents((4, 14, 15), k) & spectrum_exponents((5, 7, 24), k)) for k in range(2, 61))
check("V2c domain spectra of (4,14,15) and (5,7,24) are disjoint for k=2..60 (prime-by-prime prefix minima)", dis)

# T45 case analysis reproduced: all (A,B) allowed by T44 for degree k from (A0,Q0)=(840,10/7)
cases_ok = True
for k in range(2, 61):
    pairs = set()
    for b in range(1, 30):
        if 840 % (b ** k):
            continue
        for a in range(1, 40):
            if math.gcd(a, b) != 1:
                continue
            Q = F(10, 7) * b / a
            if Q <= 1:
                continue
            A = F(840 * a ** k, b ** k)
            if A.denominator == 1 and (A * Q).denominator == 1:
                pairs.add((int(A), int(A * Q)))
    exp = {(840, 1200)} | ({(210, 600)} if k == 2 else set()) | ({(105, 300)} if k == 3 else set())
    cases_ok &= (pairs == exp)
    cont = sorted(set(c for (A, B) in pairs for c in product_fibre(A, B)))
    cases_ok &= (cont == [(4, 14, 15), (5, 7, 24)])
check("V2d T45: the only product pairs compatible with the multiplier are (840,1200), plus (210,600) at k=2 and (105,300) at k=3; "
      "the complete fibre is {(4,14,15),(5,7,24)} for every k=2..60", cases_ok)

# ---------- V3 T46 existence ----------
def eta_vec(n, k, ps):
    return tuple(vp(n, p) % k for p in ps)


bad = 0
cnt = 0
for k in range(2, 10):
    for _ in range(4000):
        N = random.randint(1, 3000)
        x = N ** (k - 1) * random.randint(1, 5000)
        y = x // N ** (k - 1) * (N + 1) ** k
        ps = sorted(set(primes_of(x) + primes_of(N) + primes_of(N + 1) + primes_of(y)) | {2, 3})
        lhs = eta_vec(y, k, ps)
        rhs = tuple((a + b) % k for a, b in zip(eta_vec(x, k, ps), eta_vec(N, k, ps)))
        cnt += 1
        bad += lhs != rhs
        # label-1 step returns the class
        if k <= 5 and N == 1:
            bad += eta_vec(2 ** k * x, k, ps) != eta_vec(x, k, ps)
check("V3 T46 existence: eta_k(x perp_k N) = eta_k(x) + eta_k(N) on random admissible steps, k=2..9", bad == 0, f"{cnt} steps, {bad} violations")

# ---------- V4 connectivity certificates ----------
import collections


def bfs_path(k, a, b, cap):
    prev = {a: None}
    dq = collections.deque([a])
    while dq:
        u = dq.popleft()
        if u == b:
            break
        nbrs = []
        N = 1
        while N ** (k - 1) <= u:
            if u % N ** (k - 1) == 0:
                v = u // N ** (k - 1) * (N + 1) ** k
                if v <= cap:
                    nbrs.append((v, (u, N, v)))
            N += 1
        N = 1
        while (N + 1) ** k <= u:
            if u % (N + 1) ** k == 0:
                v = u // (N + 1) ** k * N ** (k - 1)
                nbrs.append((v, (v, N, u)))
            N += 1
        for v, e in nbrs:
            if v not in prev:
                prev[v] = (u, e)
                dq.append(v)
    if b not in prev:
        return None
    path, cur = [], b
    while prev[cur]:
        path.append(prev[cur][1])
        cur = prev[cur][0]
    return path[::-1]


okc = True
lens = []
for k in range(2, 9):
    for tgt in (2, 3):
        p = None
        for cap in (10 ** 4, 10 ** 6, 10 ** 8, 10 ** 10):
            p = bfs_path(k, 1, tgt, cap)
            if p:
                break
        okc &= bool(p) and all(x % N ** (k - 1) == 0 and y == x // N ** (k - 1) * (N + 1) ** k for x, N, y in p)
        lens.append(len(p) if p else -1)
# the stored certificates of the generator are valid edge chains
rows = list(csv.reader(open(os.path.join(ROOT, "results", "t46_connectivity_certificates.csv"))))[1:]
for row in rows:
    k, tgt = int(row[0]), int(row[1])
    cur = 1
    for tok in row[4].split():
        x, rest = tok.split("-[")
        N, y = rest.split("]->")
        x, N, y = int(x), int(N), int(y)
        okc &= (x % N ** (k - 1) == 0 and y == x // N ** (k - 1) * (N + 1) ** k and cur in (x, y))
        cur = y if cur == x else x
    okc &= cur == tgt
check("V4 T46: zigzag paths connect 1 to 2 and 1 to 3 for k=2..8 (own search) and the stored certificates k=2..10 are valid", okc and len(rows) == 18, f"path lengths {lens}")

# ---------- V5 universal abelian group of a window (own lattice reduction: pivot = largest column) ----------
def reduce_lattice(rows):
    piv = {}
    for row in rows:
        v = {c: x for c, x in row.items() if x}
        while v:
            c = max(v)
            if c not in piv:
                piv[c] = v if v[c] > 0 else {col: -x for col, x in v.items()}
                break
            p = piv[c]
            # Euclid on column c between the stored pivot row p and v; the remainder row keeps being reduced
            while v.get(c, 0):
                q = p[c] // v[c]
                p = {col: p.get(col, 0) - q * v.get(col, 0) for col in set(p) | set(v)}
                p = {col: x for col, x in p.items() if x}
                p, v = v, p
            if p[c] < 0:
                p = {col: -x for col, x in p.items()}
            piv[c] = p
            v = {col: x for col, x in v.items() if x}
    return piv


def in_lattice(piv, vec):
    v = dict(vec)
    while v:
        c = max(v)
        if c not in piv:
            return False
        p = piv[c]
        if v[c] % p[c]:
            return False
        q = v[c] // p[c]
        for col, x in p.items():
            nv = v.get(col, 0) - q * x
            if nv:
                v[col] = nv
            else:
                v.pop(col, None)
    return True


def eta_ord(n, k):
    o = 1
    for p in primes_of(n) if n > 1 else []:
        e = vp(n, p) % k
        if e:
            t = k // math.gcd(k, e)
            o = o * t // math.gcd(o, t)
    return o


good = True
detail = []
for k, M, NMAX, need in [(2, 2000, 40, 35), (3, 20000, 30, 15), (4, 30000, 20, 10)]:
    rows_ = []
    for x in range(1, M + 1):
        N = 1
        while N ** (k - 1) <= x:
            if x % N ** (k - 1) == 0:
                y = x // N ** (k - 1) * (N + 1) ** k
                if y <= M:
                    d = {}
                    for col, val in ((y, 1), (x, -1), (N, -1)):
                        d[col] = d.get(col, 0) + val
                    rows_.append({c: v for c, v in d.items() if v})
            N += 1
    piv = reduce_lattice(rows_)
    det = 0
    for n in range(1, NMAX + 1):
        o = next((m for m in range(1, 2 * k + 1) if in_lattice(piv, {n: m})), None)
        if o is not None:
            det += 1
            good &= (o == eta_ord(n, k))
    two = next((m for m in range(1, 2 * k + 1) if in_lattice(piv, {2: m})), None)
    good &= det >= need and two == k
    detail.append(f"k={k}: window {M}, {det}/{NMAX} determined, order of f(2) = {two}")
check("V5 T46 universality: in the exact universal abelian group of each window, every determined order of f(n) equals the order of eta_k(n) "
      "(f(2) has order exactly k)", good, "; ".join(detail))

# ---------- V6 T48 (torsion-free targets) and T49 (two-sorted contrast) ----------
bad = 0
for k in range(2, 6):
    for x in range(1, 6000):
        N = 1
        while N ** (k - 1) <= x:
            if x % N ** (k - 1) == 0:
                y = x // N ** (k - 1) * (N + 1) ** k
                for p in (2, 3, 5):
                    h = k * vp(N + 1, p) - (k - 1) * vp(N, p)      # v_p(r_N)
                    bad += vp(y, p) != vp(x, p) + h
            N += 1
check("V6 T49: with separate label map h(N)=v_p(r_N) and state map f=v_p the two-sorted relation holds on all steps and f is non-torsion (f(2)=1 in Z for p=2)",
      bad == 0, f"{bad} violations")

# ---------- V7 example and recurrence ----------
def eta_set(n, k):
    return {p: vp(n, p) % k for p in primes_of(n) if vp(n, p) % k}


ex = (6 // 3) * 16 == 32 and eta_set(32, 2) == {2: 1} and eta_set(6, 2) == {2: 1, 3: 1} and eta_set(3, 2) == {3: 1}
ret = all(eta_set(2 ** k * x, k) == eta_set(x, k) for k in range(2, 8) for x in range(1, 400))
rep = True
for k in range(2, 6):
    for N in range(1, 10):
        for t in (1, 3, 4):
            x = t * N ** (k * (k - 1))
            s = x
            for j in range(k):
                rep &= s % N ** (k - 1) == 0
                s = s * (N + 1) ** k // N ** (k - 1)
            rep &= s != x and eta_set(s, k) == eta_set(x, k)
check("V7 6 perp_2 3 = 32 with eta_2(6)+eta_2(3)=eta_2(32); eta_k(2^k x)=eta_k(x) for k=2..7, x<400; "
      "T47: if N^(k(k-1)) | x the route N^k is admissible, changes the state and returns the class", ex and ret and rep)

# ---------- V8 summary consistency ----------
ok8 = (all(d["violations_general_form"] == 0 and d["violations_product_form"] == 0 and d["violations_fibre_equals_product_fibre"] == 0 for d in S["T44"])
       and S["T45"]["complete_fibre_equals_UV_k2_60"] and S["product_fibres"]["840,1200"]["multiplicative_partitions"] == 74
       and all(d["violations"] == 0 for d in S["T46_existence"])
       and all(d["order_differs_from_eta"] == 0 for d in S["T46_universality"]) and S["T49_two_sorted_violations"] == 0 and S["T47_repetition"]["violations"] == 0)
check("V8 generator summary.json is consistent with the independent results", ok8)

json.dump(out, open(os.path.join(ROOT, "results", "verification.json"), "w"), indent=1)
n_ok = sum(o["pass"] for o in out)
print(f"{n_ok}/{len(out)} checks passed")
sys.exit(0 if n_ok == len(out) else 1)
