"""AXA-I v006 shared routines (standard library only, exact arithmetic).
Degree-k nesting: r_N = (N+1)^k / N^(k-1).  A word is a tuple of labels, applied left to right.
D(w) = least positive state from which w is admissible = lcm of the denominators of the prefix products
(AXA-I v004 T28; equal to K(w) of ANS-T47 and IAS-I v001)."""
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
    """Domain spectrum of a content: the set of D(w) over all orderings w of the multiset c."""
    return frozenset(dom(p, k) for p in set(itertools.permutations(c)))


def components(table):
    """Connected components of the graph on contents: c ~ c' iff their spectra intersect.
    table: dict content -> spectrum.  Returns list of sorted lists of contents."""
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
    """All contents (sorted label tuples) whose multiplier equals target.  Exact and complete:
    every r_N >= 4 and r_N > N, so a word has length <= log_4(target) and labels < target;
    labels are taken in nondecreasing order."""
    target = Fraction(target)
    out = []

    def rec(rem, lo, pref):
        if rem == 1:
            out.append(tuple(pref))
            return
        # r_N is NOT monotone in N for k >= 3 (r_1 = 2^k > r_2), so every label n < rem is tested:
        # r_n > n, hence n >= rem is impossible.
        for n in range(lo, math.ceil(rem)):
            r = ratio(n, k)
            if r <= rem:
                q = rem / r
                if q == 1 or q >= 4:
                    rec(q, n, pref + [n])

    rec(target, 1, [])
    return out


def census(k, R):
    """All nonempty contents with multiplier <= R, grouped by multiplier (complete for every multiplier <= R)."""
    groups = {}

    def rec(prod, lo, pref):
        if pref:
            groups.setdefault(prod, []).append(tuple(pref))
        # labels n >= R/prod are impossible since r_n > n; r_N is not monotone for k >= 3, so no early break on r_n
        for n in range(lo, math.ceil(R / prod) + 1):
            p = prod * ratio(n, k)
            if p <= R:
                rec(p, n, pref + [n])

    rec(Fraction(1), 1, [])
    return groups
