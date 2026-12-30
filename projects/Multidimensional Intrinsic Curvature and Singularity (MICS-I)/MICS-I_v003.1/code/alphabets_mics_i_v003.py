"""Critical exponent and logarithmic power (q, k) of every alphabet over the primes 2, 3, 5 from the labels
{1,2,3,4,5,8,9,15,24,80} with at least one relation.  Run:  python3 alphabets_mics_i_v003.py   (about 10 minutes)"""
import itertools, json
from collections import Counter
from multiprocessing import Pool
from labels import points
from tail import Tail

LABELS = [1, 2, 3, 4, 5, 8, 9, 15, 24, 80]


def run(S):
    W = [[int(x) for x in w] for w in points(S, (2, 3, 5))]
    if len(S) < len(W[0]) + 2:
        return None
    q, k, _ = Tail(W).critical()
    return dict(alphabet=list(S), rank=len(W[0]), q=None if q is None else str(q), k=k)


if __name__ == "__main__":
    subsets = [S for n in range(3, len(LABELS) + 1) for S in itertools.combinations(LABELS, n)]
    with Pool(2) as pool:
        out = [o for o in pool.map(run, subsets, chunksize=4) if o]
    count = Counter((o["rank"], o["k"]) for o in out)
    print({f"rank {r}, k = {k}": n for (r, k), n in sorted(count.items())})
    json.dump(out, open("alphabets_mics_i_v003.json", "w"))
