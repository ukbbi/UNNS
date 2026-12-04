"""Exact polynomial arithmetic over the integers (standard library only).

A polynomial is a dict {exponent tuple: coefficient}. Used to check the algebraic
steps of the coincidence theorem as formal identities.
"""


class P:
    def __init__(self, terms=None):
        self.t = {m: c for m, c in (terms or {}).items() if c}

    @staticmethod
    def const(c):
        return P({(): c})

    @staticmethod
    def var(name):
        return P({((name, 1),): 1})

    @staticmethod
    def of(x):
        return x if isinstance(x, P) else P.const(x)

    def __add__(self, o):
        r = dict(self.t)
        for m, c in P.of(o).t.items():
            r[m] = r.get(m, 0) + c
        return P(r)

    __radd__ = __add__

    def __neg__(self):
        return P({m: -c for m, c in self.t.items()})

    def __sub__(self, o):
        return self + (-P.of(o))

    def __rsub__(self, o):
        return P.of(o) - self

    def __mul__(self, o):
        r = {}
        for m1, c1 in self.t.items():
            for m2, c2 in P.of(o).t.items():
                d = dict(m1)
                for v, e in m2:
                    d[v] = d.get(v, 0) + e
                m = tuple(sorted(d.items()))
                r[m] = r.get(m, 0) + c1 * c2
        return P(r)

    __rmul__ = __mul__

    def __pow__(self, n):
        r = P.const(1)
        for _ in range(n):
            r = r * self
        return r

    def __eq__(self, o):
        return not (self - P.of(o)).t

    def is_zero(self):
        return not self.t


def variables(names):
    return [P.var(n) for n in names.split()]
