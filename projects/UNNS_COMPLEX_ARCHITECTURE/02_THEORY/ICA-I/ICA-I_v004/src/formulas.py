"""Formula syntax for the fixed-valuation family (T56): quantifier rank and size.

A formula is a nested tuple.  Atoms: ('E', a, b), ('eq', a, b).  Connectives: ('and', f, g, ...), ('not', f),
('ex', var, f).  Counting macros are expanded, never abbreviated, so ranks are those of genuine
first-order formulas.  Variables may be reused once their scope has closed, so only nesting depth counts.
"""
import itertools

_cnt = itertools.count()
def fresh():
    return "v%d" % next(_cnt)

def qr(f):
    t = f[0]
    if t in ("E", "eq"): return 0
    if t == "not": return qr(f[1])
    if t == "and": return max(qr(g) for g in f[1:])
    if t == "ex": return 1 + qr(f[2])
    raise ValueError(t)

def size(f):
    t = f[0]
    if t in ("E", "eq"): return 1
    if t == "not": return 1 + size(f[1])
    if t == "and": return 1 + sum(size(g) for g in f[1:])
    if t == "ex": return 1 + size(f[2])
    raise ValueError(t)

def ex(vs, f):
    for v in reversed(vs): f = ("ex", v, f)
    return f

def Cyc(x, y, z):
    return ("and", ("E", x, y), ("E", y, z), ("E", z, x))

def ge_pairs(k, x):
    """There are at least k distinct pairs (y, z) with a 3-cycle x -> y -> z -> x."""
    ys = [fresh() for _ in range(k)]; zs = [fresh() for _ in range(k)]
    parts = [Cyc(x, ys[i], zs[i]) for i in range(k)]
    for i in range(k):
        for j in range(i + 1, k):
            parts.append(("not", ("and", ("eq", ys[i], ys[j]), ("eq", zs[i], zs[j]))))
    return ex(ys + zs, ("and",) + tuple(parts))

def c_ge(k, x): return ge_pairs(k, x)
def c_eq(k, x): return ("and", ge_pairs(k, x), ("not", ge_pairs(k + 1, x)))

def n_eq1(x, y):
    z = fresh(); z1, z2 = fresh(), fresh()
    return ("and", ex([z], Cyc(x, y, z)),
            ("not", ex([z1, z2], ("and", Cyc(x, y, z1), Cyc(x, y, z2), ("not", ("eq", z1, z2))))))

def E3(a, b):
    t = fresh()
    return ("and", ("E", a, b), ex([t], ("and", ("E", b, t), ("E", t, a))))

def F4(x, y):
    return ("and", n_eq1(x, y), c_eq(9, y))

def F2(x, y):
    w = fresh()
    return ("and", E3(x, y), ex([w], ("and", F4(x, w), E3(y, w))))

def Fm(m, x, y):
    """y = 2^m x, by balanced composition."""
    if m == 0: return ("eq", x, y)
    if m == 1: return F2(x, y)
    a = m // 2; b = m - a; z = fresh()
    return ex([z], ("and", Fm(a, x, z), Fm(b, z, y)))

def Fm_chain(m, x, y):
    """The same relation by left-nested composition (rank grows linearly)."""
    if m == 0: return ("eq", x, y)
    if m == 1: return F2(x, y)
    z = fresh()
    return ex([z], ("and", Fm_chain(m - 1, x, z), F2(z, y)))

def GE(n, x):
    """v_{1+i}(x) >= n."""
    m, odd = divmod(n, 2)
    if m == 0:
        return ("eq", x, x) if not odd else c_ge(5, x)
    y = fresh()
    body = Fm(m, y, x)
    if odd: body = ("and", body, c_ge(5, y))
    return ex([y], body)

def V(n, x):
    return ("and", GE(n, x), ("not", GE(n + 1, x)))
