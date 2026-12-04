"""Finite checks accompanying IAS-I v006. They test the written statements and their ingredients;
the theorems rest on the proofs."""
import json
import os
import random
from fractions import Fraction
from itertools import combinations_with_replacement
from math import gcd, isqrt

from core import ball, factor, is_prime, labels, lower, step, upper
from search import first_exclusion, search
from selfmaps import (admissible_d, exceptional, induced_on, leaf_set_map, neighbours, one_leaf,
                      root_family, squarefree)

CHECKS = []
HERE = os.path.dirname(os.path.abspath(__file__))


def check(cid, ref):
    def wrap(fn):
        CHECKS.append((cid, ref, fn))
        return fn
    return wrap


def need(cond, detail=""):
    if not cond:
        raise AssertionError(detail)


def r(n, k=2):
    return Fraction((n + 1) ** k, n ** (k - 1))


def primes_of(n):
    return set(factor(n))


@check("K01", "T2 root family: all neighbours of f(1), and the induced property on finite sets")
def k01():
    pairs = 0
    for k in (2, 3, 4, 5):
        for q in range(3, 121):
            y = (2 * q - 1) ** (k - 1)
            edge = q ** k * 2 ** k
            in_copy = {w for w in neighbours(y, k) if w % q ** k == 0}
            need(in_copy == {edge} and edge in upper(y, k) and y % q ** k != 0, (k, q, y, in_copy))
            pairs += 1
    sizes = []
    for k, R in ((2, 5), (3, 7), (4, 7)):
        V = set(ball(1, R, k)) | set(range(1, 1500))
        for q in range(3, 12):
            ok, detail = induced_on(root_family(q, k), V, k)
            need(ok, (k, q, detail))
        sizes.append(len(V))
    return f"{pairs} pairs (k, q), k=2..5, q<=120: complete neighbourhood of f(1); induced on sets of sizes {sizes} for q<=11"


