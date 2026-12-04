"""Computational checks for IAS-I v001. Every check raises on failure and returns a summary.
Finite computations test the statements; the proofs are in PROOFS.md."""
import random
from fractions import Fraction as F
from itertools import product, combinations_with_replacement
from math import gcd
from core import *

CHECKS = []


def check(cid, refs):
    def deco(fn):
        CHECKS.append((cid, refs, fn))
        return fn
    return deco


def need(cond, msg="check failed"):
    if not cond:
        raise AssertionError(msg)


def multisets_below(ratios, bound, start=0, value=F(1), chosen=()):
    """All multisets (size >= 1) of the sorted ratio list with product <= bound."""
    for i in range(start, len(ratios)):
        v = value * ratios[i]
        if v > bound:
            break
        c = chosen + (i,)
        yield c, v
        yield from multisets_below(ratios, bound, i, v, c)


@check("K01", "T3 atoms")
def k01():
    rows = []
    for k, Nmax in ((2, 6000), (3, 3000), (4, 1500)):
        rs = sorted(ratio(N, k) for N in range(1, Nmax + 1))
        gens, n = set(rs), 0
        # every ratio with label > Nmax exceeds Nmax+1, so the list is complete below Nmax+1
        for c, v in multisets_below(rs, F(Nmax + 1)):
            if len(c) >= 2:
                n += 1
                need(v not in gens, f"k={k}: ratio {v} is a product {c}")
        rows.append(f"k={k}: {n} multisets of size>=2 with product <= {Nmax+1}, none is a generator")
    return "; ".join(rows)


@check("K02", "C3.1 unique history")
def k02():
    for k, Nmax in ((2, 3000), (3, 800), (4, 250)):
        for N in range(1, Nmax + 1):
            h = gk_histories(N ** (k - 1), (N + 1) ** k, k)
            need(h == [[N]], f"k={k} N={N}: {h}")
    # control k=1 (ratios N+1): 1 -> 4 has two histories
    ctrl = sorted(words_with_product([F(2), F(3), F(4)], F(4)))
    need(len(ctrl) == 2)
    return "only the direct step for N<=3000 (k=2), 800 (k=3), 250 (k=4); control k=1: 1->4 has 2 histories"


def random_ratios(rng, n, pmax=24):
    out = set()
    while len(out) < n:
        p, q = rng.randint(2, pmax), rng.randint(1, 8)
        if p > q:
            out.add(F(p, q))
    return sorted(out)


@check("K03", "T1 canonical presentation (ratio sets)")
def k03():
    rng, Y, removed = random.Random(1), 240, 0
    for trial in range(250):
        P = random_ratios(rng, rng.randint(1, 6))
        base = reach_pairs(P, Y)
        prim, cl, _ = primitive_and_closure(base)
        vis = {r for r in P if r.numerator <= Y}
        need(prim <= vis <= cl, f"sandwich fails for {P}")
        need(reach_pairs(sorted(prim), Y) == base)
        need(reach_pairs(sorted(cl), Y) == base)
        extra = [r for r in cl - prim if rng.random() < 0.5]
        need(reach_pairs(sorted(prim | set(extra)), Y) == base)
        for r in prim:
            need(reach_pairs(sorted(prim - {r}), Y) != base, f"{r} removable from {prim}")
            removed += 1
    return f"250 random ratio sets, states <= {Y}: Prim <= P <= Cl, equal reachability; {removed} removals of a primitive all change it"


def closure_from_seeds(seeds, Y):
    succ = [set() for _ in range(Y + 1)]
    for x in range(Y, 0, -1):
        for a, b in seeds:
            if x % a == 0 and x // a * b <= Y:
                n = x // a * b
                succ[x].add(n)
                succ[x] |= succ[n]
    return succ


