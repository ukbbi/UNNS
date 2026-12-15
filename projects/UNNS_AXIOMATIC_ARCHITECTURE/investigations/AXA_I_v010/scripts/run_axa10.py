"""AXA-I v010 generator.  python scripts/run_axa10.py   (standard library only; about half a minute)
Writes results/summary.json and the CSV tables.  Seed 10."""
import csv, json, math, os, random, sys, time
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import axa10_common as C

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, "results")
os.makedirs(RES, exist_ok=True)
random.seed(10)
S = {"release": "AXA-I v010", "seed": 10}
t0 = time.time()


def wcsv(name, header, rows):
    with open(os.path.join(RES, name), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def vpq(n, p):
    return C.vp(n, p)


# ---------------------------------------------------------------- T67/T68: signed integers, J_Z, sign sector
def nu_signed(x, k, primes):
    """class of x in Q^x / (Q_{>0}^x)^k : (sign, v_p(x) mod k for p in primes)"""
    return (1 if x > 0 else -1,) + tuple(vpq(abs(x), p) % k for p in primes)


PR = [2, 3, 5, 7, 11, 13]
edge_tests = 0
edge_fail = 0
for k in range(2, 13):
    for _ in range(3000):
        N = random.choice([n for n in range(-60, 61) if n not in (0, -1)])
        m = random.randint(-30, 30) or 1
        x = m * N ** (k - 1)
        y = x * (N + 1) ** k // N ** (k - 1)
        assert y * N ** (k - 1) == x * (N + 1) ** k
        if y == 0:
            continue
        cx, cn, cy = nu_signed(x, k, PR), nu_signed(N, k, PR), nu_signed(y, k, PR)
        prod = (cx[0] * cn[0],) + tuple((a + b) % k for a, b in zip(cx[1:], cn[1:]))
        edge_tests += 1
        edge_fail += prod != cy
S["T67_T68_edges"] = {"tests": edge_tests, "failures": edge_fail}

pos_fail = 0
for N in range(-3000, 3001):
    if N in (0, -1):
        continue
    if Fraction(N + 1, N) <= 0:
        pos_fail += 1
tele_fail = sum(1 for n in range(1, 600) if math.prod(Fraction(j + 1, j) for j in range(1, n)) != n)
minus1_fail = sum(1 for k in range(2, 41) if (2 ** (k - 1)) * (-1) ** k // (-2) ** (k - 1) != -1)
S["T68_J_Z"] = {"nonpositive_ratios": pos_fail, "telescoping_failures": tele_fail, "minus_one_edge_failures": minus1_fail}

win_rows = []
for k, M in ((2, 800), (3, 20000), (4, 50000), (5, 100000), (6, 200000)):
    L = C.Lattice()
    cnt = 0
    for N in range(-M, M + 1):
        if N in (0, -1) or abs(N) ** (k - 1) > M:
            continue
        a = abs(N) ** (k - 1)
        for mm in range(-(M // a), M // a + 1):
            if mm == 0:
                continue
            x, y = mm * N ** (k - 1), mm * (N + 1) ** k
            if abs(x) <= M and abs(y) <= M and y != 0:
                L.add({y: 1, x: -1, N: -1})
                cnt += 1
    n0 = 1
    while L.contains({n0 + 1: k}):
        n0 += 1
    sg = L.contains({-1: 2})
    n1 = 1
    while L.contains({-(n1 + 1): 1, (n1 + 1): -1, -1: -1}):
        n1 += 1
    killed = [n for n in range(2, 80) if L.contains({n: k})]
    win_rows.append([k, M, cnt, n0, int(sg), n1, len(killed)])
wcsv("t68_signed_integer_windows.csv",
     ["k", "window M", "relations", "largest n0 with k*e_n=0 for all 2<=n<=n0", "2*e_{-1}=0", "largest n1 with e_{-n}=e_n+e_{-1} for all n<=n1", "count n<80 with k*e_n=0"],
     win_rows)
S["T68_windows"] = [dict(zip(["k", "M", "relations", "n0", "sign_order_2", "n1", "killed_below_80"], r)) for r in win_rows]

# ---------------------------------------------------------------- T69 algebraic certificate
cert_rows = []
cert_json = {}
bad = 0
for k in range(2, 61):
    used, rels = C.local_certificate(k)
    ok = used is not None
    if ok:
        tot = {}
        for i, c in used.items():
            for g_, v in rels[i].items():
                tot[g_] = tot.get(g_, 0) + c * v
        ok = {g_: v for g_, v in tot.items() if v} == {0: 1}
        cert_json[str(k)] = {str(i): c for i, c in sorted(used.items())}
    cert_rows.append([k, int(ok), max(abs(c) for c in used.values()) if used else 0])
    bad += not ok
wcsv("t69_local_certificate.csv", ["k", "[N]=0 certified", "largest coefficient"], cert_rows)
json.dump(cert_json, open(os.path.join(RES, "t69_certificates.json"), "w"), indent=0)
S["T69"] = {"degrees": 59, "certificate_failures": bad}

# ---------------------------------------------------------------- T70 two-step routes
def route_zp(p, k, t, s, b, n):
    """digit lifting of  b (p^t u - 1)^(k-1) w^(k-1) = u^k (1 + p^s w)^k  modulo p^n; returns (u, w)."""
    P = p ** n

    def Fv(u, w):
        return (b * (p ** t * u - 1) ** (k - 1) * w ** (k - 1) - u ** k * (1 + p ** s * w) ** k) % P

    u = w = ((-1) ** (k - 1) * b) % p
    piv = "u" if k % p else "w"
    assert Fv(u, w) % p == 0
    for j in range(1, n):
        if Fv(u, w) % p ** (j + 1) == 0:
            continue
        for dg in range(1, p):
            nu, nw = (u + dg * p ** j, w) if piv == "u" else (u, w + dg * p ** j)
            if Fv(nu, nw) % p ** (j + 1) == 0:
                u, w = nu, nw
                break
        else:
            return None
    return (u, w) if Fv(u, w) == 0 else None


zp_rows = []
zp_fail = 0
zp_total = 0
for p in (2, 3, 5, 7, 11, 13):
    for k in range(2, 13):
        bad_ = 0
        tot = 0
        for _ in range(40):
            t, s = random.randint(1, 5), random.randint(1, 5)
            n = 24
            P = p ** n
            while True:
                b = random.randrange(P)
                if b % p:
                    break
            sol = route_zp(p, k, t, s, b, n)
            tot += 1
            if sol is None:
                bad_ += 1
                continue
            u, w = sol
            A, B = p ** t * u - 1, p ** s * w
            h = k * t - (k - 1) * s
            vx = max(0, -h) + random.randint(0, 3)
            vy = vx + h
            NP = n + 80
            PP = p ** NP
            ux = random.randrange(1, PP)
            while ux % p == 0:
                ux = random.randrange(1, PP)
            x = p ** vx * ux % PP if vx else ux
            # state y with y = x p^h b  (b known modulo p^n)
            yu = ux * b % PP
            y = p ** vy * yu
            # step 1: label A (a unit, always admissible)
            z = x * (A + 1) ** k * pow(A, -(k - 1), PP) % PP
            ok = (vpq(z, p) if z else NP) >= (k - 1) * s            # admissible for label B
            # step 2: label B = p^s w
            z2 = z // p ** ((k - 1) * s)
            y2 = z2 * (1 + p ** s * w) ** k * pow(w, -(k - 1), PP) % (PP // p ** ((k - 1) * s))
            mod = p ** (vy + n)
            ok &= (y2 - y) % mod == 0 and mod <= PP // p ** ((k - 1) * s)
            br = (u ** k * (1 + p ** s * w) ** k * pow(A ** (k - 1) * w ** (k - 1), -1, p ** n)) % p ** n
            ok &= br == b % p ** n
            bad_ += not ok
        zp_rows.append([p, k, tot, bad_])
        zp_total += tot
        zp_fail += bad_
wcsv("t70_routes_Zp.csv", ["p", "k", "routes", "failures"], zp_rows)


# totally ramified quadratic rings, residue field F_p
RAM = [("Z_2[i]", 2, 0, -1, (1, 1), -1), ("Z_2[sqrt2]", 2, 0, 2, (0, 1), 0), ("Z_2[sqrt-2]", 2, 0, -2, (0, 1), 0),
       ("Z_3[sqrt3]", 3, 0, 3, (0, 1), 0), ("Z_3[zeta3]", 3, -1, -1, (1, -1), 1), ("Z_5[sqrt5]", 5, 0, 5, (0, 1), 0)]


def route_ram(R, pi, c0, k, t, s, b):
    p, M = R.p, R.M
    L = 2 * M

    def val(z):
        if z[0] % R.P == 0 and z[1] % R.P == 0:
            return L
        return min(L, C.vp(R.norm(z), p))

    def Fv(u, w):
        A = R.sub(R.mul(R.pw(pi, t), u), (1, 0))
        lhs = R.mul(R.mul(b, R.pw(A, k - 1)), R.pw(w, k - 1))
        rhs = R.mul(R.pw(u, k), R.pw(R.add((1, 0), R.mul(R.pw(pi, s), w)), k))
        return R.sub(lhs, rhs)

    res_b = (b[0] + b[1] * c0) % p
    u = w = (((-1) ** (k - 1) * res_b) % p, 0)
    if val(Fv(u, w)) < 1:
        return None
    piv = "u" if k % p else "w"
    for j in range(1, L):
        if val(Fv(u, w)) >= j + 1:
            continue
        pj = R.pw(pi, j)
        for dg in range(1, p):
            nu, nw = (R.add(u, R.scal(dg, pj)), w) if piv == "u" else (u, R.add(w, R.scal(dg, pj)))
            if val(Fv(nu, nw)) >= j + 1:
                u, w = nu, nw
                break
        else:
            return None
    return (u, w) if val(Fv(u, w)) >= L else None


ram_rows = []
ram_fail = 0
ram_total = 0
for name, p, s_, t_, pi, c0 in RAM:
    M = 8 if p == 2 else 5
    R = C.QRing(p, s_, t_, M)
    for k in range(2, 11):
        tot = bad_ = 0
        for _ in range(8):
            t, s = random.randint(1, 4), random.randint(1, 4)
            while True:
                b = (random.randrange(R.P), random.randrange(R.P))
                if R.is_unit(b):
                    break
            sol = route_ram(R, pi, c0, k, t, s, b)
            tot += 1
            if sol is None:
                bad_ += 1
                continue
            u, w = sol
            A = R.sub(R.mul(R.pw(pi, t), u), (1, 0))
            br = R.mul(R.mul(R.pw(u, k), R.pw(R.add((1, 0), R.mul(R.pw(pi, s), w)), k)),
                       R.inv(R.mul(R.pw(A, k - 1), R.pw(w, k - 1))))
            ok = br == (b[0] % R.P, b[1] % R.P) and R.is_unit(u) and R.is_unit(w) and R.is_unit(A)
            bad_ += not ok
        ram_rows.append([name, k, tot, bad_])
        ram_total += tot
        ram_fail += bad_
wcsv("t70_routes_ramified.csv", ["ring", "k", "routes", "failures"], ram_rows)

# valuation increments of single steps: only 0, k, 2k, ... or -(k-1), -2(k-1), ...
inc_fail = 0
for p in (2, 3, 5):
    for k in range(2, 9):
        for N in range(1, 400):
            if N % p == 0:
                inc = -(k - 1) * vpq(N, p)
            else:
                inc = k * vpq(N + 1, p)
            r = Fraction((N + 1) ** k, N ** (k - 1))
            real = vpq(r.numerator, p) - vpq(r.denominator, p)
            inc_fail += inc != real
            inc_fail += (0 < inc < k)
S["T70"] = {"Zp_routes": zp_total, "Zp_failures": zp_fail, "ramified_routes": ram_total, "ramified_failures": ram_fail,
            "increment_failures": inc_fail}

# ---------------------------------------------------------------- T71 / T72 local-field orders
QF = [("Q_2(i)", 2, 0, -1, 4, 2), ("Q_2(sqrt2)", 2, 0, 2, 2, 2), ("Q_2(sqrt-2)", 2, 0, -2, 2, 2),
      ("Q_2(zeta3)", 2, -1, -1, 6, 2), ("Q_3(sqrt3)", 3, 0, 3, 2, 2), ("Q_3(zeta3)", 3, -1, -1, 6, 2),
      ("Q_5(sqrt5)", 5, 0, 5, 4, 2), ("Q_5(sqrt2)", 5, 0, 2, 24, 2), ("Q_7(sqrt7)", 7, 0, 7, 6, 2)]
ord_rows = []
ord_fail = 0
KS = list(range(2, 25))
for p in (2, 3, 5, 7, 11, 13):
    m = p - 1 if p > 2 else 2
    for k in KS:
        a = C.vp(k, p)
        idx = C.unit_index(p, 0, 0, a + 2, k) if False else None
        # degree one: units of Z/p^(a+2)
        P = p ** (a + 2)
        U = [u for u in range(P) if u % p]
        idx = len(U) // len({pow(u, k, P) for u in U})
        pred = math.gcd(k, m) * p ** a
        ord_rows.append([f"Q_{p}", p, k, a, m, 1, idx, pred, k * idx, int(idx == pred)])
        ord_fail += idx != pred
for name, p, s_, t_, m, d in QF:
    for k in KS:
        a = C.vp(k, p)
        idx = C.unit_index(p, s_, t_, a + 2, k)
        pred = math.gcd(k, m) * p ** (a * d)
        ord_rows.append([name, p, k, a, m, d, idx, pred, k * idx, int(idx == pred)])
        ord_fail += idx != pred
wcsv("t71_local_field_orders.csv", ["field", "p", "k", "a=v_p(k)", "|mu(K)|", "degree", "[U:U^k]", "gcd(k,m) p^(a d)", "|G_k|=k[U:U^k]", "match"], ord_rows)
S["T71"] = {"field_degree_pairs": len(ord_rows), "mismatches": ord_fail}

vis_rows = []
vis_fail = 0
for k in (2, 3, 4, 5, 6, 8, 12, 16, 24, 32):
    a = C.vp(k, 2)
    o = {}
    for name, s_, t_ in (("Q_2(i)", 0, -1), ("Q_2(sqrt2)", 0, 2), ("Q_2(sqrt-2)", 0, -2)):
        o[name] = k * C.unit_index(2, s_, t_, a + 2, k)
    vis_rows.append([k, o["Q_2(i)"], o["Q_2(sqrt2)"], o["Q_2(sqrt-2)"], o["Q_2(i)"] // o["Q_2(sqrt2)"]])
    vis_fail += (o["Q_2(i)"] == 2 * o["Q_2(sqrt2)"]) != (k % 4 == 0)
    vis_fail += o["Q_2(sqrt2)"] != o["Q_2(sqrt-2)"]
    vis_fail += (o["Q_2(i)"] != o["Q_2(sqrt2)"]) != (k % 4 == 0)
wcsv("t72_visibility.csv", ["k", "|G_k(Q_2(i))|", "|G_k(Q_2(sqrt2))|", "|G_k(Q_2(sqrt-2))|", "ratio i / sqrt2"], vis_rows)
S["T72"] = {"degrees": len(vis_rows), "criterion_failures": vis_fail}

# ---------------------------------------------------------------- Gaussian translation-ratio subgroup
# Group of S-smooth Gaussian rationals  = Z^18 (the listed primes) + Z/4 (units); coordinates (e_1..e_18, u mod 4).
# H = subgroup generated by the ratios (N+1)/N (|Re N|,|Im N| <= 36, both N and N+1 smooth) and by 4*e_u.
# H is everything iff the gcd of the 19 x 19 minors of the generator matrix is 1; a set of minors with gcd 1 is a certificate.
R_ = 36
nP = len(C.GPRIMES)
vecs, Ns, seen_v = [], [], set()
for a in range(-R_, R_ + 1):
    for b in range(-R_, R_ + 1):
        N = (a, b)
        if N == (0, 0) or N == (-1, 0):
            continue
        c1, c0 = C.gcoords((a + 1, b)), C.gcoords(N)
        if c1 is None or c0 is None:
            continue
        v = [c1[i] - c0[i] for i in range(nP + 1)]
        v[nP] %= 4
        if not any(v) or tuple(v) in seen_v:
            continue
        seen_v.add(tuple(v))
        vecs.append(v)
        Ns.append(N)


def det_int(M):
    n = len(M)
    M = [[Fraction(x) for x in r] for r in M]
    d = Fraction(1)
    for i in range(n):
        p = next((r for r in range(i, n) if M[r][i] != 0), None)
        if p is None:
            return 0
        if p != i:
            M[i], M[p] = M[p], M[i]
            d = -d
        d *= M[i][i]
        for r in range(i + 1, n):
            f = M[r][i] / M[i][i]
            if f:
                for c in range(i, n):
                    M[r][c] -= f * M[i][c]
    return int(d)


rg = random.Random(7)
g = 0
cert = []
for _ in range(5000):
    idx = rg.sample(range(len(vecs)), nP + 1)
    d = abs(det_int([vecs[i] for i in idx]))
    if d == 0:
        continue
    ng = math.gcd(g, d)
    if g == 0 or ng < g:
        cert.append({"labels": [list(Ns[i]) for i in idx], "det": d})
        g = ng
    if g == 1:
        break
json.dump({"box": R_, "primes": [list(p) for p in C.GPRIMES], "minors": cert, "gcd": g},
          open(os.path.join(RES, "gaussian_determinant_certificate.json"), "w"), indent=1)
wcsv("gaussian_translation_ratio_certificate.csv", ["minor", "determinant"], [[i + 1, c["det"]] for i, c in enumerate(cert)])
S["Gaussian_J"] = {"box": R_, "primes": nP, "ratio_vectors": len(vecs), "certificate_minors": [c["det"] for c in cert], "gcd": g}

# ---------------------------------------------------------------- T73 collapse
col_rows = []
col_ok = True
for n in (6, 7, 8, 12, 15):
    for k in range(2, 7):
        rels = []
        zero_rel = set()
        model_ok = True
        L = C.Lattice()
        for m in range(n):
            for N in range(n):
                x, y = (m * N ** (k - 1)) % n, (m * (N + 1) ** k) % n
                r = {}
                for c, w in ((y, 1), (x, -1), (N, -1)):
                    r[c] = r.get(c, 0) + w
                L.add(r)
                if x == 0 and N == 0:
                    zero_rel.add(y)
        triv = all(L.contains({g: 1}) for g in range(n))
        derivation = zero_rel == set(range(n))        # (0,0,m) for every m: e_m = e_0 e_0 ; (0,0,0): e_0 = e_0 e_0
        col_rows.append([f"Z/{n}", k, int(triv), int(derivation)])
        col_ok &= triv and derivation
M = 70
for k in range(2, 7):
    L = C.Lattice()
    zero_rel = set()
    for m in range(-M, M + 1):
        for N in range(-M, M + 1):
            x, y = m * N ** (k - 1), m * (N + 1) ** k
            if abs(x) <= M and abs(y) <= M:
                L.add({y: 1, x: -1, N: -1})
                if x == 0 and N == 0:
                    zero_rel.add(y)
    triv = all(L.contains({g: 1}) for g in range(-M, M + 1))
    derivation = zero_rel == set(range(-M, M + 1))
    col_rows.append([f"Z window |s|<={M}", k, int(triv), int(derivation)])
    col_ok &= triv and derivation
ctrl_ok = True
for k in range(2, 7):
    L = C.Lattice()
    for m in range(1, M + 1):
        for N in range(1, M + 1):
            x, y = m * N ** (k - 1), m * (N + 1) ** k
            if x <= M and y <= M:
                L.add({y: 1, x: -1, N: -1})
    ctrl_ok &= not all(L.contains({g_: 1}) for g_ in range(1, M + 1))     # without the state 0 the group is not trivial
wcsv("t73_collapse.csv", ["ring", "k", "abelian presentation trivial", "relations (0,0,m) present for every state m"], col_rows)
S["T73"] = {"rows": len(col_rows), "all_ok": bool(col_ok), "control_without_zero_nontrivial": bool(ctrl_ok)}

S["seconds"] = round(time.time() - t0, 1)
json.dump(S, open(os.path.join(RES, "summary.json"), "w"), indent=1)
print(json.dumps(S, indent=1))
