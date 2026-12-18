#!/usr/bin/env python3
"""Exact checks for the review of Supplement B (marking non-identifiability).

Everything is exact rational or integer arithmetic.  The transcendence statements are NOT checked here: they
rest on the registered theorem AXA-T81 (Ridout) and are only reduced, below, to the stated inequalities.

C1  the squaring history H_k (k=2,3,4) is admissible, step by step, with label-1 preparation
C2  for every subset S of the first J active steps, the marked normalized state at EVERY physical prefix equals
    the k-th power of the selected amplification product (identity x = P A Q^k of T86)
C3  the telescoping identity prod_{i<=J}(1+2^(-2^(i-1))) = 2(1-2^(-2^J)), hence the full product is 2
C4  injectivity: for all subsets of {1..J'} the exact intervals bounding L_S are pairwise disjoint and are
    ordered like the binary order of S (first difference decides)
C5  the inequality (1+u)(1-u^2) > 1 for u = 2^(-2^(j-1)), j = 1..14 (and 1-u-u^2 > 0 for 0 < u <= 1/2)
C6  growth coordinate of the even-index subset: Theta_m = 3*4^m/(4^m-1) exactly (m = 1..40) -> limit 3
C7  gap bound: at every gap of a random infinite-type subset, Theta_m > 2 (exact)
Usage: python3 scripts/review_supplement_b.py [--out PATH]
"""
import argparse
import itertools
import json
import os
import random
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
WS = os.path.dirname(HERE)


def history(k, J):
    """Return list of (label, is_original_active_index or 0) for the squaring schedule with label-1 preparation."""
    steps, state = [], 1
    for j in range(1, J + 1):
        e = 2 ** (j - 1)
        N = 2 ** e
        need = (k - 1) * e
        v = 0
        t = state
        while t % 2 == 0:
            t //= 2
            v += 1
        reps = max(0, -(-(need - v) // k))
        for _ in range(reps):
            steps.append((1, 0))
            state *= 2 ** k
        assert state % N ** (k - 1) == 0
        steps.append((N, j))
        state = state // N ** (k - 1) * (N + 1) ** k
    return steps


def check_c1_c2(out):
    res = {}
    for k in (2, 3, 4):
        J = 6
        steps = history(k, J)
        # C1: admissibility
        x = 1
        states = [1]
        for (N, _) in steps:
            assert x % N ** (k - 1) == 0, "inadmissible step"
            x = x // N ** (k - 1) * (N + 1) ** k
            states.append(x)
        # C2: all subsets of {1..J}
        checked = 0
        for mask in range(2 ** J):
            S = {j for j in range(1, J + 1) if mask >> (j - 1) & 1}
            A, P, Q = 1, Fraction(1), Fraction(1)
            for idx, (N, j) in enumerate(steps):
                r = Fraction((N + 1) ** k, N ** (k - 1))
                if j and j in S:
                    A *= N
                    Q *= Fraction(N + 1, N)
                else:
                    P *= r
                assert states[idx + 1] == P * A * Q ** k
                assert Fraction(states[idx + 1]) / (P * A) == Q ** k
                checked += 1
        res["k=%d" % k] = {"active_steps": J, "history_length": len(steps), "prefix_checks": checked,
                           "final_state_bits": states[-1].bit_length()}
    out["C1_C2"] = res


def check_c3(out):
    ok = []
    for J in range(1, 13):
        prod = Fraction(1)
        for i in range(1, J + 1):
            prod *= 1 + Fraction(1, 2 ** (2 ** (i - 1)))
        assert prod == 2 * (1 - Fraction(1, 2 ** (2 ** J)))
        ok.append(J)
    out["C3_telescoping_J"] = ok


def check_c4(out, J=10):
    u = [None] + [Fraction(1, 2 ** (2 ** (i - 1))) for i in range(1, J + 1)]
    full = Fraction(1)
    for i in range(1, J + 1):
        full *= 1 + u[i]
    tail = 2 / full  # exact value of prod_{i>J}(1+u_i), by C3
    items = []
    for mask in range(2 ** J):
        S = [i for i in range(1, J + 1) if mask >> (J - i) & 1]  # i=1 most significant
        p = Fraction(1)
        for i in S:
            p *= 1 + u[i]
        items.append((mask, p, p * tail))
    items.sort(key=lambda t: t[0])
    bad = 0
    for a, b in zip(items, items[1:]):
        if not (a[2] < b[1]):
            bad += 1
    assert bad == 0
    out["C4_injectivity"] = {"J": J, "subsets": len(items), "adjacent_interval_overlaps": bad,
                             "order": "numeric order equals binary order of the indicator word (index 1 most significant)"}


def check_c5(out):
    for j in range(1, 15):
        u = Fraction(1, 2 ** (2 ** (j - 1)))
        assert (1 + u) * (1 - u * u) > 1
        assert 1 - u - u * u > 0
    out["C5_inequality_j"] = "1..14 exact; analytic: 1-u-u^2>0 for 0<u<=1/2"


def check_c6(out):
    for m in range(1, 41):
        a_next = 2 ** (2 * m + 1)
        s = sum(2 ** (2 * i - 1) for i in range(1, m + 1))
        assert Fraction(a_next, s) == Fraction(3 * 4 ** m, 4 ** m - 1)
    out["C6_even_indices_theta"] = "m=1..40 exact: Theta_m = 3*4^m/(4^m-1) -> 3"


def check_c7(out, trials=300, n=40):
    rnd = random.Random(20261216)
    gaps = 0
    for _ in range(trials):
        S = sorted(i for i in range(1, n + 1) if rnd.random() < 0.5)
        if len(S) < 2:
            continue
        a = [2 ** (i - 1) for i in S]
        s = 0
        for m in range(len(S) - 1):
            s += a[m]
            if S[m + 1] >= S[m] + 2:
                gaps += 1
                assert Fraction(a[m + 1], s) > 2
    out["C7_gap_bound"] = {"random_subsets": trials, "gaps_checked": gaps, "all_theta_above_2": True}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(WS, "stage3", "evidence", "supplement_b_checks.json"))
    a = ap.parse_args()
    out = {"supplement": "B", "arithmetic": "exact (Fraction / int)", "note": "transcendence rests on AXA-T81, not checked here"}
    for f in (check_c1_c2, check_c3, check_c4, check_c5, check_c6, check_c7):
        f(out)
    out["all_pass"] = True
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    with open(a.out, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print(json.dumps(out, indent=1, sort_keys=True))


if __name__ == "__main__":
    main()