@check("K02", "T3 relocation of arbitrary sets of leaves, k >= 3")
def k02():
    local = 0
    for k in (3, 4, 5):
        for q in (3, 4, 5, 7):
            D = 2 * q - 1
            Lam = [x for x in range(1, 700) if squarefree(x) and gcd(x, q * D) == 1]
            ys = {x * D ** (k - 1) for x in Lam}
            for x in Lam:
                y = x * D ** (k - 1)
                edge = q ** k * 2 ** k * x
                nb = neighbours(y, k)
                need({w for w in nb if w % q ** k == 0} == {edge} and edge in upper(y, k), (k, q, x))
                need(not (nb & ys) and y % q ** k != 0, (k, q, x, "adjacent relocated states"))
                local += 1
    maps = 0
    rng = random.Random(6)
    for k, R in ((3, 6), (4, 6)):
        V = set(ball(1, R, k)) | set(range(1, 1500))
        Lam = sorted(x for x in V if squarefree(x) and gcd(x, 15) == 1)
        subsets = [set(Lam), set(), {x for x in Lam if x % 7 == 1}] + [
            set(rng.sample(Lam, len(Lam) // 2)) for _ in range(3)]
        for L in subsets:
            ok, detail = induced_on(leaf_set_map(L, 3, k), V, k)
            need(ok, (k, detail))
            maps += 1
    return f"{local} relocated leaves checked against their complete neighbourhoods; {maps} maps f_L induced on finite sets"


@check("K03", "T4 a single relocated leaf: x is taken to (2x-1)^(k-1), prime to x")
def k03():
    count = nonsqf = 0
    for k in (3, 4, 5):
        for x in range(3, 400):
            if not squarefree(x):
                continue
            y = (2 * x - 1) ** (k - 1)
            c = x ** (k - 1)
            same = {w for w in neighbours(y, k) if w % c == 0 and w // c != x}
            edge = c * 2 ** k * x
            need(same == {edge} and edge in upper(y, k) and gcd(x, y) == 1 and neighbours(x, k) == {2 ** k * x},
                 (k, x, same))
            count += 1
            nonsqf += not squarefree(2 * x - 1)
    maps = 0
    for k, R in ((3, 6), (4, 6)):
        V0 = set(range(1, 1200))
        for x in (3, 5, 6, 7, 13, 14, 41, 61):
            ok, detail = induced_on(one_leaf(x, k), V0 | set(ball(x, R, k)), k)
            need(ok, (k, x, detail))
            maps += 1
    need(one_leaf(3, 3)(3) == 25)
    return f"{count} pairs (k, x), x<400 ({nonsqf} with 2x-1 not squarefree); {maps} maps induced on finite sets; 3 -> 25 for k=3"


@check("K04", "L5 algebraic ingredient: solutions of r_b r_e = r_u r_v with u != b")
def k04():
    total = 0
    for k, N in ((2, 600), (3, 300), (4, 200)):
        vals = [None] + [r(n, k) for n in range(1, N + 1)]
        table = {}
        for a in range(1, N + 1):
            for b in range(a, N + 1):
                table.setdefault(vals[a] * vals[b], []).append((a, b))
        for pairs in table.values():
            for a, b in pairs:
                for c, d in pairs:
                    for bb, e in ((a, b), (b, a)):
                        for u, v in ((c, d), (d, c)):
                            if u == bb:
                                continue
                            if bb == 1:
                                need(v == 1 and e == u, (k, bb, e, u, v))
                            if v == 1:
                                need(bb == 1, (k, bb, e, u, v))
                            total += 1
    return f"{total} ordered solutions with u != b (labels to 600, 300, 200 for k=2,3,4) satisfy b=1 <=> v=1, then e=u"


@check("K05", "L6 connectivity without the translation step, k = 2")
def k05():
    for N in range(2, 3000):
        need(N * r(N) == (N + 1) ** 2, N)
    bound = 100000
    seen, stack = {2}, [2]
    while stack:
        x = stack.pop()
        nxt = [step(x, N, 2) for N in labels(x, 2) if N >= 2]
        nxt += [w for w in lower(x, 2) if w >= 2 and x != 4 * w]
        for y in nxt:
            if y <= bound and y not in seen:
                seen.add(y)
                stack.append(y)
    miss = [x for x in range(2, 201) if x not in seen]
    need(not miss, miss)
    return f"every x in 2..200 is joined to 2 by steps with labels >= 2 through states <= {bound}"


@check("K06", "T8 direct scan: r_l r_{p(p-2)} = r_m r_p")
def k06():
    top, cases = 601, 0
    for p in range(5, top + 1, 2):
        c = r(p * (p - 2)) / r(p)
        for l in range(1, 6 * p + 60):
            v = r(l) * c
            a, b = v.numerator, v.denominator          # r_m = (m+1)^2/m is in lowest terms
            if a == (b + 1) ** 2:
                need((l, b) == (p, p * (p - 2)), (p, l, b))
            cases += 1
        need(r(p) * r(p * (p - 2)) == r(p * (p - 2)) * r(p))
    return f"{cases} pairs (p, l), odd p<={top}, l<6p+60: the only solutions are l=p, m=p(p-2)"


@check("K07", "T8 equation E1 solved exhaustively in the branch j>0")
def k07():
    count = 0
    for p in range(5, 4002, 2):
        Q = (p - 1) ** 2
        for a in factor_divisors(p + 1):
            for j in range(1, a):
                num = (p - 3) * a * a - j * (j - 2 * a)
                den = (p - 3) * a + j * Q                 # from (p-3)a(a-b) = j(bQ-2a+j)
                count += 1
                if num % den:
                    continue
                b = num // den
                if b < 1 or gcd(a, b) != 1:
                    continue
                if (p + 1) * b % a or Q * b % (a - j):
                    continue
                l, m = (p + 1) * b // a - 1, Q * b // (a - j) - 1
                need(not (l >= 1 and m >= 1 and r(l) * r(p * (p - 2)) == r(m) * r(p)), (p, a, j, b, l, m))
    return f"{count} triples (p, a, j), odd p<=4001, a | p+1, 0<j<a: no solution"


def factor_divisors(n):
    ds = [1]
    for p, e in factor(n).items():
        ds = [d * p ** i for d in ds for i in range(e + 1)]
    return ds


@check("K08", "L9 the six-step word and its only admissible image labels")
def k08():
    word = (2, 2, 3, 3, 3, 3)
    words = 0
    for x in range(4, 4001, 4):
        z = x
        for a in word:
            need(z % a == 0, (x, a, z))
            z = step(z, a, 2)
        need(z == 4 ** 7 * x, x)
        words += 1
    cand = [n for n in range(2, 500) if r(n) * r(2) ** 5 <= 4 ** 7]
    sols = []
    for c in combinations_with_replacement(cand, 6):
        v = Fraction(1)
        for n in c:
            v *= r(n)
        if v == 4 ** 7:
            sols.append(c)
    need(cand == [2, 3, 4, 5, 6] and sols == [word], (cand, sols))
    need(r(2) ** 2 * r(3) ** 3 == 3072)
    return f"word legal from {words} states 4|x; candidates {cand}; unique multiset of image labels {sols[0]}"


@check("K09", "T10 move sequences realising a ratio in <2,3>")
def k09():
    rng, done = random.Random(10), 0
    for _ in range(3000):
        z = rng.randrange(2, 5000)
        n, al, ga = rng.randrange(-4, 5), rng.randrange(-5, 6), rng.randrange(-5, 6)
        u = Fraction(4) ** n * r(2) ** al * r(3) ** ga
        zu = z * u
        if zu.denominator != 1 or zu < 2:
            continue
        M = 60
        s = Fraction(4 ** M * z)
        raising = [(2, 1)] * max(al, 0) + [(3, -1)] * max(-ga, 0)
        lowering = [(3, 1)] * max(ga, 0) + [(2, -1)] * max(-al, 0)
        for a, sign in raising + lowering:
            t = s * r(a) ** sign
            source = s if sign == 1 else t
            need(s.denominator == 1 and t.denominator == 1 and source.numerator % a == 0, (z, n, al, ga, a, sign))
            s = t
        need(s == 4 ** (M - n) * zu.numerator, (z, n, al, ga))
        done += 1
    need(done >= 100, done)
    return f"{done} random pairs (z, u) with zu an integer >= 2: every move legal, each path ends at 4^(M-n) zu"


@check("K10", "T10 induction identities at the labels p and p(p-2)")
def k10():
    count = 0
    for p in (q for q in range(5, 300) if is_prime(q)):
        for y in range(1, 60):
            x = (p - 2) * p * y
            z1, z2 = step(x, p, 2), step(x, p * (p - 2), 2)
            need(z1 == y * (p - 2) * (p + 1) ** 2 and z2 == y * (p - 1) ** 4, (p, y))
            need(all(q < p for n in (p - 2, p + 1, p - 1) for q in primes_of(n)), p)
            count += 1
    return f"{count} pairs (p, y): z1, z2 as stated, all new prime factors below p"


def direct_root_values(c):
    """All y such that 1 -> y, x -> cx (x >= 2) preserves and reflects covers, by complete neighbourhoods."""
    out = []
    for y in sorted(lower(4 * c, 2)):
        if y % c == 0 and y // c >= 2:
            continue
        if all(not (z % c == 0 and z // c >= 2 and z != 4 * c) for z in neighbours(y, 2)):
            out.append(y)
    return out


@check("K11", "T11 values of f(1): complete neighbourhoods against the criterion")
def k11():
    top, exceptional_scales, largest = 1500, [], 1
    for c in range(1, top + 1):
        direct = direct_root_values(c)
        formula = sorted(4 * c * (d - 1) // (d * d) for d in admissible_d(c))
        need(direct == formula, (c, direct, formula))
        if len(direct) > 1:
            exceptional_scales.append(c)
        largest = max(largest, len(direct))
    need(exceptional_scales[0] == 9 and direct_root_values(9) == [5, 9])
    return (f"c<={top}: both lists agree; {len(exceptional_scales)} scales have a value other than c, the smallest "
            f"c=9; at most {largest} values for one scale")


@check("K12", "T11, C11.2 induced property and composition of the maps f_{c,d}")
def k12():
    V = set(ball(1, 5, 2)) | set(range(1, 800))
    maps = [(c, d) for c in (1, 2, 9, 12, 16, 25, 36, 49, 100, 144) for d in admissible_d(c)]
    for c, d in maps:
        ok, detail = induced_on(exceptional(c, d), V, 2)
        need(ok, (c, d, detail))
    comps = 0
    for c, d in maps:
        for c2, d2 in maps:
            d3 = d if (c2, d2) == (1, 2) else d2
            need(d3 in admissible_d(c * c2), (c, d, c2, d2))
            f, g, h = exceptional(c, d), exceptional(c2, d2), exceptional(c * c2, d3)
            need(all(f(g(x)) == h(x) for x in range(1, 50)), (c, d, c2, d2))
            comps += 1
    return f"{len(maps)} maps induced on {len(V)} states; {comps} compositions follow the stated law"


@check("K13", "F12 exclusions for self-embeddings that move the translation, 2<=x<=6, y<=30")
def k13():
    status, _, f = search(1, 5, 3, 200000)
    need(status == "yes" and f[4] != 20, "control: f_{9,6} must be found at x=1, y=5")
    need(search(2, 4, 3, 200000, moved=False)[0] == "yes", "control: m_2 must be found")
    rows, excluded, undecided = [], 0, []
    for x in range(2, 7):
        for y in range(1, 31):
            R, why = first_exclusion(x, y, 4, 40000)
            rows.append(dict(x=x, y=y, divides=y % x == 0, excluded_at_radius=R, undecided=why))
            if R is None:
                undecided.append((x, y))
            else:
                excluded += 1
    os.makedirs(os.path.join(HERE, "..", "outputs"), exist_ok=True)
    with open(os.path.join(HERE, "..", "outputs", "EXCLUSIONS.json"), "w", encoding="utf-8") as fh:
        json.dump(dict(radius_max=4, node_limit=40000, pairs=rows), fh, indent=1)
    free = [p for p in undecided if p[1] % p[0]]
    nondiv = [row for row in rows if not row["divides"]]
    need(len(rows) == 150 and excluded == 148 and undecided == [(2, 27), (5, 8)], (excluded, undecided))
    need(len(nondiv) == 107 and sum(row["excluded_at_radius"] is not None for row in nondiv) == 105, "counts of pairs x not dividing y")
    need(all(row["excluded_at_radius"] is not None for row in rows if row["divides"]), "divisible pairs")
    return (f"{excluded} of {len(rows)} pairs excluded; undecided {undecided}; "
            f"undecided with x not dividing y: {free}")


@check("K14", "OP32 record: the analogous equation for k = 3")
def k14():
    top, cases, found = 601, 0, []
    for p in range(5, top + 1, 2):
        c = r(p * (p - 2), 3) / r(p, 3)
        for l in range(1, 6 * p + 60):
            v = r(l, 3) * c
            m = isqrt(v.denominator)                    # r_m = (m+1)^3/m^2 is in lowest terms
            if m >= 1 and m * m == v.denominator and v.numerator == (m + 1) ** 3 and (l, m) != (p, p * (p - 2)):
                found.append((p, l, m))
            cases += 1
    need(not found, found)
    return f"{cases} pairs (p, l), odd p<={top}, l<6p+60, k=3: only l=p, m=p(p-2); a computation, not a proof"


@check("K15", "C2.1 cancellation and commutation in the monoid of self-embeddings")
def k15():
    cases = 0
    for k in (2, 3, 4, 5):
        for q in range(3, 40):
            f, m = root_family(q, k), (lambda x, c=q ** k: c * x)
            need(f(1) != m(1) and gcd(2 * q - 1, q) == 1, (k, q))
            for x in range(1, 400):
                need(f(2 * x) == m(2 * x), (k, q, x))                      # f o m_2 = m_{q^k} o m_2
                cases += 1
            need(f(2) == 2 * q ** k and 2 * f(1) == 2 * (2 * q - 1) ** (k - 1) and f(2) != 2 * f(1), (k, q))
    V = set(ball(1, 5, 2)) | set(range(1, 600))
    f = root_family(3, 2)
    need(induced_on(lambda x: f(2 * x), V, 2)[0] and induced_on(lambda x: 2 * f(x), V, 2)[0], "compositions are induced")
    return f"{cases} states: f_q o m_2 = m_(q^k) o m_2 for k=2..5, q<40; values at 1 differ; both compositions induced"


@check("K16", "C3.1 embeddings with the same image of 1 that differ only on leaves, k >= 3")
def k16():
    rng, maps = random.Random(16), 0
    for k, R in ((3, 6), (4, 6), (5, 5)):
        V = set(ball(1, R, k)) | set(range(1, 1500))
        Lam = sorted(x for x in V if squarefree(x) and x > 1 and gcd(x, 15) == 1)
        fs = []
        for _ in range(4):
            L = set(rng.sample(Lam, len(Lam) // 3))
            f = leaf_set_map(L, 3, k)
            ok, detail = induced_on(f, V, k)
            need(ok, (k, detail))
            need(f(1) == 3 ** k and all(f(x) == 3 ** k * x for x in V if x not in L), k)
            need(all(len(neighbours(x, k)) == 1 for x in L), "relocated states are leaves")
            fs.append((L, f))
            maps += 1
        need(len({frozenset(L) for L, _ in fs}) == len(fs) and any(fs[0][1](x) != fs[1][1](x) for x in V), k)
    return f"{maps} maps f_L with 1 not in L: f_L(1)=3^k, equal to m_(3^k) off L, induced on finite sets, pairwise different"
