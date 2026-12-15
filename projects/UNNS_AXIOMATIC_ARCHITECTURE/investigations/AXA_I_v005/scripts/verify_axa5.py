"""AXA-I v005 independent verifier (does not import axa5_common).
Partial maps are compared extensionally (by evaluating the words), domains are computed from exponent vectors,
stable words by an integer depth-first search different from the generator's.
    python scripts/verify_axa5.py        (about 1-2 minutes; standard library only)"""
import hashlib, itertools, json, math, os, random, sys
from fractions import Fraction

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open(os.path.join(ROOT, "results", "summary.json")))
out = []


def check(name, ok, note=""):
    out.append({"check": name, "pass": bool(ok), "note": note})
    print(("PASS " if ok else "FAIL ") + name + (" - " + note if note else ""))


def fac(n):
    d, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            d[p] = d.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        d[n] = d.get(n, 0) + 1
    return d


def vp(n, p):
    return fac(n).get(p, 0) if n > 1 else 0


def run(x, w, k):
    x = Fraction(x)
    for N in w:
        if (x / N ** (k - 1)).denominator != 1:
            return None
        x = x * Fraction((N + 1) ** k, N ** (k - 1))
    return x


def rho(w, k):
    q = Fraction(1)
    for N in w:
        q *= Fraction((N + 1) ** k, N ** (k - 1))
    return q


def domain_threshold(w, k):
    """Smallest source, from prefix valuations: prod over p of p^(max(0, -min prefix valuation))."""
    ps = set()
    for N in w:
        ps |= set(fac(N)) | set(fac(N + 1))
    D = 1
    for p in ps:
        pref = mn = 0
        for N in w:
            pref += k * vp(N + 1, p) - (k - 1) * vp(N, p)
            mn = min(mn, pref)
        D *= p ** (-mn)
    return D


def points(D):
    xs = set(range(1, 300))
    for j in range(1, 8):
        xs.add(D * j)
        xs.add(D * j + 1)
        xs.add(D * j - 1 if D * j > 1 else 1)
    for j in range(0, 12):
        xs.add(2 ** j * 3)
        xs.add(3 ** j)
    xs.update(D * m for m in (11, 12, 16, 30))
    return sorted(x for x in xs if x >= 1)


def same_map(u, v, k, Dhint):
    return all(run(x, u, k) == run(x, v, k) for x in points(Dhint))


def check_ext_domain(w, k):
    D = domain_threshold(w, k)
    return all((run(x, w, k) is not None) == (x % D == 0) for x in points(D))


# V0 frozen releases
base = os.path.dirname(ROOT)
seen, bad = 0, []
for nm in sorted(os.listdir(base)) if os.path.isdir(base) else []:
    mf = os.path.join(base, nm, "MANIFEST.json")
    if nm.startswith("AXA_I_v00") and nm != "AXA_I_v005" and os.path.exists(mf):
        m = json.load(open(mf))["sha256"]
        seen += 1
        for f, h in m.items():
            if hashlib.sha256(open(os.path.join(base, nm, f), "rb").read()).hexdigest() != h:
                bad.append(nm + "/" + f)
check("V0 frozen releases with a manifest in the parent folder are byte-identical to their manifests", not bad,
      f"{seen} manifests checked" if seen else "no sibling releases present (check skipped)")

# V1 composition law and domains, extensionally
rng = random.Random(4242)
POOL = (1, 1, 2, 2, 3, 4, 5, 6, 8, 9, 15, 16, 27, 35, 63)
ok = True
for k in (2, 3, 4):
    for _ in range(120):
        w1 = tuple(rng.choice(POOL) for _ in range(rng.randint(0, 3)))
        w2 = tuple(rng.choice(POOL) for _ in range(rng.randint(0, 3)))
        D1, r1 = domain_threshold(w1, k), rho(w1, k)
        D2, r2 = domain_threshold(w2, k), rho(w2, k)
        D12 = domain_threshold(w1 + w2, k)
        pred = D1 * (r1 / D2).denominator // math.gcd(D1, (r1 / D2).denominator)
        ok &= D12 == pred and rho(w1 + w2, k) == r2 * r1 and check_ext_domain(w1 + w2, k)
check("V1 composition law (D2,rho2) o (D1,rho1) = (lcm(D1, den(rho1/D2)), rho2 rho1); domain = multiples of D, extensionally", ok)

