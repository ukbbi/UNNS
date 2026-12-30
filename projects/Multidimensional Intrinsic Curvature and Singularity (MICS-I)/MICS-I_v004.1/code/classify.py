import json, sys, time, itertools
from fractions import Fraction
from collections import Counter
from labels import points
from tail import Tail
fn, maxn = sys.argv[1], int(sys.argv[2])
F = json.load(open(fn)); out = []
t = time.time()
for ls in F:
    if len(ls) > maxn: continue
    T = Tail(points(ls)); q, k = T.critical_pair_exact()
    out.append({"labels": ls, "q": str(q) if q is not None else None, "k": k})
json.dump(out, open(fn.replace(".json", "_tail.json"), "w"))
print(fn, len(out), Counter((o["q"], o["k"]) for o in out).most_common(), round(time.time() - t), flush=True)
