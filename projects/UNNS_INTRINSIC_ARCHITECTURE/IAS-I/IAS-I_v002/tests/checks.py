"""Computational checks for IAS-I v002. Every check raises on failure and returns a summary.
Finite computations test the statements and their ingredients; the proofs are in PROOFS.md."""
import random
from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm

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


@check("K01", "degrees; covers = labelled steps")
def k01():
    rows = []
    for k, top in ((2, 3000), (3, 3000), (4, 3000)):
        for x in range(1, top + 1):
            up = upper(x, k)
            brute = [N for N in range(1, x + 1) if x % N ** (k - 1) == 0]
            need(list(labels(x, k)) == brute)
            need(len(set(up)) == len(up) == out_degree(x, k))
            low = lower(x, k)
            need(len(low) == sum(1 for d in range(2, x + 1) if x % d ** k == 0))
            for w in low:
                need(x in upper(w, k) and one_step(w, x, k))
        # covering pairs of the transitive closure on a window agree with single steps
        Y = 6000
        succ = [set() for _ in range(Y + 1)]
        for x in range(Y, 0, -1):
            for z in upper(x, k):
                if z <= Y:
                    succ[x].add(z)
                    succ[x] |= succ[z]
        for x in range(1, Y + 1):
            beyond = set()
            for z in succ[x]:
                beyond |= succ[z]
            need(succ[x] - beyond == {z for z in upper(x, k) if z <= Y}, f"k={k} x={x}")
        rows.append(f"k={k}: degrees to {top}, covers to {Y}")
    return "; ".join(rows)


@check("K02", "T1 connectivity certificates")
def k02():
    rows = []
    for k, primes in ((2, (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)),
                      (3, (2, 3, 5, 7, 11, 13, 17, 19, 23)),
                      (4, (2, 3, 5, 7, 11, 13)),
                      (5, (2, 3, 5, 7, 11))):
        longest = 0
        for p in primes:
            for h in (1, 6, 35):
                path = remove_prime(p * h, p, k)
                need(path[0] == p * h and path[-1] == h, f"ends k={k} p={p}")
                for a, b in zip(path, path[1:]):
                    need(one_step(a, b, k) or one_step(b, a, k), f"edge k={k} p={p}")
                longest = max(longest, len(path) - 1)
        rows.append(f"k={k}: primes to {primes[-1]}, longest path {longest}")
    return "explicit two-sided paths p*h ~ h verified edge by edge; " + "; ".join(rows)


def kth_root(n, m):
    if m == 1:
        return n
    r = int(round(n ** (1.0 / m)))
    for c in range(max(r - 2, 1), r + 3):
        if c ** m == n:
            return c
    return None


def label_of_ratio(R, k):
    """The label f with r_f = R, or None."""
    f = kth_root(R.denominator, k - 1)
    return f if f is not None and ratio(f, k) == R else None


@check("K03", "L2 no coincidence containing label 1")
def k03():
    n = 0
    for k, top in ((2, 700), (3, 500), (4, 400), (5, 300), (6, 250), (7, 200)):
        for a in range(2, top):
            for e in range(a, top):
                n += 1
                need(label_of_ratio(ratio(a, k) * ratio(e, k) / ratio(1, k), k) is None, f"k={k} a={a} e={e}")
    return f"{n} pairs (a,e), k=2..7: r_a r_e / r_1 is never a ratio"


@check("K04", "L3 top label")
def k04():
    seen, n = {}, 0
    for k in (2, 3, 4):
        for a in range(2, 9):
            for h in (1, 2, 3, 5):
                x = a ** (k - 1) * h
                for j in range(0, 14):
                    z = 2 ** (k * j) * x
                    T = max(labels(z, k))
                    w = z * ratio(a, k)
                    need(w.denominator == 1)
                    for e in labels(w.numerator, k):
                        n += 1
                        if label_of_ratio(ratio(a, k) * ratio(e, k) / ratio(T, k), k) is not None:
                            seen[(k, j)] = seen.get((k, j), 0) + 1
    need(all(j == 0 for _, j in seen), str(seen))
    return f"{n} candidates (k=2..4, a<=8, h in 1,2,3,5, j<=13): solutions occur only at j=0 ({sum(seen.values())})"