# V2 cancellation failures k = 2..12, extensional
ok = True
for k in range(2, 13):
    u, v = (1, 2), (2, 1)
    Dv = domain_threshold(v, k)
    c1 = rho(u, k) == rho(v, k) == 2 * 3 ** k and domain_threshold(u, k) == 1 and Dv == 2 ** (k - 1)
    c2 = not same_map(u, v, k, Dv) and run(2 ** (k - 2) if k > 2 else 1, v, k) is None and run(1, u, k) is not None
    c3 = same_map((1,) + u, (1,) + v, k, 2 ** (2 * k)) and domain_threshold((1,) + u, k) == domain_threshold((1,) + v, k) == 1
    c4 = same_map(u + (4,), v + (4,), k, 2 ** (2 * k - 3)) and domain_threshold(u + (4,), k) == domain_threshold(v + (4,), k) == 2 ** (2 * k - 3)
    ok &= c1 and c2 and c3 and c4
check("V2 for k=2..12: F_u != F_v, equal after prepending label 1, equal after appending label 4 (right and left cancellation fail)", ok)

# V3 equalization by single labels
def collisions(k, labs, L):
    d = {}
    for n in range(1, L + 1):
        for ms in itertools.combinations_with_replacement(range(1, labs + 1), n):
            d.setdefault(rho(ms, k), []).append(ms)
    return [v for v in d.values() if len(v) > 1]


ok = True
cnt = ctr = 0
for k in (2, 3):
    pairs = []
    for cl in collisions(k, 25, 3):
        for a, b in itertools.combinations(cl, 2):
            pairs.append((a, b))
            pairs.append((b[::-1], a))
    for _ in range(1500):
        w = tuple(rng.choice(POOL) for _ in range(rng.randint(2, 4)))
        vv = list(w)
        rng.shuffle(vv)
        pairs.append((w, tuple(vv)))
    for u, v in pairs:
        Du, Dv = domain_threshold(u, k), domain_threshold(v, k)
        if Du == Dv:
            continue
        L = Du * Dv // math.gcd(Du, Dv)
        pre = L - 1
        suf = rho(u, k) * L
        assert suf.denominator == 1
        suf = int(suf)
        cnt += 1
        e1 = domain_threshold((pre,) + u, k) == domain_threshold((pre,) + v, k) and rho((pre,) + u, k) == rho((pre,) + v, k)
        e2 = domain_threshold(u + (suf,), k) == domain_threshold(v + (suf,), k)
        if cnt % 5 == 0:
            Dd = domain_threshold((pre,) + u, k)
            e1 &= same_map((pre,) + u, (pre,) + v, k, Dd)
            Dd2 = domain_threshold(u + (suf,), k)
            e2 &= same_map(u + (suf,), v + (suf,), k, Dd2)
        ok &= e1 and e2
check("V3a prefix label L-1 and suffix label rho*L equalize equal-multiplier words with different maps", ok and cnt > 500, f"{cnt} pairs")
ctrl = 0
for k in (2, 3):
    base_w = [(1, 2), (2, 3), (1, 4), (3, 8), (4, 5), (1, 1)]
    ctx = [()] + [(a,) for a in (1, 2, 3, 4, 5, 8, 9)] + [(a, b) for a in (1, 2, 3, 4) for b in (1, 2, 3, 4, 5, 8)]
    for u in base_w:
        for v in base_w:
            if rho(u, k) != rho(v, k):
                for H in ctx:
                    ctrl += (rho(H + u, k) == rho(H + v, k)) or (rho(u + H, k) == rho(v + H, k))
check("V3b equalization is impossible when the multipliers differ (projection to the multiplier group)", ctrl == 0)

# V4 bounds tables, recomputed independently
def C(l):
    e = {}
    for j in range(l):
        e[2 ** l - 2 ** j] = e.get(2 ** l - 2 ** j, 0) + 2 ** (l - 1 - j)
    c = 1
    for base, ex in sorted(e.items()):
        c *= base ** ex
    return c


def floor_log2(n):
    t = 0
    while 2 ** (t + 1) <= n:
        t += 1
    return t


tab = {l: (l * 2 ** l - 1, 2 ** l - 1 + floor_log2(C(l))) for l in range(1, 9)}
check("V4a bounds: l 2^l - 1 and 2^l - 1 + floor(log2 C_l) (tables for l=1..8)",
      tab[1] == (1, 1) and tab[2] == (7, 7) and tab[3] == (23, 25) and tab[4] == (63, 71) and tab[5] == (159, 181) and tab[6] == (383, 436)
      and all(S["T30_bounds"][str(l)][:2] == list(tab[l]) for l in range(1, 9)))
