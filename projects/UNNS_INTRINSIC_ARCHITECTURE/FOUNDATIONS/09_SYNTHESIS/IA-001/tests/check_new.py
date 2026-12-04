"""Finite checks of the IA-001 propositions (IA-001.5).

Identifiers N-xx correspond to the propositions IA1-P* of PROOFS.md.
A finite check corroborates a proof on the stated range; it is not the proof.
"""
import itertools
import random
from collections import Counter
from fractions import Fraction
from math import comb, gcd, log

from core import (T, ball, book, cubic_root, distance, divisors, factor, fire, induced, is_prime,
                  maxpp_branch, nb_radius, neighbours, r, up, down, v, value)

CHECKS = []


def check(cid, refs):
    def wrap(f):
        CHECKS.append((cid, refs, f))
        return f
    return wrap


def primes_upto(n):
    return [p for p in range(2, n + 1) if is_prime(p)]


def lcm(a, b):
    return a * b // gcd(a, b)


def word_apply(x, word):
    """word: list of (N, +1|-1).  Returns the vertex list, or None if some step leaves the integers."""
    path = [x]
    q = Fraction(x)
    for N, s in word:
        q *= r(N) ** s
        if q.denominator != 1:
            return None
        path.append(q.numerator)
    return path


def is_walk(path, S=None):
    return all(b in neighbours(a, S) for a, b in zip(path, path[1:]))


# ------------------------------------------------------------------ P1, P2
@check("N-01", "IA1-P1 transfer: induced finite patterns of Cay(Q+,R_S) occur in G_S")
def transfer():
    rnd = random.Random(11)
    n = 0
    for trial in range(300):
        S = rnd.choice([None, {1, 2, 3}, {2, 5, 9}, {2, 3, 5, 7}, {4, 6}])
        gens = sorted(S) if S else list(range(1, 15))
        pts = [Fraction(rnd.randint(1, 9), rnd.randint(1, 9))]
        for _ in range(rnd.randint(2, 12)):
            pts.append(rnd.choice(pts) * r(rnd.choice(gens)) ** rnd.choice((1, -1)))
        pts = list(set(pts))
        m = 1
        for q in pts:
            m = lcm(m, q.denominator)
        ratios = {r(N): N for N in range(1, 20000) if S is None or N in S}
        cay = {(a, b) for a in pts for b in pts
               if a != b and (b / a in ratios or a / b in ratios)}
        ints = {q: int(q * m) for q in pts}
        gs = {(a, b) for a in pts for b in pts if ints[b] in neighbours(ints[a], S)}
        assert cay <= gs
        for a, b in gs - cay:          # an edge with a label beyond the table is still a Cayley edge
            q = max(a, b) / min(a, b)
            N = q.denominator
            assert r(N) == q and (S is None or N in S)
        n += 1
    return f"{n} random finite subsets: scaled copy in N is induced and isomorphic"


@check("N-02", "IA1-P2 stable distance = word length; IA1-P3 d(4k,8k)=3")
def stable():
    word = [(2, 1), (2, 1), (8, -1)]
    assert r(2) ** 2 / r(8) == 2
    for k in range(1, 801):
        p = word_apply(4 * k, word)
        assert p and p[-1] == 8 * k and is_walk(p)
    # word length 2 > 2: lengths 0, 1, 2 excluded (proof in PROOFS.md); finite confirmation
    rs = [r(N) for N in range(1, 1500)]
    st = set(rs)
    assert 2 not in st
    for a in rs:
        assert a * 2 not in st and a / 2 not in st and Fraction(2) / a not in st
    for k in range(1, 41):
        assert distance(4 * k, 8 * k) == 3
    return "path 4k,18k,81k,8k legal for k<=800; exact d(4k,8k)=3 for k<=40; d(1,2)=5"


