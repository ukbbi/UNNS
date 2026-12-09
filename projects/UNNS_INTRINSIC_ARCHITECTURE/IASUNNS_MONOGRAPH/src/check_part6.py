"""Finite checks for Part VI. They test statements, ingredients and figure data on finite ranges;
they do not replace proofs. Needs sympy and networkx.  Usage: python3 src/check_part6.py"""
import math, random, re, sys
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sympy import factorint, primerange
from obs import ball, down, up

TEX = (Path(__file__).resolve().parent.parent / "manuscript/part6.tex").read_text(encoding="utf-8")
N = 0


def ok(cond, msg):
    global N
    N += 1
    if not cond:
        sys.exit("FAIL " + msg)


def part(name):
    print(f"PASS {name} ({N} assertions so far)", flush=True)


def r(n, k):
    return Fraction((n + 1) ** k, n ** (k - 1))


def induced(f, states, k, name):
    """f is injective on `states` and preserves and reflects covers between them."""
    S = set(states)
    img = {x: f(x) for x in S}
    ok(len(set(img.values())) == len(S), name + " injective")
    back = {v: x for x, v in img.items()}
    for x in S:
        a = {img[y] for y in up(x, k) if y in S}
        b = {v for v in up(img[x], k) if v in back}
        ok(a == b, f"{name} covers at {x}: {a ^ b}")


def window(k, n=1500):
    """1..n together with all neighbours, so that long edges are tested too."""
    S = set(range(1, n + 1))
    for x in range(1, n + 1):
        S.update(up(x, k))
    return S


# Chapter 20
for k in (2, 3, 4):
    W = window(k, 500)
    for c in (2, 3, 6, 9, 12):
        induced(lambda x: c * x, W, k, f"m_{c}")
    a, y = 2 ** (k - 1), 3 * 4 ** k
    for src, dst, expect in ((a, y, True), (2 ** (k - 2), 3 * 2 ** (2 * k - 1), False)):
        seen, front = {src}, [src]
        while front:
            front = [v for u in front for v in up(u, k) if v <= dst and v not in seen]
            seen.update(front)
        ok((dst in seen) is expect, f"P9 k={k} {src}->{dst}")
    ok(y == 2 * (3 * 2 ** (2 * k - 1)), "P9 doubling")
part("scalings and order")

