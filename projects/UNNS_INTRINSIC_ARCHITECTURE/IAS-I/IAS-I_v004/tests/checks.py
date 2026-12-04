"""Finite checks accompanying IAS-I v004. They test the written statements and their ingredients;
the theorems rest on the proofs."""
from itertools import combinations

from core import ball, eta, factor, lower, s_of, sigma, t_of, upper
from dynamics import D, D_by_covers, code, first_difference, index_add, index_mul, s_inverse, v2

CHECKS = []


def check(cid, ref):
    def wrap(fn):
        CHECKS.append((cid, ref, fn))
        return fn
    return wrap


def need(cond, detail=""):
    if not cond:
        raise AssertionError(detail)


def induced(x, R, k=2):
    B = ball(x, R, k)
    up = {u: [v for v in upper(u, k) if v in B] for u in B}
    dn = {u: [v for v in lower(u, k) if v in B] for u in B}
    return B, up, dn


def refine(B, up, dn):
    """Colour refinement of an induced pointed ball, started from distance and induced degrees.
    Automorphisms fixing the centre preserve the classes, so a one-element class is fixed."""
    ids = {}
    col = {u: ids.setdefault((B[u], len(up[u]), len(dn[u])), len(ids)) for u in B}
    while True:
        count = len(ids)
        ids = {}
        col = {u: ids.setdefault((col[u], tuple(sorted(col[v] for v in up[u])),
                                  tuple(sorted(col[v] for v in dn[u]))), len(ids)) for u in B}
        if len(ids) == count:
            return col


def invariant(x, R):
    """An isomorphism invariant of the pointed ball (equal for isomorphic balls)."""
    B, up, dn = induced(x, R)
    col = {u: hash((B[u], len(up[u]), len(dn[u]))) for u in B}
    for _ in range(2 * R + 2):
        col = {u: hash((col[u], tuple(sorted(col[v] for v in up[u])),
                        tuple(sorted(col[v] for v in dn[u])))) for u in B}
    return len(B), col[x], tuple(sorted(col.values()))


@check("K01", "T1 finite neighbourhoods separate small states of G_2")
def k01():
    top, rows = 60, []
    groups = [list(range(1, top + 1))]
    for R in (1, 2, 3):
        new = []
        for g in groups:
            d = {}
            for x in g:
                d.setdefault(invariant(x, R), []).append(x)
            new += [v for v in d.values() if len(v) > 1]
        groups = new
        rows.append(sum(len(g) for g in groups))
    need(rows[-1] == 0, f"not separated: {groups}")
    return (f"pointed balls of x<={top} pairwise non-isomorphic at radius <=3; states still unseparated "
            f"by the invariant at radius 1, 2, 3: {rows}")


@check("K02", "C2.3 translated balls for k=3, 4")
def k02():
    cases = 0
    for k in (3, 4):
        for x in range(1, 17):
            B = ball(x, 3, k)
            used = set()
            for u in B:
                used |= set(factor(u))
            for p in (10007, 99991):
                need(p not in used)
                C = ball(p * x, 3, k)
                need(C == {p * u: d for u, d in B.items()}, (k, x, p))
                for u in B:
                    need({v for v in upper(p * u, k) if v in C} == {p * v for v in upper(u, k) if v in B})
                cases += 1
    return f"{cases} pointed balls of radius 3 isomorphic to the ball around p*x"


RADIUS_TABLE = {1: 1, 4: 2, 16: 5, 18: 5, 25: 5, 3: 6, 100: 6, 64: 7, 81: 7,
                7: 8, 8: 8, 9: 8, 10: 8, 12: 8, 24: 8, 32: 8, 2: 10, 5: 10, 6: 10, 15: 10}


@check("K03", "P2.4 bounds for the uniqueness radius")
def k03():
    need([x for x in range(1, 20000) if len(upper(x)) == 1] == [1])
    dist = ball(1, 5, 2)
    found = {}
    for R in range(1, 6):
        B, up, dn = induced(1, R)
        col = refine(B, up, dn)
        size = {}
        for u in B:
            size[col[u]] = size.get(col[u], 0) + 1
        for u in B:
            if size[col[u]] == 1 and u not in found:
                found[u] = R
    got = {n: dist[n] + max(1, found[n]) if n != 1 else 1 for n in RADIUS_TABLE}
    need(got == RADIUS_TABLE, got)
    return "bounds rho(n) <= d(1,n)+R reproduced: " + ", ".join(f"{n}:{got[n]}" for n in sorted(got))


@check("K04", "T5 the map D evaluated through covering formulas")
def k04():
    top, tally = 60, {"E": 0, "O": 0, "Z": 0, "T": 0}
    for x in range(1, top + 1):
        sym, value = D(x)
        near = {value, value + 1, max(1, value - 1)}
        got_sym, got = D_by_covers(x, sorted(near))
        need(got_sym == sym and got == [value], (x, sym, value, got_sym, got))
        tally[sym] += 1
    return f"x<={top}: symbol and value agree with the arithmetic form; counts {tally}"


@check("K05", "L4 codes separate integers")
def k05():
    top, pairs, sharp = 2000, 0, 0
    for x in range(1, top + 1):
        for y in range(x + 1, top + 1):
            bound = v2(y - x)
            i = first_difference(x, y, bound + 1)
            need(i is not None, (x, y))
            pairs += 1
            sharp += i == bound
    return f"{pairs} pairs x<y<={top}: first differing symbol at index <= v2(y-x); equality in {sharp}"


