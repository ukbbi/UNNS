"""Finite checks of the explicit arithmetic, figure data and reconstruction examples of Part II.

Written for version 0.4 (revision 2). It is a new script, not a copy of an earlier one.
Needs networkx. Run from any folder. A finite check does not replace a proof.
"""
import random
import re
from fractions import Fraction as Fr
from math import gcd, lcm, prod
from pathlib import Path

import networkx as nx
from networkx.algorithms.isomorphism import DiGraphMatcher

MAN = Path(__file__).resolve().parent.parent / "manuscript"
PART2 = (MAN / "part2.tex").read_text(encoding="utf-8")
RECON = (MAN / "part2_reconstruction.tex").read_text(encoding="utf-8")
COUNT = 0


def ok(c, msg):
    global COUNT
    COUNT += 1
    assert c, msg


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


def v(p, n):
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def r(a, k):
    return Fr((a + 1) ** k, a ** (k - 1))


def labels(x, k):
    """All N with N^(k-1) dividing x, built from the factorization."""
    out = [1]
    for p, e in factor(x).items():
        out = [n * p ** i for n in out for i in range(e // (k - 1) + 1)]
    return sorted(out)


def up(x, k):
    return [x // n ** (k - 1) * (n + 1) ** k for n in labels(x, k)]


def down(y, k):
    """Lower covers: y = h (N+1)^k comes from x = h N^(k-1)."""
    out = []
    for m in labels_pow(y, k):
        if m >= 2:
            out.append(y // m ** k * (m - 1) ** (k - 1))
    return out


def labels_pow(y, k):
    out = [1]
    for p, e in factor(y).items():
        out = [n * p ** i for n in out for i in range(e // k + 1)]
    return sorted(out)


def delta(x, k):
    return prod(e // (k - 1) + 1 for e in factor(x).values())


KS = (2, 3, 4, 5)

# 1. upper covers, their number, lower covers
for k in KS:
    for x in range(1, 1500):
        brute = [n for n in range(1, x + 1) if n ** (k - 1) <= x and x % n ** (k - 1) == 0]
        ok(brute == labels(x, k), ("labels", k, x))
        u = up(x, k)
        ok(len(u) == len(set(u)) == delta(x, k), ("cover count", k, x))
        for y in u:
            ok(x in down(y, k), ("lower cover", k, x, y))
    for y in range(1, 1500):
        for x in down(y, k):
            ok(y in up(x, k), ("upper from lower", k, x, y))
    for x in range(1, 80):
        for z in range(1, 80):
            if gcd(x, z) == 1:
                ok(delta(x * z, k) == delta(x, k) * delta(z, k), ("multiplicative", k, x, z))

# 2. Lemma on image labels: what the valuations of r_c determine
for k in KS:
    for p in (2, 3, 5, 7):
        seen = {}
        for c in range(1, 3000):
            r_c = r(c, k)
            val = v(p, r_c.numerator) - v(p, r_c.denominator)
            ok(val == k * v(p, c + 1) - (k - 1) * v(p, c), ("v_p r_c", k, p, c))
            if val < 0:
                ok(seen.setdefault(val, v(p, c)) == v(p, c), ("negative value determines", k, p, c))
            else:
                ok(c % p != 0, ("nonnegative value", k, p, c))

# 3. Commutation with large moves: both routes, the bounds on r_t, the coefficient argument
for k in KS:
    for t in range(1, 3000):
        ok(t <= r(t, k) <= 2 ** k * t, ("bounds", k, t))
    for c in (1, 2, 4, 6):
        for a in (1, 2, 3, 5):
            for extra in (1, 7):
                w = a ** (k - 1) * extra
                y = c ** (k - 1) * w
                for i in (1, 2, 3):
                    ci = c * 2 ** (k * i)
                    z = 2 ** (k * i * (k - 1)) * y
                    ok(z % a ** (k - 1) == 0 and z % ci ** (k - 1) == 0, ("admissible at z", k, c, a, i))
                    z1, z2 = z * r(ci, k), z * r(a, k)
                    ok(z1.denominator == 1 and z1.numerator % a ** (k - 1) == 0, ("a after c", k, c, a, i))
                    ok(z2.denominator == 1 and z2.numerator % ci ** (k - 1) == 0, ("c after a", k, c, a, i))
                    ok(z1 * r(a, k) == z2 * r(ci, k), ("common endpoint", k, c, a, i))
    # r1 m' = r2 m and r1 m^(k-1) = r2 m'^(k-1) force m = m'
    for m in range(1, 40):
        for mm in range(1, 40):
            ratio_lead = Fr(m, mm)                    # r1 / r2 from leading coefficients
            ratio_const = Fr(mm, m) ** (k - 1)        # r1 / r2 from constant coefficients
            ok((ratio_lead == ratio_const) == (m == mm), ("coefficients", k, m, mm))


# 4. Controlled enlargement: carry out the recursion of the proof (arithmetic claims only)
def enlarge(x, k, n, P):
    f = factor(n)
    if not f:
        return 1
    p = max(f)
    e = f[p]
    if p == 2:
        return 2 ** (k * e)
    rest = n // p ** e
    M0 = enlarge(x, k, (p - 1) ** ((k - 1) * e) * rest, P)
    ok(x * M0 % (p - 1) ** ((k - 1) * e) == 0, ("induction divisibility", k, n))
    y = x * M0
    i = lcm(p - 1, *[l - 1 for l in P])
    Fs = []
    for t in range(e):
        F = (p - 1) * 2 ** (k * i) + 1
        ok(F % p == 0 and all(F % l == p % l and F % l for l in P), ("Fermat", k, p, P))
        label = (p - 1) * 2 ** (k * i)
        z = y * 2 ** (k * i * (k - 1))                # translation, then one large move
        ok(z % label ** (k - 1) == 0, ("large move admissible", k, p, t))
        nxt = z * r(label, k)
        ok(nxt == Fr(y * F ** k, (p - 1) ** (k - 1)), ("large move formula", k, p, t))
        y = int(nxt)
        Fs.append(F)
    M = Fr(M0, (p - 1) ** ((k - 1) * e)) * prod(F ** k for F in Fs)
    ok(M.denominator == 1 and x * M == y, ("M integral", k, n))
    M = int(M)
    ok(M % (rest * p ** (k * e)) == 0, ("divisibility of M", k, n))
    ok(all(M % l for l in P), ("M avoids P", k, n))
    return M


for k in (2, 3):
    for n, P in [(2, [3]), (3, [5, 7]), (9, [5]), (6, [7, 11]), (5, [7]), (15, [7, 11]), (45, [7])]:
        M = enlarge(1, k, n, P)
        ok(M % n == 0 and all(M % l for l in P), ("enlargement", k, n, P))

# 5. Rigidity theorem: the q-adic move, the counting equation, Hermite's identity
for k in KS:
    for q in (3, 5, 7, 11, 13):
        for mult in (1, 2, 3):
            F = (q - 1) * 2 ** (k * q * (q - 1) * mult) + 1
            ok(F % q ** 2 == q and v(q, F) == 1, ("v_q F = 1", k, q))
    d = k - 1
    for val in range(0, 60):
        ok(sum((val + e) // d for e in range(d)) == val, ("Hermite", d, val))
    f = lambda A, val: tuple(A * ((val + k * e) // d + 1) for e in range(60))
    table = {}
    for A in range(1, 25):
        for val in range(0, 12):
            ok(table.setdefault(f(A, val), (A, val)) == (A, val), ("equation determines A and v", k, A, val))

# 6. data of the valuation figure, read from the source
plots = re.findall(r"\\addplot\[[^\]]*\] coordinates \{([^}]*)\};\s*\\addlegendentry\{\$v=(\d)\$\}", PART2)
ok(len(plots) == 3, "three plots found")
for body, val in plots:
    pts = [(int(a), int(b)) for a, b in re.findall(r"\((\d+),(\d+)\)", body)]
    ok(pts == [(e, (int(val) + 3 * e) // 2 + 1) for e in range(11)], ("figure data", val))


# 7. balls of the cover graph
def ball(x, R, k):
    dist, layer = {x: 0}, [x]
    for d in range(1, R + 1):
        nxt = []
        for u in layer:
            for w in up(u, k) + down(u, k):
                if w not in dist:
                    dist[w] = d
                    nxt.append(w)
        layer = nxt
    g = nx.DiGraph()
    g.add_nodes_from((u, {"d": d}) for u, d in dist.items())
    g.add_edges_from((u, w) for u in dist for w in up(u, k) if w in dist)
    return g


same = lambda a, b: a["d"] == b["d"]
ok(set(ball(4, 1, 2).nodes) == {4, 1, 16, 18, 25}, "B_1(4) vertices")
ok(set(ball(4, 1, 2).edges) == {(1, 4), (4, 16), (4, 18), (4, 25)}, "B_1(4) edges")
for a, b in [(1, 4), (4, 16), (4, 18), (4, 25), (16, 64), (16, 72), (18, 72), (25, 100)]:
    ok(b in up(a, 2), ("edge in the ball figure", a, b))
ok(all(x in ball(4, 2, 2) for x in (64, 72, 100)), "B_2(4) vertices shown")


# 8. estimates a_R and the table of the reconstruction section
def estimate(x, R, k):
    target = ball(x, R, k)
    for n in range(1, x + 1):
        g = ball(n, R, k)
        if g.number_of_nodes() == target.number_of_nodes() and g.number_of_edges() == target.number_of_edges() \
                and DiGraphMatcher(target, g, node_match=same).is_isomorphic():
            return n
    raise AssertionError("no isomorphic ball up to x")


XS = (2, 5, 6, 9, 18)
rows = {}
for R in range(4):
    line = re.search(rf"\$a_{R}\$ & (.*?) & & \$a_{R}\$ & (.*?)\\\\", RECON)
    ok(line is not None, ("table row", R))
    rows[R] = [[int(s.strip(" $")) for s in part.split("&")] for part in line.groups()]
est = {}
for col, k in enumerate((2, 3)):
    for j, x in enumerate(XS):
        for R in range(4):
            est[k, x, R] = estimate(x, R, k)
            ok(est[k, x, R] == rows[R][col][j], ("table entry", k, x, R, est[k, x, R]))
        ok(all(est[k, x, R] <= est[k, x, R + 1] <= x for R in range(3)), ("monotone", k, x))


# 9. reconstruction from one known coordinate on a copy with hidden names
def anchored(k, w, m=1, Rmax=6):
    for R in range(0, Rmax + 1):
        std = ball(m, R, k)
        if w not in std:
            continue
        names = list(std.nodes)
        random.shuffle(names)
        hide = {u: f"s{i}" for i, u in enumerate(names)}
        copy = nx.relabel_nodes(std, hide)            # the observed ball, names carry no value
        copy.nodes[hide[m]]["root"] = True
        copy.nodes[hide[w]]["mark"] = True
        match = lambda a, b: all(a.get(key) == b.get(key) for key in ("d", "root", "mark"))
        values = []
        # the values at w of all root-preserving isomorphisms, one candidate at a time
        for u in std.nodes:
            if std.nodes[u]["d"] != std.nodes[w]["d"] or std.out_degree(u) != std.out_degree(w) \
                    or std.in_degree(u) != std.in_degree(w):
                continue
            ref = std.copy()
            ref.nodes[m]["root"] = True
            ref.nodes[u]["mark"] = True
            if DiGraphMatcher(copy, ref, node_match=match).is_isomorphic():
                values.append(u)
            if len(values) > 1:
                break
        if len(values) == 1:
            return values[0], R
    return None, Rmax


random.seed(1)
found = {}
for k, ws in [(2, (4, 16, 18, 25, 64, 72, 100)), (3, (8,))]:
    for w in ws:
        value, R = anchored(k, w)
        ok(value == w, ("anchored value", k, w, value))
        found[k, w] = R
print("radius at which all matchings agree:", {f"k={k},w={w}": R for (k, w), R in found.items()})

# 10. divisibility control: exchanging two primes preserves proper divisibility
def swap(n, p, q):
    f = factor(n)
    f[p], f[q] = f.get(q, 0), f.get(p, 0)
    return prod(a ** e for a, e in f.items())


for p, q in [(2, 3), (3, 7), (5, 11)]:
    for a in range(1, 200):
        for b in range(a + 1, 200):
            ok((b % a == 0) == (swap(b, p, q) % swap(a, p, q) == 0), ("swap", p, q, a, b))

print("Part II checks passed:", COUNT)
