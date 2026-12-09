"""Tables for ICA-I v003."""
import csv, os
from gaussian import ball, mul, norm, div, PI, factor
from nesting import successors
import relational as R

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "outputs")

# valuation stress table
rows = []
for a in ((1, 0), (2, 1), (3, 0), (1, 2), (4, 1)):
    for n in list(range(0, 11)) + [12, 14]:
        x = a
        for _ in range(n): x = mul(x, PI)
        ok4 = R.F4(x) == {mul(x, (4, 0))}
        ok2 = R.F2(x) == {mul(x, (2, 0))}
        okv = R.valuation(x) == n
        rows.append([a[0], a[1], n, ok4, ok2, okv])
with open(os.path.join(OUT, "valuation_stress.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["core_re", "core_im", "valuation", "F4_ok", "F2_ok", "valuation_ok"]); w.writerows(rows)

# row classes: symmetric difference of multiple-sets of two primes, on growing balls
primes = [(1, 1), (2, 1), (2, -1), (3, 0)]
with open(os.path.join(OUT, "row_classes.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["p", "q", "norm_bound", "multiples_p", "multiples_q", "symmetric_difference"])
    for i, p in enumerate(primes):
        for q in primes[i+1:]:
            for m in (100, 200, 400):
                pts = ball(m)
                P = {z for z in pts if div(z, p) is not None}
                Q = {z for z in pts if div(z, q) is not None}
                w.writerow(["%d%+di" % p, "%d%+di" % q, m, len(P), len(Q), len(P ^ Q)])
print("tables written")