@check("K06", "L4, T5 identities used for the symbol T")
def k06():
    n = 0
    for x in range(2, 200000, 4):
        a = (x - 2) // 4
        w = x * (x + 2) // 8
        need(w == 2 * a * a + 3 * a + 1)
        need(2 * (4 * w) + 1 == (x + 1) ** 2)            # h(s(Dx)) = t(x)
        b = a + 7
        need(w - (2 * b * b + 3 * b + 1) == (a - b) * (2 * a + 2 * b + 3))
        n += 1
    return f"{n} states"


@check("K07", "T5 addition and multiplication on the index set, through covers")
def k07():
    idx = [4 ** n for n in range(0, 12)]
    need(all(s_of(idx[n]) == idx[n + 1] for n in range(11)))
    need(all(s_inverse(idx[n + 1]) == idx[n] for n in range(11)))
    add = mul = 0
    for a in range(0, 6):
        for b in range(0, 6):
            need(index_add(idx[a], idx[b]) == 4 ** (a + b), (a, b))
            add += 1
    for a in range(0, 4):
        for b in range(0, 4):
            need(index_mul(idx[a], idx[b]) == 4 ** (a * b), (a, b))
            mul += 1
    return f"{add} sums (exponents <6) and {mul} products (exponents <4)"


@check("K08", "T5 comparison of joint orbits")
def k08():
    top, steps = 600, 12
    codes = {n: code(n, steps) for n in range(1, top + 1)}
    need(len(set(codes.values())) == top, "two integers share a code prefix")
    for x in range(1, top + 1):
        need([n for n in range(1, top + 1) if codes[n] == codes[x]] == [x])
    return f"x, n <= {top}: the first {steps} symbols agree only for n = x"


@check("K09", "R5.2 periodic codes")
def k09():
    top = 200
    for l in range(1, top + 1):
        x = 2 * (4 ** l - 1)
        orbit, y = [], x
        for _ in range(l):
            a, y = D(y)
            orbit.append(a)
        need(y == x and "".join(orbit) == "T" + "Z" * (l - 1), l)
    return f"x = 2(4^l - 1) returns after exactly the word T Z^(l-1), l <= {top}"


@check("K10", "R5.2 orbit survey (observation, no statement depends on it)")
def k10():
    top, bits = 10000, 3000
    tally = {"reaches 1": 0, "enters a cycle of the family 2(4^l-1)": 0, "exceeds 3000 bits": 0}
    for x in range(1, top + 1):
        z, seen = x, set()
        while True:
            if z == 1:
                tally["reaches 1"] += 1
                break
            if z in seen:
                w = z
                while w % 4 == 0:
                    w //= 4
                need(w % 2 == 0 and (w // 2 + 1) & (w // 2) == 0 and (w // 2 + 1).bit_length() % 2 == 1, (x, z))
                tally["enters a cycle of the family 2(4^l-1)"] += 1
                break
            seen.add(z)
            if z.bit_length() > bits:
                tally["exceeds 3000 bits"] += 1
                break
            z = D(z)[1]
    return f"x<={top}: {tally}"


@check("K11", "T7, P8 monoid examples")
def k11():
    top = 40
    gens = [(2, 0), (1, 1), (0, 2)]
    M1 = {(a, b) for a in range(top) for b in range(top) if (a + b) % 2 == 0}
    for (a, b) in M1:
        for g in gens:
            c = (a + g[0], b + g[1])
            if c[0] < top and c[1] < top:
                need(c in M1 and (b + g[1], a + g[0]) in M1)
    atoms = [m for m in M1 if m != (0, 0) and not any(
        (m[0] - n[0], m[1] - n[1]) in M1 for n in M1 if n not in ((0, 0), m))]
    need(sorted(atoms) == sorted(gens), atoms)
    # (2,0)+(0,2) = (1,1)+(1,1): search exhaustively for e,f,g,h with e+f, g+h, e+g, f+h as required
    a, b, c = (2, 0), (0, 2), (1, 1)

    def minus(u, v):
        w = (u[0] - v[0], u[1] - v[1])
        return w if w in M1 else None

    witnesses = []
    for e in M1:
        f, g = minus(a, e), minus(c, e)
        if f is None or g is None:
            continue
        h = minus(b, g)
        if h is not None and (f[0] + h[0], f[1] + h[1]) == c:
            witnesses.append((e, f, g, h))
    need(not witnesses, witnesses)
    H = [n for n in range(0, 500) if n != 1]
    low = {n: frozenset(n - a for a in (2, 3) if n - a >= 0 and n - a != 1) for n in H}
    need(low[4] == {2} and low[5] == {2, 3} and low[6] == {3, 4})
    need(len({low[n] for n in H if n >= 4}) == len([n for n in H if n >= 4]))
    return ("<(2,0),(1,1),(0,2)>: swap preserves it (entries < 40) and (2,0)+(0,2)=(1,1)+(1,1) has no refinement; "
            "<2,3>: lower-cover sets separate all elements 4..499")


def fibonacci(length):
    w = "a"
    while len(w) < length:
        w = "".join("ab" if c == "a" else "a" for c in w)
    return w


@check("K12", "C9.1 Fibonacci word (finite illustration)")
def k12():
    w = fibonacci(60000)
    n = len(w)
    for p in range(1, 2000):
        need(any(w[i] != w[i + p] for i in range(n - p)), p)
    gaps = []
    for L in (1, 3, 7, 15, 31, 63):
        pos = {}
        for i in range(n - L + 1):
            pos.setdefault(w[i:i + L], []).append(i)
        need(len(pos) == L + 1, (L, len(pos)))                 # Sturmian complexity
        need(all(len(v) >= 2 for v in pos.values()))
        gaps.append(max(b - a for v in pos.values() for a, b in zip(v, v[1:])))
    return f"prefix of length {n}: no period < 2000; L+1 factors of length L; largest return gaps {gaps}"
