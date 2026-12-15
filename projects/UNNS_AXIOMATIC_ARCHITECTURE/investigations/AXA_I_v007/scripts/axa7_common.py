"""AXA-I v007 shared routines (standard library only, exact arithmetic).
Degree-k nesting: r_N = (N+1)^k / N^(k-1); a step with label N is admissible from x iff N^(k-1) | x, and then
y = x * r_N.  Words are applied left to right.  D(w) = least admissible source (AXA-I v004 T28)."""
import itertools, math
from fractions import Fraction


def ratio(n, k):
    return Fraction((n + 1) ** k, n ** (k - 1))


def lcm(a, b):
    return a * b // math.gcd(a, b)


def rho(w, k):
    q = Fraction(1)
    for n in w:
        q *= ratio(n, k)
    return q


def dom(w, k):
    d, q = 1, Fraction(1)
    for n in w:
        q *= ratio(n, k)
        d = lcm(d, q.denominator)
    return d


def spectrum(c, k):
    return frozenset(dom(p, k) for p in set(itertools.permutations(c)))


def components(table):
    cs = sorted(table)
    parent = {c: c for c in cs}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for i, a in enumerate(cs):
        for b in cs[i + 1:]:
            if table[a] & table[b]:
                parent[find(a)] = find(b)
    groups = {}
    for c in cs:
        groups.setdefault(find(c), []).append(c)
    return sorted(groups.values())


def fibre(target, k):
    """All contents with multiplier == target (complete; every label below the remaining multiplier is tested,
    because N -> r_N is not monotone for k >= 3)."""
    target = Fraction(target)
    out = []

    def rec(rem, lo, pref):
        if rem == 1:
            out.append(tuple(pref))
            return
        for n in range(lo, math.ceil(rem)):
            r = ratio(n, k)
            if r <= rem:
                q = rem / r
                if q == 1 or q >= 4:
                    rec(q, n, pref + [n])

    rec(target, 1, [])
    return out


def census(k, R):
    groups = {}

    def rec(prod, lo, pref):
        if pref:
            groups.setdefault(prod, []).append(tuple(pref))
        for n in range(lo, math.ceil(R / prod) + 1):
            p = prod * ratio(n, k)
            if p <= R:
                rec(p, n, pref + [n])

    rec(Fraction(1), 1, [])
    return groups


# ---------------- product data of a content (T44, T45) ----------------
def prod_A(c):
    a = 1
    for n in c:
        a *= n
    return a


def prod_B(c):
    b = 1
    for n in c:
        b *= n + 1
    return b


def max_valuation(n):
    """h(n) = max_p v_p(n), with h(1) = 0."""
    h, p = 0, 2
    while p * p <= n:
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            h = max(h, e)
        p += 1
    if n > 1:
        h = max(h, 1)
    return h


