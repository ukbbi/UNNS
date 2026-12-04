"""Finite checks accompanying IAS-I v005. They test the written statements and their ingredients;
the theorems rest on the proofs."""
import random
from itertools import combinations, permutations
from math import gcd

from core import ball, factor, lower, upper
from embed import embeddings, finite_ball, pointed_ball, reaches

CHECKS = []


def check(cid, ref):
    def wrap(fn):
        CHECKS.append((cid, ref, fn))
        return fn
    return wrap


def need(cond, detail=""):
    if not cond:
        raise AssertionError(detail)


def refine(B, A):
    """Colour refinement of a pointed ball started from distance and induced degrees. Automorphisms
    fixing the centre preserve the classes, so a vertex alone in its class is fixed."""
    P = {u: [] for u in A}
    for u in A:
        for v in A[u]:
            P[v].append(u)
    ids = {}
    col = {u: ids.setdefault((B[u], len(A[u]), len(P[u])), len(ids)) for u in B}
    while True:
        count = len(ids)
        ids = {}
        col = {u: ids.setdefault((col[u], tuple(sorted(col[v] for v in A[u])),
                                  tuple(sorted(col[v] for v in P[u]))), len(ids)) for u in B}
        if len(ids) == count:
            return col


def random_connected(n, rng):
    adj = {i: set() for i in range(n)}
    for v in range(1, n):
        u = rng.randrange(v)
        a, b = (u, v) if rng.random() < 0.5 else (v, u)
        adj[a].add(b)
    for u in range(n):
        for v in range(n):
            if u != v and rng.random() < 0.12:
                adj[u].add(v)
    return adj


@check("K01", "T3(i) existential and universal parts against direct isomorphism of balls")
def k01():
    rng, graphs, cases, agree = random.Random(5), 150, 0, 0
    for _ in range(graphs):
        adj = random_connected(7, rng)
        x, z = rng.randrange(7), rng.randrange(7)
        for R in (0, 1, 2, 3):
            Bx, Ax = finite_ball(adj, x, R)
            Bz, Az = finite_ball(adj, z, R)
            E = bool(embeddings(Ax, x, adj, z))          # induced copy anywhere in the graph, root at z
            U = len(Bz) <= len(Bx)                       # no |B_R(x)|+1 elements within distance R of z
            others = [v for v in Bz if v != z]
            iso = len(Bx) == len(Bz) and any(
                all((b in Ax[a]) == (m[b] in Az[m[a]]) for a in Bx for b in Bx)
                for m in (dict(zip([x] + [v for v in Bx if v != x], [z] + list(p))) for p in permutations(others)))
            need((E and U) == iso, (adj, x, z, R, E, U, iso))
            cases += 1
            agree += iso
    return f"{cases} comparisons on {graphs} random connected digraphs on 7 vertices agree ({agree} isomorphic pairs)"


@check("K02", "P6 scaling is an induced embedding of the cover graph")
def k02():
    cases = 0
    for k in (2, 3, 4):
        for c in (2, 3, 6, 10, 12):
            for x in range(1, 241):
                need({v for v in upper(c * x, k) if v % c == 0} == {c * v for v in upper(x, k)}, (k, c, x))
                need({v for v in lower(c * x, k) if v % c == 0} == {c * v for v in lower(x, k)}, (k, c, x))
                cases += 1
    return f"{cases} states: upper and lower covers of cx inside cZ are the multiples of those of x"