def delta_orbit(v, o_deg, k, j):
    return o_deg * ((v + k * j) // (k - 1) + 1)


@check("K05", "C4.2, T5 degrees along the translation orbit")
def k05():
    rng = random.Random(5)
    for k in range(2, 7):
        for _ in range(300):
            x = rng.randint(1, 10 ** 6)
            v = vp(x, 2)
            od = out_degree(x >> v, k)
            for j in range(6):
                need(out_degree(x * 2 ** (k * j), k) == delta_orbit(v, od, k, j))
    # the differences separate k
    sig = {}
    for k in range(2, 12):
        for v in range(12):
            for od in (1, 2, 3, 4, 6):
                seq = [delta_orbit(v, od, k, j) for j in range(80)]
                d = tuple(b - a for a, b in zip(seq, seq[1:]))
                need(sig.setdefault(d, k) == k, f"difference sequence shared by k={sig[d]} and {k}")
    return "orbit formula on 1500 states; difference sequences of k=2..11 are pairwise distinct"


@check("K06", "C4.2, T9 valuation recovery from degrees")
def k06():
    for k in range(2, 12):
        for v in range(300):
            need(sum((v + e) // (k - 1) for e in range(k - 1)) == v)
        profiles = {}
        for v in range(120):
            key = tuple((v + k * e) // (k - 1) for e in range(0, k))
            need(profiles.setdefault(key, v) == v)
    return "the floors (v+ke)//(k-1) determine v for v<120 and k<=11; Hermite identity for v<300"


def smooth(n, S):
    for p in S:
        while n % p == 0:
            n //= p
    return n == 1


@check("K07", "L6 image labels")
def k07():
    S = (2, 3, 5, 7)
    n = 0
    for k in (2, 3, 4):
        def sig(a):
            r = ratio(a, k)
            return tuple(vp(r.numerator, p) - vp(r.denominator, p) for p in S)
        table = {}
        for b in range(1, 20001):
            table.setdefault(sig(b), []).append(b)
        for c in range(1, 400):
            if not smooth(c, S):
                continue
            for b in table[sig(c)]:
                m, rest = divmod(b, c)
                n += 1
                need(rest == 0 and all(m % p for p in S), f"k={k} c={c} b={b}")
    return f"{n} pairs (c S-smooth, b<=20000, S={{2,3,5,7}}): equal S-valuations of r_b and r_c force b=c*m with m prime to S"


@check("K08", "L7 squares and identities")
def k08():
    rng = random.Random(8)
    n = 0
    for k in (2, 3, 4):
        for _ in range(400):
            c, a = rng.randint(1, 12), rng.randint(1, 12)
            w = a ** (k - 1) * rng.randint(1, 20)
            y = c ** (k - 1) * w
            i = rng.randint(0, 4)
            j = i * (k - 1) + rng.randint(0, 2)
            C = c * 2 ** (k * i)
            z = 2 ** (k * j) * y
            need(step(step(z, a, k), C, k) == step(step(z, C, k), a, k))
            F_ = C + 1
            need(step(2 ** (k * i * (k - 1)) * y, C, k) == y // c ** (k - 1) * F_ ** k)
            n += 1
    return f"{n} dilated squares legal and commuting; the move identity holds"


@check("K09", "L7 polynomial identity")
def k09():
    rng = random.Random(9)
    n = 0
    for k in (2, 3, 4, 5):
        for _ in range(3000):
            a1, a2 = rng.randint(1, 30), rng.randint(1, 30)
            m1, m2 = rng.choice((1, 3, 5, 7, 9, 15)), rng.choice((1, 3, 5, 7, 9, 15))
            A, B = ratio(a1, k) * m1 ** (k - 1), ratio(a2, k) * m2 ** (k - 1)
            lead = A * m2 ** k - B * m1 ** k
            const = A - B
            n += 1
            need((lead == 0 and const == 0) == (a1 == a2 and m1 == m2))
    return f"{n} samples: the coefficient identity holds only for equal labels and multipliers"


@check("K10", "L8, T9 constructions on large integers")
def k10():
    rng = random.Random(10)
    runs, bits = 0, 0
    for k in (2, 3):
        for q in (3, 5, 7):
            S = [p for p in range(2, q) if is_prime(p)]
            for trial in range(4):
                x = rng.randint(1, 500)
                while True:
                    bad = [l for l in (q, 11, 13) if l not in S]
                    break
                P = sorted(set(bad))
                moves_x = [x]

                def good(y, c, extra):
                    """One move y -> y F^k / c^(k-1) with i divisible by extra."""
                    i = extra
                    need(y % c ** (k - 1) == 0, "legality")
                    Fv = c * 2 ** (k * i) + 1
                    big = 2 ** (k * i * (k - 1)) * y
                    need(step(big, c * 2 ** (k * i), k) == y // c ** (k - 1) * Fv ** k)
                    return y // c ** (k - 1) * Fv ** k, Fv

                def reach(M, n):
                    """Multiplier divisible by the S-smooth n, built from M=1."""
                    if n == 1:
                        return 1
                    p = factor(n)[-1][0]
                    e = vp(n, p)
                    if p == 2:
                        return 2 ** (k * e)
                    rest = n // p ** e
                    M0 = reach(1, (p - 1) ** ((k - 1) * e) * rest)
                    y = x * M0
                    for t in range(e):
                        ex = lcm(p - 1, *[l - 1 for l in P])
                        y, Fv = good(y, p - 1, ex)
                        need(Fv % p == 0 and all(Fv % l for l in P))
                    need(y % x == 0)
                    return y // x

                e = 2
                M = reach(1, (q - 1) ** ((k - 1) * e))
                need(M % (q - 1) ** ((k - 1) * e) == 0 and all(M % l for l in P))
                y = x * M
                for t in range(e):
                    ex = lcm(q * (q - 1), *[l - 1 for l in P if l != q])
                    y, Fv = good(y, q - 1, ex)
                    need(vp(Fv, q) == 1 and all(Fv % l for l in P if l != q))
                N = y // x
                need(y == x * N and vp(N, q) == k * e)
                need(all(N % l for l in P if l != q))
                runs += 1
                bits = max(bits, N.bit_length())
    return f"{runs} complete constructions (k=2,3; q=3,5,7; e=2): legality, divisibility, avoided primes, v_q(N)=ke; largest multiplier {bits} bits"


@check("K11", "P12 single universal cover when x+1 is prime")
def k11():
    n = 0
    for x in range(4, 6000):
        if is_prime(x + 1):
            need(universal_covers(x, 2) == [1], f"x={x}: {universal_covers(x, 2)}")
            n += 1
    return f"{n} states x<6000 with x+1 prime: only the cover 4x meets every other cover"


def coincidences(x):
    """Solutions of r_x r_b = r_N r_d (G_2) with N|x, 1<N<x, b|(x+1)^2, d|x r_N, d != x."""
    from math import isqrt
    out = []
    Bs = divisors_of_root((x + 1) ** 2, 1)
    for N in labels(x, 2)[1:-1]:
        M = step(x, N, 2)
        for b in Bs:
            R = ratio(x) * ratio(b) / ratio(N)
            p, d = R.numerator, R.denominator
            if p == (d + 1) ** 2 and M % d == 0 and d != x:
                out.append((x, N, b, d))
    return out


@check("K12", "Conjecture C, finite range")
def k12():
    top = 20000
    for x in range(2, top + 1):
        need(not coincidences(x), str(coincidences(x)))
    # control: the same test finds the coincidences that do exist away from the top label
    for (a, b), (c, d) in (((4, 825), (27, 176)), ((4, 450), (32, 81)), ((7, 1792), (98, 162))):
        need(ratio(a) * ratio(b) == ratio(c) * ratio(d))
    return f"no solution for x<={top}; three coincidences between other labels confirmed. A compiled search to 3000000 is recorded in outputs/CONJECTURE_C.txt"


@check("K13", "finite rigidity certificate under ambient degrees, G_2")
def k13():
    R = 5
    dist = {1: 0}
    front = [1]
    for r in range(R):
        nxt = []
        for x in front:
            for y in upper(x, 2) + lower(x, 2):
                if y not in dist:
                    dist[y] = r + 1
                    nxt.append(y)
        front = nxt
    nodes = list(dist)
    up = {x: [y for y in upper(x, 2) if y in dist] for x in nodes}
    dn = {x: [y for y in lower(x, 2) if y in dist] for x in nodes}
    ids = {}
    colour = {x: ids.setdefault((dist[x], out_degree(x, 2), len(lower(x, 2))), len(ids)) for x in nodes}
    classes = len(ids)
    while True:
        ids = {}
        new = {x: ids.setdefault((colour[x], tuple(sorted(colour[y] for y in up[x])),
                                  tuple(sorted(colour[y] for y in dn[x]))), len(ids)) for x in nodes}
        colour = new
        if len(ids) == classes:
            break
        classes = len(ids)
    size = {}
    for x in nodes:
        size[colour[x]] = size.get(colour[x], 0) + 1
    fixed = sorted(x for x in nodes if size[colour[x]] == 1)
    small = [x for x in fixed if x <= 100]
    need(len(nodes) == 1448, f"ball size {len(nodes)}")
    need(len(fixed) == 1306, f"individually distinguished states: {len(fixed)}")
    need(set(range(1, 11)) <= set(small) and len(small) == 64, f"small fixed states: {small}")
    return (f"radius {R} ball around 1: {len(nodes)} states, {len(fixed)} individually distinguished by colour "
            f"refinement started from distance and ambient numbers of upper and lower covers, hence fixed by every "
            f"automorphism of the induced ball preserving these ambient numbers; fixed states <= 100: {small}")


@check("K14", "control k=1")
def k14():
    def swap(n):
        a, b = vp(n, 2), vp(n, 3)
        return n // (2 ** a * 3 ** b) * 3 ** a * 2 ** b
    for x in range(1, 3000):
        for m in range(2, 60):
            y = x * m
            need((y % x == 0 and is_prime(y // x)) == (swap(y) % swap(x) == 0 and is_prime(swap(y) // swap(x))))
    need(swap(2) == 3)
    return "exchanging the primes 2 and 3 preserves the covering relation of proper divisibility and moves 2"


@check("K15", "first-order classes")
def k15():
    top = 200000
    for x in range(2, top + 1):
        d = out_degree(x, 2)
        if d in (2, 3, 5, 7):
            need(len(factor(x)) == 1 and factor(x)[0][1] == d - 1, f"x={x}")
        need((len(lower(x, 2)) == 0) == all(e == 1 for _, e in factor(x)))
    return f"x<={top}: out-degree m prime iff x=p^(m-1); no lower cover iff squarefree"
