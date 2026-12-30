"""Curvature tails at the critical exponent (MICS-I version 003).

Exact part (rational arithmetic): the fan of linearity of the volume exponent V and of the curvature
exponent rho, the critical exponent q, the critical cone and its dimension k.
Numerical part (double precision): a stable evaluator of volume density and curvature norms from the
circuit expansion in the greedy frame, the limit integrals of the tail constant, and sampling.
"""
import itertools
from fractions import Fraction as F
from math import factorial, gcd
import numpy as np
from mics2_core import Config, det, rank, inverse


def cross(rows, r):
    if r == 1:
        return [F(1)]
    return [(-1) ** t * det([[row[c] for c in range(r) if c != t] for row in rows]) for t in range(r)]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def prim(u):
    den = 1
    for x in u:
        x = F(x)
        den = den * x.denominator // gcd(den, x.denominator)
    v = [int(F(x) * den) for x in u]
    g = gcd(*[abs(x) for x in v]) if any(v) else 1
    return tuple(x // g for x in v)


def extreme_rays(rows, r):
    """extreme rays of the pointed cone {u : a.u >= 0 for a in rows}."""
    rows = list({prim(a) for a in rows if any(a)})
    out = set()
    for S in itertools.combinations(rows, r - 1):
        u = cross([list(map(F, s)) for s in S], r)
        if not any(u):
            continue
        u = prim(u)
        for v in (u, tuple(-x for x in u)):
            if all(dot(a, v) >= 0 for a in rows):
                out.add(v)
    return sorted(out)


class Tail:
    """Curvature quantity: 'operator' (||R - 1/4||), 'ricci' or 'scalar'."""

    def __init__(self, W, kappa=None, quantity="operator"):
        self.c = Config(W, kappa)
        self.r, self.m = self.c.r, self.c.m
        self.quantity = quantity
        self.bases = [list(B) for B in itertools.combinations(range(self.m), self.r + 1)
                      if det([[1] + self.c.W[i] for i in B])]
        self._terms = {}

    # ---------------- terms of the numerator in the frame of a basis ----------------
    def terms(self, B):
        """dict: component -> (indices of the frame vectors, {exponent sum W: coefficient}).

        The component equals exp(sum delta / 2) * sum coefficient * x^W / (normalisation)."""
        key = tuple(B)
        if key in self._terms:
            return self._terms[key]
        c, r = self.c, self.r
        out = {}
        if self.quantity == "operator":
            comp, _ = c.numerators(B)
            for (P, Q), d in comp.items():
                if d:
                    out[(P, Q)] = (c.pairs[P] + c.pairs[Q], d)
        else:
            e = c.frame(B)
            # det(g) in the frame of B carries the squared volume of the frame
            jac = det([[1] + c.W[b] for b in B]) ** 2
            size = r if self.quantity == "ricci" else r - 1
            duals = []
            for S in itertools.combinations(range(self.m), size):
                E = [[a - b for a, b in zip(e[i], e[S[0]])] for i in S[1:]]
                unit = lambda x: [F(int(s == x)) for s in range(r)]
                if self.quantity == "ricci":       # covector vanishing on the hyperplane of S
                    lam = cross(E, r)
                else:                              # two-form vanishing on the flat of S
                    lam = {(x, y): det(E + [unit(x), unit(y)]) for x, y in itertools.combinations(range(r), 2)}
                    lam = {k: v for k, v in lam.items() if v}
                if lam and any(lam):
                    duals.append((S, lam))
            raw = {}
            for J, a in c.J:
                M = [[sum(a[j] * e[j][s] * e[j][t] for j in J) for t in range(r)] for s in range(r)]
                for S, lam in duals:
                    kap = F(1)
                    for j in J:
                        kap *= c.k[j]
                    for j in S:
                        kap *= c.k[j]
                    W = tuple(sum(c.W[j][s] for j in J) + sum(c.W[j][s] for j in S) for s in range(r))
                    if self.quantity == "ricci":
                        Ml = [dot(M[s], lam) for s in range(r)]
                        lMl = dot(lam, Ml)
                        values = [((s, t), lMl * M[s][t] - Ml[s] * Ml[t]) for s in range(r) for t in range(s, r)]
                    else:
                        v = sum(lam[(x, y)] * lam[(z, w_)] * (M[x][z] * M[y][w_] - M[x][w_] * M[y][z])
                                for x, y in lam for z, w_ in lam)
                        values = [((0, 0), v)]
                    for comp, v in values:
                        if v:
                            d = raw.setdefault(comp, {})
                            d[W] = d.get(W, 0) + kap * v * jac
            raw = {k: {W: v for W, v in d.items() if v} for k, d in raw.items()}
            out = {k: (k if self.quantity == "ricci" else (), d) for k, d in raw.items() if d}
        self._terms[key] = out
        return out

    # ---------------- exact fan ----------------
    def forms(self, B):
        """linear forms on the cone of the basis B whose maximum is rho."""
        c, r = self.c, self.r
        w = c.W
        t = B[0]
        delta = [[w[t][s] - w[b][s] for s in range(r)] for b in B[1:]]
        sumB = [sum(w[b][s] for b in B) for s in range(r)]
        out = set()
        for key, (idx, d) in self.terms(B).items():
            for W in d:
                half = [sum(delta[i][s] for i in idx) / F(2) for s in range(r)]
                if self.quantity == "operator":
                    # x^W / (4 Z D)
                    out.add(tuple(half[s] + W[s] - w[t][s] - sumB[s] for s in range(r)))
                elif self.quantity == "ricci":
                    # x^W / (4 D^2)
                    out.add(tuple(half[s] + W[s] - 2 * sumB[s] for s in range(r)))
                else:
                    # Z x^W / (2 D^2)
                    out.add(tuple(W[s] + w[t][s] - 2 * sumB[s] for s in range(r)))
        return list(out)

    def cells(self):
        if hasattr(self, "_cells"):
            return self._cells
        c, r = self.c, self.r
        w = c.W
        cells, seen = [], set()
        for B0 in self.bases:
            for t in B0:
                B = [t] + [b for b in B0 if b != t]
                rows = [[w[t][s] - w[j][s] for s in range(r)] for j in range(self.m) if j != t]
                inv = inverse([[1] + w[b] for b in B])
                for i in range(self.m):
                    if i in B:
                        continue
                    v = [F(1)] + w[i]
                    e = [sum(v[s] * inv[s][k] for s in range(r + 1)) for k in range(r + 1)]
                    rows += [[w[B[k]][s] - w[i][s] for s in range(r)] for k in range(1, r + 1) if e[k]]
                R = extreme_rays(rows, r)
                if len(R) < r or rank([list(u) for u in R]) < r:
                    continue
                sumB = [sum(w[b][s] for b in B) for s in range(r)]
                Vf = tuple(((r + 1) * w[t][s] - sumB[s]) / F(2) for s in range(r))
                key = (tuple(R),)
                if key in seen:
                    continue
                seen.add(key)
                forms = self.forms(B)
                vals = {f: [dot(f, u) for u in R] for f in forms}
                keep = []
                for f in sorted(forms):
                    if not any(all(b >= a for a, b in zip(vals[f], vals[g])) for g in keep):
                        keep = [g for g in keep if not all(a >= b for a, b in zip(vals[f], vals[g]))] + [f]
                for f in keep:
                    more = [[f[s] - g[s] for s in range(r)] for g in keep if g != f]
                    Rf = extreme_rays(rows + more, r) if more else R
                    if len(Rf) >= r and rank([list(u) for u in Rf]) == r:
                        cells.append(dict(B=B, rays=Rf, V=Vf, rho=f))
        self._cells = cells
        return cells

    def exponent(self, u):
        """rho of the chosen curvature quantity at the direction u (None if the quantity is constant)."""
        c, r = self.c, self.r
        h, top, d, B = c.data(u)
        forms = self.forms([B[0]] + B[1:])
        return max((dot(f, u) for f in forms), default=None)

    def simplices(self):
        """triangulation of every cell (generators of a simplicial cone)."""
        r = self.r
        out = []
        for cell in self.cells():
            R = cell["rays"]
            if len(R) == r:
                out.append((cell, list(R)))
                continue
            V = cell["V"]
            pts = [[F(x) / dot(V, u) for x in u] for u in R]
            drop = max(range(r), key=lambda s: abs(V[s]))
            P = np.array([[float(p[s]) for s in range(r) if s != drop] for p in pts])
            if r == 2:
                order = np.argsort(P[:, 0])
                out += [(cell, [R[order[i]], R[order[i + 1]]]) for i in range(len(order) - 1)]
                continue
            from scipy.spatial import Delaunay
            for s in Delaunay(P).simplices:
                gens = [R[i] for i in s]
                if det([list(g) for g in gens]):
                    out.append((cell, gens))
        return out

    def critical_pair_exact(self):
        """Threshold and maximal critical dimension by exact cell-ray ranks.

        No call to simplices(), Delaunay, or numerical integration.
        """
        q = None
        for cell in self.cells():
            for u in cell['rays']:
                rho = dot(cell['rho'], u)
                if rho > 0:
                    v = dot(cell['V'], u) / rho
                    if q is None or v < q:
                        q = v
        if q is None:
            return None, 0
        k = max(rank([list(u) for u in c['rays']
                      if dot(c['V'], u) == q*dot(c['rho'], u)])
                for c in self.cells())
        return q, k

    def critical_dimension_exact(self):
        return self.critical_pair_exact()[1]

    def critical(self):
        """critical exponent q, dimension k of the critical cone and the k-dimensional critical simplices."""
        best = None
        for cell in self.cells():
            for u in cell["rays"]:
                rho = dot(cell["rho"], u)
                if rho > 0:
                    v = dot(cell["V"], u) / rho
                    if best is None or v < best:
                        best = v
        if best is None:
            return None, 0, []
        q = best
        k, faces = 0, {}
        for cell, gens in self.simplices():
            S = frozenset(u for u in gens if dot(cell["V"], u) == q * dot(cell["rho"], u))
            if len(S) > k:
                k, faces = len(S), {}
            if len(S) == k and k:
                faces[S] = cell
        out = [(sorted(S), cell) for S, cell in faces.items()]
        if k == 2 and self.r >= 3:
            out = self._merge_segments(out)
        assert (q, k) == self.critical_pair_exact(), 'triangulated critical dimension disagrees with exact cell rank'
        return q, k, out

    def _merge_segments(self, faces):
        """disjoint pieces of the two-dimensional critical cones."""
        planes = {}
        for gens, cell in faces:
            a = [F(x) for x in gens[0]]
            b = [F(x) for x in gens[1]]
            minors = [a[i] * b[j] - a[j] * b[i] for i, j in itertools.combinations(range(self.r), 2)]
            planes.setdefault(prim(minors) if next(x for x in minors if x) > 0
                              else prim([-x for x in minors]), []).append((gens, cell))
        out = []
        for members in planes.values():
            pts = {}
            for gens, cell in members:
                for u in gens:
                    rho = dot(cell["rho"], u)
                    pts[tuple(F(x) / rho for x in u)] = u
            keys = sorted(pts)
            for p, q_ in zip(keys, keys[1:]):
                mid = [(x + y) / 2 for x, y in zip(p, q_)]
                for gens, cell in members:
                    rho = [dot(cell["rho"], u) for u in gens]
                    a = [F(x) / rho[0] for x in gens[0]]
                    b = [F(x) / rho[1] for x in gens[1]]
                    i = next(i for i in range(self.r) if a[i] != b[i])
                    s = (mid[i] - a[i]) / (b[i] - a[i])
                    if 0 <= s <= 1 and all(a[j] + s * (b[j] - a[j]) == mid[j] for j in range(self.r)):
                        out.append(([pts[p], pts[q_]], cell))
                        break
        return out

    # ---------------- stable numerical evaluation ----------------
    def _prepare(self):
        if hasattr(self, "_num"):
            return self._num
        c, r, m = self.c, self.r, self.m
        W = np.array([[float(x) for x in w] for w in c.W])
        lk = np.log(np.array([float(x) for x in c.k]))
        bases = np.array(self.bases)
        lD = np.array([2 * np.log(abs(float(det([[1] + c.W[i] for i in B])))) for B in self.bases])
        self._num = dict(W=W, lk=lk, bases=bases, lD=lD, per={})
        return self._num

    def _per(self, b, first):
        """frame data of basis number b, with its member `first` (a point of level zero) as origin."""
        num = self._prepare()
        if (b, first) not in num["per"]:
            c, r = self.c, self.r
            B = [first] + [i for i in self.bases[b] if i != first]
            e = np.array([[float(x) for x in row] for row in c.frame(B)])
            data = []
            for key, (idx, d) in self.terms(B).items():
                Ws = np.array([[float(x) for x in W] for W in d])
                co = np.array([float(v) for v in d.values()])
                data.append((key, list(idx), Ws, co))
            num["per"][(b, first)] = (B, e, data)
        return num["per"][(b, first)]

    def evaluate(self, theta):
        """log sqrt(det g) and log of the curvature quantity at the rows of theta."""
        num = self._prepare()
        W, lk, bases, lD = num["W"], num["lk"], num["bases"], num["lD"]
        r, m = self.r, self.m
        theta = np.atleast_2d(theta)
        lx = theta @ W.T + lk
        top = lx.max(1, keepdims=True)
        lZ = top[:, 0] + np.log(np.exp(lx - top).sum(1))
        lp = lx - lZ[:, None]
        terms_D = lx[:, bases].sum(2) + lD
        tD = terms_D.max(1, keepdims=True)
        lDD = tD[:, 0] + np.log(np.exp(terms_D - tD).sum(1))
        logm = 0.5 * (lDD - (r + 1) * lZ)
        h = theta @ W.T
        d = h.max(1, keepdims=True) - h
        choice = np.argmin(d[:, bases].sum(2), axis=1)
        logf = np.empty(len(theta))
        firsts = bases[choice, np.argmin(d[np.arange(len(theta))[:, None], bases[choice]], axis=1)]
        pairs = list(itertools.combinations(range(r), 2))
        I, J = np.triu_indices(m, 1)
        for b, first in {(int(a), int(f)) for a, f in zip(choice, firsts)}:
            sel = np.where((choice == b) & (firsts == first))[0]
            B, e, data = self._per(b, first)
            delta = d[sel][:, B[1:]]
            # metric in the frame u_k exp(delta_k / 2)
            diff = e[I] - e[J]
            expo = lp[sel][:, I] + lp[sel][:, J]
            g = np.empty((len(sel), r, r))
            for k in range(r):
                for l in range(r):
                    # only pairs separated by both functionals; their exponent is bounded
                    use = (diff[:, k] != 0) & (diff[:, l] != 0)
                    g[:, k, l] = (np.exp(expo[:, use] + 0.5 * (delta[:, [k]] + delta[:, [l]]))
                                  * (diff[use, k] * diff[use, l])).sum(1)
            n = dict(operator=len(pairs), ricci=r, scalar=1)[self.quantity]
            Q = np.zeros((len(sel), n, n))
            logs = []
            for key, idx, Ws, co in data:
                base = theta[sel] @ Ws.T
                shift = 0.5 * delta[:, idx].sum(1)
                if self.quantity == "operator":
                    shift = shift - lZ[sel] - lDD[sel] - np.log(4.0)
                elif self.quantity == "ricci":
                    shift = shift - 2 * lDD[sel] - np.log(4.0)
                else:
                    shift = shift + lZ[sel] - 2 * lDD[sel] - np.log(2.0)
                logs.append((key, base + shift[:, None], co))
            # common factor exp(offset) kept outside to avoid overflow far from the origin
            offset = np.max([x.max(1) for _, x, _ in logs], axis=0) if logs else np.zeros(len(sel))
            for key, x, co in logs:
                val = (np.exp(x - offset[:, None]) * co).sum(1)
                i, j = key
                Q[:, i, j] = val
                Q[:, j, i] = val
            if self.quantity == "scalar":
                with np.errstate(divide="ignore"):
                    logf[sel] = np.log(np.abs(Q[:, 0, 0])) + offset
                continue
            if self.quantity == "operator":
                G = np.empty_like(Q)
                for P, (k, l) in enumerate(pairs):
                    for R_, (a, bb) in enumerate(pairs):
                        G[:, P, R_] = g[:, k, a] * g[:, l, bb] - g[:, k, bb] * g[:, l, a]
            else:
                G = g
            # scale by the diagonal before factorising
            s = 1.0 / np.sqrt(np.einsum("nii->ni", G))
            G = G * s[:, :, None] * s[:, None, :]
            Q = Q * s[:, :, None] * s[:, None, :]
            L = np.linalg.cholesky(G)
            A = np.linalg.solve(L, Q)
            A = np.linalg.solve(L, A.transpose(0, 2, 1))
            A = 0.5 * (A + A.transpose(0, 2, 1))
            ev = np.linalg.eigvalsh(A)
            val = np.abs(ev).max(1)
            with np.errstate(divide="ignore"):
                logf[sel] = np.log(val) + offset
        return logm, logf

    # ---------------- tail constant ----------------
    def limit_density(self, gens, cell, z, q, margin=60.0):
        """A(z) B(z)^q for the critical face spanned by gens, at the rows of z."""
        y0 = np.sum([np.array(u, float) / float(dot(cell["rho"], u)) for u in gens], axis=0)
        V0 = sum(float(dot(cell["V"], u) / dot(cell["rho"], u)) for u in gens)
        rho0 = float(len(gens))
        z = np.atleast_2d(z)
        span = np.abs(z @ self._prepare()["W"].T).max(1)
        M = margin + 4.0 * span
        logm, logf = self.evaluate(M[:, None] * y0 + z)
        return np.exp(logm + M * V0 + q * (logf - M * rho0))

    def constant(self, q, k, faces, n_angle=1440, tol=1e-9):
        """C with Vol{quantity > T} ~ C T^(-q) (log T)^(k-1)."""
        from scipy.integrate import quad
        r = self.r
        total, parts = 0.0, []
        for gens, cell in faces:
            E = np.array([np.array(u, float) / float(dot(cell["rho"], u)) for u in gens])   # rho = 1
            vol = np.sqrt(np.linalg.det(E @ E.T)) / factorial(k)
            _, _, Vt = np.linalg.svd(E)
            N = Vt[k:]                                   # orthonormal basis of the complement
            if r == k:
                integral = float(self.limit_density(gens, cell, np.zeros((1, r)), float(q))[0])
            elif r - k == 1:
                fun = lambda t: float(self.limit_density(gens, cell, t * N[0], float(q))[0])
                integral = sum(quad(fun, a, b, limit=400, epsrel=tol)[0]
                               for a, b in ((-np.inf, -5), (-5, 0), (0, 5), (5, np.inf)))
            elif r - k == 2:
                x, w = np.polynomial.legendre.leggauss(64)
                integral = 0.0
                for a in (np.arange(n_angle) + 0.5) * 2 * np.pi / n_angle:
                    direction = np.cos(a) * N[0] + np.sin(a) * N[1]
                    lo, width, acc = 0.0, 4.0, 0.0
                    for _ in range(12):
                        rr = lo + (x + 1) * width / 2
                        val = self.limit_density(gens, cell, rr[:, None] * direction, float(q))
                        piece = float((val * rr * w).sum() * width / 2)
                        acc += piece
                        lo += width
                        width *= 1.6
                        if piece < tol * acc:
                            break
                    integral += acc * 2 * np.pi / n_angle
            else:
                raise NotImplementedError("limit integral of dimension above two")
            part = k / float(q) * vol * integral
            parts.append(dict(generators=[list(u) for u in gens], volume=float(vol), integral=float(integral),
                              part=float(part)))
            total += part
        return total, parts

    # ---------------- direct sampling of the volume ----------------
    def sample_volume(self, thresholds, n, seed=0, tilt=0.9, q=None, batch=200000):
        """unbiased estimates of Vol{quantity > T} by importance sampling over the simplicial cones."""
        rng = np.random.default_rng(seed)
        q = float(q if q is not None else self.critical()[0])
        gamma = tilt * q
        cones = []
        for cell, gens in self.simplices():
            E = np.array(gens, float)
            rate = E @ np.array(cell["V"], float) - gamma * (E @ np.array(cell["rho"], float))
            mass = abs(np.linalg.det(E)) / np.prod(rate)
            cones.append((E, rate, mass))
        masses = np.array([c[2] for c in cones])
        prob = 0.5 * masses / masses.sum() + 0.5 / len(cones)
        lt = np.log(np.array(thresholds, float))
        acc = np.zeros(len(lt))
        sq = np.zeros(len(lt))
        counts = rng.multinomial(n, prob)
        for (E, rate, mass), p, nc in zip(cones, prob, counts):
            if not nc:
                continue
            s1 = np.zeros(len(lt))
            s2 = np.zeros(len(lt))
            left = nc
            while left:
                nb = min(batch, left)
                left -= nb
                t = rng.exponential(1.0, (nb, len(rate))) / rate
                theta = t @ E
                logm, logf = self.evaluate(theta)
                w = np.exp(logm + t @ rate) * mass
                hit = logf[:, None] > lt[None, :]
                s1 += (w[:, None] * hit).sum(0)
                s2 += ((w[:, None] * hit) ** 2).sum(0)
            mean = s1 / nc
            acc += mean
            sq += (s2 / nc - mean ** 2) / nc
        return acc, np.sqrt(sq)
