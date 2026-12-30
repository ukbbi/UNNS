"""Check added in MICS-I version 002.1 (Remark 4.3): the coefficients of the pyramid representation of sectional
curvature can sum to nearly the number of relations.  Run:  python3 verify_mics_i_v002_1.py"""
import itertools, json, random
from mpmath import mp, mpf
from mics2_core import Config, rank, det

mp.dps = 60
rng = random.Random(21)
out = []
for r, W in ((2, [[0,0],[1,0],[0,1],[1,1],[3,2]]), (3, [[0,0,0],[1,0,0],[0,1,0],[0,0,1],[1,1,1],[2,1,3],[3,3,1]])):
    m, l = len(W), len(W) - r - 1
    for eps in (mpf("1e-3"), mpf("1e-6"), mpf("1e-9")):
        p = [mpf(1) if i <= r else eps for i in range(m)]
        Z = sum(p); p = [x / Z for x in p]
        mean = [sum(p[i]*W[i][s] for i in range(m)) for s in range(r)]
        def cov(S):
            P = sum(p[i] for i in S)
            c = [sum(p[i]*W[i][s] for i in S)/P for s in range(r)]
            return mp.matrix([[sum(p[i]*(W[i][s]-c[s])*(W[i][t]-c[t]) for i in S)/P for t in range(r)] for s in range(r)])
        g = cov(range(m))
        D = mp.det(g)
        a = [mpf(rng.random()) for _ in range(r)]; b = [mpf(rng.random()) for _ in range(r)]
        def area(h):
            f = lambda x, y: sum(x[s]*h[s, t]*y[t] for s in range(r) for t in range(r))
            return f(a, a)*f(b, b) - f(a, b)**2
        total = mpf(0); largest = mpf(0)
        for J in itertools.combinations(range(m), r + 2):
            if rank([[1] + W[j] for j in J]) < r + 1:
                continue
            PJ = sum(p[i] for i in J)
            DJ = sum(int(det([[1] + W[i] for i in I]))**2 * mp.fprod(p[i] for i in I)
                     for I in itertools.combinations(J, r + 1))
            lam = PJ*DJ/D * area(cov(J))/area(g)
            total += lam; largest = max(largest, lam)
        out.append(dict(rank=r, relations=l, epsilon=float(eps), sum_of_coefficients=float(total),
                        largest=float(largest)))
        print(out[-1])
# the approach to the limit is linear in epsilon, with a constant of a few hundred here
ok = all(abs(o["sum_of_coefficients"] - o["relations"]) < 1000*o["epsilon"] and o["largest"] <= 1 + 1e-12
         for o in out)
print("coefficient_sum", "PASS" if ok else "FAIL")
json.dump(dict(coefficient_sum=dict(status="PASS" if ok else "FAIL", cases=out)),
          open("verify_mics_i_v002_1.json", "w"), indent=1)
