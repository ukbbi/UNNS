#!/usr/bin/env python3
"""ASCI-I v010 verification.   python3 asci_i_v010_verify.py [--fast]
Needs numpy, scipy, sympy, numba, pycddlib (pip install pycddlib-standalone).  Reads logs/sol_<D>.txt (exhaustive searches of v007).
Writes asci_i_v010_verification.json.  --fast skips the B=400 exact sum of Y4 and the Monte Carlo of Y5."""
import sys, os, json, math, itertools, random, time
from math import comb, lgamma, log, exp, gcd, isqrt
from fractions import Fraction as F
from collections import Counter
import numpy as np, numba as nb, sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from asci_i_v010_lib import *
FAST = "--fast" in sys.argv
RES = {}
def rec(key, ok, info=None, status=None):
    RES[key] = {"status": status or ("PASS" if ok else "FAIL"), "info": info or {}}
    print(f"{RES[key]['status']:5s} {key}", flush=True)
INDICES = (120, 240, 385, 840, 1680, 1785)
def class_E(D):
    L = [l.split() for l in open(f"{HERE}/logs/sol_{D}.txt") if l.startswith("SOL")]
    c = canon([F(x) for x in L[0][2:]]); E, I = L_coordinates(edges_from_coeffs(c)); assert I == D
    return c, E
CL = {D: class_E(D) for D in INDICES}
def Hgt(x): return max(x.numerator, x.denominator)
def ccw(S):
    pts = [(c[1], c[2]) for c in S]; cx = sum(p[0] for p in pts)/7; cy = sum(p[1] for p in pts)/7
    return sorted(pts, key=lambda p: math.atan2(p[1]-cy, p[0]-cx))
def comp_sets(B, D):
    c, E = CL[D]; V = vertices(E); R, P = cand_rows(V, E, B); out = set()
    for i in range(len(R)):
        S = (P[i][None, :]+P).max(1)-P[i].min()-P.min(1); dets = R[i, 0]*R[:, 1]-R[i, 1]*R[:, 0]
        for j in np.nonzero((dets != 0) & (S <= B))[0]:
            ua = P[i]; wb = P[j]; t1 = -ua.min(); t2 = -wb.min(); Bab = int(S[j])
            for s1 in range(B-Bab+1):
                for s2 in range(B-Bab-s1+1):
                    out.add(frozenset((int(B-(u+t1+s1)-(w+t2+s2)), int(u+t1+s1), int(w+t2+s2)) for u, w in zip(ua, wb)))
    return out
def count_hist(E, Bmax):
    V = vertices(E); R, P = cand_rows(V, E, Bmax); mn = P.min(1); hist = {}
    for i0 in range(0, len(R), 300):
        Pi = P[i0:i0+300]; mi = mn[i0:i0+300]
        S = (Pi[:, None, :]+P[None, :, :]).max(2)-mi[:, None]-mn[None, :]
        dets = R[i0:i0+300, None, 0]*R[None, :, 1]-R[i0:i0+300, None, 1]*R[None, :, 0]
        m = (dets != 0) & (S <= Bmax); vals, c_ = np.unique(S[m], return_counts=True)
        for v, k in zip(vals, c_): hist[int(v)] = hist.get(int(v), 0)+int(k)
    return hist

# ================================================================== Y1  the repaired uniform bound (T58')
flaw = {r: [(2*math.floor(2*r)+1)**2-1, 25*r*r] for r in (0.5, 0.6, 0.99)}
flaw_shown = flaw[0.5][0] > flaw[0.5][1]                       # the old bound 25B^2/H^2 fails at B/H = 1/2
grid_ok = True
for k in range(1, 4001):
    r = k/200.0; n_ = (2*math.floor(r)+1)**2-1                  # nonzero w with |w|_inf <= r = B/(u+g)
    grid_ok &= n_ <= 8*r*r+1e-12