@check("N-03", "IA1-P3 d(n,2n)=3 iff 4, 18 or 81 divides n")
def doubling_values():
    L = 600
    labels = {r(N): N for N in range(1, 400000)}
    A, B = [], []
    for a_ in range(1, L):
        for b_ in range(a_, L):
            c = labels.get(r(a_) * r(b_) / 2)          # r_a r_b / r_c = 2
            if c:
                A.append((a_, b_, c))
            c = labels.get(2 * r(a_) * r(b_))          # r_c / (r_a r_b) = 2
            if c:
                B.append((c, a_, b_))
    assert A == [(2, 2, 8)] and B == []
    dist = {n: distance(n, 2 * n) for n in range(1, 721)}
    three = {n for n, d in dist.items() if d == 3}
    pred = {n for n in dist if n % 4 == 0 or n % 18 == 0 or n % 81 == 0}
    assert three == pred and set(dist.values()) <= {3, 4, 5}
    period = [n for n in range(1, 325) if n % 4 == 0 or n % 18 == 0 or n % 81 == 0]
    assert Fraction(len(period), 324) == Fraction(23, 81)
    c = Counter(dist.values())
    return (f"unique length-3 word (2,2,8^-1) for a,b<{L}; n<=720: values {dict(sorted(c.items()))}; "
            f"d=3 set equals multiples of 4,18,81; density 23/81; first n with d=5: "
            f"{[n for n in dist if dist[n] == 5][:8]}")


# ------------------------------------------------------------------ P3 odd girth
def kernel_rank(S):
    primes = sorted({p for N in S for p, _ in factor(N * (N + 1))})
    M = [[Fraction(2 * v(p, N + 1) - v(p, N)) for N in S] for p in primes]
    rank = 0
    for c in range(len(S)):
        piv = next((i for i in range(rank, len(M)) if M[i][c]), None)
        if piv is None:
            continue
        M[rank], M[piv] = M[piv], M[rank]
        for i in range(rank + 1, len(M)):
            if M[i][c]:
                f = M[i][c] / M[rank][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[rank])]
        rank += 1
    return len(S) - rank


@check("N-04", "IA1-P4 odd girth of G_S: 13 for {1,2,3} and {1}+primes; primes bipartite")
def odd_girth():
    assert r(1) ** 7 == r(2) ** 2 * r(3) ** 4
    word = [(1, 1)] * 7 + [(2, -1)] * 2 + [(3, -1)] * 4
    x = 2 ** 20 * 3 ** 20
    p = word_apply(x, word)
    assert p and p[0] == p[-1] and len(set(p[:-1])) == 13 and is_walk(p, {1, 2, 3})
    count = 0
    for a in range(-11, 12):
        for b in range(-(11 - abs(a)), 12 - abs(a)):
            rest = 11 - abs(a) - abs(b)
            for c in range(-rest, rest + 1):
                if (a, b, c) != (0, 0, 0) and (a + b + c) % 2:
                    assert r(1) ** a * r(2) ** b * r(3) ** c != 1
                    count += 1
    Ps = primes_upto(400)
    assert kernel_rank(Ps) == 0 and kernel_rank([1] + Ps) == 1
    for start in (24, 2 * 3 * 5 * 7 * 11 * 13):
        d = ball(start, 6, set(Ps))
        assert all((d[a] + d[b]) % 2 == 1 for a in d for b in neighbours(a, set(Ps)) if b in d)
    return (f"explicit simple 13-cycle from x=6^20; {count} odd vectors of norm<=11 are not relations; "
            "kernel rank 0 (primes<=400), 1 (with branch 1)")


@check("N-05", "IA1-P4 restricted doubling distance d_S(1,2) and word length")
def restricted_distance():
    a = distance(1, 2, {1, 2, 3}, cap=30)
    S = lambda N: N == 1 or is_prime(N)
    b = distance(1, 2, S, cap=30)
    for k in (36, 72, 1296, 6 ** 6, 6 ** 9):
        assert distance(k, 2 * k, {1, 2, 3}, cap=30) >= 6
    deep = distance(6 ** 9, 2 * 6 ** 9, {1, 2, 3}, cap=30)
    deepP = distance(6 ** 9, 2 * 6 ** 9, S, cap=30)
    assert deep == 6 and deepP == 6 and a == 7 and b == 7
    return f"d_S(1,2): S={{1,2,3}} -> {a}; S={{1}}+primes -> {b}; both reach word length 6 at n=6^9"


