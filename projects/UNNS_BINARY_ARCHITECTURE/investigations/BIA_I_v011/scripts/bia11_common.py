"""Shared code for BIA-I v011 (standard library only): carry automata of the relation b y = a x
(exact state counts, reachability depth, minimisation), the synchronised nesting relation, the
nonregularity words, the Stormer-Lehmer search for consecutive smooth numbers, explicit
growing-alphabet entropy bounds and the large-label cross-entropy bound.  Reads earlier releases
through the v010 module."""
import math
import os
import sys
from collections import Counter

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
V10 = os.path.join(ROOT, "..", "BIA_I_v010")
V8 = os.path.join(ROOT, "..", "BIA_I_v008")
sys.path.insert(0, os.path.join(V10, "scripts"))
from bia10_common import (ctx, ln2, log2_dec, down, up, steps, all_histories, apply_labels,  # noqa: E402,F401
                          split_label, transduce, reachable_residuals, label_from_pair)


# ---- carry automaton of the relation b*y = a*x (least significant digit first) ------------------------------
def carry_step(R, x, y, a, b):
    """One synchronised digit pair (x, y).  The residual R_i = (a X_i - b Y_i) / 2^i must stay an integer:
    returns the new residual (R + a x - b y)/2, or None if R + a x - b y is odd."""
    v = R + a * x - b * y
    if v & 1:
        return None
    return v >> 1


def carry_reach(a, b):
    """Residuals reachable from 0 by consistent digit pairs."""
    seen, stack = {0}, [0]
    while stack:
        R = stack.pop()
        for x in (0, 1):
            for y in (0, 1):
                r = carry_step(R, x, y, a, b)
                if r is not None and r not in seen:
                    seen.add(r)
                    stack.append(r)
    return seen


def carry_dfa(a, b):
    """Complete DFA over the alphabet {0,1}^2 (letter index 2x + y) accepting exactly the words with
    a X = b Y: states = reachable residuals plus one dead state; accepting state: residual 0."""
    S = sorted(carry_reach(a, b))
    idx = {s: i for i, s in enumerate(S)}
    sink = len(S)
    delta = [[sink] * 4 for _ in range(sink + 1)]
    for s in S:
        for x in (0, 1):
            for y in (0, 1):
                r = carry_step(s, x, y, a, b)
                delta[idx[s]][2 * x + y] = idx[r] if r is not None else sink
    acc = [False] * (sink + 1)
    acc[idx[0]] = True
    return delta, acc, idx[0]


def moore_size(delta, acc):
    """Number of states of the minimal complete DFA (Moore partition refinement) on the states of
    delta that are reachable from state 0 of the list's own start (all states given are used)."""
    n = len(delta)
    cls = [1 if a else 0 for a in acc]
    while True:
        sig, new = {}, []
        for s in range(n):
            key = (cls[s],) + tuple(cls[delta[s][c]] for c in range(4))
            new.append(sig.setdefault(key, len(sig)))
        if len(set(new)) == len(set(cls)):
            return len(set(new))
        cls = new


def minimal_states(a, b):
    """(live states, minimal complete DFA size) of the relation b y = a x."""
    delta, acc, _ = carry_dfa(a, b)
    return len(delta) - 1, moore_size(delta, acc)


def union_dfa(labels):
    """Reachable product DFA of the relations d^2 y = (d-1) x, d in labels; accepts a word iff it lies in
    the union.  Returns (delta, acc)."""
    parts = []
    for d in labels:
        delta, acc, st = carry_dfa(d - 1, d * d)
        parts.append((delta, acc, st))
    start = tuple(p[2] for p in parts)
    seen = {start: 0}
    order = [start]
    table = []
    i = 0
    while i < len(order):
        st = order[i]
        row = []
        for c in range(4):
            nxt = tuple(parts[j][0][st[j]][c] for j in range(len(parts)))
            if nxt not in seen:
                seen[nxt] = len(order)
                order.append(nxt)
            row.append(seen[nxt])
        table.append(row)
        i += 1
    acc = [any(parts[j][1][s[j]] for j in range(len(parts))) for s in order]
    return table, acc


# ---- reachability depth ------------------------------------------------------------------------------
def relation_layers(a, b, nmax):
    """Residuals reachable in exactly n digit pairs, n = 0..nmax (consistent words only)."""
    S = {0}
    out = [S]
    for _ in range(nmax):
        T = set()
        for R in S:
            for x in (0, 1):
                for y in (0, 1):
                    r = carry_step(R, x, y, a, b)
                    if r is not None:
                        T.add(r)
        S = T
        out.append(S)
    return out


def bound_depth(a, b):
    """ceil(log2(a b)) computed exactly in integers."""
    return (a * b - 1).bit_length() if a * b > 1 else 0


def lower_depth(a, b):
    """ceil(log2(a + b - 1)): at most 2^n residuals can be reached with n digit pairs."""
    return (a + b - 2).bit_length() if a + b - 1 > 1 else 0


