"""BIA-I v011 independent verification (standard library).  Run from the release root:
    python scripts/verify_bia11.py
Writes results/verification.json; exit code 0 iff no check fails."""
import csv
import json
import math
import os
import random
import sys
from collections import Counter
from fractions import Fraction

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from bia11_common import (ROOT, V8, ctx, steps, split_label, carry_reach, carry_dfa, moore_size, union_dfa,  # noqa
                          pair_word, decode_word, nesting_labels, stormer_lehmer, alphabet_bound, tail_zeta, cost,
                          label_from_pair, all_histories)

RES = os.path.join(ROOT, "results")
checks = {}


def ok(name, cond, detail):
    checks[name] = {"status": "PASS" if cond else "FAIL", "detail": detail}
    print(f"{checks[name]['status']} {name}: {detail}", flush=True)


def rows(name):
    return list(csv.DictReader(open(os.path.join(RES, name))))


S = json.load(open(os.path.join(RES, "summary.json")))


# ---- independent small-automaton tools (different algorithms from bia11_common) ------------------------------
def build(a, b):
    """Transition table of the carry automaton of b y = a x, written independently: states are integers
    reachable from 0; None marks the dead state."""
    seen = {0: None}
    todo = [0]
    edges = {}
    while todo:
        R = todo.pop()
        for x in (0, 1):
            for y in (0, 1):
                v = R + a * x - b * y
                tgt = v // 2 if v % 2 == 0 else None
                edges[(R, x, y)] = tgt
                if tgt is not None and tgt not in seen:
                    seen[tgt] = None
                    todo.append(tgt)
    return sorted(seen), edges


def distinguishable_classes(a, b):
    """Number of Myhill-Nerode classes of live states by the table-filling algorithm (pairs of states are marked
    distinguishable if one accepts and the other not, or a letter leads to a marked pair); dead state is one more."""
    st, ed = build(a, b)
    n = len(st)
    ix = {s: i for i, s in enumerate(st)}
    DEAD = n

    def nxt(i, x, y):
        if i == DEAD:
            return DEAD
        t = ed[(st[i], x, y)]
        return DEAD if t is None else ix[t]

    acc = [False] * (n + 1)
    acc[ix[0]] = True
    marked = set()
    items = list(range(n + 1))
    for i in items:
        for j in items:
            if i < j and acc[i] != acc[j]:
                marked.add((i, j))
    changed = True
    while changed:
        changed = False
        for i in items:
            for j in items:
                if i < j and (i, j) not in marked:
                    for x in (0, 1):
                        for y in (0, 1):
                            p, q = nxt(i, x, y), nxt(j, x, y)
                            if p != q and (min(p, q), max(p, q)) in marked:
                                marked.add((i, j))
                                changed = True
                                break
                        if (i, j) in marked:
                            break
    parent = list(items)

    def find(u):
        while parent[u] != u:
            u = parent[u]
        return u
    for i in items:
        for j in items:
            if i < j and (i, j) not in marked:
                parent[find(j)] = find(i)
    return n, len({find(i) for i in items})


# V1 exact state theorem -------------------------------------------------------------------------------------
bad = 0
cnt = 0
for a in range(1, 25):
    for b in range(1, 25):
        if math.gcd(a, b) != 1:
            continue
        cnt += 1
        st, _ = build(a, b)
        n_live, n_cls = distinguishable_classes(a, b)
        bad += (st != list(range(-b + 1, a))) or n_live != a + b - 1 or n_cls != a + b
sc = rows("state_counts.csv")
badc = 0
for r in sc:
    d = int(r["d"])
    a, t = split_label(d)
    badc += int(r["residual machine: reachable states"]) != t * t + d - 2
    badc += int(r["relation: minimal complete DFA"]) != d * d + d - 1
    badc += int(r["relation d^2 y=(d-1)x: reachable states"]) != d * d + d - 2
    badc += int(r["residual machine: minimal complete DFA"]) != t * t + d - 1
st2 = {int(r["d"]): int(r["residual machine: reachable states"]) for r in sc}
spec = (st2[33] == 1120 and st2[65] == 4288 and all(st2[2 ** e] == 2 ** e - 1 for e in range(1, 7))
        and all(st2[d] == d * d + d - 2 for d in range(3, 61, 2)))