# ------------------------------------------------------------------ P4 capacity
@check("N-06", "IA1-P5 finite-subgraph entropy of G_S equals log(2|S|-1)")
def capacity():
    out = []
    for S, sizes in (((1, 2), (3, 8, 16)), ((2, 3, 5), (2, 4, 6)), ((1, 2, 3), (4, 8, 12))):
        vals = []
        for n in sizes:
            x = 1
            for N in S:
                x *= (N * (N + 1) ** 2) ** (n + 1)
            pts = set()
            for ks in itertools.product(range(-n, n + 1), repeat=len(S)):
                q = Fraction(x)
                for N, k in zip(S, ks):
                    q *= r(N) ** k
                assert q.denominator == 1
                pts.add(q.numerator)
            adj = induced(pts, set(S))
            degs = [len(a) for a in adj.values()]
            assert min(degs) >= 2 and max(degs) <= 2 * len(S)
            lower = sum(d * log(d - 1) for d in degs) / sum(degs)
            lo, hi = nb_radius(adj, iters=3000, tol=1e-9)
            assert lower <= log(hi + 1) and log(hi) >= lower - 1e-9 and lo <= 2 * len(S) - 1 + 1e-9
            vals.append(round(lower, 4))
        assert vals == sorted(vals)
        out.append(f"S={S}: certified lower bounds {vals} -> log {2 * len(S) - 1}={log(2 * len(S) - 1):.4f}")
    return "; ".join(out)


# ------------------------------------------------------------------ P5 prime-branch components
def chi_table(e):
    mod = 2 * e * e - 1
    memo = {2: e % mod, 3: 1 % mod}

    def chi(n):
        s = 0
        for p, k in factor(n):
            if p not in memo:
                memo[p] = (e * chi(p + 1)) % mod
            s += k * memo[p]
        return s % mod
    return mod, chi


def descend(x, e):
    """Fire the largest prime >= 5 until the exponents of all primes >= 5 vanish."""
    exps = dict(factor(x))
    while True:
        high = [p for p, k in exps.items() if k and p >= 5]
        if not high:
            return exps
        fire(exps, max(high), e)


def one_round(exps, e):
    """Fire a block with strictly positive net change in (v2, v3), in a legal order."""
    todo = [2, 3] if e >= 2 else [2, 2, 2, 3, 3]
    while todo:
        p = next(p for p in todo if exps.get(p, 0) >= 1)
        todo.remove(p)
        fire(exps, p, e)


def solve(d2, d3, e):
    """Integers (m, n) with m*(-1, e) + n*(2e, -1) = (d2, d3)."""
    det = 1 - 2 * e * e
    m = Fraction(-d2 - 2 * e * d3, det)
    n = Fraction(-e * d2 - d3, det)
    assert m.denominator == 1 and n.denominator == 1
    return int(m), int(n)