check("V4b adopted K_l = min of the two: 1, 7, 23, 63, 159, 383", [min(tab[l]) for l in range(1, 7)] == [1, 7, 23, 63, 159, 383])


def kmax_direct(w):
    """Largest k with rho_k(w) integral, by testing integrality directly (k up to 40)."""
    last = 0
    for k in range(1, 41):
        if rho(w, k).denominator == 1:
            last = k
        else:
            break
    return last


# threshold law: d^k | A, with A, Q computed directly
ok = True
for w in list(itertools.combinations_with_replacement(range(1, 40), 2)) + [(3, 11, 32), (4, 8, 15), (1, 1, 4), (2, 5, 9)]:
    A = math.prod(w)
    Q = math.prod([Fraction(N + 1, N) for N in w])
    d = Q.denominator
    pred = 40 if d == 1 else max(k for k in range(0, 60) if A % (d ** k) == 0)
    ok &= min(pred, 40) == kmax_direct(w)
check("V4c k_max(w) = max{k : d^k | A(w)} agrees with direct integrality of rho_k(w)", ok)

# recursions of both proofs on independent random words
rng = random.Random(77)
viol = n = 0
for _ in range(6000):
    l = rng.randint(2, 5)
    w = tuple(sorted(rng.choice([1, 2, 3, 4, 5, 6, 8, 9, 11, 15, 16, 24, 32, 35, 48, 63, 80, 99, 255, 256]) for _ in range(l)))
    d = math.prod([Fraction(N + 1, N) for N in w]).denominator
    Bp, Ap = 1, 1
    for j in range(1, l + 1):
        m = l - j + 1
        viol += w[j - 1] > (2 ** m - 1) * d * Bp
        Bp *= w[j - 1] + 1
        viol += w[j - 1] > (2 ** l - 2 ** (j - 1)) * d * Ap
        Ap *= w[j - 1]
    n += 1
check("V4d prefix inequalities of Proof A (N_j <= (2^m-1) d B_(j-1)) and Proof B (N_j <= (2^l-2^(j-1)) d A_(j-1)) on 6000 words", viol == 0)

# V5 stable populations: integer depth-first search and brute force
def stable(l):
    res = []

    def rec(pref, pn, pd, m):
        lo = pref[-1] if pref else 1
        if m == 1:
            q = pn // pd + 1
            while Fraction(q * pd, pn) - 1 > 0 and Fraction(pn, pd) * Fraction(lo + 1, lo) >= q:
                N = Fraction(pn, q * pd - pn)
                if N.denominator == 1 and N >= lo:
                    res.append(tuple(pref) + (int(N),))
                q += 1
            return
        qmin = pn // pd + 1
        N = lo
        while True:
            # exists integer q >= qmin with q <= P (1+1/N)^m ?
            if pn * (N + 1) ** m < qmin * pd * N ** m:
                break
            rec(pref + [N], pn * (N + 1), pd * N, m - 1)
            N += 1

    rec([], 1, 1, l)
    return sorted(set(res))


sw = {l: stable(l) for l in range(1, 6)}
check("V5a stable words up to permutation, lengths 1..5: counts 1, 3, 12, 83, 1323",
      [len(sw[l]) for l in range(1, 6)] == [1, 3, 12, 83, 1323] and S["T31"]["stable_words_up_to_permutation"] == {str(l): len(sw[l]) for l in range(1, 6)})
check("V5b every stable word has integral Q and A(w) <= C_l; largest labels 1, 3, 15, 255, 65535",
      all(math.prod([Fraction(N + 1, N) for N in w]).denominator == 1 and math.prod(w) <= C(l) for l in range(1, 6) for w in sw[l])
      and [max(max(w) for w in sw[l]) for l in range(1, 6)] == [1, 3, 15, 255, 65535])
br3 = sorted((a, b, c) for a in range(1, 150) for b in range(a, 150) for c in range(b, 150) if ((a + 1) * (b + 1) * (c + 1)) % (a * b * c) == 0)
check("V5c brute force (labels < 150) equals the 12 stable triples", br3 == sw[3] and len(br3) == 12)
br4 = []
for a in range(1, 40):
    for b in range(a, 120):
        for c in range(b, 260):
            P = Fraction((a + 1) * (b + 1) * (c + 1), a * b * c)
            for q in range(math.floor(P) + 1, math.floor(P * 2) + 1):
                dd = P / (q - P)
                if dd.denominator == 1 and dd >= c:
                    br4.append((a, b, c, int(dd)))