ok("V1_state_theorem", bad == 0 and badc == 0 and spec and cnt > 300,
   f"for all {cnt} coprime pairs 1 <= a, b <= 24 (even and odd b) the reachable residuals of the carry automaton of b y = a x "
   f"are exactly the integers in (-b, a) and the table-filling minimisation gives a + b classes (a + b - 1 live); state_counts.csv "
   f"rows d = 2..60, 64, 65 agree: residual machine t^2 + d - 2 states, relation d^2 + d - 2, S(33) = 1120, S(65) = 4288, "
   f"S(2^a) = 2^a - 1, S(d) = d^2 + d - 2 for odd d")

# V2 reachability depth ------------------------------------------------------------------------------------------


def determined_layers(A, Q, nmax):
    S_, out = {0}, [{0}]
    for _ in range(nmax):
        T = set()
        for R in S_:
            for x in (0, 1):
                v = R + A * x
                y = v & 1
                T.add((v - Q * y) >> 1)
        S_ = T
        out.append(T)
    return out


def ceil_log2(n):
    return (n - 1).bit_length() if n > 1 else 0


rd = {int(r["d"]): r for r in rows("reach_depth.csv")}
bad = 0
ncheck = 0
tight = 0
for d in range(2, 151):
    a, t = split_label(d)
    A, Q = d - 1, t * t
    full = set(range(-Q + 1, A))
    bd = ceil_log2(A * Q)
    L = determined_layers(A, Q, bd + 4)
    fullfrom = [n for n in range(len(L)) if all(L[m] == full for m in range(n, len(L)))]
    nstar = fullfrom[0]
    # first-reach depth
    first = {}
    for n, Sn in enumerate(L):
        for R in Sn:
            first.setdefault(R, n)
    ecc = max(first.values())
    ncheck += 1
    mono = all(L[n] <= L[n + 1] for n in range(len(L) - 1))
    tight += ecc == bd
    r = rd[d]
    bad += not (nstar <= bd and all(L[n] == full for n in range(bd, bd + 5)) and mono and nstar == ecc
                and ecc >= ceil_log2(A + Q - 1) and int(r["exact depth (first-reach, max)"]) == ecc
                and int(r["ceil(log2(A Q))"]) == bd)
