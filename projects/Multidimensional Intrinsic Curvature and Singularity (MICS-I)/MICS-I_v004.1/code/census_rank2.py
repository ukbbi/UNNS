import json, itertools, sys, time
import numpy as np
from fractions import Fraction as F
from math import gcd
from uns_labels import *
from planar4 import planar_threshold
from mics2_core import Config

def planes(labels, primes):
    W = np.array([displacement(n, primes) for n in labels], dtype=np.int64)
    L = len(labels)
    found = {}
    for i in range(L):
        for j in range(i + 1, L):
            u = W[j] - W[i]
            for k in range(j + 1, L):
                v = W[k] - W[i]
                # independence of u, v and coplanarity of every x
                nz = None
                for a in range(len(primes)):
                    for b in range(a + 1, len(primes)):
                        m = u[a] * v[b] - u[b] * v[a]
                        if m:
                            nz = (a, b, m); break
                    if nz: break
                if nz is None: continue
                a, b, m = nz
                X = W - W[i]
                lam = X[:, a] * v[b] - X[:, b] * v[a]
                mu = u[a] * X[:, b] - u[b] * X[:, a]
                ok = (m * X == lam[:, None] * u[None, :] + mu[:, None] * v[None, :]).all(axis=1)
                S = frozenset(np.nonzero(ok)[0].tolist())
                if len(S) >= 4:
                    found[S] = 1
    return found

if __name__ == "__main__":
    k = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    primes = PRIMES[:k]
    labels = storm_labels(primes)
    print(primes[-1], len(labels), flush=True)
    t0 = time.time()
    P = planes(labels, primes)
    print(len(P), "planes", time.time() - t0)
    out = []
    for S in sorted(P, key=lambda s: (len(s), sorted(s))):
        ls = [labels[i] for i in sorted(S)]
        out.append(ls)
    print(out[:20], len(out))
    json.dump(out, open(f"planes_{primes[-1]}.json", "w"))