check("V5d length 4 solved-last-label search (a<40, b<120, c<260) reproduces the 83 stable words", sorted(set(br4)) == sw[4], f"{len(set(br4))} found")
q_of = {t: math.prod([Fraction(N + 1, N) for N in t]) for t in sw[3]}
check("V5e stable triples by integer q: 8:(1,1,1) 6:(1,1,2) 5:(1,1,4) 4:(1,2,3) 3: three, 2: five",
      sorted(int(v) for v in q_of.values()) == [2, 2, 2, 2, 2, 3, 3, 3, 4, 5, 6, 8])

# V6 decomposition of the stable triples
def indecomposable(t, k):
    for L in (1, 2):
        for s in itertools.combinations(range(3), L):
            if rho(tuple(t[i] for i in s), k).denominator == 1:
                return False
    return True


cnts = {k: sum(indecomposable(t, k) for t in sw[3]) for k in range(2, 13)}
check("V6a stable triples without an integral proper subword: 2 at k=2, 4 at k=3, 5 for k=4..12", cnts[2] == 2 and cnts[3] == 4 and all(cnts[k] == 5 for k in range(4, 13)), str(cnts))
trans = {
    ((2, 5, 9), 2): not indecomposable((2, 5, 9), 2), ((2, 5, 9), 3): indecomposable((2, 5, 9), 3),
    ((3, 4, 5), 2): not indecomposable((3, 4, 5), 2), ((3, 4, 5), 3): indecomposable((3, 4, 5), 3),
    ((3, 3, 8), 3): not indecomposable((3, 3, 8), 3), ((3, 3, 8), 4): indecomposable((3, 3, 8), 4)}
subs = {(2, 5, 9): [(2, 9), (5, 9)], (3, 4, 5): [(4, 5)], (3, 3, 8): [(3, 8)]}
check("V6b exact transitions: (2,5,9) and (3,4,5) lose their integral pairs at degree 3, (3,3,8) at degree 4; pairs (2,9),(5,9),(4,5),(3,8) are integral exactly up to degrees 2,2,2,3",
      all(trans.values()) and all(rho(p, 2).denominator == 1 for ps in subs.values() for p in ps)
      and all(rho(p, 3).denominator > 1 for p in [(2, 9), (5, 9), (4, 5)]) and rho((3, 8), 3).denominator == 1 and rho((3, 8), 4).denominator > 1)

# V7 lower bounds
ok = all(kmax_direct((1,) * (l - 1) + (2 ** l,)) == l for l in range(1, 11))
check("V7a witness words (1,...,1,2^l) have threshold exactly l (l=1..10)", ok)
w = (3, 11, 32)
check("V7b (3,11,32): A=1056, Q=3/2, integral at k=5, not at k=6", math.prod(w) == 1056 and math.prod([Fraction(N + 1, N) for N in w]) == Fraction(3, 2)
      and rho(w, 5).denominator == 1 and rho(w, 6).denominator > 1)
check("V7c finite search: among triples with labels <= 400 the largest finite threshold is 5, attained by (3,11,32) and (4,8,15)",
      S["T35_triple_search_labels<=400"]["max_finite_threshold"] == 5 and S["T35_triple_search_labels<=400"]["words_with_threshold>=5"] == [[5, 3, 11, 32], [5, 4, 8, 15]]
      and kmax_direct((4, 8, 15)) == 5)
# V8 consistency
s = S
check("V8 generator summary consistent",
      s["T36"]["composition_law"]["mismatches"] == 0 and s["T36"]["cancellation_failures_k2_12_all_hold"] and
      s["T37_T38"]["witness_failures"] == 0 and s["T37_T38"]["controls_equalized"] == 0 and
      s["T30_recursions"]["A_label"] == 0 and s["T30_recursions"]["B_label"] == 0 and s["T33"]["stable_triples"] == 12 and
      s["T33"]["equals_recursive_enumeration"] and s["T33"]["brute_force_labels<400_agrees"])
n = sum(o["pass"] for o in out)
json.dump({"passed": n, "total": len(out), "checks": out}, open(os.path.join(ROOT, "results", "verification.json"), "w"), indent=1)
print(f"{n}/{len(out)} PASS")
sys.exit(0 if n == len(out) else 1)
