"""Independent finite checks of the explicit examples and figure data of Part I.
Standard library only. A finite check does not replace a proof."""
from fractions import Fraction as F
from math import gcd, lcm, prod
from itertools import combinations_with_replacement


def r(N, k=2):
    return F((N + 1) ** k, N ** (k - 1))


def succ(x, k=2, cap=None):
    N = 1
    while N ** (k - 1) <= x:
        if x % N ** (k - 1) == 0:
            y = x // N ** (k - 1) * (N + 1) ** k
            if cap is None or y <= cap:
                yield N, y
        N += 1


def KQ(word):
    q, K = F(1), 1
    for s in word:
        q *= s
        K = lcm(K, q.denominator)
    return K, q


ok = []
# atoms (Theorem: no ratio is a product of others), small range
for k in (2, 3, 4):
    gens = {r(N, k) for N in range(1, 200)}
    low = sorted(g for g in gens if g <= 200)
    for l in (2, 3):
        assert all(prod(c) not in gens for c in combinations_with_replacement(low, l) if prod(c) <= 200)
ok.append("atoms: no product of 2 or 3 ratios up to 200 is a ratio (k=2,3,4)")
# the composite examples
for word, den, E in [((1, 1), 1, 16), ((1, 3), 3, 64), ((2, 3), 2, 48), ((3, 2), 3, 72)]:
    K, Q = KQ([r(n) for n in word])
    assert K == den and K * Q == E, (word, K, Q)
ok.append("composites 16, 64/3, 24: least sources as stated")
# core and value example
P = [F(9, 2), F(16, 3)]
E = []
for l in (1, 2):
    for i in range(2 ** l):
        w = [P[(i >> j) & 1] for j in range(l)]
        K, Q = KQ(w)
        if Q <= 24:
            E.append(K * Q)
assert sorted(set(map(int, E))) == [9, 16, 48, 72, 81] and all(24 % e for e in E)
assert P[0] * P[1] == 24
ok.append("pair {9/2,16/3}: E values 9,16,81,48,72, none divides 24")
# refinement failure
for k in range(2, 8):
    assert r(2, k) ** (k * (k - 1)) * r(3, k) ** (k * k) == r(1, k) ** (k * k + 2 * k - 1)
assert r(8) * r(9) == r(1) * r(2) * r(4) == F(225, 2)
for src, word in [(8, (8, 9)), (8, (1, 4, 2))]:
    x = src
    for N in word:
        assert x % N == 0
        x = x // N * (N + 1) ** 2
    assert x == 900
ok.append("refinement identities (k=2..7) and histories 8 -> 900")
# translation lemma, finite range
for k in (2, 3, 4):
    vals = {}
    for a in range(2, 200):
        for e in range(2, 200):
            vals[r(a, k) * r(e, k)] = (a, e)
    assert all(r(1, k) * r(f, k) not in vals for f in range(1, 3000))
ok.append("r1 rf != ra re for 2<=a,e<200, f<3000 (k=2,3,4)")
# degree formula and difference sequences
def val(n, p):
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def delta_formula(x, k):
    out, p = 1, 2
    while x > 1:
        if x % p == 0:
            v = val(x, p)
            out *= v // (k - 1) + 1
            x //= p ** v
        p += 1
    return out


for k in (2, 3, 4):
    assert all(delta_formula(x, k) == sum(1 for _ in succ(x, k)) for x in range(1, 3000))
diffs = {k: [delta_formula(2 ** (k * (j + 1)), k) - delta_formula(2 ** (k * j), k) for j in range(13)] for k in (2, 3, 4, 5)}
ok.append("degree formula, x<3000; differences along 2^{kj}: " + str(diffs))
# arithmetic identity
for a in range(1, 40):
    for b in range(1, 40):
        for c in range(1, 80):
            assert ((a * c + 1) * (b * c + 1) == c * c * (a * b + 1) + 1) == (a + b == c)
ok.append("Robinson identity, a,b<40, c<80")
# abscissae by bisection
def root(f):
    lo, hi = 0.01, 5.0
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(m) > 1 else (lo, m)
    return lo


a23 = root(lambda a: 2 ** -a + 3 ** -a)
a25 = root(lambda a: 2 ** -a + 5 ** -a)
assert abs(a23 - 0.787885) < 1e-5 and abs(a25 - 0.638731) < 1e-5
ok.append(f"abscissae {a23:.6f}, {a25:.6f}")
# cover graph used in the figure
CAP = 450
seen, todo, edges = {1}, [1], []
while todo:
    x = todo.pop()
    for N, y in succ(x, 2, CAP):
        edges.append((x, y, N))
        if y not in seen:
            seen.add(y)
            todo.append(y)
ok.append(f"states reachable from 1 up to {CAP}: {sorted(seen)}")
print("\n".join(ok))
print("EDGES", sorted(edges))

# critical exponents: B(a) = sum_{N>=1} (N + 2 + 1/N)^(-a), tail by Euler-Maclaurin
def B(a, M=20000):
    f = lambda t: (t + 2 + 1 / t) ** -a          # = t^a (t+1)^(-2a)
    head = sum(f(n) for n in range(1, M))
    # tail integral from M: f(t) = (t+1)^(-a) (1 - 1/(t+1))^a, expanded in u = t+1
    u, c, integral = M + 1.0, 1.0, 0.0
    for j in range(8):
        integral += c * u ** (1 - a - j) / (a + j - 1)
        c *= -(a - j) / (j + 1)
    d = (f(M + 1e-3) - f(M - 1e-3)) / 2e-3
    return head + integral + f(M) / 2 - d / 12


sc = root(B)
s64 = root(lambda a: B(a) + (64 / 3) ** -a)
s16 = root(lambda a: B(a) + 16 ** -a)
print(f"sigma_c {sc:.6f}  sigma_64/3 {s64:.6f}  sigma_16 {s16:.6f}")
assert abs(sc - 1.546381) < 2e-6 and abs(s64 - 1.549338) < 2e-6 and abs(s16 - 1.550994) < 2e-6
