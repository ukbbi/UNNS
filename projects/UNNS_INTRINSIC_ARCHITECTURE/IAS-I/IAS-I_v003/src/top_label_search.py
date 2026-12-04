"""Finite search for a coincidence involving the largest label (statement C_k, k >= 3).

Usage: python top_label_search.py K LIMIT
Searches all x <= LIMIT whose largest label T has a divisor 1 < N < T.
"""
import sys
import time
from math import gcd

from core import divisors_of, factor, labels, step


def iroot(n, m):
    r = int(round(n ** (1.0 / m)))
    for c in (r - 2, r - 1, r, r + 1, r + 2):
        if c > 0 and c ** m == n:
            return c
    return None


def search(k, limit):
    states = triples = 0
    found = []
    top_label = 2
    while top_label ** (k - 1) <= limit:
        if len(divisors_of(factor(top_label))) > 2:
            for h in range(1, limit // top_label ** (k - 1) + 1):
                x = h * top_label ** (k - 1)
                ls = labels(x, k)
                if ls[-1] != top_label:
                    continue
                states += 1
                top = step(x, top_label, k)
                bs = labels(top, k)
                for N in ls[1:-1]:
                    y = step(x, N, k)
                    for b in bs:
                        num = (top_label + 1) ** k * (b + 1) ** k * N ** (k - 1)
                        den = top_label ** (k - 1) * b ** (k - 1) * (N + 1) ** k
                        g = gcd(num, den)
                        num, den = num // g, den // g
                        triples += 1
                        d = iroot(den, k - 1)      # r_d is the reduced fraction (d+1)^k / d^(k-1)
                        if d and (d + 1) ** k == num and y % d ** (k - 1) == 0:
                            found.append((x, N, b, d))
        top_label += 1
    return states, triples, found


if __name__ == "__main__":
    k, limit = int(sys.argv[1]), int(sys.argv[2])
    start = time.time()
    states, triples, found = search(k, limit)
    print(f"k={k} x<={limit}: states={states} triples={triples} found={len(found)} {found[:5]} "
          f"({time.time() - start:.0f} s)")
