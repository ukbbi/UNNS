import json, sys, time, signal
from multiprocessing import Pool
from collections import Counter
from sympy import factorint
from labels import points
from tail import Tail
LIMIT = 30
class TO(Exception): pass
def handler(s, f): raise TO()
def work(ls):
    signal.signal(signal.SIGALRM, handler); signal.alarm(LIMIT)
    try:
        P = tuple(sorted({p for n in ls for m in (n, n + 1) for p in factorint(m)}))
        pts = points(ls, P); q, k = Tail(pts).critical_pair_exact()
        return {"labels": ls, "rank": len(pts[0]), "q": str(q) if q is not None else None, "k": k}
    except TO:
        return {"labels": ls, "rank": None, "q": "timeout", "k": None}
    finally:
        signal.alarm(0)
if __name__ == "__main__":
    fn, maxn = sys.argv[1], int(sys.argv[2])
    F = [s for s in json.load(open(fn)) if len(s) <= maxn]
    out = []; t = time.time()
    with Pool(2) as pool:
        for i, r in enumerate(pool.imap(work, F, chunksize=1)):
            out.append(r)
            if i % 10 == 0:
                json.dump(out, open(fn.replace(".json", "_tail.json"), "w")); print(i, len(F), round(time.time() - t), flush=True)
    json.dump(out, open(fn.replace(".json", "_tail.json"), "w"))
    print(fn, len(out), Counter((o["q"], o["k"]) for o in out).most_common(40), round(time.time() - t), flush=True)
