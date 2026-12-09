"""Finite checks for Part V. They test statements, ingredients and figure data on finite ranges;
they do not replace proofs. Needs sympy and networkx.  Usage: python3 src/check_part5.py"""
import itertools, math, random, re, sys
from math import gcd, isqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import networkx as nx
from networkx.algorithms.isomorphism import DiGraphMatcher
from sympy import factorint, nextprime, primerange
from obs import ball, classes, down, radius, same, up

TEX = (Path(__file__).resolve().parent.parent / "manuscript/part5.tex").read_text(encoding="utf-8")
N = 0


def ok(cond, msg):
    global N
    N += 1
    if not cond:
        sys.exit("FAIL " + msg)


def part(name):
    print(f"PASS {name} ({N} assertions so far)", flush=True)


# 1. covers: the formulas against the definition, and the neighbour count
for k in (2, 3, 4):
    for x in range(1, 301):
        direct = sorted(x * (a + 1) ** k // a ** (k - 1) for a in range(1, x + 1) if x % a ** (k - 1) == 0)
        ok(list(up(x, k)) == direct, f"upper covers k={k} x={x}")
        for y in down(x, k):
            ok(x in up(y, k), "lower cover")
        e = factorint(x).values()
        count = math.prod(a // (k - 1) + 1 for a in e) + math.prod(a // k + 1 for a in e) - 1
        ok(len(up(x, k)) + len(down(x, k)) == count, f"neighbour count k={k} x={x}")
part("covers and neighbour count")

# 2. scaling is an induced embedding (P6); the ball of 1 occurs at every state (T7)
for k in (2, 3, 4):
    for c in (2, 3, 12):
        for x in range(1, 60):
            ok({c * y for y in up(x, k)} == {y for y in up(c * x, k) if y % c == 0}, "P6 upper")
            ok({c * y for y in down(x, k)} == {y for y in down(c * x, k) if y % c == 0}, "P6 lower")
    for x in range(2, 40):
        A, B = ball(1, 2, k), ball(x, 2, k)
        S = B.subgraph([x * u for u in A if x * u in B])
        ok(S.number_of_nodes() == A.number_of_nodes(), "root copy inside ball")
        ok({(x * u, x * v) for u, v in A.edges} == set(S.edges), "root copy induced")
part("scaling and the root")

# 3. separation figure
shown = [[1], [2, 3, 5, 7, 11], [4, 9], [6, 10], [8], [12]]
ok(classes(range(1, 13), 0, 2) == [list(range(1, 13))], "radius 0")
ok(classes(range(1, 13), 1, 2) == shown, "radius 1 classes")
ok(all(len(c) == 1 for c in classes(range(1, 13), 2, 2)), "radius 2 separates")
part("separation figure")

# 4. entropy figure, recomputed and compared with the coordinates in the manuscript
start = TEX.index("ylabel={$H(X")
fig = TEX[start:TEX.index("\\label{fig:entropy}", start)]
series = [dict((int(a), float(b)) for a, b in re.findall(r"\((\d),([\d.]+)\)", block))
          for block in re.findall(r"coordinates \{(.*?)\};", fig)]
ok(len(series) == 2, "two series")
mu = lambda n: 2.0 ** -n
for k, data in zip((2, 3), series):
    previous = None
    for R, value in sorted(data.items()):
        cl = classes(range(1, 61), R, k)
        H = sum(mu(n) * math.log2(sum(map(mu, c)) / mu(n)) for c in cl for n in c)
        # for R = 0 the classes are infinite and the tail of mu is below 2^-59
        ok(abs(H - value) < 5.1e-5, f"entropy k={k} R={R}: {H}")
        ok(previous is None or H <= previous + 1e-12, "monotone")
        previous = H
part("entropy figure")

# 5. figure of R(p,1) for k = 3
start = TEX.index("ylabel={$R(p,1)$}")
fig = TEX[start:TEX.index("\\label{fig:nullprimes}", start)]
points = [(int(a), int(b)) for a, b in re.findall(r"\((\d+),(\d)\)", " ".join(re.findall(r"coordinates \{(.*?)\};", fig)))]
ok(sorted(p for p, _ in points) == list(primerange(2, 100)), "all primes below 100")
for p, shownR in points:
    r = radius(1, p, 3, 6)
    ok((r if r is not None else 7) == shownR, f"R({p},1) = {r}")
part("radius figure")

# 6. T11: admissible multipliers reproduce balls; others change a cover count
for k in (2, 3, 4):
    for x in (1, 4, 6, 8):
        B = ball(x, 3 if k > 2 else 2, k)
        m = 1
        p = nextprime(10 ** 4 + max(max(factorint(u), default=1) for u in B))
        if k > 2:
            m = p * nextprime(p)
            Bm = ball(m * x, 3, k)
            ok({m * u for u in B} == set(Bm), "T11 vertices")
            ok({(m * u, m * v) for u, v in B.edges} == set(Bm.edges), "T11 edges")
    for m in range(2, 200):
        bad = any(a >= k - 1 for a in factorint(m).values())
        if bad:
            ok(len(up(m, k)) > 1, "necessity: power divisor")
        for q in factorint(m):
            ok(len(up(m * q ** (k - 2), k)) > 1, "necessity: prime")
part("null scalings")

# 7. divisibility fact used for coprime scalings (C11.1)
for k in (2, 3, 4):
    free = [m for m in range(1, 80) if all(a < k - 1 for a in factorint(m).values())]
    for m, z in itertools.product(free, range(1, 200)):
        if gcd(m, z) == 1:
            for d in range(1, 15):
                for e in (k - 1, k):
                    if (m * z) % d ** e == 0:
                        ok(z % d ** e == 0, "coprime divisibility")
part("coprime divisibility")

# 8. E and U against isomorphism of balls on random connected digraphs (T3(i))
rng = random.Random(5)


def rball(G, x, R):
    d = nx.single_source_shortest_path_length(G.to_undirected(as_view=True), x, cutoff=R)
    return G.subgraph(d)


for _ in range(80):
    G = nx.DiGraph((i, rng.randrange(i)) for i in range(1, 7))
    for _e in range(3):
        a, b = rng.sample(range(7), 2)
        G.add_edge(a, b)
    x, z, R = rng.randrange(7), rng.randrange(7), rng.randrange(3)
    A, B = rball(G, x, R), rball(G, z, R)
    E = any(all(A.has_edge(a, b) == G.has_edge(f[a], f[b]) for a in A for b in A)
            for f in (dict(zip([x] + [u for u in A if u != x], (z,) + t))
                      for t in itertools.permutations([u for u in G if u != z], len(A) - 1)))
    U = len(B) <= len(A)
    iso = len(A) == len(B) and any(m[x] == z for m in DiGraphMatcher(A, B).isomorphisms_iter())
    ok((E and U) == iso, "E and U")
part("existential and universal descriptions")

# 9. finite certificates for T3(v): colour refinement of the ball of 1 isolates x,
# so every automorphism of that ball fixing 1 fixes x
def isolated(G, x):
    colour = {u: (d,) for u, d in G.nodes(data="d")}
    count = 0
    while len(set(colour.values())) > count:
        count = len(set(colour.values()))
        new = {u: (colour[u], tuple(sorted(colour[v] for v in G.successors(u))),
                   tuple(sorted(colour[v] for v in G.predecessors(u)))) for u in G}
        names = {c: i for i, c in enumerate(sorted(set(new.values()), key=repr))}
        colour = {u: (names[new[u]],) for u in G}
    return list(colour.values()).count(colour[x]) == 1


for k, Rmax, targets in ((2, 5, (2, 3, 4, 5)), (3, 7, (2, 4, 8))):
    for x in targets:
        found = False
        for R in range(1, Rmax + 1):
            A = ball(1, R, k, 20000)
            if x in A and isolated(A, x):
                found = True
                break
        ok(found, f"certificate k={k} x={x}")
part("rooted certificates")

# 10. C7.1 and P10: only the state 1 has one upper cover, resp. one neighbour
for x in range(1, 100001):
    ok((4 * x != (x + 1) ** 2) == (x != 1), "two distinct covers")
for x in range(1, 3001):
    ok((len(up(x, 2)) == 1) == (x == 1), "one upper cover")
    ok((len(up(x, 2)) + len(down(x, 2)) <= 1) == (x == 1), "one neighbour")
part("definitions of 1")

# 11. Fibonacci word: universal definitions of positions (P16) and windows as balls
w = "a"
while len(w) < 20000:
    w = "".join("ab" if c == "a" else "a" for c in w)
for n in range(0, 40):
    forbidden = []
    for m in range(n):
        L = 1
        while w[m:m + L] == w[n:n + L]:
            L += 1
        forbidden.append(w[m:m + L])
    holds = [z for z in range(0, 300) if z <= n and not any(w.startswith(f, z) for f in forbidden)]
    ok(holds == [n], f"position {n}")
for n in range(1, 60):
    ok(len({w[i:i + n] for i in range(len(w) - n)}) == n + 1, "factor complexity")
part("Fibonacci positions and windows")

print(f"all Part V checks passed: {N} assertions")
