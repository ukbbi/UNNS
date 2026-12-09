"""Finite checks for Part VII and for the sections added to Parts V and VI. They test statements,
ingredients, tables and figure data on finite ranges; they do not replace proofs.
Needs sympy, networkx and numpy.  Usage: python3 src/check_part7.py"""
import itertools, math, random, re, sys
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import gcd, isqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
import sympy as sp
from sympy import divisors, factorint, primerange
from sympy.parsing.sympy_parser import (implicit_multiplication_application, parse_expr,
                                        standard_transformations)
from obs import down, up

MS = Path(__file__).resolve().parent.parent / "manuscript"
TEX = (MS / "part7.tex").read_text(encoding="utf-8")
N = 0


def ok(cond, msg):
    global N
    N += 1
    if not cond:
        sys.exit("FAIL " + msg)


def part(name):
    print(f"PASS {name} ({N} assertions so far)", flush=True)


def r(n):
    return Fraction((n + 1) ** 2, n)


def nb(x):
    return up(x, 2) + down(x, 2)


def labels_at(x, S):
    """Neighbours of x along labels in the set S."""
    out = [x // n * (n + 1) ** 2 for n in S if x % n == 0]
    out += [x // (n + 1) ** 2 * n for n in S if x % (n + 1) ** 2 == 0]
    return out


def ball(x, R, nbf=nb, inside=None):
    dist, front = {x: 0}, [x]
    for k in range(1, R + 1):
        new = []
        for u in front:
            for v in nbf(u):
                if v not in dist and (inside is None or v <= inside):
                    dist[v] = k
                    new.append(v)
        front = new
    return dist


def d(a, b, nbf=nb, cap=14):
    """Exact distance by growing the smaller of the two balls."""
    if a == b:
        return 0
    A, B = {a: 0}, {b: 0}
    fa, fb, ra, rb = [a], [b], 0, 0
    while ra + rb < cap:
        if len(fa) > len(fb):
            A, B, fa, fb, ra, rb = B, A, fb, fa, rb, ra
        ra += 1
        new, best = [], None
        for u in fa:
            for v in nbf(u):
                if v in B:
                    best = ra + B[v] if best is None else min(best, ra + B[v])
                if v not in A:
                    A[v] = ra
                    new.append(v)
        if best is not None:
            return best
        fa = new
        if not fa:
            return math.inf
    return math.inf


def path_ok(states):
    return all(b in nb(a) for a, b in zip(states, states[1:]))


# ---------------- Chapter 25: neighbourhoods, cycles
for x in range(1, 4001):
    tau = len(divisors(x))
    sq = sum(1 for q in range(2, isqrt(x) + 1) if x % (q * q) == 0)
    deg = len(set(nb(x)))
    ok(deg == tau + sq == len(nb(x)), f"degree {x}")
    ok((deg == 1) == (x == 1) and deg != 3 and (deg == 2) == (tau == 2), f"degree classes {x}")
part("degrees")

for a in range(1, 401):
    for b in range(a, 401):
        v = r(a) * r(b)
        c = v.denominator
        ok(r(c) != v, f"triangle relation {a},{b}")
ok(r(1) * r(1) * r(6) == r(2) * r(27), "five-cycle relation")
for cyc in ([2, 8, 36, 9, 2], [6, 24, 96, 784, 27, 6]):
    ok(path_ok(cyc) and len(set(cyc)) == len(cyc) - 1, f"cycle {cyc}")
ok(r(1) ** 7 * r(2) ** -2 * r(3) ** -4 == 1, "relation (7,-2,-4)")
S123 = (1, 2, 3)
words = [k for k in itertools.product(range(-8, 9), repeat=3) if r(1) ** k[0] * r(2) ** k[1] * r(3) ** k[2] == 1]
ok(min(sum(map(abs, k)) for k in words if sum(k) % 2) == 13, "odd girth 13")
two = [k for k in itertools.product(range(-8, 9), repeat=3) if r(1) ** k[0] * r(2) ** k[1] * r(3) ** k[2] == 2]
ok(min(sum(map(abs, k)) for k in two) == 6, "length of 2 in {1,2,3}")
ok(d(1, 2, lambda x: labels_at(x, S123)) == 7, "d_S(1,2)=7 for {1,2,3}")
ok(d(1, 2, lambda x: labels_at(x, [1] + list(primerange(2, 400))), cap=9) == 7, "d_S(1,2)=7 for 1 and primes (labels below 400)")
part("girth, odd girth, restricted doubling")


# components under prime labels
def chi_table(e, bound=3000):
    mod = 2 * e * e - 1
    val = {2: e % mod, 3: 1 % mod}

    def chi_int(n):
        return sum(a * val[p] for p, a in factorint(n).items()) % mod

    for p in primerange(5, bound):
        val[p] = e * chi_int(p + 1) % mod
    return chi_int, mod


for e in (1, 2, 3):
    chi, mod = chi_table(e)
    for p in primerange(2, 2000):
        ok((e * chi(p + 1) - chi(p)) % mod == 0, f"chi vanishes on r_{p}, e={e}")
    ok({chi(x) for x in range(2, 200)} == set(range(mod)), f"chi surjective e={e}")

    def step(x, p):
        assert x % p ** (e - 0) == 0 or x % p == 0
        return x // p * (p + 1) ** e

    def join(x, y):
        """The construction of the proof; returns the common descendant."""
        def reduce(x):
            while max(factorint(x)) >= 5:
                x = step(x, max(factorint(x)))
            f = factorint(x)
            return [f.get(2, 0), f.get(3, 0)]
        u, w = reduce(x), reduce(y)
        t2, t3 = (-1, e), (2 * e, -1)
        da, db = w[0] - u[0], w[1] - u[1]
        det = t2[0] * t3[1] - t3[0] * t2[1]
        m, n = Fraction(da * t3[1] - t3[0] * db, det), Fraction(t2[0] * db - da * t2[1], det)
        ok(m.denominator == 1 == n.denominator, "difference in the lattice")
        m, n = int(m), int(n)

        def fire(s, k2, k3):
            s = list(s)
            while k2 or k3:
                if k2 and s[0] > 0:
                    s, k2 = [s[0] - 1, s[1] + e], k2 - 1
                elif k3 and s[1] > 0:
                    s, k3 = [s[0] + 2 * e, s[1] - 1], k3 - 1
                else:
                    ok(False, "legal ordering stuck")
            return s
        blk = (1, 1) if e >= 2 else (3, 2)
        while min(u + w) < abs(m) + abs(n):
            u, w = fire(u, *blk), fire(w, *blk)
        a = fire(u, max(m, 0), max(n, 0))
        b = fire(w, max(-m, 0), max(-n, 0))
        ok(a == b, "common descendant")

    rng, done = random.Random(e), 0
    while done < 120:
        x, y = rng.randrange(2, 400), rng.randrange(2, 400)
        if chi(x) == chi(y):
            join(x, y)
            done += 1
chi, mod = chi_table(2)
ok(chi(4) == 4 and (chi(49) - chi(6)) % 7 == 0, "chi(r1)=4 and chi(r6)=0")
part("prime-label components")


# ---------------- distance tables
def table(tag):
    return [ln for ln in TEX.split(f"%{tag}BEGIN")[1].split(f"%{tag}END")[0].splitlines() if ln.strip()]


t = sp.Symbol("t")
TR = standard_transformations + (implicit_multiplication_application,)


def poly(s):
    return sp.expand(parse_expr(s.replace("^{2}", "**2").replace("^2", "**2"), transformations=TR,
                                local_dict={"t": t}))


def labels(cell):
    cell = cell.replace("\\\\", "").strip().strip("$")
    return [(m[0], poly(m[1:])) for m in (c.strip() for c in cell.split(",\\ "))]


def integer_valued(q):
    if sp.denom(sp.together(q)) != 1 and not sp.together(q).is_polynomial(t):
        return False
    P = sp.Poly(q, t)
    return all(P.eval(i).is_integer for i in range(P.degree() + 1))


def verify(start, end, word, t0, name, maxlen):
    ok(len(word) <= maxlen, name + " length")
    x = start
    for sign, n in word:
        P = sp.Poly(n, t)
        ok(all(c > 0 for c in P.shift(t0).all_coeffs() if c != 0) and P.eval(t0) >= 1, name + " label positive")
        div = n if sign == "+" else (n + 1) ** 2
        q = sp.cancel(x / div)
        ok(q.is_polynomial(t) and integer_valued(q), f"{name} divisibility {sign}{n}")
        x = sp.expand(q * ((n + 1) ** 2 if sign == "+" else n))
    ok(sp.expand(x - end) == 0, name + " endpoint")


def run_successor(rows):
    classes = []
    for ln in rows:
        c = [s.strip() for s in ln.split("&")]
        n = poly(c[1].strip("$"))
        verify(n, n + 1, labels(c[3]), int(c[2]), "successor " + c[0], 6)
        P = sp.Poly(n, t)
        classes.append((int(P.coeff_monomial(t)), int(P.coeff_monomial(1)), int(c[2])))
    return classes


succ_rows = table("SUCC")
classes = run_successor(succ_rows)
ok(len(classes) == 9, "nine classes")
for n in range(1, 20000):
    covered = any((n - b) % a == 0 and (n - b) // a >= t0 for a, b, t0 in classes)
    ok(covered == (n not in (1, 3)), f"successor coverage {n}")
sq_rows = table("SQ")
ok(len(sq_rows) == 24, "24 square rows")
t0s = {}
for ln in sq_rows:
    c = [s.strip() for s in ln.split("&")]
    k, t0 = int(c[0]), int(c[1])
    t0s[k] = t0
    verify((24 * t + k) ** 2, (24 * t + k + 1) ** 2, labels(c[2]), t0, f"square {k}", 5)
for n in range(1, 2000):
    ok((n // 24 >= t0s[n % 24]) == (n not in (1, 2, 3)), f"square coverage {n}")
# mutation tests: a damaged table row must be rejected
for bad in (succ_rows[0].replace("-(2t)", "-(2t + 1)", 1), succ_rows[1].replace("+2,", "+3,", 1)):
    ok(bad not in succ_rows, "mutation applied")
    try:
        saved = N
        run_successor([bad])
        sys.exit("FAIL mutation accepted: " + bad)
    except SystemExit as exc:
        if "mutation accepted" in str(exc):
            raise
part("successor and square identity tables, with mutation tests")

# exceptions, sharp pairs, powers, logarithm
for p in ([1, 4, 18, 81, 8, 2], [3, 16, 4], [1, 4], [4, 16, 100, 9], [9, 100, 16], [1, 4, 16, 100, 9, 2],
          [163, 652, 107584, 20172, 243, 7056, 164], [529, 2116, 9522, 136, 2592, 576],
          [61, 244, 1098, 12200, 5978025, 36450, 268, 67],
          [661, 438244, 1972098, 1984, 217, 7168, 1344, 454276, 673]):
    ok(path_ok(p), f"path {p}")
for a, sa, b, sb, na, nbb in ((1, 2, 2, 2, 5, 9), (163, 3, 164, 2, 874, 123), (529, 2, 576, 2, 97, 562),
                              (61, 3, 67, 3, 322, 721), (661, 4, 673, 3, 123993, 570)):
    A, B = ball(a, sa), ball(b, sb)
    ok(len(A) == na and len(B) == nbb, f"ball sizes {a},{b}: {len(A)},{len(B)}")
    ok(not set(A) & set(B), f"balls disjoint {a},{b}")
ok(d(1, 2) == 5 and d(163, 164) == 6 and d(529, 576) == 5 and d(61, 67) == 7 and d(661, 673) == 8, "sharp values")
part("sharp distance certificates")

dist_s = Counter(d(n, n + 1) for n in range(1, 2501))
dist_q = Counter(d(n * n, (n + 1) ** 2) for n in range(1, 151))
ok(dist_s == Counter({2: 2, 3: 21, 4: 1545, 5: 891, 6: 41}), f"successor distribution {dist_s}")
ok(dist_q == Counter({1: 1, 2: 2, 3: 37, 4: 89, 5: 21}), f"square distribution {dist_q}")
for cnt, tot, key in ((dist_s, 2500, "$n\\le2500$"), (dist_q, 150, "$n\\le150$")):
    shown = [m for m in re.findall(r"\\addplot\[fill=c[ab],draw=c[ab]\] coordinates \{(.*?)\};", TEX)]
    vals = shown[0 if tot == 2500 else 1]
    for k, v in re.findall(r"\((\d+),([\d.]+)\)", vals):
        ok(abs(cnt[int(k)] / tot - float(v)) < 6e-5, f"figure value {tot} d={k}")
for x, y in ((2, 3), (4, 5), (10, 11), (7, 14)):
    for j in (2, 3):
        ok(d(x ** j, y ** j) <= j * d(x, y), f"power lifting {x},{y},{j}")
for n in range(2, 1500):
    ok(d(1, n) <= 11 * int(math.log2(n)), f"log distance {n}")
part("distribution, power and logarithm data")

# doubling at distance three (section added to Part VI)
reps = []
vals = {(n, s): r(n) ** s for n in range(1, 250) for s in (1, -1)}
letters = list(vals)
single = {v: k for k, v in vals.items()}
for a in letters:
    if vals[a] == 2:
        reps.append((a,))
    for b in letters:
        rest = Fraction(2) / vals[a]
        if vals[b] == rest:
            reps.append((a, b))
        c = single.get(rest / vals[b])
        if c:
            reps.append(tuple(sorted((a, b, c))))
ok(set(map(lambda w: tuple(sorted(w)), reps)) == {((2, 1), (2, 1), (8, -1))}, f"representations of 2: {set(reps)}")
cnt = 0
for n in range(1, 3001):
    v = d(n, 2 * n)
    cond = n % 4 == 0 or n % 18 == 0 or n % 81 == 0
    ok((v == 3) == cond and 3 <= v <= 5, f"doubling {n}: {v}")
    cnt += cond
ok(sum(1 for n in range(324) if n % 4 == 0 or n % 18 == 0 or n % 81 == 0) * 81 == 23 * 324, "density 23/81")
for n, mids in ((4, [18, 81, 8]), (18, [81, 8, 36]), (81, [8, 36, 162])):
    ok(path_ok([n] + mids) and mids[-1] == 2 * n, f"doubling path from {n}")
part("doubling classification")

# parity barrier
rng = random.Random(7)
for _ in range(4000):
    x = rng.randrange(1, 10 ** 6)
    y = rng.choice(nb(x))
    for p in set(factorint(x)) | set(factorint(y)):
        if (factorint(x).get(p, 0) - factorint(y).get(p, 0)) % 2:
            ok(max(x, y) >= (p + 1) ** 2, f"parity barrier {x},{y},{p}")
part("parity barrier")

# fixed vertices
B6 = ball(1, 6)
V5 = [v for v, k in B6.items() if k <= 5]
ok([sum(1 for v in B6 if B6[v] == k) for k in range(6)] == [1, 1, 3, 13, 101, 1329] and len(V5) == 1448, "shells")


def relabel(sig):
    ids = {s: i for i, s in enumerate(sorted(set(sig.values())))}
    return {v: ids[s] for v, s in sig.items()}


deg = {v: len(nb(v)) for v in B6}
col = {v: (deg[v], tuple(sorted(deg[u] for u in nb(v)))) for v in V5}
col = relabel({v: (B6[v], col[v]) for v in V5})
inside = set(V5)
while True:
    new = relabel({v: (col[v], tuple(sorted(col[u] for u in nb(v) if u in inside))) for v in V5})
    if len(set(new.values())) == len(set(col.values())):
        break
    col = new
ok(len(set(col.values())) == 1448, f"colour classes {len(set(col.values()))}")
part("fixed-vertex certificate")


# ---------------- Chapter 26 and projections
def occurrences(x):
    a = x.numerator
    out = []
    for q in range(2, isqrt(a) + 2):
        n = q - 1
        M = x * n / (q * q)
        if M.denominator == 1 and M >= 1:
            out.append(q)
    return out


rng = random.Random(11)
for x in [Fraction(2304, 5), Fraction(72), Fraction(900, 7)] + [Fraction(rng.randrange(1, 4000), rng.randrange(1, 12)) for _ in range(1500)]:
    a, b = x.numerator, x.denominator
    want = [q for q in range(2, isqrt(a) + 2) if a % (q * q) == 0 and (q - 1) % b == 0]
    ok(occurrences(x) == want, f"fibre {x}")
ok(occurrences(Fraction(2304, 5)) == [6, 16], "example 2304/5")


def histories(x):
    """All histories ending at x from a state without predecessor: (source, labels)."""
    preds = [(x // (q * q) * (q - 1), q - 1) for q in range(2, isqrt(x) + 1) if x % (q * q) == 0]
    if not preds:
        return [(x, ())]
    return [(s, w + (n,)) for y, n in preds for s, w in histories(y)]


ok(sorted(histories(72)) == [(1, (1, 1, 2)), (1, (1, 2, 1)), (3, (3, 2)), (10, (5,))], "histories of 72")
H = lambda ps: -sum(p * math.log2(p) for p in ps)
ok(abs(H([.5, .25, .25]) - 1.5) < 1e-12 and abs(H([.25] * 4) - 1.5 - 0.5) < 1e-12, "entropy split of 72")


def admissible(src, word):
    x = src
    for n in word:
        if x % n:
            return False
        x = x // n * (n + 1) ** 2
    return True


def complex_data(labs, src):
    A = [w for w in itertools.permutations(labs) if admissible(src, w)]
    As = set(A)
    cells = {}

    def blocks(items):
        if not items:
            yield ()
            return
        for k in range(1, len(items) + 1):
            for first in itertools.combinations(items, k):
                rest = tuple(i for i in items if i not in first)
                for tail in blocks(rest):
                    yield (frozenset(first),) + tail

    for c in blocks(tuple(labs)):
        ext = itertools.product(*[itertools.permutations(sorted(bl)) for bl in c])
        if all(tuple(i for seg in e for i in seg) in As for e in ext):
            cells.setdefault(len(labs) - len(c), []).append(c)

    def faces(c):
        for i, bl in enumerate(c):
            for k in range(1, len(bl)):
                for first in itertools.combinations(sorted(bl), k):
                    yield c[:i] + (frozenset(first), bl - frozenset(first)) + c[i + 1:]

    def rank(k):
        if k not in cells:
            return 0
        idx = {c: i for i, c in enumerate(cells[k - 1])}
        piv, rk = {}, 0
        for c in cells[k]:
            v = 0
            for f in faces(c):
                v ^= 1 << idx[f]
            while v:
                h = v.bit_length() - 1
                if h not in piv:
                    piv[h], rk = v, rk + 1
                    break
                v ^= piv[h]
        return rk

    b = [len(cells.get(k, [])) - (rank(k) if k else 0) - rank(k + 1) for k in range(4)]
    seen, stack = {A[0]}, [A[0]]
    while stack:
        w = stack.pop()
        for i in range(len(w) - 1):
            v = w[:i] + (w[i + 1], w[i]) + w[i + 2:]
            if v in As and v not in seen:
                seen.add(v)
                stack.append(v)
    return len(A), len(seen), b


for labs, src, b1 in (((2, 3, 14, 15), 210, 1), ((1, 2, 3, 4), 6, 0)):
    nA, ncls, betti = complex_data(labs, src)
    ok(nA == 16 and ncls == 16 and betti[0] == 1 and betti[1] == b1, f"homology {labs}: {nA} {ncls} {betti}")
part("occurrences, histories, homology certificate")

# projections (section added to Part V)
vp = lambda x, p: factorint(x).get(p, 0)
pi = lambda x, P: tuple(vp(x, p) for p in P)
ok(pi(6, (2, 3)) == pi(30, (2, 3)) == (1, 1) and 30 % 5 == 0 and 6 % 5 != 0, "collision 6, 30")
ok(pi(1, (2, 3)) == pi(5, (2, 3)) and pi(4, (2, 3)) == (2, 0) and pi(36, (2, 3)) == (2, 2), "collision 1, 5")
ok(d(4, 36) >= 3, "d(4,36)>=3")


def adjacent_rule(u, w, P):
    for s in (1, -1):
        dl = [s * (a - b) for a, b in zip(u, w)]
        if all(c >= 0 or c % 2 == 0 for c in dl) and (2 not in P or dl[P.index(2)] != 0):
            return True
    return False


from sympy.ntheory.modular import crt
for P in ((2,), (3,), (2, 3), (3, 5), (2, 3, 7)):
    for x in range(1, 300):
        for y in nb(x):
            if pi(x, P) != pi(y, P):
                ok(adjacent_rule(pi(x, P), pi(y, P), P), f"projection necessity {x},{y},{P}")
    rng = random.Random(len(P) + P[0])
    for _ in range(300):
        u = tuple(rng.randrange(0, 4) for _ in P)
        w = tuple(rng.randrange(0, 4) for _ in P)
        if u == w or not adjacent_rule(u, w, P):
            continue
        for a, b in ((u, w), (w, u)):
            dl = [i - j for i, j in zip(a, b)]
            if all(c >= 0 or c % 2 == 0 for c in dl) and (2 not in P or dl[P.index(2)] != 0):
                break
        al = [max(c, 0) for c in dl]
        be = [max(-c, 0) // 2 for c in dl]
        mods, res = [], []
        for p, i, j in zip(P, al, be):
            m = p ** (max(i, j) + 1)
            ra = next(v for v in range(m) if (min(vp(v, p), max(i, j) + 1) if v else max(i, j) + 1) == i
                      and (min(vp(v + 1, p), max(i, j) + 1) if v + 1 < m else max(i, j) + 1) == j)
            mods.append(m)
            res.append(ra)
        n = int(crt(mods, res)[0]) or math.prod(mods)
        c = math.prod(p ** min(i, j) for p, i, j in zip(P, a, b))
        x, y = c * n, c * (n + 1) ** 2
        ok(pi(x, P) == a and pi(y, P) == b, f"projection sufficiency {u},{w},{P}")
    if len(P) >= 2:
        for _ in range(200):
            u = [rng.randrange(0, 4) for _ in P]
            w = [rng.randrange(0, 4) for _ in P]
            z = [max(a, b) for a, b in zip(u, w)]
            z[P.index(2) if 2 in P else 0] += 1
            ok(adjacent_rule(z, u, P) and adjacent_rule(z, w, P), "diameter two")
        u, w = [2] + [0] * (len(P) - 1), [1, 1] + [0] * (len(P) - 2)
        ok(not adjacent_rule(u, w, P), "non-adjacent pair")
part("finite prime projections")

# ---------------- Chapter 27
for x in range(2, 2001):
    D = [n for n in divisors(x) if n >= 2]
    V = [x, 4 * x] + [x // n * (n + 1) ** 2 for n in D] + [4 * x // n * (n + 1) ** 2 for n in D]
    S = set(V)
    ok(len(S) == 2 * len(D) + 2, f"book vertices {x}")
    E = {frozenset((a, b)) for a in S for b in up(a, 2) if b in S}
    want = {frozenset((x, 4 * x))}
    for n in D:
        y = x // n * (n + 1) ** 2
        want |= {frozenset((x, y)), frozenset((y, 4 * y)), frozenset((4 * y, 4 * x))}
    ok(E == want and len(E) == 3 * len(D) + 1, f"book induced {x}")
for a in range(2, 600):
    for b in range(2, 600):
        v = r(a) * r(b) / 4
        c = v.denominator
        ok(a == c or b == c or r(c) != v, f"r_N r_K = 4 r_M: {a},{b}")
        v = 4 * r(a) * r(b)
        ok(r(v.denominator) != v, f"r_N = 4 r_M r_K: {a},{b}")
part("books are induced")

u = sp.Symbol("u")


def book_B(m):
    E = [(0, 1)]
    nxt = 2
    for _ in range(m):
        E += [(0, nxt), (nxt, nxt + 1), (nxt + 1, 1)]
        nxt += 2
    D = E + [(b, a) for a, b in E]
    return np.array([[1 if f[0] == e[1] and f[1] != e[0] else 0 for f in D] for e in D])


for m in range(1, 6):
    B = sp.Matrix(book_B(m).tolist())
    lhs = (sp.eye(B.rows) - u * B).det(method="domain-ge")
    rhs = (1 - u ** 6) ** (m - 1) * (1 - u ** 2) * (1 - u + u ** 2 - m * u ** 3) * (1 + u + u ** 2 + m * u ** 3)
    ok(sp.expand(lhs - rhs) == 0, f"determinant m={m}")


def lam(m):
    lo, hi = 0.0, m + 2.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if mid ** 3 - mid ** 2 + mid < m else (lo, mid)
    return lo


for m in range(2, 40):
    ev = np.linalg.eigvals(book_B(m))
    mod = sorted(abs(ev), reverse=True)
    L = lam(m)
    ok(abs(mod[0] - L) < 1e-7 and abs(mod[1] - L) < 1e-7 and mod[2] < L - 1e-4, f"spectrum m={m}")
    ok(abs(mod[2] - L * math.sqrt(1 - 1 / L + 1 / L ** 2)) < 1e-6, f"gap m={m}")
for m in range(2, 100000, 97):
    h = math.log(lam(m))
    ok(math.log(m) / 3 < h < math.log(m) / 3 + 1 / (3 * m ** (1 / 3)), f"bounds m={m}")
ok(abs(lam(6) - 2) < 1e-9 and len(divisors(64)) == len(divisors(729)) == 7, "x=64")
gaps = {m: 1 / lam(m) - 1 / lam(m) ** 2 for m in range(2, 200)}
ok(max(gaps, key=gaps.get) == 6, "gap maximal at m=6")
q = (3 - 5 ** .5) / 2
f = lambda q: (-q * math.log(q) - (1 - q) * math.log(1 - q)) / (3 * (1 + q))
ok(abs(f(q) - math.log((1 + 5 ** .5) / 2) / 3) < 1e-12 and all(f(i / 1000) <= f(q) + 1e-12 for i in range(1, 1000)), "golden ratio")
# finite grammar capacity on boxes, S = {1,2}
prev = 0
for n in (3, 6, 10):
    V = {(i, j) for i in range(-n - 1, n + 2) for j in range(-n - 1, n + 2)}
    ok(len({r(1) ** i * r(2) ** j for i, j in V}) == len(V), "r1, r2 independent")
    D = [(a, (a[0] + s, a[1] + w)) for a in V for s, w in ((1, 0), (-1, 0), (0, 1), (0, -1)) if (a[0] + s, a[1] + w) in V]
    ix = {e: i for i, e in enumerate(D)}
    out = {}
    for a, b in D:
        out.setdefault(a, []).append(b)
    vec = np.ones(len(D))
    succ_ix = [np.array([ix[(b, c)] for c in out[b] if c != a], dtype=int) for a, b in D]
    for _ in range(400):
        new = np.array([vec[s].sum() for s in succ_ix]) + vec
        rho = np.linalg.norm(new) / np.linalg.norm(vec) - 1
        vec = new / np.linalg.norm(new)
    ok(prev < rho < 3, f"box capacity n={n}: {rho}")
    prev = rho
ok(prev > 2.9, "box capacity tends to 3")
part("spectra and capacities")


# ---------------- Chapter 28
def maxpp(x0, steps):
    f = dict(factorint(x0))
    word = []
    for _ in range(steps):
        p = max(f, key=lambda p: p ** f[p])
        word.append(p)
        f[p] -= 1
        if not f[p]:
            del f[p]
        for q_, a in factorint(p + 1).items():
            f[q_] = f.get(q_, 0) + 2 * a
    return word, f


theta = math.log(48) / math.log(864)
gamma = theta * math.log2(4.5) + (1 - theta) * math.log2(16 / 3)
ok(abs(theta - 0.57252) < 1e-5 and abs(gamma - 2.27470) < 1e-5, "theta, gamma")
for x0 in (2, 5, 7, 36, 1001, 30030, 123456):
    w, _ = maxpp(x0, 1500)
    tail = w[500:]
    ok(set(tail) == {2, 3}, f"MAXPP tail {x0}")
    for k in range(1, 12):
        ok(len({tuple(tail[i:i + k]) for i in range(len(tail) - k)}) == k + 1, f"Sturmian {x0} k={k}")
    c = 0
    for n, p in enumerate(tail, 1):
        c += p == 2
        ok(abs(c - n * theta) < 1, f"discrepancy {x0}")


def run(word, a, b):
    for p in word:
        ok((a if p == "2" else b) > 0, "legal periodic word")
        a, b = (a - 1, b + 2) if p == "2" else (a + 4, b - 1)
    return a, b


ok(run("22223" * 50, 4, 0) == (4, 350), "word 22223")
ok(run("233" * 50, 1, 1) == (351, 1), "word 233")
ok(abs((4 / 5) * math.log2(4.5) + (1 / 5) * math.log2(16 / 3) - 1.4 * math.log2(3)) < 1e-12, "growth at 4/5")
ok(abs((1 / 3) * math.log2(4.5) + (2 / 3) * math.log2(16 / 3) - 7 / 3) < 1e-12, "growth at 1/3")
allw = ["".join(w) for k in range(1, 8) for w in itertools.product("23", repeat=k)]
run("".join("23" * (len(w) + 1) + w for w in allw), 1, 1)
for x0 in range(2, 600):
    f = dict(factorint(x0))
    rng, high = random.Random(x0), 0
    for step_ in range(400):
        p = rng.choice(sorted(f))
        if p >= 5:
            ok(step_ < 200, f"high prime fired late from {x0}")
        f[p] -= 1
        if not f[p]:
            del f[p]
        for q_, a in factorint(p + 1).items():
            f[q_] = f.get(q_, 0) + 2 * a
ok(Fraction(151, 49) * Fraction(38, 2) * Fraction(2, 2) == Fraction(2869, 49), "ADJ4 factorisation")
part("selected dynamics")


# ---------------- Chapter 29
def monoid(gens, M):
    H = {0}
    for n in range(1, M + 1):
        if any(n - g in H for g in gens if n >= g):
            H.add(n)
    return H


def refines(H, bound):
    for a in H:
        for b in H:
            for c in H:
                dd = a + b - c
                if max(a, b, c, dd) <= bound and dd in H:
                    if not any(e in H and a - e in H and c - e in H and dd - (a - e) in H for e in range(min(a, c) + 1)):
                        return False
    return True


ok(not refines(monoid((2, 3), 40), 6), "<2,3> has no refinement")
for gens in itertools.combinations(range(1, 9), 2):
    g = gcd(*gens)
    ok(refines(monoid(gens, 80), 40) == (min(gens) == g), f"rank one {gens}")
words_by_end = Counter()
hist = Counter()
LIM = 400
stack = [((), 1)]
while stack:
    w, E = stack.pop()
    words_by_end[(len(w), E)] += 1
    for n in range(1, isqrt(LIM) + 1):
        E2 = E * (n + 1) ** 2 // gcd(E, n)
        if E2 <= LIM:
            stack.append((w + (n,), E2))


@lru_cache(maxsize=None)
def Hk(n, k):
    if k == 0:
        return 1
    return sum(Hk(n // (q * q) * (q - 1), k - 1) for q in range(2, isqrt(n) + 1) if n % (q * q) == 0)


for n in range(1, LIM + 1):
    for k in range(5):
        ok(Hk(n, k) == sum(words_by_end[(k, e)] for e in divisors(n)), f"zeta identity {n},{k}")
part("refinement and histories series")
print(f"all Part VII checks passed: {N} assertions")
