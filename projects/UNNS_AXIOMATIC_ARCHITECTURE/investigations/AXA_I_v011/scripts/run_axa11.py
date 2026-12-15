"""AXA-I v011 generator. python scripts/run_axa11.py   (standard library only, well under a minute)"""
import csv, itertools, json, math, os, random, sys, time
from fractions import Fraction as F
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from axa11_common import *

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, "results")
os.makedirs(RES, exist_ok=True)
random.seed(11)
t0 = time.time()
S = {"release": "AXA_I_v011", "seed": 11}


def wcsv(name, header, rows):
    with open(os.path.join(RES, name), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        w.writerows(rows)


# ===== T77 Liouville dyadic schedule =====
exps = liouville_exps(9)           # a_m exponents, N_m = 2^a_m
s_list, acc = [], 0
for a in exps:
    acc += a
    s_list.append(acc)
fact_ok = all(s_list[m - 1] * 24 == math.factorial(m + 3) for m in range(1, 10))
rows, ok_chain = [], True
for m in range(1, 9):
    am1 = exps[m]                  # exponent of N_{m+1}
    sm = s_list[m - 1]
    rec = am1 == (m + 3) * sm
    strictly = exps[m] > exps[m - 1]
    # exact structure of Q_m = B_m/A_m with A_m = 2^s_m, B_m odd: reduced denominator = A_m
    ok_chain &= rec and strictly and (3 * sm > 2.6)   # A_m^3 > 6 so 6 N_{m+1}^{-1} < A_m^{-m}
    rows.append([m, exps[m - 1], sm, am1, round(am1 / sm, 6)])
wcsv("t77_liouville_schedule.csv", ["m", "a_m", "s_m", "a_{m+1}", "a_{m+1}/s_m"], rows)
S["T77_schedule"] = {"labels_exponents_first7": exps[:7], "first_labels": ["2", "2^4", "2^25", "2^180", "2^1470"],
                     "s_m_equals_(m+3)!/24_m<=9": fact_ok, "chain_ok_m<=8": ok_chain}
# value of L to 60 digits and approximation exponents
Bm, Am = 1, 1
Q = []
for m in range(1, 7):
    N = 1 << exps[m - 1]
    Bm *= N + 1
    Am *= N
    Q.append((Bm, Am))
assert math.gcd(Q[3][0], Q[3][1]) == 1 and all(math.gcd(b, a) == 1 for b, a in Q)
L = F(Q[5][0], Q[5][1])
S["T77_L_digits"] = str(int(L * 10 ** 60)).rjust(61, "0")
expo = []
for m in range(1, 6):
    d = F(Q[m][0], Q[m][1]) - F(Q[m - 1][0], Q[m - 1][1])          # Q_{m+1}-Q_m  <= L-Q_m
    expo.append(round((d.denominator.bit_length() - d.numerator.bit_length()) / (Q[m - 1][1].bit_length() - 1), 3))
S["T77_approx_exponent_proxy_m1_5"] = expo

# realized admissible histories (k=2..5) and exact normalization/class checks
rows, hist_ok = [], True
for k, mmax in [(2, 7), (3, 7), (4, 6), (5, 6)]:
    H = build_history(k, exps[:mmax])
    for m in range(1, mmax + 1):
        x, s = H[m - 1]["x"], H[m - 1]["s"]
        A = 1 << s_list[m - 1]
        B = 1
        for j in range(m):
            B *= (1 << exps[j]) + 1
        lhs_num = x
        den = (1 << (k * s)) * A
        norm_ok = (x * A ** (k - 1)) == (1 << (k * s)) * B ** k       # x_m / (2^{ks} A_m) = (B/A)^k
        # class in G_k: v_2(x) = ks-(k-1)s_m, odd part = B^k
        odd = x >> v2(x)
        class_ok = (v2(x) % k == s_list[m - 1] % k) and odd == B ** k
        hist_ok &= norm_ok and class_ok
        rows.append([k, m, s, v2(x) % k, s_list[m - 1] % k, int(norm_ok), int(class_ok)])
wcsv("t77_history_realization.csv", ["k", "m", "padding_steps_s_m", "v2(x_m) mod k", "s_m mod k", "normalization_exact", "class_ok"], rows)
S["T77_history_realization_ok"] = hist_ok
# T80: class of x_m is (s_m mod k) e_2; eventually 0
ev = {}
for k in range(2, 61):
    mm = None
    for m in range(1, 80):
        if (math.factorial(m + 3) // 24) % k == 0:      # s_{m+1} = (m+4) s_m, so zero persists
            mm = m
            break
    ev[k] = mm
S["T80_class_eventually_zero_from_m"] = ev
S["T80_all_k_le_60_eventually_zero"] = all(v is not None for v in ev.values()) and all(ev[k] <= max(k - 3, 5) for k in ev)

# T80b: indistinguishability. squaring schedule (rational limit 2) versus a Liouville-type schedule (transcendental limit)
# with the same residues s_m mod k
rows, ind_ok = [], True
for k in range(2, 9):
    sq = [1 << j for j in range(7)]
    ssq = [sum(sq[:m]) for m in range(1, 8)]
    b, sb = [1], [1]
    for m in range(1, 7):
        target = ssq[m] % k                          # residue wanted for s_{m+1}
        a = (m + 3) * sb[-1] + k
        while (sb[-1] + a) % k != target:
            a += 1
        b.append(a)
        sb.append(sb[-1] + a)
    same = all(ssq[m] % k == sb[m] % k for m in range(7))
    big = all(b[m + 1] >= (m + 3) * sb[m] for m in range(6)) and all(b[j + 1] > b[j] for j in range(6))
    ind_ok &= same and big
    if k in (2, 3):
        Hs, Hb = build_history(k, sq[:6]), build_history(k, b[:6])
        for m in range(6):
            cs = v2(Hs[m]["x"]) % k
            cb = v2(Hb[m]["x"]) % k
            odd_s, odd_b = Hs[m]["x"] >> v2(Hs[m]["x"]), Hb[m]["x"] >> v2(Hb[m]["x"])
            same_cls = cs == cb and iroot(odd_s, k) ** k == odd_s and iroot(odd_b, k) ** k == odd_b
            ind_ok &= same_cls
            rows.append([k, m + 1, cs, cb, round(b[m] / (sb[m - 1] if m else 1), 2)])
wcsv("t80_indistinguishable.csv", ["k", "m", "class_squaring_schedule", "class_liouville_type_schedule", "a_m / s_{m-1}"], rows)
S["T80_indistinguishable_k2_8_ok"] = ind_ok

# ===== T78 greedy expansions and exact schedules =====
consts = {"pi": pi_frac(), "e": e_frac(), "sqrt2": sqrt_frac(2), "7/3": F(7, 3), "10": F(10)}
rows, greedy_ok = [], True
gsum = {}
for nm, x in consts.items():
    a, r = greedy_dyadic(x, 140)
    inc = all(a[j + 1] > a[j] for j in range(len(a) - 1) if a[j] >= 2)
    lead1 = sum(1 for t in a if t == 1)
    resid_ok = (r - 1) < F(1, 1 << a[-1])
    greedy_ok &= inc and resid_ok
    gsum[nm] = {"terms": len(a), "ones": lead1, "first12": a[:12], "last": a[-1], "strict_increase_after_first_ge2": inc, "residual_lt_2^-a_last": resid_ok}
    for j, aj in enumerate(a[:30], 1):
        rows.append([nm, j, aj])
wcsv("t78_greedy_expansions.csv", ["x", "j", "a_j"], rows)
S["T78_greedy"] = gsum
S["T78_greedy_ok"] = greedy_ok
# realized history for pi, e, 10 (k=2,3), first 25 terms
real_ok = True
for nm in ["pi", "e", "10"]:
    a, _ = greedy_dyadic(consts[nm], 25)
    for k in (2, 3):
        H = build_history(k, a)
        for m in range(1, len(a) + 1):
            x, s = H[m - 1]["x"], H[m - 1]["s"]
            A = 1
            Qm = F(1)
            for j in range(m):
                A *= 1 << a[j]
                Qm *= 1 + F(1, 1 << a[j])
            real_ok &= F(x, (1 << (k * s)) * A) == Qm ** k
        real_ok &= abs(Qm - consts[nm]) < consts[nm] * F(1, 1 << a[-1])
S["T78_realized_histories_ok"] = real_ok
# squaring recurrence: N_1 = 2, N_{j+1} = N_j^2 : Q_m = 2 (1 - 2^{-2^m})
sq_ok = True
Qm = F(1)
for m in range(1, 11):
    Qm *= 1 + F(1, 1 << (1 << (m - 1)))
    sq_ok &= Qm == 2 * (1 - F(1, 1 << (1 << m)))
# A_j recurrence: N_1=2, N_{j+1} = A_j : Q_m = 3 (1 - 2^{-2^{m-1}})
aj_ok = True
Aprod, Qm, N = 1, F(1), 2
for m in range(1, 9):
    Aprod *= N
    Qm *= 1 + F(1, N)
    aj_ok &= Qm == 3 * (1 - F(1, 1 << (1 << (m - 1))))
    N = Aprod
# general N_{j+1}=N_j^2 from N: product -> N/(N-1)
gen_ok = True
for N0 in (2, 3, 5, 7):
    Qm, N = F(1), N0
    for m in range(1, 9):
        Qm *= 1 + F(1, N)
        N = N * N
    gen_ok &= Qm == F(N0, N0 - 1) * (1 - F(1, N0 ** (1 << 8)))     # exact: (1 - x^(2^m))/(1-x), x=1/N0, m=8
# realized squaring history, k=2,3
ex = [1 << j for j in range(7)]
sq_hist_ok = True
for k in (2, 3):
    H = build_history(k, ex)
    for m in range(1, 8):
        x, s = H[m - 1]["x"], H[m - 1]["s"]
        A = 1 << sum(ex[:m])
        Qm = F(1)
        for j in range(m):
            Qm *= 1 + F(1, 1 << ex[j])
        sq_hist_ok &= F(x, (1 << (k * s)) * A) == Qm ** k and Qm == 2 * (1 - F(1, 1 << (1 << m)))
S["T78_squaring_identity_m<=10"] = sq_ok
S["T78_Aj_recurrence_identity_m<=8"] = aj_ok
S["T78_general_square_recurrence_N0_2_3_5_7"] = gen_ok
S["T78_squaring_history_realized_k2_3"] = sq_hist_ok
wcsv("t78_exact_schedules.csv", ["schedule", "limit", "identity"],
     [["N_{j+1}=N_j^2, N_1=2", "2", "Q_m = 2(1-2^{-2^m})"], ["N_1=2, N_{j+1}=A_j", "3", "Q_m = 3(1-2^{-2^{m-1}})"],
      ["N_{j+1}=N_j^2, N_1=N", "N/(N-1)", "Q_m = N/(N-1) (1-N^{-2^m})"]])
# ratio table for schedules (criterion a_{m+1}/s_m)
def ratios(gen, n=8):
    a = gen(n + 1)
    s, out = 0, []
    for m in range(n):
        s += a[m]
        out.append(round(a[m + 1] / s, 3))
    return out
S["T77_criterion_ratio_tables"] = {
    "review_schedule a_{m+1}=(m+3)s_m": ratios(lambda n: liouville_exps(n)),
    "squaring a_j=2^{j-1}": ratios(lambda n: [1 << j for j in range(n)]),
    "a_j=j": ratios(lambda n: list(range(1, n + 1))),
}
c2 = [1]
sacc = 1
for _ in range(9):
    c2.append(2 * sacc)
    sacc += c2[-1]
S["T77_criterion_ratio_tables"]["N_{m+1}=A_m^2 (ratio constant 2)"] = ratios(lambda n: c2[:n + 1])

# ===== T79 Euler =====
rows, eul_ok = [], True
for k in range(2, 6):
    prev = 0
    for N in range(1, 41):
        x0 = N ** ((k - 1) * N)
        x = x0
        for _ in range(N):
            assert x % N ** (k - 1) == 0
            x = x * (N + 1) ** k // N ** (k - 1)
        rho = F(x, x0)
        val = F((N + 1) ** (k * N), N ** (k * N))
        good = x == (N + 1) ** (k * N) and rho / N ** N == val
        eul_ok &= good and float(val) > prev
        prev = float(val)
        gap = math.exp(k) - float(val)
        eul_ok &= 0 < gap < k * math.exp(k) / N
        if N in (1, 2, 5, 10, 20, 40):
            rows.append([k, N, float(val), math.exp(k), gap])
wcsv("t79_euler.csv", ["k", "N", "normalized_amplification", "e^k", "gap"], rows)
S["T79_euler_ok"] = eul_ok

# ===== T75 polynomial independence =====
def pmul(p, q):
    r = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return r


def ppow(p, n):
    r = [F(1)]
    for _ in range(n):
        r = pmul(r, p)
    return r


def poly_kth_root_exact(f, k):
    """f monic, degree = k r; return True iff f = g^k for a rational polynomial g (top-down coefficient solve)."""
    n = len(f) - 1
    if n % k:
        return False
    r = n // k
    g = [F(1)]                       # g(t) = t^r + g1 t^(r-1) + ...  stored high to low
    for i in range(1, r + 1):
        # coefficient of t^(n-i) in (t^r + g1 t^(r-1)+...+g_i t^(r-i))^k determines g_i linearly: k g_i + (known)
        trial = g + [F(0)]
        hi_to_lo = trial
        # compute k-th power of poly given high->low
        pw = [F(1)]
        for _ in range(k):
            pw = pmul_hl(pw, hi_to_lo)
        known = pw[i]
        g_i = (f[i] - known) / k
        g = g + [g_i]
    pw = [F(1)]
    for _ in range(k):
        pw = pmul_hl(pw, g)
    return pw == f


def pmul_hl(p, q):
    r = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return r


irr = {"t": [F(1), F(0)], "t+1": [F(1), F(1)], "t-1": [F(1), F(-1)], "t^2+1": [F(1), F(0), F(1)],
       "t^2-2": [F(1), F(0), F(-2)], "t^2-t+1": [F(1), F(-1), F(1)]}
names = list(irr)
rows, poly_ok = [], True
for k, nirr in [(2, 6), (3, 5), (4, 4), (5, 4), (6, 3)]:
    use = names[:nirr]
    cnt_pow = cnt_nonpow = 0
    for ex in itertools.product(range(k + 1), repeat=nirr):
        f = [F(1)]
        for nm, e in zip(use, ex):
            f = pmul_hl(f, ppow(irr[nm], e))
        isp = poly_kth_root_exact(f, k)
        expect = all(e % k == 0 for e in ex)
        poly_ok &= (isp == expect)
        cnt_pow += isp
        cnt_nonpow += (not isp)
    rows.append([k, nirr, cnt_pow, cnt_nonpow])
wcsv("t75_polynomial_independence.csv", ["k", "num_irreducibles", "k-th_powers", "not_k-th_powers"], rows)
S["T75_polynomial_classes_ok"] = poly_ok

# ===== T76 real multiplier ranges and algebraically closed diameter 1 =====
rows, real_ok = [], True
for k in range(2, 10):
    # positive range
    mn = min(mult_real(1e-3 + i * 1e-3, k) for i in range(1, 30000))
    pred = k ** k / (k - 1) ** (k - 1)
    real_ok &= abs(mn - pred) / pred < 1e-5
    # negative multipliers cover (-inf,0): solve r_N = y for several y<0 with N in (-1,0)
    neg_ok = True
    for y in (-1e-6, -0.01, -1.0, -50.0, -1e6):
        N = bisect(lambda n: mult_real(n, k) - y, -1 + 1e-12, -1e-12)
        neg_ok &= abs(mult_real(N, k) - y) <= 1e-6 * abs(y) + 1e-9 if k % 2 == 0 else True
    # odd k: positive multipliers on (-1,0) cover (0,inf); negative on (-inf,-1)
    pos_odd = neg_odd = None
    if k % 2:
        pos_odd = True
        for y in (1e-6, 0.01, 0.5, 1.0, 50.0, 1e6):
            N = bisect(lambda n: mult_real(n, k) - y, -1 + 1e-12, -1e-12)
            pos_odd &= abs(mult_real(N, k) - y) <= 1e-6 * y
        neg_odd = True
        for y in (-1e-3, -1.0, -1e4):
            N = bisect(lambda n: mult_real(n, k) - y, -1e9, -1 - 1e-12)
            neg_odd &= abs(mult_real(N, k) - y) <= 1e-6 * abs(y)
        real_ok &= pos_odd and neg_odd
    else:
        real_ok &= neg_ok
        # no positive multiplier below pred: for N<0 r<0 (k even); for N>0 r>=pred
        real_ok &= all(mult_real(-(0.001 * i), k) < 0 for i in range(1, 2000) if abs(0.001 * i - 1) > 1e-9)
        # two-step: y = a*b, a=r_{N1}=-1, b=r_{N2}=-y (both negative multipliers)
        y = 0.5 * pred
        N1 = bisect(lambda n: mult_real(n, k) + 1.0, -1 + 1e-12, -1e-12)
        N2 = bisect(lambda n: mult_real(n, k) + y, -1 + 1e-12, -1e-12)
        real_ok &= abs(mult_real(N1, k) * mult_real(N2, k) - y) < 1e-8 * y
    rows.append([k, "even" if k % 2 == 0 else "odd", pred, mn])
wcsv("t76_real_multipliers.csv", ["k", "parity", "min_positive_multiplier_k^k/(k-1)^(k-1)", "grid_min"], rows)
S["T76_real_ok"] = real_ok
cl_ok, cl_cnt = True, 0
for k in range(2, 9):
    from math import comb
    for _ in range(40):
        c = complex(random.uniform(-5, 5), random.uniform(-5, 5))
        if abs(c) < 1e-3:
            continue
        coeffs = [comb(k, k - i) for i in range(k + 1)]       # high->low: (N+1)^k
        coeffs[1] -= c                                       # N^(k-1) term
        roots = durand_kerner([complex(v) for v in coeffs])
        for N in roots:
            r = (N + 1) ** k / N ** (k - 1)
            cl_ok &= abs(r - c) < 1e-7 * max(1, abs(c)) and abs(N) > 1e-9 and abs(N + 1) > 1e-9
            cl_cnt += 1
S["T76_closed_field_single_step_ok"] = cl_ok
S["T76_closed_field_roots_checked"] = cl_cnt

S["all_ok"] = all([fact_ok, ok_chain, hist_ok, S["T80_all_k_le_60_eventually_zero"], ind_ok, greedy_ok, real_ok, sq_ok, aj_ok, gen_ok, sq_hist_ok,
                   eul_ok, poly_ok, S["T76_real_ok"], cl_ok])
S["seconds"] = round(time.time() - t0, 1)
json.dump(S, open(os.path.join(RES, "summary.json"), "w"), indent=1)
print(json.dumps({k: v for k, v in S.items() if k.endswith("_ok") or k in ("all_ok", "seconds")}, indent=1))
