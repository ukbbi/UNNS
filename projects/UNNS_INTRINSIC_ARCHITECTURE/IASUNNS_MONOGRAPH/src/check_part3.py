"""Finite checks for Part III and for the reconstruction theorems of Chapter 6.
They test statements and ingredients on finite ranges; they do not replace proofs."""
import sys
from functools import lru_cache
from sympy import factorint, divisors, primerange
import networkx as nx

@lru_cache(maxsize=None)
def up(x, k=2):
    t = 1
    for p, e in factorint(x).items():
        t *= p ** (e // (k - 1))
    return tuple(sorted(x // N ** (k - 1) * (N + 1) ** k for N in divisors(t)))

@lru_cache(maxsize=None)
def down(x, k=2):
    t = 1
    for p, e in factorint(x).items():
        t *= p ** (e // k)
    return tuple(sorted(x // d ** k * (d - 1) ** (k - 1) for d in divisors(t) if d >= 2))

count = 0
def check(cond, msg):
    global count
    count += 1
    if not cond:
        sys.exit("FAIL " + msg)

tau = lambda x: len(up(x))
sh = lambda u, v: bool(set(up(u)) & set(up(v)))
square = lambda n: int(n ** 0.5) ** 2 == n

@lru_cache(maxsize=None)
def sigma(x, v):
    if v not in up(x): return False
    t = tau(x)
    if t == 1: return True
    if t == 2: return tau(v) in (4, 6)
    return all(sh(u, v) for u in up(x) if u != v)

def theta(x, y):
    if y not in up(x): return False
    t = tau(x)
    if t == 1: return True
    if t == 2: return not sigma(x, y)
    if t == 3 or sigma(x, y): return False
    return all(sigma(x, u) for u in up(x) if u != y and sh(y, u))

def taustar(x, y):
    if tau(x) != 3: return theta(x, y)
    if y not in up(x): return False
    if x == 4: return tau(y) == 3
    if sigma(x, y): return False
    return any(theta(w, y1) for y1 in up(y) if sigma(y, y1) for w in down(y1))

# Theorem T2: the three formulas
for x in range(1, 4001):
    check([v for v in up(x) if sigma(x, v)] == [4 * x], f"sigma {x}")
    if tau(x) != 3:
        check([y for y in up(x) if theta(x, y)] == [(x + 1) ** 2], f"theta {x}")
    check([y for y in up(x) if taustar(x, y)] == [(x + 1) ** 2], f"taustar {x}")
for p in primerange(2, 200):
    x = p * p
    check([y for y in up(x) if taustar(x, y)] == [(x + 1) ** 2], f"taustar p^2 {p}")
print("definability formulas: x <= 4000 and squares of primes below 200")

# Theorem T1: the largest label meets no intermediate label
pairs = 0
for x in range(4, 6001):
    top = set(up((x + 1) ** 2))
    for N in divisors(x)[1:-1]:
        v = x // N * (N + 1) ** 2
        check(not (top & set(up(v))), f"T1 x={x} N={N}")
        pairs += 1
print("coincidence theorem: x <= 6000,", pairs, "intermediate covers")
# Figure: meet graph at x = 6
meet = {(a, b) for a in up(6) for b in up(6) if a < b and sh(a, b)}
check(up(6) == (24, 27, 32, 49), "covers of 6")
check(meet == {(24, 27), (24, 32), (24, 49), (27, 32)}, "meet graph of 6")

def ball(c, R, k):
    dist = {c: 0}; layer = [c]
    for r in range(1, R + 1):
        nxt = []
        for x in layer:
            for y in up(x, k) + down(x, k):
                if y not in dist:
                    dist[y] = r; nxt.append(y)
        layer = nxt
    g = nx.DiGraph(); g.add_nodes_from(dist)
    g.add_edges_from((x, y) for x in dist for y in up(x, k) if y in dist)
    for v in dist: g.nodes[v]["root"] = (v == c)
    return g, dist

# Theorem T6(i): ball copying for k = 3, 4
check(up(8, 3) == (54, 64) and down(8, 3) == (1,), "B1(8)")
check(up(40, 3) == (270, 320) and down(40, 3) == (5,), "B1(40)")
for k in (3, 4):
    for x in range(1, 81):
        g, d = ball(x, 2, k)
        used = set().union(*(factorint(v).keys() for v in d))
        p = next(q for q in primerange(2, 10 ** 6) if q not in used)
        h, e = ball(p * x, 2, k)
        check(set(e) == {p * v for v in d}, f"T6 vertices k={k} x={x}")
        check(set(h.edges) == {(p * a, p * b) for a, b in g.edges}, f"T6 edges k={k} x={x}")
print("ball copying: k = 3, 4; x <= 80; radius 2")

# Figure of Chapter 6: edges drawn around 4
for a, b in [(1, 4), (4, 16), (4, 18), (4, 25), (16, 64), (16, 72), (18, 72), (25, 100)]:
    check(b in up(a), f"edge {a}->{b}")

# Limit estimates: monotone, bounded by x, and separation
iso = lambda g, h: nx.is_isomorphic(g, h, node_match=lambda a, b: a["root"] == b["root"])
for k in (2, 3):
    for x in (2, 3, 4, 5, 6, 8, 9, 12, 16, 18):
        prev = 1; seq = []
        for R in range(0, 4):
            g, _ = ball(x, R, k)
            a = next(n for n in range(1, x + 1) if iso(g, ball(n, R, k)[0]))
            check(prev <= a <= x, f"monotone k={k} x={x}"); prev = a; seq.append(a)
        print(f"  k={k} x={x:2d} a_R for R=0..3: {seq}")

# Radius bounds (quadratic law): colour refinement of B_R(1)
def refine(g, root):
    col = {v: int(v == root) for v in g}
    while True:
        sig = {v: (col[v], tuple(sorted(col[u] for u in g.successors(v))),
                   tuple(sorted(col[u] for u in g.predecessors(v)))) for v in g}
        ids = {s: i for i, s in enumerate(sorted(set(sig.values())))}
        new = {v: ids[sig[v]] for v in g}
        if len(set(new.values())) == len(set(col.values())): return new
        col = new

balls = {}
for R in range(1, 6):
    g, d = ball(1, R, 2)
    col = refine(g, 1)
    mult = {}
    for v in g: mult[col[v]] = mult.get(col[v], 0) + 1
    balls[R] = (d, {v for v in g if mult[col[v]] == 1})
    print(f"  B_{R}(1): {len(g)} vertices, {len(balls[R][1])} certainly fixed")
dist1 = balls[5][0]
table = {}
for n in sorted(dist1):
    if n > 100 or n == 1: continue
    d = dist1[n]
    Rs = [R for R in range(max(1, d), 6) if n in balls[R][1]]
    if Rs: table.setdefault(d + Rs[0], []).append(n)
print("radius bounds rho(n) <= value:", {r: table[r] for r in sorted(table)})
print("PASS", count, "checks")
