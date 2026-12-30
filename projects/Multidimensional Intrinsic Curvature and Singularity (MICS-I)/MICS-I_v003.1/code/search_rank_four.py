"""Logarithmic power k among random six-point configurations of rank four.  Run:  python3 search_rank_four.py
(about five minutes)."""
import json, random
from collections import Counter
from multiprocessing import Pool
from mics2_core import rank
from tail import Tail


def run(seed):
    rng = random.Random(seed)
    hi = rng.choice((1, 2))
    while True:
        W = [[rng.randint(0, hi) for _ in range(4)] for _ in range(6)]
        if len({tuple(w) for w in W}) == 6 and rank([[1] + w for w in W]) == 5:
            break
    q, k, _ = Tail(W).critical()
    return dict(seed=seed, points=W, q=None if q is None else str(q), k=k)


if __name__ == "__main__":
    with Pool(2) as pool:
        out = pool.map(run, range(48), chunksize=1)
    count = Counter(o["k"] for o in out)
    print("configurations:", len(out), " counts of k (0 = bounded curvature):", dict(sorted(count.items())))
    json.dump(out, open("search_rank_four.json", "w"))
