import numpy as np, sys, json
from fractions import Fraction
N = int(sys.argv[1])
n = np.arange(1, N + 1, dtype=np.float64)
lr = 2 * np.log(n + 1) - np.log(n)
keys = []; codes = []
for x in range(1, N + 1):
    ys = np.arange(x, N + 1)
    keys.append(lr[x - 1] + lr[ys - 1]); codes.append(x * 65536 + ys)
keys = np.concatenate(keys); codes = np.concatenate(codes).astype(np.int64)
o = np.argsort(keys, kind='stable'); keys = keys[o]; codes = codes[o]
idx = np.nonzero(np.diff(keys) < 1e-11)[0]
def rr(m): return Fraction((m + 1) ** 2, m)
sols = set()
for i in idx:
    for j in range(i + 1, min(i + 30, len(keys))):
        if keys[j] - keys[i] >= 1e-11: break
        a, b = divmod(int(codes[i]), 65536), divmod(int(codes[j]), 65536)
        if rr(a[0]) * rr(a[1]) == rr(b[0]) * rr(b[1]) and len({*a, *b}) >= 3:
            sols.add(tuple(sorted([a, b])))
print(N, len(keys), sorted(sols))
json.dump(sorted(sols), open(f"parallelograms_N{N}.json", "w"))
