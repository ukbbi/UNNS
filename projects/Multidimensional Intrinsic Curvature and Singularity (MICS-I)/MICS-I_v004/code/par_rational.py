import numpy as np, sys, json
from math import gcd
from fractions import Fraction
M = int(sys.argv[1])
labs = [(a, b) for a in range(1, M + 1) for b in range(1, a + 1) if gcd(a, b) == 1]
lr = np.array([2 * np.log(a + b) - np.log(a) - np.log(b) for a, b in labs])
L = len(labs)
keys = []; ii = []; jj = []
for i in range(L):
    keys.append(lr[i] + lr[i:]); ii.append(np.full(L - i, i)); jj.append(np.arange(i, L))
keys = np.concatenate(keys); ii = np.concatenate(ii).astype(np.int32); jj = np.concatenate(jj).astype(np.int32)
o = np.argsort(keys, kind="stable"); keys = keys[o]; ii = ii[o]; jj = jj[o]
idx = np.nonzero(np.diff(keys) < 1e-11)[0]
rr = lambda l: Fraction((l[0] + l[1]) ** 2, l[0] * l[1])
sols = set()
for i in idx:
    j = i + 1
    while j < len(keys) and keys[j] - keys[i] < 1e-11:
        A = (labs[ii[i]], labs[jj[i]]); B = (labs[ii[j]], labs[jj[j]])
        if rr(A[0]) * rr(A[1]) == rr(B[0]) * rr(B[1]) and len({*A, *B}) == 4:
            sols.add(tuple(sorted([A, B])))
        j += 1
print(M, L, len(sols)); print(sorted(sols)[:12])
json.dump([[list(map(list, s[0])), list(map(list, s[1]))] for s in sorted(sols)], open(f"par_rational_{M}.json", "w"))