# Chapter 21: degrees along the chain, placement, stable distance
for k in (2, 3, 4):
    for x in (1, 5, 12):
        for n in range(1, 13 if k > 2 else 11):
            ok(len(up(math.factorial(n) * x, k)) >= n // (k - 1), f"degree growth k={k} n={n}")
rng = random.Random(7)
for k in (2, 3):
    S = (1, 2, 3, 8)
    for _ in range(60):
        F = {Fraction(rng.randint(1, 30), rng.randint(1, 12))}
        for _ in range(8):
            q = rng.choice(sorted(F))
            n = rng.choice(S)
            F.add(q * r(n, k) if rng.random() < .6 else q / r(n, k))
        m = math.lcm(*[q.denominator for q in F]) * rng.randint(1, 4)
        for p in F:
            for q in F:
                rat = q / p in [r(n, k) for n in S]
                n = [n for n in S if r(n, k) == q / p]
                integ = bool(n) and int(m * p) % n[0] ** (k - 1) == 0
                ok(rat == integ, "placement of edges")
ok(Fraction(2) == r(2, 2) ** 2 / r(8, 2), "2 = r2^2 / r8")


def dist(a, b, S, k, bound):
    seen, front, d = {a}, [a], 0
    while b not in seen and d < bound:
        d += 1
        new = []
        for u in front:
            for n in S:
                nb = []
                if u % n ** (k - 1) == 0:
                    nb.append(u // n ** (k - 1) * (n + 1) ** k)
                v = Fraction(u) / r(n, k)
                if v.denominator == 1 and int(v) % n ** (k - 1) == 0:
                    nb.append(int(v))
                new += [v for v in nb if v not in seen]
                seen.update(nb)
        front = new
    return d if b in seen else None


S = (1, 2, 8)
vals = {m: dist(m, 2 * m, S, 2, 7) for m in (1, 2, 4, 8, 16, 32, 64, 128, 256)}
ok(all(v is None or v >= 3 for v in vals.values()), "d >= word length")
ok(vals[256] == 3, "eventually equal")
seq = [vals[2 ** i] or 99 for i in range(9)]
ok(all(a >= b for a, b in zip(seq, seq[1:])), "monotone along divisibility")
part("chain degrees, placement, stable distance")

# Chapter 22
for k in (2, 3, 4):
    for x in range(1, 2001):
        leaf = len(up(x, k)) + len(down(x, k)) == 1
        free = all(a < k - 1 for a in factorint(x).values())
        ok(leaf == free, f"leaf characterisation k={k} x={x}")
    W = window(k, 700)
    for q in (3, 4, 5, 7, 10):
        D = 2 * q - 1
        f = lambda x: D ** (k - 1) if x == 1 else q ** k * x
        induced(f, W | {D ** (k - 1)}, k, f"T2 q={q}")
        # the only multiple of q^k adjacent to the relocated root
        y = D ** (k - 1)
        ok([v for v in up(y, k) if v % q ** k == 0] == [q ** k * 2 ** k], "T2 unique upper")
        ok(not [v for v in down(y, k) if v % q ** k == 0], "T2 no lower")
for k in (3, 4):
    W = window(k, 900)
    for q in (3, 4, 5, 6):
        D = 2 * q - 1
        lam = [x for x in range(1, 901) if max(factorint(x).values(), default=0) <= 1 and gcd(x, q * D) == 1]
        for trial in range(4):
            L = set(lam if trial == 0 else [x for x in lam if rng.random() < .5])
            f = lambda x: x * D ** (k - 1) if x in L else q ** k * x
            induced(f, W, k, f"T3 q={q} k={k}")
    for x in range(3, 60):
        if max(factorint(x).values()) > 1:
            continue
        y = (2 * x - 1) ** (k - 1)
        f = lambda z: y if z == x else x ** (k - 1) * z
        induced(f, set(range(1, 600)) | {x, 2 ** k * x}, k, f"T4 x={x}")
        ok(gcd(x, y) == 1, "coprime")
        ok([v for v in up(y, k) if v % x ** (k - 1) == 0] == [x ** (k - 1) * 2 ** k * x], "T4 unique upper")
        ok(not [v for v in down(y, k) if v % x ** (k - 1) == 0], "T4 no lower")
part("leaves and non-scaling embeddings")

# Chapter 23
for k in (2, 3, 4, 5):
    R = {n: r(n, k) for n in range(1, 160)}
    prod = {}
    for a in range(2, 160):
        for e in range(2, 160):
            prod.setdefault(R[a] * R[e], set()).add((a, e))
    for f in range(1, 160):
        ok(R[1] * R[f] not in prod, "L2: r1 r_f is not r_a r_e")
parent = {}


def find(x):
    while parent.setdefault(x, x) != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


B = 2_000_000
for x in range(2, 60000):
    for a in (range(2, x + 1) if x < 400 else range(2, 200)):
        if x % a == 0 and x * (a + 1) ** 2 // a <= B:
            parent[find(x)] = find(x * (a + 1) ** 2 // a)
ok(len({find(x) for x in range(2, 41)}) == 1, "L6: 2..40 connected by labels >= 2")
part("exclusion of r1, connectivity without label 1")

count = 0
for p in range(5, 202, 2):
    for l in range(1, 3001):
        R = r(l, 2) * r(p * (p - 2), 2) / r(p, 2)
        b = R - 2
        if b <= 0:
            continue
        disc = b * b - 4
        if disc < 0:
            continue
        sn, sd = isqrt(disc.numerator), isqrt(disc.denominator)
        if sn * sn != disc.numerator or sd * sd != disc.denominator:
            continue
        for m in {(b + Fraction(sn, sd)) / 2, (b - Fraction(sn, sd)) / 2}:
            if m.denominator == 1 and m >= 1:
                ok(l == p and m == p * (p - 2), f"T8 p={p} l={l} m={m}")
                count += 1
ok(count == len(range(5, 202, 2)), "T8 finds the trivial solution each time")
# E1 against E0
for _ in range(3000):
    p, a, b, j = rng.randrange(5, 99, 2), rng.randint(1, 60), rng.randint(1, 60), rng.randint(-50, 50)
    Q, w, wp = (p - 1) ** 2, Fraction(a, b), Fraction(a - j, b)
    e0 = wp * (Q - wp) - (p - 2) * w * (p + 1 - w)
    ok(b * b * e0 == (p - 3) * a * (a - b) - j * (b * Q - 2 * a + j), "E1 is E0")
ok(r(2, 2) ** 2 * r(3, 2) ** 4 == 4 ** 7, "L9 word")
ok(r(1, 2) == 4 and r(2, 2) == Fraction(9, 2) and r(3, 2) == Fraction(16, 3), "J5 generators")
sols = []
from itertools import combinations_with_replacement
for cs in combinations_with_replacement(range(2, 9), 6):
    if math.prod((r(c, 2) for c in cs), start=Fraction(1)) == 4 ** 7:
        sols.append(cs)
ok(sols == [(2, 2, 3, 3, 3, 3)], f"L9 factorisations {sols}")
for p in primerange(5, 60):
    for y in range(1, 30):
        x2 = (p - 2) * p * y
        ok(x2 % p == 0 and x2 % (p * (p - 2)) == 0, "T10 labels legal")
        ok(x2 * r(p, 2) == y * (p - 2) * (p + 1) ** 2 and x2 * r(p * (p - 2), 2) == y * (p - 1) ** 4, "T10 z1 z2")
part("coincidence theorem and core rigidity ingredients")


def fcd(c, d):
    return lambda x: Fraction(4 * c * (d - 1), d * d) if x == 1 else c * x


W = window(2, 600)
for c in range(1, 61):
    y1 = {}
    for d in range(2, 2 * isqrt(4 * c) + 3):
        if (4 * c) % (d * d):
            continue
        y = int(fcd(c, d)(1))
        S = W | {1, 3, 8, 9}
        f = lambda x: y if x == 1 else c * x
        if d in (3, 4):
            S2 = {1, 3, 4, 8, 9}
            img = {x: f(x) for x in S2}
            bad = any((img[b] in up(img[a], 2)) != (b in up(a, 2)) for a in S2 for b in S2)
            ok(bad or len(set(img.values())) < len(S2), f"d={d} fails c={c}")
        else:
            induced(f, S, 2, f"f_({c},{d})")
    # every lower cover of 4c is one of the candidates
    ok(sorted(down(4 * c, 2)) == sorted(4 * c * (d - 1) // d ** 2 for d in range(2, 2 * isqrt(4 * c) + 3)
                                        if (4 * c) % (d * d) == 0), "candidates for f(1)")
ok(min(c for c in range(1, 100) if any((4 * c) % (d * d) == 0 for d in range(5, 40))) == 9, "smallest c")
ok(fcd(9, 6)(1) == 5, "f(1)=5")
pairs = [(c, d) for c in range(1, 40) for d in range(2, 30) if (4 * c) % (d * d) == 0 and (d == 2 or d >= 5)]
for _ in range(1500):
    (c, d), (c2, d2) = rng.choice(pairs), rng.choice(pairs)
    if (c2, d2) == (1, 2):
        continue
    for x in (1, 2, 3, 10):
        ok(fcd(c, d)(fcd(c2, d2)(x)) == fcd(c * c2, d2)(x), "composition law")
ok(fcd(9, 6)(2) == 18 and 2 * fcd(9, 6)(1) == 10, "figure: noncommutation")
for k in (2, 3):
    for q in (3, 5):
        f = lambda x: (2 * q - 1) ** (k - 1) if x == 1 else q ** k * x
        ok(f(2 * 1) == q ** k * 2 and all(f(2 * x) == q ** k * 2 * x for x in range(1, 50)), "right cancellation")
        ok(f(2) != 2 * f(1), "noncommutative")
part("classification and composition")

# figure data: fibre sizes
blk = TEX[TEX.index("thick] coordinates {") + len("thick] coordinates {"):]
blk = blk[:blk.index("};")]
fib = {int(a): int(b) for a, b in re.findall(r"\((\d+),(\d+)\)", blk)}
ok(sorted(fib) == list(range(1, 101)), "100 scales")
for c, v in fib.items():
    ok(v == len({4 * c * (d - 1) // d ** 2 for d in range(2, 41) if (4 * c) % (d * d) == 0 and d not in (3, 4)}),
       f"fibre c={c}")

# figure data: exclusion table, recomputed with an independent search
cells = {(int(y), 2 - int(row)): v for y, row, v in
         re.findall(r"font=\\scriptsize\] at \((\d+),(-?\d+)\) \{([0-9?])\};", TEX) if int(row) <= 0}
ok(len(cells) == 150, f"150 cells ({len(cells)})")
ok(sum(v != "?" for v in cells.values()) == 148, "148 decided")
nd = [(x, y) for (y, x) in cells if y % x]
ok(len(nd) == 107 and sum(cells[y, x] != "?" for x, y in nd) == 105, "107 / 105")
ok({(x, y) for (y, x), v in cells.items() if v == "?"} == {(2, 27), (5, 8)}, "undecided pairs")


class Limit(Exception):
    pass


def embeds(x, y, R, limit=200000):
    """Backtracking for an induced embedding of the ball, choosing the vertex with fewest candidates first."""
    G = ball(x, R, 2)
    f, used, nodes = {x: y}, {y}, [0]

    def candidates(u):
        pool = None
        for a in list(G.pred[u]) + list(G.succ[u]):
            if a in f:
                s = set(up(f[a], 2) if G.has_edge(a, u) else down(f[a], 2))
                pool = s if pool is None else pool & s
        out = []
        for w in pool:
            if w in used or (u == 4 * x and w == 4 * y):
                continue
            U, L = set(up(w, 2)), set(down(w, 2))
            if len(U) < G.out_degree(u) or len(L) < G.in_degree(u):
                continue
            if all((G.has_edge(u, v) == (z in U)) and (G.has_edge(v, u) == (z in L)) for v, z in f.items()):
                out.append(w)
        return out

    def go(front):
        if len(f) == len(G):
            return True
        nodes[0] += 1
        if nodes[0] > limit:
            raise Limit
        best = None
        for u in sorted(front, key=lambda z: (G.nodes[z]["d"], z)):
            cs = candidates(u)
            if best is None or len(cs) < len(best[1]):
                best = (u, cs)
            if len(cs) <= 1:
                break
        u, cs = best
        for w in cs:
            f[u] = w
            used.add(w)
            if go((front | set(G.pred[u]) | set(G.succ[u])) - set(f)):
                return True
            del f[u]
            used.discard(w)
        return False

    if len(up(y, 2)) < len(up(x, 2)) or len(down(y, 2)) < len(down(x, 2)):
        return False
    return go(set(G.pred[x]) | set(G.succ[x]))


confirmed = skipped = 0
for (y, x), v in sorted(cells.items()):
    if v == "?":
        continue
    try:
        ok(not embeds(x, y, int(v), 30000), f"exclusion ({x},{y}) at radius {v}")
        confirmed += 1
    except Limit:
        skipped += 1
print(f"     exclusion table: {confirmed} cells confirmed independently, {skipped} beyond the node limit")
part("figure data")

print(f"all Part VI checks passed: {N} assertions")