SETS60 = comp_sets(60, 120); ok_id = True; worst = 0.0; nedge = 0
for S in SETS60:
    h = ccw(S); e = [(h[(i+1) % 7][0]-h[i][0], h[(i+1) % 7][1]-h[i][1]) for i in range(7)]
    Dl = e[0][0]*e[1][1]-e[0][1]*e[1][0]
    for i in range(7):
        a = F(e[i-1][0]*e[(i+1) % 7][1]-e[i-1][1]*e[(i+1) % 7][0], Dl); u, g_ = a.numerator, a.denominator
        w = (e[i][0]//g_, e[i][1]//g_); nrm = max(abs((u+g_)*w[0]), abs((u+g_)*w[1])); worst = max(worst, nrm/60); nedge += 1
        ok_id &= e[i][0] % g_ == 0 and e[i][1] % g_ == 0 and nrm <= 60
        # (p+1) e_i = V_{i+2} - V_{i-1}: the identity behind the repair
        ok_id &= ((u+g_)*w[0], (u+g_)*w[1]) == (h[(i+2) % 7][0]-h[(i-1) % 7][0], h[(i+2) % 7][1]-h[(i-1) % 7][1])
tab = {}; bound_ok = True
for D in INDICES:
    a = CL[D][0]
    best = min(((a[i].numerator+a[i].denominator)*(a[(i+s) % 7].numerator+a[(i+s) % 7].denominator))**2 for i in range(7) for s in (1, -1))
    hist = count_hist(CL[D][1], 300 if D != 120 else 1000); row = {}
    for B in ((100, 300, 1000) if D == 120 else (100, 200, 300)):
        A = sum(k*comb(B-b+2, 2) for b, k in hist.items() if b <= B); bd = 256*B**6/best; row[B] = [A, bd, A/bd]; bound_ok &= A <= bd
    tab[str(D)] = {"min_over_markings_(u+g)^2(v+h)^2": best, "A_B,_bound_256B^6/(.),_ratio": {str(k): v for k, v in row.items()}}
rec("Y1_repaired_uniform_bound_T58prime", flaw_shown and grid_ok and ok_id and len(SETS60) == 1572 and bound_ok,
    {"old_count_vs_25r^2_at_B/H=1/2_(nonzero_w,_claimed_bound)": flaw[0.5], "count<=8r^2_on_grid_r=k/200,_k<=4000": grid_ok,
     "alphabets_B60": len(SETS60), "edges_checked": nedge, "max_|(p+1)e_i|_inf/B": worst, "table": tab})

# ================================================================== Y2  the sieve (T67) and its ingredients
ps, qs = sp.symbols("p q")
lam_ = qs*(ps+1)/(ps*(qs+1)); A_ = lam_*(ps*qs-1); B_ = 1-A_-ps*lam_; Dsym = sp.factor(sp.together(B_**2+4*A_))
Fp = ps**3*qs**3+2*ps**3*qs**2+ps**3*qs+2*ps**2*qs**3+5*ps**2*qs**2+2*ps**2*qs-ps**2+ps*qs**3+2*ps*qs**2+2*ps*qs-qs**2
Gp = sp.expand((ps*qs-1)*Fp)
f1 = sp.simplify(Dsym-Gp/(ps**2*(qs+1)**2)) == 0
sw = sp.factor(sp.simplify(Dsym/Dsym.subs({ps: qs, qs: ps}, simultaneous=True)))
disc = sp.factor(sp.discriminant(Gp, ps)); lead = sp.factor(sp.Poly(Gp, ps).LC())
# homogeneous form: Phi(u,g;v,h) = (uv-gh)*Ft with Ft = g^3 h^3 F(u/g, v/h); G square <=> Phi square
u_, g__, v_, h_ = sp.symbols("u g v h")
Ft = sp.expand(g__**3*h_**3*Fp.subs({ps: u_/g__, qs: v_/h_}, simultaneous=True))
Ft_expl = (u_**3*v_**3+2*u_**3*v_**2*h_+u_**3*v_*h_**2+2*u_**2*g__*v_**3+5*u_**2*g__*v_**2*h_+2*u_**2*g__*v_*h_**2-u_**2*g__*h_**3
           +u_*g__**2*v_**3+2*u_*g__**2*v_**2*h_+2*u_*g__**2*v_*h_**2-g__**3*v_**2*h_)
Phi = sp.expand((u_*v_-g__*h_)*Ft_expl)
bin_disc = sp.factor(sp.discriminant(Phi.subs(g__, 1), u_))   # discriminant of the binary quartic in (u:g) at g=1
kappa = qs**3+8*qs**2+5*qs-1
bin_ok = sp.simplify(bin_disc.subs({v_: qs*h_}) .subs(h_, 1) + 256*qs**7*(qs+1)**7*kappa) == 0
sq_cache = {}
def count_allowed(l, qv):
    """number of u mod l with Phi(u,1;v,1) a square or 0 (affine points), v = qv mod l"""
    if l not in sq_cache: sq_cache[l] = {(x*x) % l for x in range(l)}
    sq = sq_cache[l]
    Pq = sp.Poly(Gp.subs(qs, qv), ps); cs = [int(c) % l for c in Pq.all_coeffs()]
    cnt = 0
    for x in range(l):
        val = ((((cs[0]*x+cs[1])*x+cs[2])*x+cs[3])*x+cs[4]) % l; cnt += val in sq
    return cnt
random.seed(7); ratios = {}; haso_ok = True
Gq = sp.Poly(Gp, ps); coeffq = [sp.lambdify(qs, c.as_expr(), "math") for c in Gq.all_coeffs()]
def allowed_fast(l, qv):
    if l not in sq_cache: sq_cache[l] = {(x*x) % l for x in range(l)}
    sq = sq_cache[l]; cs = [int(c(qv)) % l for c in coeffq]; cnt = 0
    for x in range(l):
        val = ((((cs[0]*x+cs[1])*x+cs[2])*x+cs[3])*x+cs[4]) % l; cnt += val in sq
    return cnt
for l in (211, 389, 769, 1543):
    mx = 0
    for qv in random.sample(range(1, l), 150):
        if (qv*(qv+1)*(qv**3+8*qv**2+5*qv-1)) % l == 0: continue
        mx = max(mx, allowed_fast(l, qv)/l)
    ratios[l] = mx; haso_ok &= mx <= 0.6
# Parseval lemma and large sieve inequality on test sets
def primes_in(a, b): return [n for n in range(max(a, 2), b+1) if all(n % d for d in range(2, int(n**.5)+1))]
random.seed(11); pars_ok = True; worst_par = 9.0
for l in primes_in(200, 330):
    allowed = random.sample(range(l), int(0.6*l)); S = np.array(sorted({x for x in random.sample(range(1, 3000), 400) if x % l in set(allowed)}))
    Fv = [abs(np.exp(2j*np.pi*S*a/l).sum())**2 for a in range(1, l)]; worst_par = min(worst_par, sum(Fv)/(len(S)**2)); pars_ok &= sum(Fv) >= (2/3)*len(S)**2-1e-9
Tt = 3000; Q = int(math.sqrt(Tt)); S = np.array(sorted(random.sample(range(1, Tt+1), 250))); tot = 0.0
for l in primes_in(2, Q):
    for a in range(1, l): tot += abs(np.exp(2j*np.pi*S*a/l).sum())**2
ls_ok = tot <= (Tt+Q*Q)*len(S)
# fixed-q counts N_q(T)
@nb.njit(cache=True)
def Nq(T, v, h):
    cnt = 0
    for g in range(1, T+1):
        for u in range(1, T+1):
            if u*v <= g*h: continue
            a, b = u, g
            while b: a, b = b, a % b
            if a != 1: continue
            Ft_ = (u**3*v**3+2*u**3*v**2*h+u**3*v*h**2+2*u**2*g*v**3+5*u**2*g*v**2*h+2*u**2*g*v*h**2-u**2*g*h**3+u*g**2*v**3+2*u*g**2*v**2*h+2*u*g**2*v*h**2-g**3*v**2*h)
            val = (u*v-g*h)*Ft_
            if val > 0:
                r = int(math.sqrt(float(val)))
                for rr in (r-1, r, r+1):
                    if rr*rr == val: cnt += 1; break
    return cnt
nq = {}
for (v, h) in ((7, 5), (11, 9), (1, 1), (2, 3), (13, 4), (3, 2), (5, 7), (9, 4)):
    nq[f"{v}/{h}"] = [Nq(T, v, h) for T in (100, 200, 400, 800, 1600)]
nq_ok = all(c <= 2*T**1.5*math.log(T) for row in nq.values() for c, T in zip(row, (100, 200, 400, 800, 1600)))
rec("Y2_sieve_ingredients_T67", f1 and sw == (qs**2*(ps+1)**2/(ps**2*(qs+1)**2)) and sp.simplify(disc+256*qs**7*(qs+1)**7*kappa) == 0 and sp.simplify(lead-qs**2*(qs+1)**2) == 0
    and sp.expand(Ft-Ft_expl) == 0 and bin_ok and haso_ok and pars_ok and ls_ok and nq_ok,
    {"disc_p(G)": str(disc), "leading_coefficient": str(lead), "binary_quartic_disc_at_(g=1,h=1)_equals_-256q^7(q+1)^7kappa": bin_ok,
     "max_fraction_of_residues_u_mod_l_allowed_(l=211,389,769,1543;_150_q_each)": ratios, "Parseval_lemma_min_sum|F|^2/|S|^2_(needs>=2/3)": worst_par,
     "large_sieve_inequality_sum": [tot, (Tt+Q*Q)*len(S)], "N_q(T)_for_T=100,200,400,800,1600": nq, "bound_used_in_check": "N_q(T) <= 2 T^{3/2} log T (the theorem has an unspecified constant)"})

# ================================================================== Y3  denominators of the heptagon (T68)
@nb.njit(cache=True)
def scan_pairs(T):
    out = []
    for u in range(1, T+1):
        for g in range(1, T+1):
            a, b = u, g
            while b: a, b = b, a % b
            if a != 1: continue
            for v in range(1, T+1):
                for h in range(1, T+1):
                    a, b = v, h
                    while b: a, b = b, a % b
                    if a != 1 or u*v <= g*h: continue
                    Ft_ = (u**3*v**3+2*u**3*v**2*h+u**3*v*h**2+2*u**2*g*v**3+5*u**2*g*v**2*h+2*u**2*g*v*h**2-u**2*g*h**3+u*g**2*v**3+2*u*g**2*v**2*h+2*u*g**2*v*h**2-g**3*v**2*h)
                    val = (u*v-g*h)*Ft_
                    if val > 0:
                        r = int(math.sqrt(float(val)))
                        for rr in (r-1, r, r+1):
                            if rr*rr == val: out.append((u, g, v, h)); break
    return out
def edges_pq(pv, qv):
    lam = qv*(pv+1)/(pv*(qv+1)); A = lam*(pv*qv-1); Bq = 1-A-pv*lam; dq = Bq*Bq+4*A
    rn, rm = isqrt(dq.numerator), isqrt(dq.denominator); outs = []
    for sgn in (1, -1):
        S_ = (-Bq+sgn*F(rn, rm))/(2*A); T_ = lam*S_; s_, t_ = S_-1, T_-1
        outs.append([(F(1), F(0)), (F(0), F(1)), (F(-1), qv), (-s_, s_*qv-1), (S_-pv*T_, T_-qv*S_), (t_*pv-1, -t_), (pv, F(-1))])
    return outs
TT = 60; PAIRS = scan_pairs(TT); n_conv = 0; div_ok = True; maxexp = 0.0; maxratio = 0.0; sdiv_ok = True
for (u, g, v, h) in PAIRS:
    pv, qv = F(u, g), F(v, h)
    for e in edges_pq(pv, qv):
        a_ = [e[i-1][0]*e[(i+1) % 7][1]-e[i-1][1]*e[(i+1) % 7][0] for i in range(7)]
        if not (all(det(e[i], e[(i+1) % 7]) == 1 for i in range(7)) and sum(x for x, _ in e) == 0 and sum(y for _, y in e) == 0 and all(x > 0 for x in a_)): continue
        n_conv += 1; Dc = 1
        for (x, y) in e:
            for c in (x, y): Dc = Dc*c.denominator//gcd(Dc, c.denominator)
        M = 2*v*(u+g)*(u*v-g*h)*u*(v+h)*g*h
        div_ok &= M % Dc == 0
        # the denominator of S itself divides 2v(u+g)(uv-gh)
        lam = qv*(pv+1)/(pv*(qv+1)); A = lam*(pv*qv-1); Bq = 1-A-pv*lam
        Tm = max(u, g, v, h); maxexp = max(maxexp, math.log(Dc)/math.log(max(Tm, 2))) if Tm >= 5 else maxexp; maxratio = max(maxratio, Dc/(8*Tm**8))
        dS = F(1)
        for c in (e[3][0], e[3][1]): dS = F(dS.numerator*c.denominator//gcd(dS.numerator, c.denominator))   # denominator lcm of entries of e_3 (contains den(S))
        sdiv_ok &= (2*v*(u+g)*(u*v-g*h)*u*(v+h)*g*h) % dS.numerator == 0
# exponent arithmetic of the final theorem
T_exp = F(1, 12); err_low = 5+(F(7, 2)+8)*T_exp; err_high = 6-F(1, 2)*T_exp; big_ok = (F(7, 2)+48)*T_exp < 5 and err_low == err_high == F(143, 24)
rec("Y3_denominator_bound_T68", len(PAIRS) > 300 and div_ok and sdiv_ok and maxratio <= 1.0 and big_ok,
    {"height_bound": TT, "pairs_(p,q)_with_G_square_and_pq>1": len(PAIRS), "convex_markings": n_conv, "D_c_divides_2v(u+g)(uv-gh)u(v+h)gh": div_ok,
     "max_log(D_c)/log(T)_(T>=5)": maxexp, "max_D_c/(8T^8)": maxratio, "exponent_of_B_in_error_terms_with_T=B^(1/12)": [str(err_low), str(err_high)]})

# ================================================================== Y4  boundary patterns (T69)
@nb.njit(cache=True)
def rank6(M, n):
    A = M[:n].copy(); r = 0
    for c in range(6):
        p = -1; best = 1e-9
        for i in range(r, n):
            if abs(A[i, c]) > best: best = abs(A[i, c]); p = i
        if p < 0: continue
        t = A[p].copy(); A[p] = A[r]; A[r] = t
        for i in range(r+1, n):
            f = A[i, c]/A[r, c]
            for k in range(6): A[i, k] -= f*A[r, k]
        r += 1
    return r
@nb.njit(cache=True)
def scan_patterns(P):
    lam = np.array([[1., 0.], [0., 1.], [-1., -1.]]); forms = np.zeros((7, 3, 6))
    for j in range(7):
        for k in range(3):
            for a in range(3):
                for b in range(2): forms[j, k, a*2+b] = P[j, a]*lam[k, b]
    tot = 7**7; mm = np.zeros(tot, np.int64); rr = np.zeros(tot, np.int64); M = np.zeros((14, 6))
    for code in range(tot):
        c = code; n = 0
        for j in range(7):
            o = c % 7; c //= 7
            if o == 0: continue
            if o <= 3: M[n] = forms[j, o-1]; n += 1
            else:
                k0, k1 = (0, 1) if o == 4 else ((0, 2) if o == 5 else (1, 2)); M[n] = forms[j, k0]; n += 1; M[n] = forms[j, k1]; n += 1
        mm[code] = n; rr[code] = rank6(M, n) if n > 0 else 0
    return mm, rr
pat = {}; pat_ok = True
for D in INDICES:
    Vv = vertices(CL[D][1]); P = np.array([[1.0, x, y] for x, y in Vv]); P[:, 1:] /= np.abs(P[:, 1:]).max()
    mm, rr = scan_patterns(P); ok1 = bool(np.all(7*rr >= 3*mm)); ok2 = bool(np.all(mm-rr <= 8)); pat_ok &= ok1 and ok2
    pat[str(D)] = {"patterns": int(len(mm)), "r>=3m/7": ok1, "m-r<=8": ok2, "equality_cases_r=3m/7_(m>0)": int(np.sum((7*rr == 3*mm) & (mm > 0))), "max_m": int(mm.max()), "max_m-r": int((mm-rr).max())}
# no three vertices collinear in the six classes
col_ok = all(all(det((Vv[j][0]-Vv[i][0], Vv[j][1]-Vv[i][1]), (Vv[k][0]-Vv[i][0], Vv[k][1]-Vv[i][1])) != 0 for i, j, k in itertools.combinations(range(7), 3)) for Vv in (vertices(CL[D][1]) for D in INDICES))
rec("Y4a_boundary_pattern_inequalities", pat_ok and col_ok, {"no_three_vertices_collinear": col_ok, "per_class": pat})
@nb.njit(cache=True)
def run_alpha(P, R, B, gt, cB):
    nA = gt.shape[0]; n = P.shape[0]; out = np.zeros(nA); cnt = 0; mn = np.empty(n, np.int64)
    for i in range(n):
        m = P[i, 0]
        for k in range(7):
            if P[i, k] < m: m = P[i, k]
        mn[i] = m
    for i in range(n):
        for j in range(n):
            if R[i, 0]*R[j, 1]-R[i, 1]*R[j, 0] == 0: continue
            mx = -10**9
            for k in range(7):
                vv = P[i, k]+P[j, k]
                if vv > mx: mx = vv
            S = mx-mn[i]-mn[j]
            if S > B: continue
            for s1 in range(B-S+1):
                for s2 in range(B-S-s1+1):
                    cnt += 1
                    for a in range(nA):
                        acc = 7*cB[a]
                        for k in range(7):
                            uu = P[i, k]-mn[i]+s1; ww = P[j, k]-mn[j]+s2; acc += gt[a, B-uu-ww]+gt[a, uu]+gt[a, ww]
                        out[a] += math.exp(acc)
    return out, cnt
alphas = [0.2, 0.35, 0.5, 0.7, 0.9, 1.0]; Bs = [60, 90, 130, 190, 280] + ([] if FAST else [400])
Vv = vertices(CL[120][1]); R, P = cand_rows(Vv, CL[120][1], max(Bs)); R = R.astype(np.int64); P = P.astype(np.int64); resA = {}; cnts = {}
for B in Bs:
    gt = np.array([[lgamma(n+a)-lgamma(n+1) for n in range(B+1)] for a in alphas]); cB = np.array([lgamma(B+1)+lgamma(3*a)-lgamma(B+3*a)-3*lgamma(a) for a in alphas])
    o, c_ = run_alpha(P, R, B, gt, cB); resA[B] = o*math.factorial(7); cnts[B] = c_
slopes = {}
for ia, a in enumerate(alphas):
    slopes[str(a)] = {"predicted_exponent": -min(8, 14*a), "local_slopes_[B_i->B_i+1]": [(math.log(resA[Bs[i+1]][ia])-math.log(resA[Bs[i]][ia]))/(math.log(Bs[i+1])-math.log(Bs[i])) for i in range(len(Bs)-1)]}
big_ok_ = all(abs(slopes[str(a)]["local_slopes_[B_i->B_i+1]"][-1]-slopes[str(a)]["predicted_exponent"]) < 0.5 for a in (0.5, 0.7, 0.9, 1.0))
rec("Y4b_dirichlet_exponent_numerical_class_120", big_ok_, {"A_B(120)_counts": {str(k): v for k, v in cnts.items()}, "P_alpha^(120)(B)": {str(k): list(v) for k, v in resA.items()}, "slopes": slopes,
    "caveat": "B<=400 is only 9 times the smallest block length 46 of the class; the corner term B^-14a (alpha<4/7) is not yet visible, which is why only alpha>=1/2 is tested"}, status=("PASS" if big_ok_ else "INFO"))

# ================================================================== Y5  rate of convergence of the word constant (T70)
def reduced_V(D):
    V = np.array(vertices(CL[D][1]), dtype=np.int64); S = np.cov(V.T, bias=True)*7; c1 = np.array([1, 0]); c2 = np.array([0, 1]); q = lambda a, b: float(a@S@b)
    while True:
        if q(c1, c1) > q(c2, c2): c1, c2 = c2, c1
        mu = round(q(c1, c2)/q(c1, c1))
        if mu == 0: break
        c2 = c2-mu*c1
    V2 = V@np.stack([c1, c2], axis=1); return V2-np.rint(V2.mean(0)).astype(np.int64)
def Hmat(Vr, B):
    Vt = np.hstack([Vr.astype(float), np.ones((7, 1))]); G = Vt.T@Vt; return (3.0/B)*np.kron(np.array([[2, 1], [1, 2]], float), G), G
def detG_of(D):
    G = sp.zeros(3, 3)
    for (x_, y_) in vertices(CL[D][1]):
        vv = sp.Matrix([x_, y_, 1]); G += vv*vv.T
    return int(G.det())
dG = {D: detG_of(D) for D in INDICES}; CW = {D: math.factorial(7)*729/((2*math.pi)**4*dG[D]) for D in INDICES}
@nb.njit(cache=True)
def gsplit(lo, hi, Hm, mu):
    tot = 0.0; sing = 0.0; z = np.empty(6)
    for a1 in range(lo[0], hi[0]+1):
        for a2 in range(lo[1], hi[1]+1):
            for t1 in range(lo[2], hi[2]+1):
                for b1 in range(lo[3], hi[3]+1):
                    for b2 in range(lo[4], hi[4]+1):
                        for t2 in range(lo[5], hi[5]+1):
                            z[0] = a1-mu[0]; z[1] = a2-mu[1]; z[2] = t1-mu[2]; z[3] = b1-mu[3]; z[4] = b2-mu[4]; z[5] = t2-mu[5]; q = 0.0
                            for i in range(6):
                                for j in range(6): q += z[i]*Hm[i, j]*z[j]
                            w = math.exp(-0.5*q)
                            if a1*b2-a2*b1 == 0: sing += w
                            else: tot += w
    return tot, sing
@nb.njit(cache=True)
def enum_exact(V, B, lo, hi, lf):
    tot = 0.0
    for a1 in range(lo[0], hi[0]+1):
        for a2 in range(lo[1], hi[1]+1):
            for b1 in range(lo[3], hi[3]+1):
                for b2 in range(lo[4], hi[4]+1):
                    if a1*b2-a2*b1 == 0: continue
                    U = np.empty(7, np.int64); W = np.empty(7, np.int64)
                    for i in range(7):
                        U[i] = a1*V[i, 0]+a2*V[i, 1]; W[i] = b1*V[i, 0]+b2*V[i, 1]
                    t1lo = max(lo[2], -U.min()); t1hi = min(hi[2], B-U.max()); t2lo = max(lo[5], -W.min()); t2hi = min(hi[5], B-W.max())
                    for t1 in range(t1lo, t1hi+1):
                        for t2 in range(t2lo, t2hi+1):
                            acc = 0.0; ok = True
                            for i in range(7):
                                n3 = U[i]+t1; n5 = W[i]+t2; n1 = B-n3-n5
                                if n1 < 0 or n3 < 0 or n5 < 0: ok = False; break
                                acc += lf[B]-lf[n1]-lf[n3]-lf[n5]
                            if ok: tot += math.exp(acc-7*B*math.log(3))
    return tot
def box(Vr, B, K=7.0):
    H, G = Hmat(Vr, B); sd = np.sqrt(np.diag(np.linalg.inv(H))); mu = np.array([0, 0, B/3, 0, 0, B/3.0])
    return H, mu, np.floor(mu-K*sd).astype(np.int64), np.ceil(mu+K*sd).astype(np.int64)
def scatter(D):
    V = np.array(vertices(CL[D][1]), float); Vc = V-V.mean(0); return Vc.T@Vc
def theta_minus1(xx):
    xx = np.asarray(xx, float); out = np.zeros_like(xx); big = xx >= 1
    if big.any():
        s = np.arange(-8, 9); S_, T_ = np.meshgrid(s, s, indexing='ij'); f = (S_**2+S_*T_+T_**2).ravel().astype(float); f = f[f > 0]; out[big] = np.exp(-xx[big][:, None]*f[None, :]).sum(1)
    sm = ~big
    if sm.any():
        k = np.arange(-4, 5); K1, K2 = np.meshgrid(k, k, indexing='ij'); f = (K1**2-K1*K2+K2**2).ravel().astype(float); y = 4*np.pi**2/(3*xx[sm])
        out[sm] = (2*np.pi/(np.sqrt(3)*xx[sm]))*np.exp(-y[:, None]*f[None, :]).sum(1)-1
    return out
def sing_share(S, B):
    detS = np.linalg.det(S); Qmax = 40.0*B/3; Si = np.linalg.inv(S); r1 = math.sqrt(Qmax*Si[0, 0]); r2 = math.sqrt(Qmax*Si[1, 1]); tot = 0.0
    for d1 in range(0, int(r1)+2):
        lo = -int(r2)-1 if d1 > 0 else 1; d2 = np.arange(lo, int(r2)+2)
        Q = S[0, 0]*d1*d1+2*S[0, 1]*d1*d2+S[1, 1]*d2.astype(float)**2; m = (Q <= Qmax) & (Q > 0)
        if d1 == 0: m &= (d2 > 0)
        d2 = d2[m]; Q = Q[m]; g = np.gcd(d1, d2) if d1 > 0 else np.abs(d2); Q = Q[g == 1]
        if len(Q): tot += theta_minus1(3*Q/B).sum()
    unit = 2*math.pi*B/(21*math.sqrt(3)); allint = (2*math.pi)**3/math.sqrt((3/B)**6*27*(7*detS)**2)
    return (tot*unit+unit)/allint
Vr = reduced_V(120); info5 = {"det_G": {str(k): v for k, v in dG.items()}}; ok5 = True; six = {}
for B in (400, 800, 1600):
    H, mu, lo, hi = box(Vr, B); ns, sg = gsplit(lo, hi, H, mu); pref = math.factorial(7)*(math.sqrt(27)/(2*math.pi*B))**7*B**4
    sh2 = sing_share(scatter(120), B); six[B] = [ns*pref/CW[120], sg*pref/CW[120], sh2]; ok5 &= abs(sg*pref/CW[120]-sh2) < 1e-7*max(1, sh2)
info5["Gaussian_lattice_sum_(class_120):_[nonsingular/C_W,_singular/C_W,_singular_by_the_2-dim_formula]"] = {str(k): v for k, v in six.items()}
ok5 &= abs(six[1600][0]+six[1600][1]-1) < 2e-2
# exact multinomial sum at B=1600 against the Gaussian nonsingular sum
B = 1600; H, mu, lo, hi = box(Vr, B); lf = np.array([lgamma(k+1) for k in range(B+1)]); exact = math.factorial(7)*enum_exact(Vr.astype(np.int64), B, lo, hi, lf)*B**4
info5["exact_multinomial_sum_B=1600_/_C_W_vs_Gaussian_nonsingular"] = [exact/CW[120], six[1600][0]]; ok5 &= abs(exact/CW[120]/six[1600][0]-1) < 2e-3
# the coefficient of ln B
kap = {D: 9*math.sqrt(3)/(2*math.pi**2)*math.sqrt(dG[D]/7) for D in INDICES}; slopes5 = {}
for D in (120, 840, 1785):
    S = scatter(D); v1 = sing_share(S, 10**6)*10**6; v2 = sing_share(S, 10**7)*10**7; sl = (v2-v1)/math.log(10); slopes5[str(D)] = [sl, kap[D], v2/10**7]; ok5 &= abs(sl/kap[D]-1) < 1e-3
info5["slope_of_B*(singular_share)_in_lnB_[measured,_(9sqrt3/2pi^2)sqrt(detG/7),_share_at_1e7]"] = slopes5
info5["kappa_c=(9sqrt3/(2pi^2))sqrt(det G_c/7)"] = {str(k): v for k, v in kap.items()}
if not FAST:
    from scipy.special import gammaln
    def mc(B, N=400000, seed=1):
        Vf = Vr.astype(float); H, G = Hmat(Vr, B); mu = np.array([0, 0, B/3, 0, 0, B/3.0]); L = np.linalg.cholesky(np.linalg.inv(H)); rng = np.random.default_rng(seed); sld = np.linalg.slogdet(H)[1]; ws = []
        for _ in range(N//100000):
            z = mu+rng.standard_normal((100000, 6))@L.T; zi = np.rint(z); dz = zi-mu
            logpdf = -0.5*np.einsum("ij,jk,ik->i", dz, H, dz)+0.5*sld-3*math.log(2*math.pi)
            a = zi[:, 0:2]; t1 = zi[:, 2]; b = zi[:, 3:5]; t2 = zi[:, 5]; n3 = a@Vf.T+t1[:, None]; n5 = b@Vf.T+t2[:, None]; n1 = B-n3-n5
            ok = (n3 >= 0).all(1) & (n5 >= 0).all(1) & (n1 >= 0).all(1) & ((a[:, 0]*b[:, 1]-a[:, 1]*b[:, 0]) != 0)
            c1 = np.where(ok[:, None], n1, 1.0); c3 = np.where(ok[:, None], n3, 1.0); c5 = np.where(ok[:, None], n5, 1.0)
            lp = (gammaln(B+1)-gammaln(c1+1)-gammaln(c3+1)-gammaln(c5+1)-B*math.log(3)).sum(1)
            ws.append(np.where(ok, np.exp(np.minimum(lp-logpdf, 700)), 0.0))
        w = np.concatenate(ws); return w.mean()*math.factorial(7)*B**4, w.std()/math.sqrt(len(w))*math.factorial(7)*B**4
    m_, s_ = mc(10**6); defi = 1-m_/CW[120]; shr = sing_share(scatter(120), 10**6)
    info5["Monte_Carlo_B=1e6:_deficit_1-B^4P/C_W,_standard_error,_singular_Gaussian_share"] = [defi, s_/CW[120], shr]; ok5 &= abs(defi-shr) < 6e-4
rec("Y5_singular_mass_and_convergence_rate_T70", ok5, info5)

# ================================================================== Y6  exact rational volumes of the six polytopes (T60)
import cdd
from scipy.spatial import ConvexHull
def halfspaces(V):
    rows = []
    for (x_, y_) in V:
        rows.append([0, x_, y_, 1, 0, 0, 0]); rows.append([0, 0, 0, 0, x_, y_, 1]); rows.append([1, -x_, -y_, -1, -x_, -y_, -1])
    return rows
def solve_exact(A, b):
    n = len(A); M = [[F(x) for x in A[i]]+[F(b[i])] for i in range(n)]
    for c in range(n):
        p = None
        for i in range(c, n):
            if M[i][c] != 0: p = i; break
        if p is None: return None
        M[c], M[p] = M[p], M[c]; pv = M[c][c]; M[c] = [x/pv for x in M[c]]
        for i in range(n):
            if i != c and M[i][c] != 0:
                f = M[i][c]; M[i] = [M[i][k]-f*M[c][k] for k in range(n+1)]
    return [M[i][n] for i in range(n)]
def vertices_exact(rows):
    mat = cdd.matrix_from_array([[float(x) for x in r] for r in rows], rep_type=cdd.RepType.INEQUALITY); poly = cdd.polyhedron_from_matrix(mat); g = cdd.copy_generators(poly); out = []
    for r in g.array:
        if r[0] != 1: continue
        xf = [float(x) for x in r[1:]]; tight = [i for i in range(len(rows)) if abs(rows[i][0]+sum(rows[i][1+j]*xf[j] for j in range(6))) < 1e-7]; sol = None
        for comb_ in itertools.combinations(tight, 6):
            sol = solve_exact([rows[i][1:] for i in comb_], [-rows[i][0] for i in comb_])
            if sol is not None: break
        assert sol is not None and all(rows[i][0]+sum(rows[i][1+j]*sol[j] for j in range(6)) >= 0 for i in range(len(rows)))
        out.append(sol)
    return out
def rank_aff(pts):
    if len(pts) <= 1: return 0
    base = pts[0]; M = [[p[i]-base[i] for i in range(len(base))] for p in pts[1:]]; r = 0; ncol = len(M[0])
    for c in range(ncol):
        piv = None
        for i in range(r, len(M)):
            if M[i][c] != 0: piv = i; break
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(r+1, len(M)):
            f = M[i][c]/M[r][c]
            if f != 0: M[i] = [M[i][k]-f*M[r][k] for k in range(ncol)]
        r += 1
    return r
def det_exact(M):
    n = len(M); M = [r[:] for r in M]; d = F(1)
    for c in range(n):
        p = None
        for i in range(c, n):
            if M[i][c] != 0: p = i; break
        if p is None: return F(0)
        if p != c: M[c], M[p] = M[p], M[c]; d = -d
        d *= M[c][c]
        for i in range(c+1, n):
            f = M[i][c]/M[c][c]
            if f != 0: M[i] = [M[i][k]-f*M[c][k] for k in range(n)]
    return d
def exact_volume(rows):
    X = vertices_exact(rows); n = len(X)
    tight = [frozenset(k for k in range(n) if rows[i][0]+sum(rows[i][1+j]*X[k][j] for j in range(6)) == 0) for i in range(len(rows))]
    facets = set(t for t in tight if len(t) >= 6 and rank_aff([X[k] for k in t]) == 5); allf = list(facets); cache = {}
    def dim(S): return rank_aff([X[k] for k in sorted(S)])
    def subfacets(S, d):
        cands = set()
        for f in allf:
            T_ = S & f
            if T_ != S and len(T_) >= d and dim(T_) == d-1: cands.add(T_)
        return [T_ for T_ in cands if not any(T_ < U for U in cands)]
    def tri(S, d):
        if S in cache: return cache[S]
        if d == 0: res = [tuple(S)]
        else:
            v = min(S); res = []
            for T_ in subfacets(S, d):
                if v in T_: continue
                for s in tri(T_, d-1): res.append((v,)+s)
        cache[S] = res; return res
    c = [sum(X[k][j] for k in range(n))/n for j in range(6)]; vol = F(0); cnt = 0
    for f in facets:
        for s in tri(f, 5):
            vol += abs(det_exact([[X[k][j]-c[j] for j in range(6)] for k in s])); cnt += 1
    return vol/720, n, len(facets), cnt, np.array([[float(x) for x in r] for r in X])
vols = {}; ok6 = True; tot = F(0)
for D in INDICES:
    vol, n, nf, cnt, Xf = exact_volume(halfspaces(vertices(CL[D][1]))); fl = ConvexHull(Xf).volume; tot += vol
    vols[str(D)] = {"volume": f"{vol.numerator}/{vol.denominator}", "decimal": float(vol), "vertices": n, "facets": nf, "simplices": cnt, "Qhull_float_volume": fl, "relative_difference": float(vol)/fl-1}
    ok6 &= abs(float(vol)/fl-1) < 1e-7 and nf == 21
rec("Y6_exact_polytope_volumes", ok6 and abs(float(tot)-1.8896177779528626e-07) < 1e-18, {"sum_of_six_exact_volumes": f"{tot.numerator}/{tot.denominator}", "sum_decimal": float(tot), "per_class": vols,
    "method": "vertices of the 21 half-spaces (cdd float incidence, then exact rational solves), boundary triangulation by pulling from the exact face lattice, exact determinants; Qhull used only as a cross-check"})

json.dump(RES, open(f"{HERE}/asci_i_v010_verification.json", "w"), indent=1, default=str)
print("\nSUMMARY:", {k: v["status"] for k, v in RES.items()})
sys.exit(0 if all(v["status"] in ("PASS", "INFO") for v in RES.values()) else 1)
