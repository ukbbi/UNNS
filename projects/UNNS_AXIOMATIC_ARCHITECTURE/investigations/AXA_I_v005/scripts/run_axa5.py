"""AXA-I v005 - Axiomatic abstraction, stability and structural decomposition.
    python scripts/run_axa5.py      (about 2 minutes; standard library only)
Every table cited in REGISTER.md is produced here.  Flags: PROVED statements are proved in REGISTER.md;
this script only supplies FINITE_CHECK evidence for them."""
import csv, itertools, json, math, os, random, sys, time
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from axa5_common import *

ROOT = os.path.dirname(HERE)
RES = os.path.join(ROOT, "results")
os.makedirs(RES, exist_ok=True)
S = {"release": "AXA-I v005"}
T0 = time.time()


def write_csv(name, header, rows):
    with open(os.path.join(RES, name), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def test_points():
    """Structured test set for extensional comparison of partial maps."""
    xs = set(range(1, 400))
    for j in range(0, 27):
        for m in (1, 3, 5, 7, 9, 15, 27, 45, 63):
            xs.add(2 ** j * m)
    for j in range(0, 10):
        for m in (1, 2, 4, 8, 16, 5, 25):
            xs.add(3 ** j * m)
    for j in range(0, 8):
        xs.add(5 ** j * 4)
        xs.add(7 ** j * 8)
    return sorted(xs)


XS = test_points()


def same_map(w1, w2, k):
    """Extensional equality on the test set: same domain and same values."""
    for x in XS:
        if run_word(x, w1, k) != run_word(x, w2, k):
            return False
    return True


def domain_is_multiples(w, k):
    D = key(w, k)[0]
    return all((run_word(x, w, k) is not None) == (x % D == 0) for x in XS)


rng = random.Random(20261214)
POOL = (1, 1, 2, 2, 3, 4, 5, 6, 7, 8, 9, 12, 15, 16, 20, 27, 32, 35, 63)

# ================================================================= T36 partial actions
S36 = {}
bad = tot = dom_bad = 0
for k in (2, 3, 4, 5):
    for _ in range(1500):
        w1 = tuple(rng.choice(POOL) for _ in range(rng.randint(0, 4)))
        w2 = tuple(rng.choice(POOL) for _ in range(rng.randint(0, 4)))
        tot += 1
        bad += key(w1 + w2, k) != compose(key(w2, k), key(w1, k))
        if _ < 120:
            dom_bad += not domain_is_multiples(w1 + w2, k)
S36["composition_law"] = {"pairs": tot, "mismatches": bad, "domain_is_multiples_of_D_failures": dom_bad}
rows = []
ok_all = True
for k in range(2, 13):
    u, v = (1, 2), (2, 1)
    ku, kv = key(u, k), key(v, k)
    distinct = ku != kv and not same_map(u, v, k)
    pre = key((1,) + u, k) == key((1,) + v, k) and same_map((1,) + u, (1,) + v, k)
    suf = key(u + (4,), k) == key(v + (4,), k) and same_map(u + (4,), v + (4,), k)
    D_suf = key(u + (4,), k)[0]
    ok_all &= distinct and pre and suf and ku[1] == kv[1] == Fraction(2 * 3 ** k) and ku[0] == 1 and kv[0] == 2 ** (k - 1) and D_suf == 2 ** (2 * k - 3)
    rows.append((k, ku[0], kv[0], str(ku[1]), distinct, pre, suf, D_suf, 2 ** (2 * k - 3)))
write_csv("cancellation_failures.csv", ["k", "D_u (u=(1,2))", "D_v (v=(2,1))", "rho", "F_u != F_v",
                                       "F_u after F_1 = F_v after F_1", "F_4 after F_u = F_4 after F_v",
                                       "D of the common map (suffix)", "2^(2k-3)"], rows)
S36["cancellation_failures_k2_12_all_hold"] = ok_all
S["T36"] = S36

# ================================================================= T37 / T38 equalization
def equalize_witnesses(u, v, k):
    """Prefix label L-1 and suffix label rho*L for words u, v with equal multiplier."""
    (Du, ru), (Dv, rv) = key(u, k), key(v, k)
    assert ru == rv
    L = lcm(Du, Dv)
    if L == 1:
        return None
    pre = L - 1
    suf = ru * L
    assert suf.denominator == 1
    return pre, int(suf), L


def collisions(kdeg, labels, maxlen):
    by = {}
    for L in range(1, maxlen + 1):
        for ms in itertools.combinations_with_replacement(range(1, labels + 1), L):
            v = key(ms, kdeg)[1]
            by.setdefault(v, []).append(ms)
    return [l for l in by.values() if len(l) > 1]


stats = {"pairs": 0, "different_maps": 0, "witness_ok": 0, "witness_fail": 0, "L=1": 0}
examples = []
for k in (2, 3, 4):
    # equal multiplier by permutation, and by content collision
    pairs = []
    for _ in range(1200):
        w = tuple(rng.choice(POOL) for _ in range(rng.randint(2, 5)))
        v = list(w)
        rng.shuffle(v)
        pairs.append((w, tuple(v)))
    coll = collisions(k, 40 if k == 2 else 30, 3)
    for cl in coll:
        for a_, b_ in itertools.combinations(cl, 2):
            pairs.append((a_, b_))
            # also reversed orders
            pairs.append((tuple(reversed(a_)), b_))
    for u, v in pairs:
        stats["pairs"] += 1
        ku, kv = key(u, k), key(v, k)
        if ku[1] != kv[1]:
            continue
        if ku == kv:
            continue
        stats["different_maps"] += 1
        pre, suf, L = equalize_witnesses(u, v, k)
        ok = key((pre,) + u, k) == key((pre,) + v, k) and key(u + (suf,), k) == key(v + (suf,), k)
        if len(examples) < 200 and rng.random() < 0.02:
            ok &= same_map((pre,) + u, (pre,) + v, k) and same_map(u + (suf,), v + (suf,), k)
        if ok:
            stats["witness_ok"] += 1
            if len(examples) < 12 and max(u + v) < 40:
                examples.append((k, str(u), str(v), ku[0], kv[0], pre, suf))
        else:
            stats["witness_fail"] += 1
# unequal multiplier controls: no context equalizes
ctrl = 0
ctrl_bad = 0
labs = (1, 2, 3, 4, 5, 6, 8, 9)
words = [()] + [(a,) for a in labs] + [(a, b) for a in labs for b in labs]
for k in (2, 3):
    base = [(1, 2), (2, 3), (1, 4), (3, 8), (4, 5)]
    for u in base:
        for v in base:
            if key(u, k)[1] == key(v, k)[1]:
                continue
            for H in words:
                ctrl += 1
                ctrl_bad += key(H + u, k) == key(H + v, k) or key(u + H, k) == key(v + H, k)
S["T37_T38"] = {"equal_multiplier_pairs_examined": stats["pairs"], "pairs_with_different_maps": stats["different_maps"],
                "prefix_and_suffix_witnesses_ok": stats["witness_ok"], "witness_failures": stats["witness_fail"],
                "unequal_multiplier_controls": ctrl, "controls_equalized": ctrl_bad}
write_csv("equalization_examples.csv", ["k", "u", "v", "D_u", "D_v", "prefix label L-1", "suffix label rho L"], examples)

# distinctions that must be lost: words, contents, partial maps, multipliers
rows = []
for k in (2, 3):
    for lab, maxlen in ((8, 4), (12, 3)):
        words = [w for L in range(0, maxlen + 1) for w in itertools.product(range(1, lab + 1), repeat=L)]
        contents = {tuple(sorted(w)) for w in words}
        maps = {key(w, k) for w in words}
        mults = {key(w, k)[1] for w in words}
        rows.append((k, lab, maxlen, len(words), len(contents), len(maps), len(mults)))
write_csv("information_loss.csv", ["k", "labels 1..", "max length", "words (routes)", "contents (multisets)",
                                  "partial maps (D, rho)", "multipliers rho"], rows)
S["information_loss"] = [list(map(str, r_)) for r_ in rows]

# exploratory (O25): do equal-multiplier contents share a common D over their orderings?
share = noshare = 0
noshare_ex = []
for k in (2, 3):
    for cl in collisions(k, 40 if k == 2 else 30, 4):
        for a_, b_ in itertools.combinations(cl, 2):
            Da = {key(p, k)[0] for p in set(itertools.permutations(a_))}
            Db = {key(p, k)[0] for p in set(itertools.permutations(b_))}
            if Da & Db:
                share += 1
            else:
                noshare += 1
                if len(noshare_ex) < 6:
                    noshare_ex.append((k, a_, b_))
S["O25_exploratory"] = {"equal_multiplier_content_pairs": share + noshare, "share_a_common_domain_threshold": share,
                        "no_common_threshold_over_orderings": noshare, "examples_without": noshare_ex}

# ================================================================= T30 bounds
rows = []
for l in range(1, 9):
    rows.append((l, bound_A(l), bound_B(l), bound_K(l), bound_K(l) + 1))
write_csv("bounds.csv", ["length", "bound A: l 2^l - 1", "bound B: 2^l - 1 + floor(log2 C_l)", "adopted K_l", "stable from degree"], rows)
S["T30_bounds"] = {str(l): [bound_A(l), bound_B(l), bound_K(l)] for l in range(1, 9)}
# recursions on diverse words
viol = {"A_label": 0, "A_B": 0, "B_label": 0, "kmax_le_K": 0, "A_le_C_stable": 0}
tested = 0
words_t = list(itertools.combinations_with_replacement(range(1, 31), 2)) + \
    [tuple(sorted(w)) for w in (tuple(rng.choice(POOL + (11, 32, 255, 100)) for _ in range(l_)) for l_ in (3, 4, 5) for _ in range(4000))]
words_t += [tuple(sorted(w)) for l_ in (3, 4) for w in stable_words(l_)]
for w in set(words_t):
    l = len(w)
    Q = Q_ratio(w)
    d = Q.denominator
    A = A_content(w)
    tested += 1
    B = 1
    for j in range(1, l + 1):
        m = l - j + 1
        if w[j - 1] > (2 ** m - 1) * d * B:
            viol["A_label"] += 1
        Bn = B * (w[j - 1] + 1)
        if Bn > 2 ** m * d * B * B:
            viol["A_B"] += 1
        B = Bn
    Aj = 1
    for j in range(0, l):
        if w[j] > (2 ** l - 2 ** j) * d * Aj:
            viol["B_label"] += 1
        Aj *= w[j]
    km = kmax(w)
    if km is not None and km > bound_K(l):
        viol["kmax_le_K"] += 1
    if d == 1 and A > C_ell(l):
        viol["A_le_C_stable"] += 1
S["T30_recursions"] = {"words_tested": tested, **viol}
# exact threshold boundary against direct integrality of the multiplier
bnd_bad = bnd_tot = 0
for w in rng.sample(sorted(set(words_t)), 400) + [(3, 11, 32), (1, 4), (3, 8), (8, 27), (1, 1, 1, 16)]:
    km = kmax(w)
    for k in range(2, 14):
        bnd_tot += 1
        exp = True if km is None else k <= km
        bnd_bad += integral_at(w, k) != exp
S["T30_threshold_boundary"] = {"checks": bnd_tot, "mismatches": bnd_bad}

# ================================================================= T31 / T32 stable populations
pop = {}
maxlab = {}
t_ok = True
for l in range(1, 6):
    sw = stable_words(l)
    pop[str(l)] = len(sw)
    maxlab[str(l)] = max(max(w) for w in sw)
    t_ok &= all(Q_ratio(w).denominator == 1 and A_content(w) <= C_ell(l) for w in sw)
S["T31"] = {"stable_words_up_to_permutation": pop, "max_label": maxlab, "all_stable_have_A_le_C_l": t_ok,
            "C_l": {str(l): C_ell(l) for l in range(1, 6)}}
rows = [(l, pop.get(str(l)), maxlab.get(str(l)), C_ell(l)) for l in range(1, 6)]
write_csv("stable_populations.csv", ["length", "stable words (sorted)", "largest label", "C_l (bound on prod N_i)"], rows)
# T32: fragile words of length 2 and 3 have finite thresholds; maximum below the bound
fr2 = max((kmax(w) or 0, w) for w in itertools.combinations_with_replacement(range(1, 501), 2) if kmax(w) is not None)
S["T32_pairs_max_finite_threshold_labels<=500"] = [fr2[0], list(fr2[1])]

# ================================================================= T33 stable triples
fp = []
for a in range(1, 4):
    for b in range(a, 7):
        # proof bounds: a=1 -> b<=4, a=2 -> b<=6, a=3 -> b<=4
        fp.append((a, b))
proof_pairs = [(a, b) for (a, b) in fp if (a == 1 and b <= 4) or (a == 2 and b <= 6) or (a == 3 and b <= 4)]
tri = []
for a, b in proof_pairs:
    P = Fraction((a + 1) * (b + 1), a * b)
    for q in range(math.floor(P) + 1, math.floor(P * Fraction(b + 1, b)) + 1):
        c = P / (q - P)
        if c.denominator == 1 and c >= b:
            tri.append((q, a, b, int(c)))
tri.sort()
write_csv("stable_triples.csv", ["q = prod(1+1/N_i)", "N1", "N2", "N3"], tri)
S["T33"] = {"initial_pairs": len(proof_pairs), "stable_triples": len(tri),
            "equals_recursive_enumeration": sorted(t[1:] for t in tri) == stable_words(3),
            "list": tri}
brute = [(a, b, c) for a in range(1, 400) for b in range(a, 400) for c in (range(b, 400) if a <= 3 else []) if
         ((a + 1) * (b + 1) * (c + 1)) % (a * b * c) == 0]
S["T33"]["brute_force_labels<400_agrees"] = sorted(brute) == sorted(t[1:] for t in tri)

# ================================================================= T34 decomposition
rows = []
cnt = {}
for k in range(2, 13):
    n = 0
    for t in stable_words(3):
        subs = [s for L in (1, 2) for s in itertools.combinations(range(3), L) if integral_at(tuple(t[i] for i in s), k)]
        if not subs:
            n += 1
    cnt[k] = n
detail = []
for t in stable_words(3):
    for L in (1, 2):
        for s in itertools.combinations(range(3), L):
            sub = tuple(t[i] for i in s)
            km = kmax(sub)
            detail.append((str(t), str(sub), "inf" if km is None else km))
write_csv("triple_subwords.csv", ["stable triple", "proper subword", "largest degree with integral multiplier"], detail)
S["T34"] = {"indecomposable_stable_triples_by_k": {str(k): v for k, v in cnt.items()},
            "integral_subwords_finite_threshold": sorted({(d[0], d[1], d[2]) for d in detail if d[2] != "inf"})}

# ================================================================= T35 lower bounds
lb = []
ok = True
for l in range(1, 13):
    w = (1,) * (l - 1) + (2 ** l,)
    km = kmax(w)
    ok &= km == l and A_content(w) == 2 ** l and Q_ratio(w) == Fraction(2 ** l + 1, 2)
    lb.append((l, km))
S["T35"] = {"witness_thresholds_l=1..12": lb, "all_equal_l": ok,
            "(3,11,32)": {"A": A_content((3, 11, 32)), "Q": str(Q_ratio((3, 11, 32))), "kmax": kmax((3, 11, 32)),
                          "integral_k5": integral_at((3, 11, 32), 5), "integral_k6": integral_at((3, 11, 32), 6)}}
# finite search for the largest finite threshold among triples (labels <= 400): evidence only
best, hits = 0, []
for a in range(1, 401):
    for b in range(a, 401):
        n1 = (a + 1) * (b + 1)
        d1 = a * b
        g = math.gcd(n1, d1)
        n1 //= g
        d1 //= g
        for c in range(b, 401):
            n = n1 * (c + 1)
            d = d1 * c
            g = math.gcd(n, d)
            dd = d // g
            if dd == 1:
                continue
            A = a * b * c
            k = 0
            while A % dd == 0:
                A //= dd
                k += 1
            if k >= 5:
                hits.append((k, a, b, c))
            best = max(best, k)
S["T35_triple_search_labels<=400"] = {"max_finite_threshold": best, "words_with_threshold>=5": sorted(hits)}

S["seconds_total"] = round(time.time() - T0)
json.dump(S, open(os.path.join(RES, "summary.json"), "w"), indent=1, default=str)
print(json.dumps(S, indent=1, default=str)[:6000])