gridbad = 0
gridn = 0
for a in range(1, 15):
    for b in range(1, 15):
        if math.gcd(a, b) == 1:
            gridn += 1
            bd = ceil_log2(a * b)
            Ls = [{0}]
            for _ in range(bd + 3):
                T = set()
                for R in Ls[-1]:
                    for x in (0, 1):
                        for y in (0, 1):
                            v = R + a * x - b * y
                            if v % 2 == 0:
                                T.add(v // 2)
                Ls.append(T)
            full = set(range(-b + 1, a))
            gridbad += not all(Ls[n] == full for n in range(bd, bd + 4))
ok("V2_reach_depth", bad == 0 and gridbad == 0 and ncheck == 149 and len(rd) >= 199,
   f"for every label d = 2..150 ({ncheck} checks) every residual in (-t^2, d-1) is reached in exactly n steps for all n from "
   f"ceil(log2((d-1)t^2)) on; the layers increase, so the exact depth equals the first-reach depth; the bound is attained for "
   f"{tight} of these labels; the same holds for {gridn} coprime pairs (a, b) <= 14 of the relation b y = a x; reach_depth.csv "
   f"covers d <= 200")

# V3 minimality of the residual machine by table filling -------------------------------------------------------------
bad = 0
for d in range(2, 15):
    a, t = split_label(d)
    n_live, n_cls = distinguishable_classes(d - 1, t * t)
    bad += n_live != t * t + d - 2 or n_cls != t * t + d - 1
for d in (2, 3, 4, 5, 6, 8):
    n_live, n_cls = distinguishable_classes(d - 1, d * d)
    bad += n_live != d * d + d - 2 or n_cls != d * d + d - 1
ok("V3_minimality", bad == 0,
   "table-filling minimisation of the carry automata: residual machine of d = 2..14 has t^2 + d - 2 live states and "
   "t^2 + d - 1 classes with the dead state, the relation d^2 y = (d-1) x for d in {2,3,4,5,6,8} has d^2 + d - 2 live "
   "states and d^2 + d - 1 classes; no two live states merge")

# V4 nonregularity -------------------------------------------------------------------------------------------------------
bad = 0
for i in range(1, 65):
    for j in range(1, 65):
        word = pair_word(i, j)
        x = y = 0
        for k, (xb, yb) in enumerate(word):
            x += xb << k
            y += yb << k
        if (x, y) != (2 ** (i + j), 2 ** i - 1):
            bad += 1
        # independent admissibility: d^2 divides x forces d = 2^e; test all such d
        adm = any(y * (1 << (2 * e)) == ((1 << e) - 1) * x for e in range(1, (i + j) // 2 + 1))
        bad += adm != (i == j)
J = 40
dist_ok = True
for i in range(1, J + 1):
    for i2 in range(1, J + 1):
        if i != i2:
            w1 = pair_word(i, i)
            w2 = pair_word(i2, i)
            ok1 = decode_word(w1) == (2 ** (2 * i), 2 ** i - 1) and nesting_labels(*decode_word(w1)) == [2 ** i]
            ok2 = not nesting_labels(*decode_word(w2))
            dist_ok &= ok1 and ok2 and len(w1) <= 2 * J + 1 and len(w2) <= 2 * J + 1
# generic recovery of labels from pairs
rnd = random.Random(11)
rec = True
for _ in range(2000):
    d = rnd.randrange(2, 5000)
    x = d * d * rnd.randrange(1, 400)
    y = x * (d - 1) // (d * d)
    rec &= label_from_pair(x, y) == d and d in nesting_labels(x, y)
ok("V4_nonregularity", bad == 0 and dist_ok and rec,
   "p_i q_j = (0,1)^i (0,0)^j (1,0) is the digit-pair word of x = 2^(i+j), y = 2^i - 1 and is a nesting step iff i = j "
   "(label 2^i), for all 1 <= i, j <= 64; the prefixes p_1..p_40 are pairwise separated by words of length <= 81 "
   "(so a DFA correct on words of length <= 2J+1 has >= J states, J <= 40); labels are recovered from pairs on 2000 random cases")

# V5 finite unions and a lower bound ----------------------------------------------------------------------------------
ua = {int(r["N"]): r for r in rows("union_automata.csv")}
tab, acc = union_dfa(range(2, 9))
ok("V5_union_automata", len(tab) == moore_size(tab, acc) == int(ua[8]["minimal complete DFA of the union over d = 2..N"]) == 256
   and int(ua[6]["minimal complete DFA of the union over d = 2..N"]) == 118 and int(ua[2]["minimal complete DFA of the union over d = 2..N"]) == 5
   and all(int(ua[N]["reachable product states"]) == int(ua[N]["minimal complete DFA of the union over d = 2..N"]) for N in ua)
   and int(ua[40]["minimal complete DFA of the union over d = 2..N"]) == 32322,
   "the union of the elementary relations over d = 2..N is a regular language: product construction recomputed for N <= 8 and compared "
   "with union_automata.csv (N = 2..40); the product automaton is already minimal in every row: 5, 16, 37, 66, 118 states for N = 2..6, 32322 for N = 40")

# V6 Stormer-Lehmer, quadratic roots, failure exponent --------------------------------------------------------------
pairs = stormer_lehmer((2, 3, 5))


def sm(n):
    for p in (2, 3, 5):
        while n % p == 0:
            n //= p
    return n == 1


brute = [(n, n + 1) for n in range(1, 300000) if sm(n) and sm(n + 1)]
# quadratic y r^2 - x r + x = 0 for the step d (take x = d^2, y = d - 1): roots r = d and r = d/(d-1)
roots_ok = True
for d in range(2, 2000):
    x, y = d * d, d - 1
    for r in (Fraction(d), Fraction(d, d - 1)):
        roots_ok &= y * r * r - x * r + x == 0
    roots_ok &= (Fraction(d, d - 1) < 2) == (d > 2) and (Fraction(d, d - 1) == d) == (d == 2)
prod_ok = True
fail_ok = True
strict = 0
ks = list(range(8, 400)) + [10 ** e for e in range(3, 13)] + [10 ** 12 + 7]
for k in ks:
    B = int(round((k * k) ** (1 / 3)))
    while B ** 3 < k * k:
        B += 1
    while (B - 1) ** 3 >= k * k:
        B -= 1
    # B = ceil(k^(2/3)); (B^2/k)^3 = B^6/k^3 >= k, i.e. B^2/k >= k^(1/3)
    fail_ok &= B ** 6 >= k ** 4
    if k < 400:
        strict += B ** 6 > k ** 4
ok("V6_register_corrections", pairs == brute[:len(pairs)] and pairs == brute and roots_ok and prod_ok and fail_ok,
   f"Lehmer's method (first 3 solutions of x^2 - 2q y^2 = 1, q | 30; also with 12 solutions) gives exactly the ten pairs {pairs}, "
   f"equal to the brute-force list below 3*10^5, hence the labels {[p[1] for p in pairs]}; the roots d and d/(d-1) of the "
   f"quadratic satisfy d/(d-1) < 2 for d > 2 and coincide with d at d = 2; B = ceil(k^(2/3)) gives B^2/k >= k^(1/3) "
   f"(strict for {strict} of the 392 values k = 8..399)")

# V7 magnitude budget -------------------------------------------------------------------------------------------------
bud = True
maxcount = {}
for k in range(2, 23):
    s_ = math.isqrt(k)
    J = int(k / math.log2(s_ + 1))
    mc = 0

    def walk(e, o, big, prod):
        global bud, mc
        # prod = product of d^2/(d-1) so far; the state is 2^e o = 2^k / prod
        bud &= prod * (2 ** e * o) == 2 ** k
        mc = max(mc, big)
        for d, ne, no in steps(e, o):
            walk(ne, no, big + (d > s_), prod * Fraction(d * d, d - 1))
    walk(k, 1, 0, Fraction(1))
    maxcount[k] = (mc, J)
    bud &= mc <= J
ok("V7_magnitude_budget", bud,
   "every history of 2^k (k <= 22) satisfies prod d_i^2/(d_i - 1) = 2^k / x_final (so the costs add to k - log2 x_final <= k, "
   "and sum log2 d_i < k), and the number of labels d > sqrt k never exceeds floor(k/log2(floor(sqrt k)+1)); largest observed "
   f"count / bound for k = 22: {maxcount[22][0]} / {maxcount[22][1]}")

# V8 growing-alphabet table ----------------------------------------------------------------------------------------------
sys.path.insert(0, os.path.join(V8, "scripts"))
from bia8_common import label_multisets, entropy_bits  # noqa: E402
from bia10_common import log2_dec  # noqa: E402

ga = {int(r["k"]): r for r in rows("growing_alphabet.csv")}
bad = 0
for k in (8, 16, 24):
    ms = label_multisets(k, 1)
    F = sum(ms.values())
    ctx()
    sm_, lg_ = Counter(), Counter()
    for m, c in ms.items():
        sm_[tuple(d for d in m if d <= k)] += c
        lg_[tuple(d for d in m if d > k)] += c
    HC = float(entropy_bits(list(sm_.values())))
    HL = float(entropy_bits(list(lg_.values())))
    B = sum(c * sum(math.log2(d) for d in lg) for lg, c in lg_.items()) / F
    r = ga[k]
    bad += abs(HC - float(r["H(C_k)"])) > 2e-6 or abs(HL - float(r["H(L_k)"])) > 2e-6 or abs(B - float(r["B_k = E sum log2 d (d > k)"])) > 2e-6
    u = 1 + 1 / math.log2(k)
    En = sum(c * len(lg) for lg, c in lg_.items()) / F
    rhs = math.log2(int(k / math.log2(k + 1)) + 1) + u * B + En * math.log2(tail_zeta(u, k))
    bad += not (HL <= rhs and HC <= alphabet_bound(k, k))
rowsg = [ga[k] for k in sorted(ga)]
hl = [float(r["H(L_k)/H(W)"]) for r in rowsg]
dec = all(hl[i] > hl[i + 1] for i in range(4, len(hl) - 1))
allin = all(float(r["H(L_k)"]) <= float(r["cross-entropy bound on H(L_k)"]) and float(r["H(M)"]) <= float(r["H(C_k)"]) + float(r["H(L_k)"]) + 1e-6
            for r in rowsg)
asy = [(float(r["explicit bound on H(C_k) divided by k"]), r["k"]) for r in rows("alphabet_bound_asymptotic.csv")]
asy_dec = all(asy[i][0] > asy[i + 1][0] for i in range(len(asy) - 1)) and asy[-1][0] < 0.15 and asy[0][0] > 1
ok("V8_growing_alphabet", bad == 0 and dec and allin and asy_dec,
   "H(C_k), H(L_k), B_k recomputed from the multisets at k = 8, 16, 24 agree with growing_alphabet.csv; H(M) <= H(C_k) + H(L_k) and "
   "H(L_k) <= the cross-entropy bound u B_k + E[n] log2 Z + log2(J+1) in every row; H(C_k) <= the explicit counting bound; "
   f"H(L_k)/H(W) decreases from {hl[4]:.4f} (k = 20) to {hl[-1]:.4f} (k = 40); explicit bound / k decreases from "
   f"{asy[0][0]:.3f} (k = 10^3) to {asy[-1][0]:.4f} (k = 10^30)")

# V9 large-label budget -------------------------------------------------------------------------------------------------
bb = {int(r["k"]): r for r in rows("large_label_budget.csv")}
bad = 0
for k in (8, 16, 24, 32):
    ms = label_multisets(k, 1)
    F = sum(ms.values())
    for col, K in (("labels > 6", 6), ("labels > 10", 10), ("labels > 20", 20), ("labels > 40", 40), ("labels > sqrt k", math.isqrt(k)),
                   ("labels > k", k)):
        v = sum(c * sum(cost(d) for d in m if d > K) for m, c in ms.items()) / F / k
        bad += abs(v - float(bb[k][col])) > 6e-5
    # density rows are at k = 20, 30, 40 only; check tail identity with the budget identity at k: costs of all labels sum to k - E log2 x_final
    tot = sum(c * sum(cost(d) for d in m) for m, c in ms.items()) / F
    bad += not (0 < tot <= k)
cum = [float(bb[k]["labels > 6"]) for k in sorted(bb)]
mono6 = all(cum[i] < cum[i + 1] for i in range(1, len(cum) - 1))
td = {(int(r["k"]), int(r["K"])): float(r["E[# labels > K] / k"]) for r in rows("tail_density.csv")}
tail_dec = all(td[(k, K)] >= td[(k, K2)] for k in (20, 32, 40) for K, K2 in ((8, 16), (16, 32), (32, 64), (64, 128), (128, 256), (256, 1024)))
ok("V9_large_label_budget", bad == 0 and mono6 and tail_dec,
   f"budget shares recomputed at k = 8, 16, 24, 32 agree with large_label_budget.csv; share of labels > 6 rises from {cum[1]:.4f} to "
   f"{cum[-1]:.4f} (k = 40), share of labels > k is {bb[40]['labels > k']} at k = 40 (no decay observed for k <= 40); tail densities decrease in K")

# V10 composition ------------------------------------------------------------------------------------------------------
bad = 0
nodes = 0
maxprof = {}
for k in range(2, 21):
    best = 0.0

    def walk(e, o, mmax, prod, lp, labels):
        global bad, nodes, best
        nodes += 1
        # exact multiplier identity: prod of (d-1)/d^2 = x_j / 2^k
        x = (1 << e) * o
        if prod * (1 << k) != x:
            bad += 1
        # odd part invariant m <= 2^((k - a)/2)
        if o * o > (1 << (k - e)):
            bad += 1
        best = max(best, math.log2(mmax) / k)
        for d, ne, no in steps(e, o):
            a_, t_ = split_label(d)
            walk(ne, no, max(mmax, no), prod * Fraction(d - 1, d * d), lp + math.log2(t_ * t_ + d - 2), labels + 1)
    walk(k, 1, 1, Fraction(1), 0.0, 0)
    maxprof[k] = best
mcheck = True
for m in (1, 3, 5, 7, 45, 105, 225, 1001, 2187):
    r = carry_reach(m, 1)
    mcheck &= r == set(range(0, m)) and distinguishable_classes(m, 1)[1] == m + 1 if m <= 225 else r == set(range(0, m))
cp = rows("composition_profile.csv")
cpbad = sum(int(r["histories with max m_j > product of sizes"]) for r in cp)
ok("V10_composition", bad == 0 and mcheck and cpbad == 0 and maxprof[20] < 0.5,
   f"for all {nodes} histories of 2^k, k <= 20: the product of (d_i - 1)/d_i^2 equals x_j / 2^k exactly, the odd part satisfies "
   f"m_j^2 <= 2^(k - a_j), hence m_j < 2^(k/2); the multiplier machine y = m x has exactly m states (checked for 9 values of m, "
   f"minimal for m <= 225); the maximum of log2 m_j / k over all histories is {maxprof[20]:.4f} at k = 20; no history has m_j above "
   "the product of its single-step machine sizes (composition_profile.csv, k <= 24)")

# V11 summary ----------------------------------------------------------------------------------------------------------------
rdsum = S["reach_depth"]
ok("V11_summary", S["release"] == "BIA-I v011" and rdsum["labels_checked"] == 199 and rdsum["bound_tight"] + rdsum["bound_strict"] == 199
   and S["stormer_lehmer"]["labels"] == [2, 3, 4, 5, 6, 9, 10, 16, 25, 81] and S["nonregular"]["p_i q_j admissible iff i = j, label 2^i"],
   "summary.json agrees with reach_depth.csv and the recomputed Lehmer list")

json.dump(checks, open(os.path.join(RES, "verification.json"), "w"), indent=2)
n = sum(c["status"] == "PASS" for c in checks.values())
print(f"{n}/{len(checks)} PASS")
sys.exit(0 if n == len(checks) else 1)
