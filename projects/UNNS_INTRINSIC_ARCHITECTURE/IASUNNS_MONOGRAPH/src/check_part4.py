"""Finite checks for Part IV. Standard library only. These checks do not replace the proofs."""
import random
from math import isqrt

N_CHECKS = 0


def ok(c, msg):
    global N_CHECKS
    N_CHECKS += 1
    assert c, msg


def divisors(x):
    small = [d for d in range(1, isqrt(x) + 1) if x % d == 0]
    return sorted(set(small + [x // d for d in small]))


def up(x):  # covers in G_2: x -> x(N+1)^2/N for N dividing x
    return [x // n * (n + 1) ** 2 for n in divisors(x)]


# distinct labels give distinct covers; 1 is the only state with one upper cover
for x in range(1, 3000):
    u = up(x)
    ok(len(u) == len(set(u)), ("repeated cover", x))
    ok((len(u) == 1) == (x == 1), ("one cover", x))

s = lambda x: 4 * x
t = lambda x: (x + 1) ** 2
h = lambda x: 2 * x + 1
for x in range(1, 5000):
    ok(t(h(x)) == s(t(x)), ("t h = s t", x))

# Theorem T4: the recursion for dyadic classes, as a membership test
def member(x, j, r):
    if j == 0:
        return True
    r %= 2 ** j
    if j == 1:
        odd = x == 1 or (x - 1) % 2 == 0 and x >= 3
        return odd if r == 1 else not odd
    if r % 2 == 1:
        return (x == 1 and r == 1) or (x >= 3 and x % 2 == 1 and member((x - 1) // 2, j - 1, (r - 1) // 2))
    if r % 4 == 0:
        return x % 4 == 0 and member(x // 4, j - 2, r // 4)
    if not (x % 2 == 0 and x % 4 != 0):
        return False
    if j == 2:
        return True
    w = x * (x + 2) // 8
    ok(h(s(w)) == t(x), ("w identity", x))
    return member(w, j - 2, r * (r + 2) // 8)


for j in range(1, 8):
    for r in range(2 ** j):
        for x in range(1, 700):
            ok(member(x, j, r) == (x % 2 ** j == r), ("class", j, r, x))


# dyadic map, symbols, codes
def D(x):
    if x == 1:
        return 1
    if x % 2:
        return (x - 1) // 2
    if x % 4 == 0:
        return x // 4
    return x * (x + 2) // 8


def sym(x):
    return "E" if x == 1 else "O" if x % 2 else "Z" if x % 4 == 0 else "T"


def code(x, n):
    out = []
    for _ in range(n):
        out.append(sym(x))
        if x == 1:
            break
        if x.bit_length() > 4000:
            break
        x = D(x)
    return "".join(out)


ok(code(10, 9) == "TOOOE" and code(9, 9) == "OZE" and code(6, 6) == "TTTTTT", "figure codes")
for x in range(1, 400):
    for y in range(x + 1, 400):
        d = y - x
        v = (d & -d).bit_length() - 1
        ok(code(x, v + 1) != code(y, v + 1), ("codes differ by position v2", x, y))

# periodic orbits x_l = 2(4^l - 1)
for l in range(1, 40):
    x0 = 2 * (4 ** l - 1)
    x, seen = x0, []
    for _ in range(l):
        seen.append(sym(x))
        x = D(x)
        if len(seen) < l:
            ok(x != x0, ("shorter period", l))
    ok(x == x0 and "".join(seen) == "T" + "Z" * (l - 1), ("cycle", l))

# survey of states up to 10^4
cycles = {2 * (4 ** l - 1) for l in range(1, 400)}
counts = {"one": 0, "cycle": 0, "large": 0, "other": 0}
for x0 in range(1, 10001):
    x, seen = x0, set()
    while True:
        if x == 1:
            counts["one"] += 1
            break
        if x in seen:
            y, orb = D(x), {x}
            while y != x:
                orb.add(y)
                y = D(y)
            counts["cycle" if orb & cycles else "other"] += 1
            break
        if x.bit_length() > 3000:
            counts["large"] += 1
            break
        seen.add(x)
        x = D(x)
print("survey", counts)
ok(counts == {"one": 2737, "cycle": 552, "large": 6711, "other": 0}, counts)

# arithmetic walks on the orbit I = {4^n}
for a in range(0, 12):
    for b in range(0, 12):
        u, w = 4 ** a, 1
        while w != 4 ** b:
            u, w = 4 * u, 4 * w
        ok(u == 4 ** (a + b), "Add walk")
        u, v = 4 ** a, 4 ** b
        while v != 1:
            u, v = 4 * u, v // 4
        ok(u == 4 ** (a + b), "backward Add walk")
        u, w = 1, 1
        while w != 4 ** b:
            u, w = u * 4 ** a, 4 * w
        ok(u == 4 ** (a * b), "Mul walk")

# monoid <2,3>: S(u,v) holds exactly for v = u + 2
H = lambda n: n == 0 or n >= 2
cov = lambda u: [u + 2, u + 3]
for u in [0] + list(range(2, 300)):
    two = {b2 for b1 in cov(u) for b2 in cov(b1)}
    got = [v for v in cov(u) if any(w in two for a in cov(v) for w in cov(a))]
    ok(got == [u + 2], ("S", u, got))
lower = [n for n in range(0, 300) if H(n) and not any(m >= 0 and H(m) and n in cov(m) for m in (n - 2, n - 3))]
ok(lower == [0], lower)

# identity phi(u)a reversed, palindromes, centres, parity
phi = lambda w: "".join("ab" if c == "a" else "a" for c in w)
T = lambda p: phi(p) + "a"
for _ in range(3000):
    u = "".join(random.choice("ab") for _ in range(random.randrange(0, 20)))
    ok(T(u)[::-1] == T(u[::-1]), ("reverse identity", u))
ps = ["aa"]
for j in range(1, 6):
    p = ps[-1]
    for _ in range(3):
        p = T(p)
    ps.append(p)
f = "a"
while len(f) < 3 * len(ps[-1]):
    f = phi(f)
for j, p in enumerate(ps):
    ok(p == p[::-1] and len(p) % 2 == 0, ("palindrome", j))
    ok(p in f, ("factor", j))
    if j:
        q = ps[j - 1]
        k = (len(p) - len(q)) // 2
        ok(len(p) > len(q) and p[k:k + len(q)] == q, ("centre", j))
big = ps[-1]
c0 = len(big) // 2 - 1  # index of position 0
ok("".join(big[c0 + i] for i in range(-5, 7)) == "aababaababaa", "window in the figure")
# only c = 0 passes the reflection test on a long window
M = 2000
for c in range(-300, 301):
    passes = all(big[c0 + c - i] == big[c0 + c + 1 + i] for i in range(M))
    ok(passes == (c == 0), ("centre of symmetry", c))

print("Part IV checks passed:", N_CHECKS)