@check("K04", "C1.2 anchored generators")
def k04():
    rng, Y = random.Random(2), 200
    for trial in range(250):
        seeds = set()
        for _ in range(rng.randint(1, 6)):
            a = rng.randint(1, 20)
            seeds.add((a, rng.randint(a + 1, 60)))
        base = closure_from_seeds(seeds, Y)
        cov = covering_pairs(base)
        prim = set()
        for a, b in cov:
            g = gcd(a, b)
            if not any(g % h == 0 and b // h in base[a // h] for h in range(2, g + 1)):
                prim.add((a, b))
        need(prim <= seeds, f"{prim - seeds} not among seeds {seeds}")
        need(closure_from_seeds(prim, Y) == base)
        for s in prim:
            need(closure_from_seeds(prim - {s}, Y) != base)
    return f"250 random anchored seed sets, states <= {Y}: primary covering pairs lie in the seeds, generate, and are each necessary"


@check("K05", "C1.1 composite criterion")
def k05():
    rng, Y, yes, no = random.Random(3), 400, 0, 0
    while yes + no < 600:
        P = [r for r in random_ratios(rng, rng.randint(3, 6), 12) if r >= F(3, 2)]
        if len(P) < 2:
            continue
        if rng.random() < 0.75:
            R = F(1)
            for _ in range(rng.randint(2, 3)):
                R *= rng.choice(P)
        else:
            R = F(rng.randint(2, 60), rng.randint(1, 6))
        if R <= 1 or R > 30 or R.numerator > Y or R in P:
            continue
        crit = any(anchor(w)[0] == R.denominator for w in words_with_product(P, R))
        same = reach_pairs(P, Y) == reach_pairs(P + [R], Y)
        need(crit == same, f"P={P} R={R} criterion={crit} observed={same}")
        yes += crit
        no += not crit
    return f"600 composites: {yes} preserve, {no} change reachability; criterion agrees in every case"


G2 = lambda Y: [ratio(N) for N in range(1, int(Y ** 0.5) + 1) if (N + 1) ** 2 <= Y]


@check("K06", "section 4 experiment")
def k06():
    Y = 1500
    base = reach_pairs(G2(Y), Y)
    for R in (F(16), F(64, 3)):
        need(reach_pairs(G2(Y) + [R], Y) == base, f"{R} changes reachability")
    r1, r2, r3 = ratio(1), ratio(2), ratio(3)
    need(r1 * r1 == 16 and anchor((r1, r1))[0] == 1)
    need(r1 * r3 == F(64, 3) and anchor((r1, r3))[0] == 3 and anchor((r3, r1))[0] == 3)
    need(r2 * r3 == 24 and anchor((r2, r3))[0] == 2 and anchor((r3, r2))[0] == 3)
    new = reach_pairs(G2(Y) + [F(24)], Y)
    need(24 in new[1] and 24 not in base[1])
    # restricted domains for x -> 24x : domain DZ preserves iff 2|D or 3|D
    for D in range(1, 31):
        same = closure_from_seeds({(r.denominator, r.numerator) for r in G2(Y)} | {(D, 24 * D)}, Y) == base
        need(same == (D % 2 == 0 or D % 3 == 0), f"D={D}")
    return "x16 and x64/3 preserve reachability on states<=1500; x24 on all integers adds 1->24; on domain DZ it preserves exactly when 2|D or 3|D (D<=30)"


@check("K07", "T2 invariants and non-invariants")
def k07():
    Y = 2500
    base = word_sets(G2(Y), Y)
    ext = word_sets(G2(Y) + [F(16), F(64, 3)], Y)
    rho0 = [None] + [ancestry_core(base[y]) for y in range(1, Y + 1)]
    rho1 = [None] + [ancestry_core(ext[y]) for y in range(1, Y + 1)]
    need(rho0 == rho1, "cores differ")
    grew = sum(len(ext[y]) > len(base[y]) for y in range(1, Y + 1))
    for x in range(1, 301):
        for y in range(1, 301):
            need((base[x] <= base[y]) == (ext[x] <= ext[y]))
    cores = sum(rho0[y] == y for y in range(1, Y + 1))
    sf = lambda n: all(e == 1 for e in factor(n).values())
    def complete(W, t):
        return [w for w in W[t] if sf(int(t / anchor(w)[1]))]
    b72 = complete(base, 72)
    e72 = complete(word_sets(G2(Y) + [F(16)], Y), 72)
    need((len(b72), len(e72)) == (4, 5), f"{len(b72)}, {len(e72)}")
    at = lambda W: [w for w in W[64] if anchor(w)[1] == F(64, 3)]
    need(len(at(base)) == 2 and len(at(word_sets(G2(Y) + [F(64, 3)], Y))) == 3)
    return (f"core map and ancestry inclusion unchanged for y<={Y} ({cores} cores) while {grew} ancestry sets grow; "
            "complete histories of 72: 4 -> 5 with x16; histories 3->64: 2 -> 3 with x64/3")


@check("K08", "T4 critical exponent (floating point)")
def k08():
    s0 = root_B()
    s16 = root_B((F(16),))
    s64 = root_B((F(64, 3),))
    s2 = root_B((F(2),))
    need(abs(sum(s0) / 2 - 1.546381) < 5e-6, str(s0))
    need(abs(sum(s2) / 2 - 1.680811) < 5e-6, str(s2))
    need(min(s16) > max(s0) and min(s64) > max(s0))
    a = sum(s64) / 2
    drift = {}
    for p in (2, 3):
        tot = 0.0
        for N in range(1, 200001):
            vN, vN1, m = 0, 0, N
            while m % p == 0:
                m //= p; vN += 1
            m = N + 1
            while m % p == 0:
                m //= p; vN1 += 1
            tot += (2 * vN1 - vN) * (N / (N + 1) ** 2) ** a
        tot += (6 if p == 2 else -1) * (3 / 64) ** a
        drift[p] = tot
    need(all(v > 0 for v in drift.values()), str(drift))
    n = 0
    r2f = lambda N: (N + 1) ** 2 / N
    for L in (2, 3):
        for w in combinations_with_replacement(range(1, 61 if L == 2 else 25), L):
            R = 1.0
            for N in w:
                R *= r2f(N)
            Rq = F(1)
            for N in w:
                Rq *= ratio(N)
            for p in (2, 3, 5, 7):
                E = sum(factor(N).get(p, 0) for N in w)
                num, den = factor(Rq.numerator), factor(Rq.denominator)
                need(num.get(p, 0) - den.get(p, 0) >= -E)
                for a_ in (1.0001, 1.5, 3.0):
                    if E:
                        need(sum(r2f(p ** j - 1) ** -a_ for j in range(1, E + 1)) > E * R ** -a_,
                             f"w={w} p={p} a={a_}")
                        n += 1
    return (f"drift inequality of the proof holds in {n} cases (composites of 2-3 labels); "
            f"roots: nesting {s0[0]:.6f}..{s0[1]:.6f}, +x16 {s16[0]:.6f}, +x64/3 {s64[0]:.6f}, "
            f"+x2 {s2[0]:.6f} (reproduces the recorded 1.680811); partial drift sums at 2,3 positive")


@check("K09", "T6 reversible reachability")
def k09():
    def path(p, m):
        """Vertices of a walk from p*m to m using one-step moves in either direction (p prime)."""
        if p == 2:                                    # 2m -> 9m, then 9m -> 3m -> m
            return [2 * m] + path(3, 3 * m) + path(3, m)[1:]
        if p == 3:                                    # 3m -> 16m <- 4m <- m
            return [3 * m, 16 * m, 4 * m, m]
        out, rest = [p * m], (p + 1) ** 2 * m          # pm -> (p+1)^2 m
        out.append(rest)
        for q, e in factor(p + 1).items():
            for _ in range(2 * e):
                rest //= q
                out += path(q, rest)[1:]
        return out
    n = edges = 0
    for p in range(2, 200):
        if is_prime(p):
            for m in range(1, 41):
                w = path(p, m)
                need(w[0] == p * m and w[-1] == m)
                for u, v in zip(w, w[1:]):
                    need(gk_edge(u, v), f"not an edge {u} {v}")
                    edges += 1
                n += 1
    return f"{n} walks from pm to m (primes p<200, m<=40) constructed as in the proof; all {edges} steps are legal one-step moves"


@check("K10", "T5 common refinement, nesting witness")
def k10():
    need(ratio(8) * ratio(9) == ratio(1) * ratio(2) * ratio(4) == F(225, 2))
    h = gk_histories(8, 900)
    contents = {tuple(sorted(w)) for w in h}
    need((8, 9) in contents and (1, 2, 4) in contents, str(h))
    Y = 800
    W = word_sets(G2(Y), Y)
    first = None
    for y in range(1, Y + 1):
        seen = {}
        for w in W[y]:
            if w:
                seen.setdefault(anchor(w)[1], set()).add(tuple(sorted(w)))
        if any(len(v) > 1 for v in seen.values()):
            first = (y, [sorted(tuple(map(str, c)) for c in v) for v in seen.values() if len(v) > 1][0])
            break
    need(first and first[0] == 784, str(first))
    return f"r8 r9 = r1 r2 r4; both realised 8->900 ({len(h)} histories); least different-content merger y<=800 is 784 (agrees with the recorded value)"


@check("K11", "T5 explicit relation")
def k11():
    for k in range(2, 41):
        r1, r2, r3 = (ratio(N, k) for N in (1, 2, 3))
        need(r2 ** (k * (k - 1)) * r3 ** (k * k) == r1 ** (k * k + 2 * k - 1), f"k={k}")
    need(ratio(2) ** 2 * ratio(3) ** 4 == 4 ** 7)
    return "r2^(k(k-1)) r3^(k^2) = r1^(k^2+2k-1) holds exactly for k = 2..40 (k=2: r2^2 r3^4 = r1^7)"


def in_monoid_factorisations(q, k):
    """All label multisets with product q.  r_a > a, so only labels a < q occur;
    ratios need not increase with the label (k >= 3), so they are sorted by value."""
    gens = sorted((ratio(a, k), a) for a in range(1, int(q) + 1) if ratio(a, k) <= q)

    def go(rem, start):
        res = []
        for i in range(start, len(gens)):
            r, a = gens[i]
            if r > rem:
                break
            if r == rem:
                res.append([a])
            elif rem / r >= r:
                res.extend([[a] + t for t in go(rem / r, i)])
        return res

    return go(q, 0)


@check("K12", "T7 successor from the value monoid")
def k12():
    for k, Nmax in ((2, 120), (3, 60)):
        for N in range(1, Nmax + 1):
            found = []
            for z in range(1, N + 25):
                x, y = N ** (k - 1), z ** k
                if gcd(x, y) != 1 or y <= x:
                    continue
                fs = in_monoid_factorisations(F(y, x), k)
                if fs and all(len(f) == 1 for f in fs):      # member and an atom
                    found.append(z)
            need(found == [N + 1], f"k={k} N={N}: {found}")
    return "the unique z <= N+24 with (N^(k-1), z^k) an atom pair of the value monoid is N+1: N<=120 (k=2), N<=60 (k=3)"


@check("K13", "T7 successor from reachability")
def k13():
    for k, Y in ((2, 2500), (3, 8000)):
        ratios = [ratio(a, k) for a in range(1, Y) if (a + 1) ** k <= Y]
        cov = covering_pairs(reach_pairs(ratios, Y))
        got = {(x, y) for x, y in cov if gcd(x, y) == 1}
        want = {(a ** (k - 1), (a + 1) ** k) for a in range(1, Y) if (a + 1) ** k <= Y}
        need(got == want, f"k={k}: extra {sorted(got - want)[:5]} missing {sorted(want - got)[:5]}")
    return "coprime covering pairs of reachability are exactly (a^(k-1),(a+1)^k): all states <=2500 (k=2), <=8000 (k=3)"


@check("K14", "T7 undirected one-step relation")
def k14():
    for k in (2, 3):
        for t in range(1, 801 if k == 2 else 301):
            if kroot(t, k) is not None:
                continue
            sols = [u for u in range(1, 3 * t + 12)
                    if gcd(t ** (k - 1), u ** k) == 1 and gk_edge(t ** (k - 1), u ** k, k)]
            need(sols == [t + 1], f"k={k} t={t}: {sols}")
    two = [u for u in range(1, 80) if gcd(25, u * u) == 1 and gk_edge(25, u * u)]
    need(two == [2, 26], str(two))
    n = 0
    for k in (2, 3):
        for a, b, c in product(range(1, 31), repeat=3):
            q = 2
            while not (is_prime(q) and a % q and b % q and c % q):
                q += 1
            def S(t):
                need(kroot(t, k) is None, "argument is a k-th power")
                need(gk_edge(t ** (k - 1), (t + 1) ** k, k))
                return t + 1
            lhs = S(q * a * c) * S(q * b * c)
            rhs = S(q * c * c * S(q * a * b))
            need((lhs == rhs) == (a + b == c))
            n += 1
    return f"successor on non-powers recovered (t<=800 k=2, t<=300 k=3); control t=25 has two solutions {two}; addition identity checked on {n} triples"


@check("K15", "T8 transport by a permutation of primes")
def k15():
    def swap(x):
        x = F(x)
        def s(n):
            out = 1
            for p, e in factor(n).items():
                out *= {3: 5, 5: 3}.get(p, p) ** e
            return out
        return F(s(x.numerator), s(x.denominator))
    P = [ratio(N) for N in range(1, 7)]
    Q = [swap(r) for r in P]
    n = 0
    for L in range(1, 5):
        for w in product(range(len(P)), repeat=L):
            K0, Q0 = anchor([P[i] for i in w])
            K1, Q1 = anchor([Q[i] for i in w])
            need(F(K1) == swap(K0) and Q1 == swap(Q0))
            n += 1
    def root(rs):
        lo, hi = 0.01, 5.0
        for _ in range(80):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if sum(r ** -m for r in rs) > 1 else (lo, m)
        return lo
    a, b = root((2, 3)), root((2, 5))
    need(a - b > 0.1)
    def count(rs, X):
        def go(v):
            return sum(1 + go(v * r) for r in rs if v * r <= X)
        return go(1)
    c = (count((2, 3), 10 ** 6), count((2, 5), 10 ** 6))
    need(c[0] > c[1])
    return f"anchors and products commute with the swap 3<->5 on {n} words; abscissae {a:.6f} vs {b:.6f}; words with E<=10^6: {c[0]} vs {c[1]}"


@check("K16", "T9 the case k=1")
def k16():
    Y = 600
    succ = reach_pairs([F(N + 1) for N in range(1, Y)], Y)
    for x in range(1, Y + 1):
        need(succ[x] == set(range(2 * x, Y + 1, x)))
    prim = {F(y, x) for x, y in covering_pairs(succ) if gcd(x, y) == 1}
    need(prim == {F(p) for p in range(2, Y + 1) if is_prime(p)}, "Prim differs from the primes")
    return f"k=1: reachability equals proper divisibility and Prim equals the set of primes (states <= {Y})"


@check("K17", "C3.2 hierarchy of generator sets")
def k17():
    A, B = F(9, 2), F(16, 3)
    P = [A, B, F(24)]
    prim, _, _ = primitive_and_closure(reach_pairs(P, 200))
    need(F(24) in prim and A * B == 24)
    prim2, _, _ = primitive_and_closure(reach_pairs([F(2), F(4)], 64))
    need(prim2 == {F(2)})
    _, cl, _ = primitive_and_closure(reach_pairs([A, B], 200))
    need(F(24) not in cl)
    return "24 is primitive but not a value atom in {9/2,16/3,24}; 4 is not primitive in {2,4}; 24 lies in M but not in Cl for {9/2,16/3}"


@check("K18", "T2 identity levels are distinct")
def k18():
    Y = 600
    def data(P):
        W = word_sets(P, Y)
        rho = [ancestry_core(W[y]) for y in range(1, Y + 1)]
        return reach_pairs(P, Y), rho
    def in_monoid(P, R):
        return bool(words_with_product(P, R))
    A, B = [F(2)], [F(2), F(4)]
    need(data(A) == data(B) and set(A) != set(B))
    C, D = [F(2), F(3)], [F(3, 2), F(2), F(3)]
    (rc, ac), (rd, ad) = data(C), data(D)
    need(ac == ad and rc != rd and 3 in rd[2] and 3 not in rc[2])
    need(not in_monoid(C, F(3, 2)) and in_monoid(D, F(3, 2)))
    G, H = [F(9, 2), F(16, 3)], [F(9, 2), F(16, 3), F(24)]
    (rg, ag), (rh, ah) = data(G), data(H)
    need(in_monoid(G, F(24)) and rg != rh and ag != ah and (ag[23], ah[23]) == (1, 24))
    return ("{2}~{2,4}: same reachability, different one-step; {2,3} vs {2,3,3/2}: same cores, different reachability "
            "and value monoid; {9/2,16/3} vs +24: same value monoid, different reachability and cores (states <= 600)")