def mult_partitions(n, lo=2):
    """Unordered factorizations of n into factors >= 2 (nondecreasing)."""
    if n == 1:
        yield ()
        return
    d = lo
    while d * d <= n:
        if n % d == 0:
            for rest in mult_partitions(n // d, d):
                yield (d,) + rest
        d += 1
    if n >= lo:
        yield (n,)


_PF = {}


def product_fibre(A, B):
    """All contents (labels >= 1) with prod N = A and prod (N+1) = B.  Labels equal to 1 contribute a factor 2 to B."""
    key = (A, B)
    if key not in _PF:
        res, nparts = [], 0
        for p in mult_partitions(A):
            nparts += 1
            b = 1
            for x in p:
                b *= x + 1
            if B % b == 0:
                m = B // b
                if m & (m - 1) == 0:
                    res.append(tuple([1] * (m.bit_length() - 1)) + p)
        _PF[key] = (sorted(res), nparts)
    return _PF[key]


# ---------------- T46: valuation map and the integer graph ----------------
def valuations(n):
    out, p = {}, 2
    while p * p <= n:
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            out[p] = e
        p += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def eta(n, k):
    """(v_p(n) mod k)_p as a dict of the nonzero coordinates."""
    return {p: e % k for p, e in valuations(n).items() if e % k}


def eta_add(a, b, k):
    out = dict(a)
    for p, e in b.items():
        v = (out.get(p, 0) + e) % k
        if v:
            out[p] = v
        else:
            out.pop(p, None)
    return out


def eta_order(n, k):
    o = 1
    for e in eta(n, k).values():
        o = lcm(o, k // math.gcd(k, e))
    return o


def succ(x, k):
    N = 1
    while N ** (k - 1) <= x:
        if x % N ** (k - 1) == 0:
            yield N, x // N ** (k - 1) * (N + 1) ** k
        N += 1


def pred(y, k):
    N = 1
    while (N + 1) ** k <= y:
        if y % (N + 1) ** k == 0:
            yield N, y // (N + 1) ** k * N ** (k - 1)
        N += 1


def zigzag_path(k, start, target, caps=(10 ** 4, 10 ** 6, 10 ** 8, 10 ** 10, 10 ** 12)):
    """Shortest zigzag path (edges traversed in either direction) between two states, states bounded by a cap.
    Returns a list of (x, N, y) triples with y = x * r_N (an admissible forward edge), and the direction flag."""
    import collections
    for cap in caps:
        par = {start: None}
        dq = collections.deque([start])
        while dq and target not in par:
            u = dq.popleft()
            for N, v in list(succ(u, k)):
                if v <= cap and v not in par:
                    par[v] = (u, (u, N, v), '+')
                    dq.append(v)
            for N, v in list(pred(u, k)):
                if v not in par:
                    par[v] = (u, (v, N, u), '-')
                    dq.append(v)
        if target in par:
            path, cur = [], target
            while par[cur] is not None:
                u, edge, d = par[cur]
                path.append(edge)
                cur = u
            return path[::-1]
    return None


# ---------------- exact universal abelian group of a window (integer lattice) ----------------
def window_edges(k, M):
    E = []
    for x in range(1, M + 1):
        N = 1
        while N ** (k - 1) <= x:
            if x % N ** (k - 1) == 0:
                y = x // N ** (k - 1) * (N + 1) ** k
                if y <= M:
                    E.append((x, N, y))
            N += 1
    return E


def _egcd(a, b):
    if b == 0:
        return (abs(a), (1 if a > 0 else -1), 0)
    g, s, t = _egcd(b, a % b)
    return g, t, s - (a // b) * t


def lattice_echelon(rows):
    """Row echelon basis (pivot = smallest column) of the integer lattice spanned by the sparse rows (dicts)."""
    piv = {}
    for r in rows:
        v = dict(r)
        while v:
            c = min(v)
            if c not in piv:
                if v[c] < 0:
                    v = {a: -b for a, b in v.items()}
                piv[c] = v
                break
            p = piv[c]
            a, b = p[c], v[c]
            if b % a == 0:
                q = b // a
                for col, val in p.items():
                    nv = v.get(col, 0) - q * val
                    if nv:
                        v[col] = nv
                    else:
                        v.pop(col, None)
            else:
                g, s, t = _egcd(a, b)
                newp, nv = {}, {}
                for col in set(p) | set(v):
                    x1 = s * p.get(col, 0) + t * v.get(col, 0)
                    x2 = (b // g) * p.get(col, 0) - (a // g) * v.get(col, 0)
                    if x1:
                        newp[col] = x1
                    if x2:
                        nv[col] = x2
                piv[c] = newp
                v = nv
    return piv


def lattice_member(piv, vec):
    v = dict(vec)
    while v:
        c = min(v)
        if c not in piv:
            return False
        p = piv[c]
        if v[c] % p[c]:
            return False
        q = v[c] // p[c]
        for col, val in p.items():
            nv = v.get(col, 0) - q * val
            if nv:
                v[col] = nv
            else:
                v.pop(col, None)
    return True


def window_group(k, M):
    rows = []
    for (x, N, y) in window_edges(k, M):
        d = {}
        for col, val in ((y, 1), (x, -1), (N, -1)):
            d[col] = d.get(col, 0) + val
        rows.append({c: v for c, v in d.items() if v})
    return lattice_echelon(rows)


def window_order(piv, n, limit):
    for m in range(1, limit + 1):
        if lattice_member(piv, {n: m}):
            return m
    return None
