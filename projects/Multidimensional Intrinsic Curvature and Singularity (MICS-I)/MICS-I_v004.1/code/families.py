import json, time, sys
from sympy import factorint
from labels import points
from tail import Tail
from mics2_core import rank
def primes_of(A): return sorted({p for n in A for m in (n, n+1) for p in factorint(m)})
def fresh(A, p): return all(n % p and (n+1) % p for n in A)
out = []
for base, apex, name in (([1,3,4,9],[11,13,17,19],'A'), ([1,4,7,49],[3,11,13,17],'B'), ([4,32,81,450],[7,13,17,19],'P')):
    A = list(base)
    for step in range(0, 4):
        if step:
            p = apex[step-1]; assert fresh(A, p), (A, p); A = A + [p]
        t0 = time.time()
        P = tuple(primes_of(A)); pts = points(A, P)
        T = Tail(pts); q, k = T.critical_pair_exact()
        rk = len(pts[0])
        row = {"family": name, "labels": list(A), "rank": rk, "q": str(q) if q is not None else None, "k": k, "sec": round(time.time()-t0, 1)}
        print(row, flush=True); out.append(row)
        if rk >= 5: break
json.dump(out, open("families.json", "w"), indent=1)