@check("K03", "T7 the ball of the root occurs, induced, at every state")
def k03():
    cases = 0
    for k, R in ((2, 2), (3, 4), (4, 4)):
        B, A = pointed_ball(1, R, k)
        for z in range(2, 41):
            for u in B:
                need({v for v in upper(z * u, k) if v % z == 0 and v // z in B} == {z * v for v in A[u]}, (k, z, u))
            Bz = ball(z, R, k)
            need(all(z * u in Bz and Bz[z * u] <= B[u] for u in B), (k, z))
            cases += 1
    return f"{cases} states z: z times the ball of 1 is an induced pointed copy inside the ball of z"


@check("K04", "T7 no state other than 1 has all its finite patterns at 1 (sample)")
def k04():
    out = []
    for k, top, rmax in ((2, 400, 1), (3, 30, 8), (4, 30, 8)):
        sizes = {R: len(ball(1, R, k)) for R in range(1, rmax + 1)}
        worst, left = 0, []
        for z in range(2, top + 1):
            for R in range(1, rmax + 1):
                if len(ball(z, R, k)) > sizes[R]:        # a ball with more elements cannot embed
                    worst = max(worst, R)
                    break
            else:
                left.append(z)
        for z in left:                                   # otherwise search for an induced embedding
            for R in range(1, rmax + 1):
                _, A = pointed_ball(z, R, k)
                _, T = pointed_ball(1, R, k)
                if not embeddings(A, z, T, 1):
                    worst = max(worst, R)
                    break
            else:
                need(False, (k, z))
        out.append(f"k={k}: z<=" + f"{top} excluded by radius {worst}")
    return "; ".join(out)


@check("K05", "T7 radius at which an automorphism of the ball of 1 must fix x")
def k05():
    rows = []
    for k, Rmax in ((2, 5), (3, 7), (4, 7)):
        first = {}
        for R in range(1, Rmax + 1):
            B, A = pointed_ball(1, R, k)
            col = refine(B, A)
            size = {}
            for u in B:
                size[col[u]] = size.get(col[u], 0) + 1
            for u in B:
                if size[col[u]] == 1:
                    first.setdefault(u, R)
        rows.append(f"k={k}: {len(first)} states certified by radius {Rmax}, smallest "
                    + ",".join(f"{u}:{first[u]}" for u in sorted(first)[:5]))
        need(first[1] == 1 and first[2 ** k] == 1)
    return "; ".join(rows)


@check("K06", "C7.1 the universal formula for 1 in G_2")
def k06():
    need([x for x in range(1, 100001) if len(upper(x, 2)) <= 1] == [1])
    return "exactly one state x<=100000 has at most one upper cover, namely 1"


@check("K07", "T8 finite parts of the scaling limit lie in G_k")
def k07():
    rng, cases = random.Random(8), 0
    from fractions import Fraction
    for k in (2, 3):
        r = {N: Fraction((N + 1) ** k, N ** (k - 1)) for N in range(1, 13)}
        for _ in range(300):
            q = Fraction(rng.randint(1, 30), rng.randint(1, 30))
            pts = [q]
            for _ in range(5):
                N = rng.randint(1, 12)
                q = q * r[N] if rng.random() < 0.5 else q / r[N]
                pts.append(q)
            D = 1
            for p in pts:
                D = D * p.denominator // gcd(D, p.denominator)
            for a, b in zip(pts, pts[1:]):
                x, y = int(a * D), int(b * D)
                need(y in upper(x, k) or y in lower(x, k), (k, a, b, D))
                cases += 1
    return f"{cases} steps between rationals become covering pairs of G_k after multiplication by a common denominator"


@check("K08", "P9 scaling by 2 does not reflect reachability")
def k08():
    for k in range(2, 13):
        x, y = 2 ** (k - 2), 3 * 2 ** (2 * k - 1)
        a, b, c = 2 ** (k - 1), 3 ** k, 3 * 4 ** k
        need(b in upper(a, k) and c in upper(b, k) and c == 2 * y and a == 2 * x, k)
        need(not reaches(x, y, k), k)
    return "k=2..12: 2^(k-1) -> 3^k -> 3*4^k, while 3*2^(2k-1) is not reachable from 2^(k-2) (exhaustive)"


@check("K09", "P10 degrees in the undirected graph")
def k09():
    need([x for x in range(1, 100001) if len(upper(x, 2)) + len(lower(x, 2)) <= 1] == [1])
    need(not any(upper(x, 2) & lower(x, 2) for x in range(1, 5001)))
    return "1 is the only vertex x<=100000 of degree at most one"


@check("K10", "T11 observationally null scalings")
def k10():
    copies = 0
    for k in (3, 4):
        for x in range(1, 17):
            B = ball(x, 3, k)
            m = 10007 * 99991 * 100003
            need(not any(p in factor(u) for u in B for p in (10007, 99991, 100003)))
            need(ball(m * x, 3, k) == {m * u: d for u, d in B.items()}, (k, x))
            copies += 1
    bad = 0
    for k in (2, 3, 4):
        for m in range(2, 400):
            powerful = any(m % d ** (k - 1) == 0 for d in range(2, m + 1) if d ** (k - 1) <= m)
            if powerful:
                need(len(upper(m, k)) > len(upper(1, k)), (k, m))
                bad += 1
        for p in (2, 3, 5, 7, 11):
            need(len(upper(p ** (k - 2) * p, k)) > len(upper(p ** (k - 2), k)), (k, p))
    return f"{copies} balls of radius 3 reproduced at mx for a product m of three large primes; {bad} non-admissible m change the number of covers"


@check("K11", "C11.1 divisibility fact used for coprime scalings")
def k11():
    cases = 0
    for j in (1, 2, 3):
        free = [m for m in range(1, 120) if not any(m % d ** j == 0 for d in range(2, m + 1) if d ** j <= m)]
        for m in free:
            for z in range(1, 120):
                if gcd(m, z) != 1:
                    continue
                for d in range(1, 40):
                    if (m * z) % d ** j == 0:
                        need(z % d ** j == 0, (j, m, z, d))
                    if (m * z) % d ** (j + 1) == 0:
                        need(z % d ** (j + 1) == 0, (j, m, z, d))
                    cases += 1
    return f"{cases} cases: for j-free m coprime to z, d^j | mz implies d^j | z, and likewise for j+1"


# ---------------------------------------------------------------- the monoid <2,3>

def H(n):
    return n >= 0 and n != 1


def h_up(u):
    return {v for v in (u + 2, u + 3) if H(v)}


def S(u, v):
    """S(u,v): v covers u, there is a path u-v-a-w and a path u-b-w."""
    return v in h_up(u) and any(w in h_up(a) for a in h_up(v) for w in {c for b in h_up(u) for c in h_up(b)})


def h_succ(u):
    hits = [v for v in h_up(u) if S(u, v)]
    need(len(hits) == 1, (u, hits))
    return hits[0]


@check("K12", "C14.1 the step u -> u+2 defined from covers in <2,3>")
def k12():
    for u in [0] + list(range(2, 2000)):
        need(h_succ(u) == u + 2, u)
    lower_free = [z for z in [0] + list(range(2, 2000)) if not any(H(w) and z in h_up(w) for w in (z - 2, z - 3))]
    need(lower_free == [0])
    return "the existential formula selects u+2 for all u<2000; 0 is the only element without a lower cover"


def paired_arithmetic(o, s, top):
    """Add and Mul on the orbit of o by forward walks only."""
    orbit = [o]
    for _ in range(top * top + top):
        orbit.append(s(orbit[-1]))
    need(len(set(orbit)) == len(orbit))
    idx = {z: i for i, z in enumerate(orbit)}

    def add(p, q, r):
        u, w = p, o
        for _ in range(len(orbit)):
            if w == q:
                return u == r          # the second coordinate meets q exactly once
            u, w = orbit[idx[u] + 1] if idx[u] + 1 < len(orbit) else None, s(w)
            if u is None:
                return False
        return False

    def mul(p, q, r):
        u, w = o, o
        for _ in range(len(orbit)):
            if w == q:
                return u == r
            nxt = idx[u] + idx[p]
            if nxt >= len(orbit):
                return False
            need(add(u, p, orbit[nxt]))
            u, w = orbit[nxt], s(w)
        return False

    count = 0
    for a in range(top):
        for b in range(top):
            for c in (a + b, a + b + 1):
                need(add(orbit[a], orbit[b], orbit[c]) == (c == a + b), (a, b, c))
            for c in (a * b, a * b + 1):
                need(mul(orbit[a], orbit[b], orbit[c]) == (c == a * b), (a, b, c))
            count += 4
    return count


@check("K13", "T14 forward walks give addition and multiplication")
def k13():
    n1 = paired_arithmetic(0, h_succ, 12)
    n2 = paired_arithmetic(1, lambda x: 4 * x, 6)
    n3 = paired_arithmetic(0, lambda i: i + 1, 12)
    return f"orbits of 0 in <2,3> ({n1} tests), of 1 under 4x in G_2 ({n2}) and of position 0 in a word ({n3})"


@check("K14", "P15 translations of <2,3> are induced embeddings")
def k14():
    pts = [0] + list(range(2, 120))
    for c in (2, 3, 4, 7):
        for x in pts:
            for y in pts:
                need((y in h_up(x)) == (y + c in h_up(x + c)), (c, x, y))
    return "x -> x+c preserves and reflects covers on all pairs below 120, c in {2,3,4,7}"


def fib(n):
    a, b = "a", "ab"
    while len(b) < n:
        a, b = b, b + a
    return b[:n]


@check("K15", "P16 universal definitions of positions in the one-sided Fibonacci word")
def k15():
    w = fib(20000)
    longest = 0
    for n in range(0, 41):
        patterns = []
        for m in range(n):
            L = next(L for L in range(1, 5000) if w[m:m + L] != w[n:n + L])
            patterns.append(w[m:m + L])
            longest = max(longest, L)
        for z in range(0, 300):
            holds = z <= n and not any(w.startswith(p, z) for p in patterns)   # z has at most n predecessors
            need(holds == (z == n), (n, z))
    return f"positions n<=40: the forbidden-pattern formula holds at n only (z<300); longest pattern {longest}"


@check("K16", "T14 and P15: other upper cover reaches the odd elements of <2,3>")
def k16():
    seen = set()
    u = 0
    for _ in range(500):
        seen.add(u)
        (t,) = h_up(u) - {h_succ(u)}
        seen.add(t)
        u = h_succ(u)
    need(set([0] + list(range(2, 999))) <= seen)
    return "every element below 999 is s^n(0) or the other upper cover of one"


def phi(u):
    return "".join("ab" if c == "a" else "a" for c in u)


@check("K17", "T15 nested even palindromes and the centre of symmetry")
def k17():
    T = lambda p: phi(p) + "a"
    seq = ["aa"]
    for _ in range(12):
        seq.append(T(seq[-1]))
    ps = seq[::3]
    for p, q in zip(ps, ps[1:]):
        i = (len(q) - len(p)) // 2
        need(len(p) % 2 == 0 and len(q) % 2 == 0 and q == q[::-1] and q[i:i + len(p)] == p and len(q) > len(p))
    for u in ("a", "b", "ab", "aab", "abbab", "babaab"):
        need((phi(u) + "a")[::-1] == phi(u[::-1]) + "a", u)
    w = fib(20000)
    big = ps[-1]
    need(all(big[i:i + 40] in w for i in range(len(big) - 40)))
    half = len(big) // 2
    centres = [c for c in range(half - 60, half + 60)
               if all(big[c - i] == big[c + 1 + i] for i in range(200))]
    need(centres == [half - 1], centres)
    return (f"palindrome lengths {[len(p) for p in ps]}, each central in the next; in a window the only "
            f"position of mirror symmetry (radius 200, within 60 of the middle) is the centre")
