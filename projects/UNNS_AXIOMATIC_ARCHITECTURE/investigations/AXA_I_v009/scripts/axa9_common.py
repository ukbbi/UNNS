"""AXA-I v009 shared routines (standard library only, exact arithmetic).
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


# =====================================================================================================
# v009 additions
# =====================================================================================================

# ---------------- U_k: the universal associative monoid of the binary operation ----------------
def kth_power_free(n, k):
    p = 2
    while p * p <= n:
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            if e >= k:
                return False
        p += 1
    return True


def expansions(y, k):
    """Pairs (x, N) with y = x r_N and N^(k-1) | x  (found by trying N = 1, 2, ... with (N+1)^k <= y)."""
    out = []
    N = 1
    while (N + 1) ** k <= y:
        if y % (N + 1) ** k == 0:
            out.append((y // (N + 1) ** k * N ** (k - 1), N))
        N += 1
    return out


def contraction(a, b, k):
    """Endpoint of the step with label b from state a, or None when b^(k-1) does not divide a."""
    if a % b ** (k - 1):
        return None
    return a // b ** (k - 1) * (b + 1) ** k


def word_moves(w, k, commutative=False):
    """All words reachable by one application of a defining relation e_y = e_x e_N (either direction)."""
    out = set()
    for i, y in enumerate(w):
        for x, N in expansions(y, k):
            out.add(w[:i] + (x, N) + w[i + 1:])
    for i in range(len(w) - 1):
        for (a, b, pos) in ((w[i], w[i + 1], i),) + (((w[i + 1], w[i], i),) if commutative else ()):
            y = contraction(a, b, k)
            if y is not None:
                out.add(w[:i] + (y,) + w[i + 2:])
    if commutative:
        out = {tuple(sorted(u)) for u in out}
    return out


def singleton_criterion(w, k):
    """AXA-T50: every letter k-th-power-free and n_{i+1}^(k-1) does not divide n_i."""
    return all(kth_power_free(n, k) for n in w) and all(w[i] % w[i + 1] ** (k - 1) for i in range(len(w) - 1))


def class_size(w, k, commutative=False, cap=400):
    """Size of the congruence class of w found by breadth-first search (stops at `cap` words)."""
    start = tuple(sorted(w)) if commutative else tuple(w)
    seen, frontier = {start}, [start]
    while frontier and len(seen) < cap:
        nxt = []
        for u in frontier:
            for v in word_moves(u, k, commutative):
                if v not in seen:
                    seen.add(v)
                    nxt.append(v)
        frontier = nxt
    return len(seen)


# ---------------- T56: all-degree parametrization of a multiplier fibre ----------------
def candidate_pairs(A0, B0, k):
    """All (A,B) with A Q^k = A0 Q0^k (Q = B/A, Q0 = B0/A0), from Q0/Q = a/b in lowest terms:
    A = A0 a^k / b^k, B = B0 a^(k-1) / b^(k-1); b^k | A0, b^(k-1) | B0, 1 <= a < b Q0, gcd(a,b) = 1."""
    out = []
    b = 1
    while b ** k <= A0:
        if A0 % b ** k == 0 and B0 % b ** (k - 1) == 0:
            a = 1
            while a * A0 < b * B0:       # a < b Q0
                if math.gcd(a, b) == 1:
                    A = A0 * a ** k // b ** k
                    B = B0 * a ** (k - 1) // b ** (k - 1)
                    out.append((A, B))
                a += 1
        b += 1
    return out


def fibre_from_pairs(A0, B0, k):
    cs = set()
    for (A, B) in candidate_pairs(A0, B0, k):
        for c in product_fibre(A, B)[0]:
            cs.add(c)
    return sorted(cs)


# ---------------- Gaussian integers (pairs of ints) ----------------
def gmul(u, v):
    return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def gnorm(u):
    return u[0] * u[0] + u[1] * u[1]


def gpow(u, e):
    r = (1, 0)
    for _ in range(e):
        r = gmul(r, u)
    return r


def gdivexact(u, v):
    """u / v when v | u in Z[i]; None otherwise."""
    n = gnorm(v)
    re = u[0] * v[0] + u[1] * v[1]
    im = u[1] * v[0] - u[0] * v[1]
    if re % n or im % n:
        return None
    return (re // n, im // n)


UNITS = [(1, 0), (0, 1), (-1, 0), (0, -1)]          # i^0, i^1, i^2, i^3


def gcanon(u):
    """The associate of u with Re > 0, Im >= 0, and the exponent a with u = i^a * canon."""
    for a, un in enumerate(UNITS):
        v = gmul(u, (un[0], -un[1]))                   # u * i^(-a)
        if v[0] > 0 and v[1] >= 0:
            return v, a
    raise ValueError(u)


def int_factor(n):
    out, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


_GP = {}


def gprimes_over(p):
    """Canonical Gaussian primes over the rational prime p."""
    if p not in _GP:
        if p == 2:
            _GP[p] = [(1, 1)]
        elif p % 4 == 3:
            _GP[p] = [(p, 0)]
        else:
            a = 1
            while True:
                b2 = p - a * a
                b = math.isqrt(b2)
                if b * b == b2 and b > 0:
                    break
                a += 1
            q1 = gcanon((a, b))[0]
            q2 = gcanon((a, -b))[0]
            _GP[p] = sorted({q1, q2})
    return _GP[p]


def gfactor(z):
    """z = i^a * prod pi^e  with pi canonical Gaussian primes.  Returns (a, {pi: e})."""
    rest, exps = z, {}
    for p in int_factor(gnorm(z)):
        for pi in gprimes_over(p):
            while True:
                q = gdivexact(rest, pi)
                if q is None:
                    break
                rest = q
                exps[pi] = exps.get(pi, 0) + 1
    assert gnorm(rest) == 1, (z, rest)
    a = UNITS.index(rest)
    return a, exps


def geta(z, k):
    """Class of z in K^x/(K^x)^k = Z/gcd(4,k) + sum_pi Z/k:  (a mod gcd(4,k), {pi: e mod k})."""
    a, exps = gfactor(z)
    g = math.gcd(4, k)
    return (a % g, {pi: e % k for pi, e in exps.items() if e % k})


def geta_add(s, t, k):
    g = math.gcd(4, k)
    d = dict(s[1])
    for pi, e in t[1].items():
        v = (d.get(pi, 0) + e) % k
        if v:
            d[pi] = v
        else:
            d.pop(pi, None)
    return ((s[0] + t[0]) % g, d)


def geta_order(z, k):
    a, d = geta(z, k)
    g = math.gcd(4, k)
    o = g // math.gcd(g, a) if a else 1
    for e in d.values():
        o = lcm(o, k // math.gcd(k, e))
    return o


def gsteps(x, k, labels_box=None):
    """All elementary steps (N, y) from the Gaussian state x: N in Z[i]\\{0,-1}, N^(k-1) | x, y = x (N+1)^k / N^(k-1)."""
    a, exps = gfactor(x)
    # candidate N0 up to units: prod pi^f with (k-1) f <= e
    divs = [((1, 0))]
    for pi, e in exps.items():
        new = []
        for d in divs:
            for f in range(0, e // (k - 1) + 1):
                new.append(gmul(d, gpow(pi, f)))
        divs = new
    out = []
    for N0 in divs:
        for un in UNITS:
            N = gmul(N0, un)
            if N == (-1, 0) or N == (0, 0):
                continue
            q = gdivexact(x, gpow(N, k - 1))
            if q is None:
                continue
            Np1 = (N[0] + 1, N[1])
            y = gmul(q, gpow(Np1, k))
            out.append((N, y))
    return out


def gaussian_window_group(k, W):
    """Exact universal abelian group of the relations f(y) = f(x) + f(N) among Gaussian states in the box |re|,|im| <= W."""
    idx = {}
    states = [(a, b) for a in range(-W, W + 1) for b in range(-W, W + 1) if (a, b) != (0, 0)]
    for s in states:
        idx[s] = len(idx)
    rows = []
    for x in states:
        for N, y in gsteps(x, k):
            if y in idx and N in idx:
                d = {}
                for col, val in ((idx[y], 1), (idx[x], -1), (idx[N], -1)):
                    d[col] = d.get(col, 0) + val
                rows.append({c: v for c, v in d.items() if v})
    return idx, lattice_echelon(rows), len(rows)


def presentation_group_trivial(k, P, B, gaussian=True):
    """The abelian group generated by (a unit generator, for the Gaussian case) and the primes of norm <= P,
    subject to (k-1) v(N) = k v(N+1) for every label N (|re|,|im| <= B, or 1 <= N <= B) whose N and N+1 are P-smooth.
    Returns (group trivial?, number of generators, number of relations)."""
    gens = {}
    if gaussian:
        gens["unit"] = 0
        for p in range(2, P + 1):
            if all(p % q for q in range(2, int(p ** 0.5) + 1)):
                for pi in gprimes_over(p):
                    if gnorm(pi) <= P:
                        gens[pi] = len(gens)
    else:
        for p in range(2, P + 1):
            if all(p % q for q in range(2, int(p ** 0.5) + 1)):
                gens[p] = len(gens)

    def vec(z):
        d = {}
        if gaussian:
            a, ex = gfactor(z)
            if a:
                d[gens["unit"]] = a
            for pi, e in ex.items():
                if pi not in gens:
                    return None
                d[gens[pi]] = e
        else:
            for p, e in int_factor(z).items():
                if p not in gens:
                    return None
                d[gens[p]] = e
        return d

    rows = []
    if gaussian:
        rows.append({gens["unit"]: 4})
        cand = [(a, b) for a in range(-B, B + 1) for b in range(-B, B + 1) if (a, b) not in ((0, 0), (-1, 0))]
        nxt = lambda N: (N[0] + 1, N[1])
    else:
        cand = list(range(1, B + 1))
        nxt = lambda N: N + 1
    for N in cand:
        v1, v2 = vec(N), vec(nxt(N))
        if v1 is None or v2 is None:
            continue
        r = {}
        for c, e in v1.items():
            r[c] = r.get(c, 0) + (k - 1) * e
        for c, e in v2.items():
            r[c] = r.get(c, 0) - k * e
        r = {c: e for c, e in r.items() if e}
        if r:
            rows.append(r)
    piv = lattice_echelon(rows)
    trivial = all(lattice_member(piv, {g: 1}) for g in gens.values())
    return trivial, len(gens), len(rows)


# =====================================================================================================
# v009 additions: dyadic architecture (states Z_2 \ {0}), power classes of Q_2^x
# =====================================================================================================
from fractions import Fraction as _Fr


def v2(n):
    """2-adic valuation of a nonzero integer."""
    return (n & -n).bit_length() - 1


def v2q(q):
    q = _Fr(q)
    return v2(q.numerator) - v2(q.denominator)


def hensel_even(k, t, b, n):
    """Unit u mod 2^n with (1 + 2^t u)^k == b u^(k-1) (mod 2^n); k even, t >= 1, b odd.  Bit-by-bit lifting."""
    mod = 1 << n
    F = lambda u: (b * pow(u, k - 1, mod) - pow(1 + (1 << t) * u, k, mod)) % mod
    u = 1
    for j in range(1, n):
        if F(u) % (1 << (j + 1)):
            u += 1 << j
    assert F(u) == 0
    return u


def hensel_odd(k, t, b, n):
    """Unit u mod 2^n with u^k == b (2^t u - 1)^(k-1) (mod 2^n); k odd, t >= 1, b odd."""
    mod = 1 << n
    F = lambda u: (pow(u, k, mod) - b * pow((1 << t) * u - 1, k - 1, mod)) % mod
    u = 1
    for j in range(1, n):
        if F(u) % (1 << (j + 1)):
            u += 1 << j
    assert F(u) == 0
    return u


def unit_map(k, t, u, n):
    """The unit coordinate of the multiplier r_N for the label family used in AXA-T61 (value mod 2^n)."""
    mod = 1 << n
    if k % 2 == 0:
        return pow(1 + (1 << t) * u, k, mod) * pow(pow(u, k - 1, mod), -1, mod) % mod
    return pow(u, k, mod) * pow(pow((1 << t) * u - 1, k - 1, mod), -1, mod) % mod


def kpow_units(k, n):
    """Set of k-th powers of the units modulo 2^n."""
    mod = 1 << n
    return {pow(w, k, mod) for w in range(1, mod, 2)}


_S = {}


def class2(q, k):
    """Class of the nonzero rational q (odd denominator or not) in Q_2^x / (Q_2^x)^k:
    (v_2(q) mod k, canonical representative of the unit part in (Z/2^(a+3))^x modulo k-th powers), a = v_2(k)."""
    q = _Fr(q)
    a = v2(k)
    n = a + 3
    mod = 1 << n
    if (k, n) not in _S:
        _S[(k, n)] = sorted(kpow_units(k, n))
    S = _S[(k, n)]
    v = v2q(q)
    num = q.numerator >> v2(q.numerator)
    den = q.denominator >> v2(q.denominator)
    u = num * pow(den, -1, mod) % mod
    return (v % k, min(u * s % mod for s in S))


def two_adic_unit_index(k):
    """(order, exponent, number of elements killed by 2) of Z_2^x/(Z_2^x)^k, by brute force modulo 2^(a+3)."""
    a = v2(k)
    n = a + 3
    mod = 1 << n
    S = kpow_units(k, n)
    units = list(range(1, mod, 2))
    order = len(units) // len(S)
    e = 1
    while not all(pow(u, e, mod) in S for u in units):
        e += 1
    t2 = sum(1 for u in units if pow(u, 2, mod) in S) // len(S)
    return order, e, t2


def killed_by_4_divisible_by_2(orders):
    """Property P(G): every element of G = prod Z/orders[i] annihilated by 4 lies in 2G."""
    import itertools
    elems4 = [x for x in itertools.product(*[range(m) for m in orders]) if all((4 * xi) % m == 0 for xi, m in zip(x, orders))]
    twoG = {tuple((2 * xi) % m for xi, m in zip(x, orders)) for x in itertools.product(*[range(m) for m in orders])}
    return all(x in twoG for x in elems4)