def depth_stats(a, b):
    """Exact reachability depth data of the carry automaton of b y = a x:
    ecc = largest first-reach depth; nstar = least n with every layer from n to bound+4 full."""
    full = set(range(-b + 1, a))
    bd = bound_depth(a, b)
    L = relation_layers(a, b, bd + 4)
    nstar = None
    for n in range(len(L)):
        if all(L[m] == full for m in range(n, len(L))):
            nstar = n
            break
    mono = all(L[n] <= L[n + 1] for n in range(len(L) - 1))
    first = {0: 0}
    for n, S in enumerate(L):
        for R in S:
            first.setdefault(R, n)
    ecc = max(first.values())
    return {"states": len(full), "bound": bd, "lower": lower_depth(a, b), "nstar": nstar, "ecc": ecc,
            "monotone": mono, "complete": len(first) == len(full)}


# ---- the nesting relation as a synchronised language (BIA-84, BIA-85) -------------------------------------
def pair_word(i, j):
    """p_i q_j = (0,1)^i (0,0)^j (1,0): digit pairs (x_k, y_k), least significant digit first."""
    return [(0, 1)] * i + [(0, 0)] * j + [(1, 0)]


def decode_word(word):
    X = Y = 0
    for k, (x, y) in enumerate(word):
        X |= x << k
        Y |= y << k
    return X, Y


def nesting_labels(x, y):
    """All integers d >= 2 with d^2 y = (d-1) x (x, y > 0), by the exact quadratic root formula
    y d^2 - x d + x = 0."""
    if x <= 0 or y <= 0:
        return []
    disc = x * (x - 4 * y)
    if disc < 0:
        return []
    s = math.isqrt(disc)
    if s * s != disc:
        return []
    out = []
    for r in {x + s, x - s}:
        if r > 0 and r % (2 * y) == 0 and r // (2 * y) >= 2:
            d = r // (2 * y)
            if d * d * y == (d - 1) * x:
                out.append(d)
    return sorted(out)


# ---- Stormer-Lehmer: consecutive smooth numbers (BIA-73 c) ----------------------------------------------
def fundamental_pell(D):
    """Fundamental solution of x^2 - D y^2 = 1 (D not a square) by the continued fraction of sqrt(D)."""
    a0 = math.isqrt(D)
    m, d, a = 0, 1, a0
    p0, p1 = 1, a0
    q0, q1 = 0, 1
    while p1 * p1 - D * q1 * q1 != 1:
        m = d * a - m
        d = (D - m * m) // d
        a = (a0 + m) // d
        p0, p1 = p1, a * p1 + p0
        q0, q1 = q1, a * q1 + q0
    return p1, q1


def smooth(n, primes):
    for p in primes:
        while n % p == 0:
            n //= p
    return n == 1


def stormer_lehmer(primes, nsol=None):
    """All consecutive pairs (n, n+1) of P-smooth numbers by Lehmer's method: for every squarefree
    P-smooth q, the first max(3, (p_max + 1)/2) solutions of x^2 - 2 q y^2 = 1 give the candidates
    ((x-1)/2, (x+1)/2).  nsol overrides the number of solutions per equation."""
    m = nsol or max(3, (max(primes) + 1) // 2)
    pairs = set()
    k = len(primes)
    for mask in range(1 << k):
        q = 1
        for j in range(k):
            if mask >> j & 1:
                q *= primes[j]
        D = 2 * q
        if math.isqrt(D) ** 2 == D:
            continue
        x1, y1 = fundamental_pell(D)
        x, y = x1, y1
        for _ in range(m):
            n = (x - 1) // 2
            if n >= 1 and smooth(n, primes) and smooth(n + 1, primes):
                pairs.add((n, n + 1))
            x, y = x * x1 + D * y * y1, x * y1 + y * x1
    return sorted(pairs)


# ---- explicit growing-alphabet entropy bound (BIA-86) -----------------------------------------------------
def log2_binom(n, r):
    if r < 0 or r > n:
        return float("-inf")
    return (math.lgamma(n + 1) - math.lgamma(r + 1) - math.lgamma(n - r + 1)) / math.log(2)


def alphabet_bound(k, m):
    """Upper bound (bits) on H(C_m) for histories of 2^k, from the proof of BIA-86: labels 2..s,
    s = floor(sqrt k), have multiplicities in [0, k/2]; labels s < d <= m have total multiplicity at most
    J = floor(k / log2(s + 1)) because the budget sum log2 d_i < k and log2 d >= log2(s + 1)."""
    s = math.isqrt(k)
    small = max(0, min(s, m) - 1) * math.log2(k // 2 + 1)
    if m <= s:
        return small
    J = int(k / math.log2(s + 1))
    return small + log2_binom(m - s + J, J)


def tail_zeta(u, K, N=400000):
    """Upper bound on sum_{d > K} d^(-u): partial sum to N plus the integral bound for the rest."""
    tot = math.fsum(d ** (-u) for d in range(K + 1, N + 1))
    return tot + N ** (1 - u) / (u - 1)


def cost(d):
    """Magnitude cost log2(d^2/(d-1)) of the step d; the costs of a history of 2^k add to exactly k."""
    return math.log2(d * d / (d - 1))
