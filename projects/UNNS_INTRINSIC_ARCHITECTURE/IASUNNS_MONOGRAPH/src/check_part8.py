"""Exact checks of the statements added in version 0.8. Standard library only."""
from fractions import Fraction as Q
from math import gcd, isqrt
from functools import reduce
from itertools import combinations
import random

lcm = lambda a, b: a * b // gcd(a, b)
random.seed(8)
count = 0
def ok(c, msg):
    global count
    assert c, msg
    count += 1

def D(x):
    x = Q(x); a, b = x.numerator, x.denominator
    return [d for d in range(2, isqrt(a) + 1) if a % (d * d) == 0 and (d - 1) % b == 0]
nest = lambda M, N: Q(M * (N + 1) ** 2, N)

# 1. common values of a finite set of labels
for _ in range(200):
    S = random.sample(range(1, 9), random.randint(1, 3))
    step = Q(reduce(lcm, [(N + 1) ** 2 for N in S]), reduce(gcd, S))
    bound = 3 * step
    sets = [{nest(M, N) for M in range(1, int(bound / Q((N + 1) ** 2, N)) + 1)} for N in S]
    ok(set.intersection(*sets) == {step, 2 * step, 3 * step}, ("common", S))

# 2. collective step: monotonicity, divisibility of G
def C(x):
    d = D(x); L = reduce(lcm, d); G = reduce(gcd, [q - 1 for q in d])
    return x + Q(L * L, G), L, G
tested = 0
for a in range(1, 3000):
    for b in (1, 2, 3, 4, 5):
        x = Q(a, b)
        if x.denominator != b or not D(x): continue
        y, L, G = C(x)
        ok(set(D(x)) <= set(D(y)), ("mono", x))
        ok(C(y)[2] and G % C(y)[2] == 0, ("G", x))
        tested += 1

# 3. integers divisible by 4: G = 1 and eventually x_{n+3} = 4 x_n
def sigma_t(x):
    s, t, n, p = 1, 1, x, 2
    while p * p <= n:
        e = 0
        while n % p == 0: n //= p; e += 1
        s *= p ** (e // 2); t *= p ** (e % 2); p += 1
    return s, t * n
def step_pair(s, t):                      # (sigma, t) -> data of C(t sigma^2)
    u, w = sigma_t(t + 1)
    return s * u, w
for x in range(2, 2000):
    d = D(x)
    if d:
        ok((reduce(gcd, [q - 1 for q in d]) == 1) == (x % 4 == 0), ("G1", x))
for x in range(4, 40000, 4):
    s, t = sigma_t(x)
    seen = 0
    while t != 1:
        s2, t2 = step_pair(s, t); ok(s2 ** 2 * t2 == (t + 1) * s * s, "pair"); s, t = s2, t2
        seen += 1; assert seen < 200
    orbit = [(s, t)]
    for _ in range(6): orbit.append(step_pair(*orbit[-1]))
    vals = [a * a * b for a, b in orbit]
    ok(all(vals[i + 3] == 4 * vals[i] for i in range(4)), ("three", x))
    ok([b for _, b in orbit[:4]] == [1, 2, 3, 1], ("cycle", x))
# direct comparison with C on small states
for x in range(4, 400, 4):
    s, t = sigma_t(x); s2, t2 = step_pair(s, t)
    ok(C(Q(x))[0] == t2 * s2 * s2, ("C", x))

# 4. no least common descendant, no greatest common ancestor
def up(m): return {m // N * (N + 1) ** 2 for N in range(1, m + 1) if m % N == 0}
def desc(s, B):
    seen, st = {s}, [s]
    while st:
        for t in up(st.pop()):
            if t <= B and t not in seen: seen.add(t); st.append(t)
    return seen
def anc(t):
    out = {t}
    for d in D(t): out |= anc(t // (d * d) * (d - 1))
    return out
ok(desc(1, 100) & desc(2, 100) == {81, 100}, "join")
ok(100 not in desc(81, 100), "join2")
ok(anc(32) == {2, 6, 8, 32} and anc(300) == {2, 3, 6, 9, 12, 27, 48, 75, 300}, "meet")
ok(6 not in anc(2) and 2 not in anc(6), "meet2")

# 5. the new occurrence used against stationarity
def isprime(n): return n > 1 and all(n % p for p in range(2, isqrt(n) + 1))
for (x, d, e) in [(36, 2, 3), (Q(400, 3), 4, 10), (144, 3, 4)]:
    x = Q(x); a, b = x.numerator, x.denominator
    g = gcd(d - 1, e - 1); L = lcm(d, e); Delta = Q(L * L, g)
    p = max(g, L) + 1
    for _ in range(4):
        while not (isprime(p) and p % g == 1 % g): p += 1
        i = next(i for i in range(p * p) if (a * g // b + i * L * L) % (p * p) == 0)
        y = x + i * Delta
        ok(all((y.numerator % (q * q) == 0) and (q - 1) % y.denominator == 0 for q in (d, e, p)), "newocc")
        ok(Q(lcm(d, p) ** 2, gcd(d - 1, p - 1)).numerator % (p * p) == 0, "p2")
        p += 1

# 6. relations among multipliers realised by histories
R = lambda N: Q((N + 1) ** 2, N)
ok(R(1) ** 7 == R(2) ** 2 * R(3) ** 4, "rel")
def run(m, w):
    for N in w:
        assert m % N == 0
        m = m // N * (N + 1) ** 2
    return m
m = 1 ** 7 * 2 ** 2 * 3 ** 4
for _ in range(300):
    w1 = [1] * 7; w2 = [2, 2, 3, 3, 3, 3]; random.shuffle(w2)
    ok(run(m, w1) == run(m, w2), "realise")

# 7. escape radius for a perturbed expansion
for _ in range(2000):
    lam = Q(random.choice([-1, 1]) * random.randint(11, 40), 10)
    h = Q(random.randint(0, 30), 7); r = h / (abs(lam) - 1)
    u = random.choice([-1, 1]) * (r + Q(random.randint(1, 50), 100)); gap = abs(u) - r
    for n in range(1, 12):
        u = lam * u + random.choice([-1, 0, 1]) * h
        ok(abs(u) - r >= abs(lam) ** n * gap, "escape")

# 8. the minus sign in the rotation estimate for MAXPP
from math import log
def maxpp_f():
    f, n2 = 1.0, 0
    th = log(48) / log(864); f0 = f
    for n in range(1, 2000):
        if f > 0: f -= log(18); n2 += 1
        else: f += log(48)
        ok(abs((n2 - n * th) + (f - f0) / log(864)) < 1e-9, "sign")
maxpp_f()
print("version 0.8 checks passed:", count, "assertions;", tested, "collective states")
