import json, sys, time
from flats import *
k, r = int(sys.argv[1]), int(sys.argv[2])
primes = PRIMES[:k]; L = storm_labels(primes)
t = time.time()
F = flats(L, primes, r)
big = sorted((sorted(L[i] for i in s) for s in F if len(s) >= r + 2), key=lambda s: (len(s), s))
json.dump(big, open(f"flats_r{r}_p{primes[-1]}.json", "w"))
print(primes[-1], r, len(L), len(F), len(big), [len(s) for s in big][-5:], round(time.time() - t), flush=True)