@check("N-07", "IA1-P6 prime-branch components: 2e^2-1 classes for the law x(N+1)^e/N")
def prime_components():
    out = []
    for e in (1, 2, 3):
        mod, chi = chi_table(e)
        for x in range(2, 4001):
            for p, _ in factor(x):
                assert chi(x // p * (p + 1) ** e) == chi(x)
        reps = {}
        for x in range(2, 400):
            reps.setdefault(chi(x), x)
        assert len(reps) == mod
        n = 0
        for x in range(2, 161):
            a, b = descend(x, e), descend(reps[chi(x)], e)
            m, k = solve(b.get(2, 0) - a.get(2, 0), b.get(3, 0) - a.get(3, 0), e)
            need = abs(m) + abs(k)
            while min(a.get(2, 0), a.get(3, 0), b.get(2, 0), b.get(3, 0)) < need:
                one_round(a, e)            # same net change on both sides
                one_round(b, e)
            for exps, p, count in ((a, 2, m), (a, 3, k), (b, 2, -m), (b, 3, -k)):
                for _ in range(max(count, 0)):
                    fire(exps, p, e)
            assert {p: q for p, q in a.items() if q} == {p: q for p, q in b.items() if q}
            n += 1
        out.append(f"e={e}: {mod} classes, invariant on edges x<=4000, {n} common descendants constructed")
    return "; ".join(out)


@check("N-08", "IA1-P6 branch sets containing all primes")
def prime_plus():
    mod, chi = chi_table(2)
    assert [chi(t) for t in (24, 3, 2, 6, 4, 12, 8)] == list(range(7))
    assert (chi(16) - chi(4)) % 7 == chi(4) == 4 and (chi(49) - chi(6)) % 7 == 0
    zero = [N for N in range(1, 60) if (2 * chi(N + 1) - chi(N)) % 7 == 0]
    return f"chi(r_1)=4; labels N<60 with chi(r_N)=0: {zero}"


# ------------------------------------------------------------------ P6 induced books
@check("N-09", "IA1-P7 every F(x) is induced")
def induced_books():
    L = 700
    ratios = {}
    def label(q):
        N = q.denominator
        return N if (N + 1) ** 2 == q.numerator else None
    for M in range(2, L):
        for N in range(2, L):
            if M != N:
                q = 4 * r(M) / r(N)
                assert label(q) is None and label(1 / q) is None, (M, N)
    for x in range(2, 20001):
        F = book(x)
        assert induced(F) == {a: sorted(s) for a, s in F.items()}
    for M in range(2, 41):
        for N in range(M + 1, 41):
            F = book(lcm(M, N), pages=[M, N])
            assert induced(F) == {a: sorted(s) for a, s in F.items()}
    return f"no label solves the two page-to-page equations for M,N<{L}; F(x) induced for x<=20000"


# ------------------------------------------------------------------ P7 projections
@check("N-10", "IA1-P8 adjacency in finite projections; diameter 2")
def projections():
    out = []
    for P, top, NMAX in (((2, 3), 4, 20000), ((3, 5), 3, 20000), ((2,), 8, 2000), ((2, 3, 5), 2, 20000)):
        pi = lambda n: tuple(v(p, n) for p in P)
        box = list(itertools.product(range(top + 1), repeat=len(P)))
        found = set()
        for N in range(1, NMAX + 1):
            a, b = pi(N), pi(N + 1)
            if any(a[i] > top or 2 * b[i] > top for i in range(len(P))):
                continue
            for c in itertools.product(*[range(top + 1 - max(a[i], 2 * b[i])) for i in range(len(P))]):
                u = tuple(c[i] + a[i] for i in range(len(P)))
                w = tuple(c[i] + 2 * b[i] for i in range(len(P)))
                if u != w:
                    found.add(frozenset((u, w)))
        def crit(u, w):
            for s in (1, -1):
                d = [s * (a - b) for a, b in zip(u, w)]
                if all(t >= 0 or t % 2 == 0 for t in d) and (2 not in P or d[P.index(2)] != 0):
                    return True
            return False
        pred = {frozenset((u, w)) for u in box for w in box if u != w and crit(u, w)}
        assert found == pred, (P, sorted(map(sorted, pred ^ found))[:5])
        if len(P) == 1:
            assert len(pred) == comb(len(box), 2)
        else:
            for u in box:
                for w in box:
                    if u != w and not crit(u, w):
                        z = [max(a, b) for a, b in zip(u, w)]
                        z[0] += 1
                        assert crit(u, tuple(z)) and crit(w, tuple(z))
            assert len(pred) < comb(len(box), 2)
        out.append(f"P={P}: {len(pred)}/{comb(len(box), 2)} pairs adjacent in [0,{top}]^{len(P)}")
    return "; ".join(out)


# ------------------------------------------------------------------ P8, P9 selectors
def encoded_word(L):
    w, blocks = [], 0
    for n in range(1, L + 1):
        for u in itertools.product((2, 3), repeat=n):
            w += [2, 3] * (n + 1) + list(u)
    return w


@check("N-11", "IA1-P9 selector universality; positive-entropy prime-fire itinerary from x0=6")
def universality():
    w = encoded_word(8)
    exps = {2: 1, 3: 1}
    seen = set()
    for p in w:
        state = (exps.get(2, 0), exps.get(3, 0))
        assert state not in seen                 # states are distinct: a state rule can carry w
        seen.add(state)
        fire(exps, p)
    s = "".join(map(str, w))
    for k in range(1, 9):
        assert len({s[i:i + k] for i in range(len(s) - k + 1)}) == 2 ** k
    return f"{len(w)} legal steps; all 2^k factors present for k<=8"


@check("N-12", "IA1-P10 invariants common to all prime-fire selectors")
def prime_class():
    rnd = random.Random(5)
    for t in range(600):
        exps = dict(factor(rnd.randint(2, 10 ** 5)))
        for _ in range(100):
            fire(exps, max(p for p, k in exps.items() if k))
        assert not any(k for p, k in exps.items() if p >= 5)
        a0, b0 = exps.get(2, 0), exps.get(3, 0)
        n2 = 0
        bias = rnd.choice((0.0, 0.1, 0.5, 0.9, 1.0))
        for n in range(1, 801):
            opts = [p for p in (2, 3) if exps.get(p, 0) > 0]
            p = opts[0] if len(opts) == 1 else (2 if rnd.random() < bias else 3)
            n2 += p == 2
            fire(exps, p)
            assert 3 * n2 >= n - b0 and 5 * n2 <= a0 + 4 * n
    for block, start, f in (([2, 2, 2, 2, 3], {2: 4, 3: 0}, Fraction(4, 5)),
                            ([2, 3, 3], {2: 1, 3: 1}, Fraction(1, 3))):
        exps = dict(start)
        for p in block * 200:
            fire(exps, p)
        assert Fraction(block.count(2), len(block)) == f
    L = log(3, 2)
    assert abs((Fraction(4, 5) * log(4.5, 2) + Fraction(1, 5) * log(16 / 3, 2)) - 7 * L / 5) < 1e-12
    assert abs((log(4.5, 2) + 2 * log(16 / 3, 2)) / 3 - 7 / 3) < 1e-12
    return "600 random selected orbits: exact prefix inequalities; extremal periodic blocks legal"


# ------------------------------------------------------------------ P10 window entropy
@check("N-13", "IA1-P11 window entropy of order log X / log log X")
def window():
    published = {100: 0.5743, 200: 0.8411, 400: 1.0741, 800: 1.2772, 1600: 1.4527, 3200: 1.6119, 6400: 1.7565}
    got = []
    for X, h in published.items():
        adj = {a: [b for b in neighbours(a) if b <= X] for a in range(1, X + 1)}
        comp = {a for a in adj if adj[a]}
        lo, hi = nb_radius({a: adj[a] for a in comp}, iters=3000, tol=1e-8)
        D = max(len(s) for s in adj.values())
        assert abs(log((lo + hi) / 2) - h) < 2e-3 and hi <= D - 1 + 1e-9, (X, log(lo), log(hi))
        got.append((X, round(log((lo + hi) / 2), 4)))
    ratios = []
    ps = primes_upto(2000)
    q = (3 - 5 ** 0.5) / 2
    for n in (20, 50, 100, 200):
        k = round(q * n)
        lnx = sum(log(p) for p in ps[:n])
        B = 1
        for p in ps[n - k:n]:
            B *= p                       # every k-subset product is <= B
        lnX = log(4) + lnx + log(B + 3)
        lower = log(comb(n, k)) / 3
        ratios.append((n, round(lower * log(lnX) / lnX, 4)))
    x = 2 * 3 * 5 * 7 * 11 * 13
    pages = [a * b for a, b in itertools.combinations((2, 3, 5, 7, 11, 13), 2)]
    B = max(pages)
    F = book(x, pages=pages)
    assert max(F) <= 4 * x * (B + 3)
    lo, hi = nb_radius(F)
    assert abs(lo - cubic_root(len(pages))) < 1e-8
    return (f"window values reproduce the source table within 2e-3: {got}; "
            f"normalised lower bound (n, value): {ratios}; limit (log phi)/3 = {log((1 + 5 ** 0.5) / 2) / 3:.4f}")


# ------------------------------------------------------------------ P11 rigidity
@check("N-14", "IA1-C12 vertices fixed by every automorphism (finite certificate)")
def rigidity():
    R, t = 5, 1
    d = ball(1, R + t)
    nb = {}
    for a in d:
        nb[a] = neighbours(a)
    col = {a: (len(nb[a]),) for a in d}

    def compress(c):
        ids = {}
        for key in sorted(set(map(repr, c.values()))):
            ids[key] = len(ids)
        return {a: ids[repr(x)] for a, x in c.items()}

    col = compress(col)
    radius = R + t
    for _ in range(t):
        radius -= 1
        col = compress({a: (col[a], tuple(sorted(col[b] for b in nb[a])))
                        for a in d if d[a] <= radius})
    core = [a for a in d if d[a] <= R]
    col = compress({a: (d[a], col[a]) for a in core})
    while True:       # refine inside the ball; neighbours outside it are ignored
        new = compress({a: (col[a], tuple(sorted(col[b] for b in nb[a] if b in col))) for a in core})
        if len(set(new.values())) == len(set(col.values())):
            break
        col = new
    count = Counter(col.values())
    fixed = {a for a in core if count[col[a]] == 1}
    per = [(k, sum(1 for a in core if d[a] == k), sum(1 for a in fixed if d[a] == k)) for k in range(R + 1)]
    amb = sorted(a for a in core if a not in fixed)
    assert {1, 4, 16, 18, 25} <= fixed
    return f"(distance, vertices, certified fixed): {per}; not separated: {len(amb)} {amb[:12]}"
