"""All maximal affine flats of dimension r (r = 2, 3, 4) spanned by the displacement points of labels with prime support in S."""
import itertools, json, sys, time
import numpy as np
from uns_labels import *

def flats(labels, primes, r):
    W = np.array([displacement(n, primes) for n in labels], dtype=np.int64)
    L, K = W.shape
    found = set()
    seen_bases = set()
    for base in itertools.combinations(range(L), r + 1):
        if any(frozenset(sub) in seen_bases for sub in ()):   # placeholder (kept simple)
            pass
        D = [W[b] - W[base[0]] for b in base[1:]]
        M = np.array(D, dtype=object)
        # choose r coordinates with non-zero minor
        pick = None
        for cols in itertools.combinations(range(K), r):
            m = int(round(np.linalg.det(np.array(D, dtype=float)[:, cols])))
            if m != 0:
                pick = (cols, m); break
        if pick is None: continue
        cols, m = pick
        A = np.array(D, dtype=np.int64)[:, list(cols)]            # r x r
        adj = np.round(np.linalg.inv(A.astype(float)) * m).astype(np.int64)    # integer adjugate (m * A^{-1})
        X = W - W[base[0]]
        coef = X[:, list(cols)] @ adj                               # m * lambda
        ok = (m * X == coef @ np.array(D, dtype=np.int64)).all(axis=1)
        S = frozenset(np.nonzero(ok)[0].tolist())
        found.add(S)
    return found
