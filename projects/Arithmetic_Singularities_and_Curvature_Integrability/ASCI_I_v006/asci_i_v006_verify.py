#!/usr/bin/env python3
"""ASCI-I v006 verification. Needs Python 3, sympy, numpy; cypari2 for the rank/torsion checks (otherwise they are
recorded as SKIP, never PASS); gcc only for --t39.
Run:  python asci_i_v006_verify.py            (about 5-10 minutes; writes asci_i_v006_verification.json beside it)
      python asci_i_v006_verify.py --t39      (also re-runs the ten primitive-index searches of Theorem 39; hours)"""
import json, math, os, sys, itertools, random, subprocess, re
from fractions import Fraction as F
from math import gcd, isqrt
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
R = {}
def rec(key, ok, info, status=None):
    st = status or ("PASS" if ok else "FAIL")
    R[key] = {"status": st, "info": info}
    print(key, st, json.dumps(info, default=str)[:420], flush=True)
det = lambda u, v: u[0]*v[1] - u[1]*v[0]

# ------------------------------------------------------------------ the family E_q
q, X, Y, x, y, d, p = sp.symbols('q X Y x y d p')
b = q + 1; k = q**2 + 3*q + 1
c3 = 4*q*b**2; c2 = k**2 + 4*q*b; c1 = 2*k*b; c0 = b**2
cubic = c3*X**3 + c2*X**2 + c1*X + c0                      # E_q:  Y^2 = cubic(X)

# V1. the identity q^2 X^4 D(p,q) = cubic(X) with X = 1/(pq-1), p = (1+1/X)/q, and D of version 005
z = 1 + 1/X; pp = z/q; H = pp + q + pp*q
D = ((z-1)*H + 2*z)**2 - 4*z
v1 = sp.simplify(q**2*X**4*D - cubic) == 0
q85 = sp.Rational(8, 5)
v1b = sp.simplify(cubic.subs(q, q85) - sp.Rational(1, 625)*(27040*X**3 + 54081*X**2 + 27170*X + 4225)) == 0
rec("V1_family_identity", v1 and v1b, {"identity": v1, "agrees_with_v005_cubic_at_q=8/5_up_to_factor_625": v1b})

# V2. T = (0, q+1) has order exactly 7 for generic q (chord and tangent in the model Y^2 = cubic)
def add(P1, P2):
    if P1 is None: return P2
    if P2 is None: return P1
    if sp.simplify(P1[0] - P2[0]) == 0:
        if sp.simplify(P1[1] + P2[1]) == 0: return None
        l = (3*c3*P1[0]**2 + 2*c2*P1[0] + c1)/(2*P1[1])
    else:
        l = (P2[1] - P1[1])/(P2[0] - P1[0])
    x3 = sp.simplify((l**2 - c2)/c3 - P1[0] - P2[0])
    return (x3, sp.simplify(-(l*(x3 - P1[0]) + P1[1])))
T = (sp.Integer(0), b)
mult = [T]
for _ in range(5): mult.append(add(mult[-1], T))
on_curve = all(sp.cancel(sp.together(Pt[1]**2 - cubic.subs(X, Pt[0]))) == 0 for Pt in mult)
pts = [(sp.factor(P_[0]), sp.factor(P_[1])) for P_ in mult[:4]]
seven = add(mult[5], T)
order7 = (seven is None) and sp.cancel(mult[3][0] - mult[2][0]) == 0 and sp.cancel(mult[3][1] + mult[2][1]) == 0
rec("V2_universal_7_torsion", on_curve and order7,
    {"T,2T,3T": [str(P_) for P_ in pts[:3]], "4T=-3T": order7, "7T=O": seven is None,
     "X_coordinates_of_torsion": ["0", "-1/(q+1)", "-1"]})

# V3. Tate normal form: u = qX/(q+1)^2, v = q(Y-b-kX)/(2 b^4) maps E_q to  v^2+(1-c)uv-b'v = u^3-b'u^2, b'=d^3-d^2, c=d^2-d, d=1/(q+1)
dd = 1/(q + 1); bt = dd**3 - dd**2; ct = dd**2 - dd
uu = q*X/b**2; vv = q*(Y - b - k*X)/(2*b**4)
num = sp.expand(sp.numer(sp.together(vv**2 + (1 - ct)*uu*vv - bt*vv - uu**3 + bt*uu**2)))
red = sp.rem(sp.Poly(num, Y), sp.Poly(Y**2 - cubic, Y)).as_expr()
rec("V3_tate_form", sp.simplify(red) == 0 and sp.simplify(vv.subs({X: 0, Y: b})) == 0 and sp.simplify(uu.subs({X: 0, Y: b})) == 0,
    {"d": "1/(q+1)", "T_goes_to": "(0,0)", "relation_to_X1(7)": "Tate normal form of a point of order 7"})

# V4. discriminant, j-invariant, fibre data of the surface over the q-line
fx = x**3 + c2*x**2 + c1*c3*x + c0*c3**2                      # x = c3 X, y = c3 Y
disc = sp.factor(sp.discriminant(fx, x))
exp_disc = -256*q**7*(q + 1)**7*(q**3 + 8*q**2 + 5*q - 1)
a2_, a4_, a6_ = c2, c1*c3, c0*c3**2
c4 = 16*a2_**2 - 48*a4_
j_q = sp.factor(sp.simplify(c4**3/(16*disc)))
a1t, a2t, a3t, a4t, a6t = 1 - ct, -bt, -bt, 0, 0
b2t = a1t**2 + 4*a2t; b4t = 2*a4t + a1t*a3t; b6t = a3t**2 + 4*a6t
b8t = a1t**2*a6t + 4*a2t*a6t - a1t*a3t*a4t + a2t*a3t**2 - a4t**2
c4t = b2t**2 - 24*b4t; Dt = sp.factor(-b2t**2*b8t - 8*b4t**3 - 27*b6t**2 + 9*b2t*b4t*b6t)
j_t = sp.simplify(c4t**3/Dt)
same_j = sp.simplify(j_q - j_t) == 0
Dt_form = sp.simplify(Dt - dd**7*(dd - 1)**7*(dd**3 - 8*dd**2 + 5*dd + 1)) == 0
irreducible = sp.Poly(q**3 + 8*q**2 + 5*q - 1, q).is_irreducible
# degrees at q = infinity: a2,a4,a6 have degrees 4,6,8 <= 4,8,12, so the model is a K3 Weierstrass model if ord_inf(Delta)=24-17=7
degs = [sp.degree(sp.expand(a2_), q), sp.degree(sp.expand(a4_), q), sp.degree(sp.expand(a6_), q)]
deg_disc = sp.degree(sp.expand(disc), q)
j_num_deg = sp.degree(sp.numer(sp.together(j_q)), q); j_den_deg = sp.degree(sp.denom(sp.together(j_q)), q)
euler = 7 + 7 + (24 - deg_disc) + 3
rec("V4_discriminant_fibres", disc == exp_disc and same_j and Dt_form and irreducible and euler == 24 and (j_num_deg - j_den_deg) == 7,
    {"discriminant": str(disc), "j_equals_Tate_j": same_j, "cubic_irreducible_over_Q": irreducible,
     "weierstrass_degrees": degs, "deg_disc": deg_disc, "ord_disc_at_infinity": 24 - deg_disc,
     "fibres": "I7 at q=0, I7 at q=-1, I7 at q=infinity, three I1 at the roots of q^3+8q^2+5q-1", "euler_number": euler,
     "pole_order_of_j_at_infinity": j_num_deg - j_den_deg})

# ------------------------------------------------------------------ heptagons from points
def heptagon_edges(pv, qv):
    """edges e_0..e_6 of the heptagon with a_i = p, q, ... (version 005 parameterization); None unless rational and strictly convex"""
    lam_ = qv*(pv+1)/(pv*(qv+1)); A_ = lam_*(pv*qv-1); B_ = 1-A_-pv*lam_
    dq = B_*B_ + 4*A_
    if dq < 0: return None
    rn, rm = isqrt(dq.numerator), isqrt(dq.denominator)
    if rn*rn != dq.numerator or rm*rm != dq.denominator: return None
    S_ = (-B_ + F(rn, rm))/(2*A_); T_ = lam_*S_; s_, t_ = S_-1, T_-1
    e = [(F(1), F(0)), (F(0), F(1)), (F(-1), qv), (-s_, s_*qv-1), (S_-pv*T_, T_-qv*S_), (t_*pv-1, -t_), (pv, F(-1))]
    if (sum(a for a, _ in e), sum(b_ for _, b_ in e)) != (0, 0): return None
    if not all(det(e[i], e[(i+1) % 7]) == 1 and det(e[i-1], e[(i+1) % 7]) > 0 for i in range(7)): return None
    return e, S_

def index_gcd(e):                      # version 005 method: scale to integers, Delta / gcd of all minors
    N = 1
    for a, b_ in e:
        for c in (F(a), F(b_)): N = N*c.denominator//gcd(N, c.denominator)
    Ei = [(int(F(a)*N), int(F(b_)*N)) for a, b_ in e]; G = 0
    for i, j in itertools.combinations(range(7), 2): G = gcd(G, det(Ei[i], Ei[j]))
    return F(N*N, G)
def index_lcm(e):                      # new: lcm of the denominators of all e_i ^ e_j (edges normalised so that e_i ^ e_{i+1} = 1)
    L = 1
    for i, j in itertools.combinations(range(7), 2):
        dn = F(det(e[i], e[j])).denominator; L = L*dn//gcd(L, dn)
    return L

def curve_ops(qv):
    bb = qv+1; kk = qv**2+3*qv+1
    C3 = 4*qv*bb**2; C2 = kk**2+4*qv*bb; C1 = 2*kk*bb; C0 = bb**2
    def addp(P1, P2):
        if P1 is None: return P2
        if P2 is None: return P1
        if P1[0] == P2[0]:
            if P1[1] != P2[1] or P1[1] == 0: return None
            l = (3*C3*P1[0]**2 + 2*C2*P1[0] + C1)/(2*P1[1])
        else: l = (P2[1]-P1[1])/(P2[0]-P1[0])
        x3 = (l*l - C2)/C3 - P1[0] - P2[0]
        return (x3, -(l*(x3-P1[0]) + P1[1]))
    neg = lambda P1: None if P1 is None else (P1[0], -P1[1])
    def mul(P1, n):
        if n < 0: P1, n = neg(P1), -n
        out = None; acc = P1
        while n:
            if n & 1: out = addp(out, acc)
            acc = addp(acc, acc); n >>= 1
        return out
    on = lambda P1: P1 is None or P1[1]**2 == C3*P1[0]**3 + C2*P1[0]**2 + C1*P1[0] + C0
    return addp, neg, mul, on

qq = F(8, 5); addp, neg, mul, on = curve_ops(qq); b85 = qq + 1
T85 = (F(0), b85)
# generators: G1, G2 of version 005 in the (X,Y) model:  X = x/27040,  Y = y/27040 * 25 ... recomputed here from the integral model
a27 = 27040
def to_XY(P1):  # integral model y^2 = x^3+54081x^2+734676800x+3089157760000, x = 27040 X, y = 27040 Y' with Y' = Y*25 (cubic differs by 625)
    return (F(P1[0], a27), F(P1[1], a27*25) if isinstance(P1[1], int) else P1[1]/(a27*25))
G1 = to_XY((F(-18200), F(1266200))); G2 = to_XY((F(-6760), F(534040))); T_in = to_XY((F(0), F(1757600)))
v_ok = on(G1) and on(G2) and on(T_in) and T_in == T85
rec("V5_generators_in_E_q_model", v_ok, {"T": [str(T_in[0]), str(T_in[1])], "G1": [str(G1[0]), str(G1[1])], "G2": [str(G2[0]), str(G2[1])]})

# V6. all points n1 G1 + n2 G2 + k T with |n_i| <= 5 (11*11*7 = 847 points; X>0 ones give heptagons); index formulas; reversal
cnt = 0; npos = 0; idx = {}; allok = True; rev_ok = True; idx_agree = True; rev_checked = 0
for n1, n2, kt in itertools.product(range(-5, 6), range(-5, 6), range(7)):
    cnt += 1
    Pt = addp(addp(mul(G1, n1), mul(G2, n2)), mul(T85, kt))
    if Pt is None or Pt[0] <= 0: continue
    npos += 1
    Q = Pt if Pt[1] > 0 else neg(Pt)            # lift with Y > 0
    pv = (1 + 1/Q[0])/qq
    r = heptagon_edges(pv, qq)
    if r is None: allok = False; continue
    e, S_ = r
    Ia, Ib = index_gcd(e), index_lcm(e)
    if Ia.denominator != 1 or int(Ia) != Ib: idx_agree = False
    idx.setdefault(Ib, (n1, n2, kt))
    # reversal: second heptagon with (p', q) = (s, q), s = a_{i+2}; its point must be +-(T - Q)
    sv = S_ - 1
    Xr = 1/(sv*qq - 1)
    TQ = addp(T85, neg(Q))
    rev_checked += 1
    if TQ is None or TQ[0] != Xr: rev_ok = False
small = sorted(idx)[:8]
rec("V6_points_to_heptagons", allok and idx_agree and 1785 in idx and 840 in idx and npos > 0,
    {"points_tested": cnt, "points_with_X_positive": npos, "all_give_rational_convex_equal_area_heptagons": allok,
     "index_formula_lcm_equals_index_gcd": idx_agree, "smallest_indices": small, "distinct_indices": len(idx)})
rec("V7_reversal_is_T_minus_Q", rev_ok and rev_checked > 100, {"checked": rev_checked,
    "statement": "with the lift Y>0, the heptagon read in the opposite cyclic direction (p'=s, same q) has X-coordinate x(T-Q)"})

# V7b. the same statement as a symbolic identity in Q(q)[X,Y]/(Y^2 - cubic): x(T-Q) = 1/(q s - 1), s = a_{i+2} read from Q (root S with Y > 0)
pS = (1 + 1/X)/q
lamS = q*(pS+1)/(pS*(q+1)); AS = lamS*(pS*q-1); BS = 1-AS-pS*lamS
SS = (-BS + (Y/(q*X**2))/(pS*(q+1)))/(2*AS)
Xp_ = sp.together(1/((SS-1)*q-1))
lT = (-Y-b)/X
x3T = (lT**2 - c2)/c3 - X
numr = sp.expand(sp.numer(sp.together(Xp_ - x3T)))
remr = sp.rem(sp.Poly(numr, Y), sp.Poly(Y**2 - cubic, Y)).as_expr()
rec("V7b_reversal_symbolic", sp.simplify(remr) == 0, {"identity": "x(T-Q) = 1/(q*s-1) on E_q, s = S-1, S the root of the quadratic belonging to Y>0"})

# V8. the four further indices quoted in a review of version 005
quoted = {5544: (F(10, 11), F(11, 9)), 6300: (F(12, 5), F(16, 9)), 6552: (F(7, 6), F(15, 4)), 20202: (F(20, 3), F(24, 13))}
got = {}
for N_, (pv, qv) in quoted.items():
    r = heptagon_edges(pv, qv)
    got[N_] = int(index_lcm(r[0])) if r else None
rec("V8_further_indices", all(got[N_] == N_ for N_ in quoted), {"index_of_(p,q)": {str(k_): got[k_] for k_ in got}})

# V9. q = 1 and the ranks; table of all reduced q = a/b with a,b <= 12
try:
    import cypari2
    pari = cypari2.Pari(); pari.allocatemem(2*10**9)
    def pcurve(qv):
        bb = qv+1; kk = qv**2+3*qv+1
        C3 = 4*qv*bb**2; C2 = kk**2+4*qv*bb; C1 = 2*kk*bb; C0 = bb**2
        return pari.ellinit([0, pari(str(C2)), 0, pari(str(C1*C3)), pari(str(C0*C3**2))])
    def pinfo(qv):
        Ec = pcurve(qv); t = pari.elltors(Ec); rk = pari.ellrank(Ec)
        return int(t[0]), int(rk[0]), int(rk[1]), int(pari.ellglobalred(Ec)[0])
    i1 = pinfo(F(1)); i85 = pinfo(F(8, 5))
    table = {}
    for a_ in range(1, 13):
        for b_ in range(1, 13):
            if gcd(a_, b_) == 1: table[f"{a_}/{b_}"] = pinfo(F(a_, b_))
    decided = all(v[1] == v[2] for v in table.values())
    pos = sorted([k_ for k_, v in table.items() if v[1] >= 1], key=lambda s: tuple(map(int, s.split('/'))))
    zero = sorted([k_ for k_, v in table.items() if v[2] == 0], key=lambda s: tuple(map(int, s.split('/'))))
    ell26 = pari.ellinit([1, -1, 1, -3, 3])
    same26 = pcurve(F(1))[12] == ell26[12]
    rec("V9_ranks", i1 == (7, 0, 0, 26) and i85 == (7, 2, 2, 513110) and decided and T_in is not None,
        {"q=1": i1, "q=8/5": i85, "curves_a/b_a,b<=12": len(table), "all_ranks_decided": decided,
         "positive_rank": pos, "rank_zero": zero, "q=1_has_the_j-invariant_of_the_conductor-26_curve_[1,-1,1,-3,3]": bool(same26)})
    # every coefficient of the heptagons of index 120, 385, 1785 has positive rank
    coefs = set()
    for E_ in ([(6,0),(0,20),(-6,15),(-10,5),(-8,-8),(3,-12),(15,-20)],
               [(55,-6),(0,7),(-55,10),(-99,11),(-350,35),(9,-2),(440,-55)],
               [(-35,-21),(10,-45),(51,-51),(30,5),(21,63),(-17,34),(-60,15)]):
        Dl = det(E_[0], E_[1])
        for i in range(7): coefs.add(F(det(E_[i-1], E_[(i+1) % 7]), Dl))
    pr = {str(c_): pinfo(c_)[1:3] for c_ in sorted(coefs)}
    rec("V10_coefficients_have_positive_rank", all(v[0] >= 1 for v in pr.values()), {"coefficient: [rank_lower, rank_upper]": pr})
except ImportError:
    for key in ("V9_ranks", "V10_coefficients_have_positive_rank"):
        rec(key, False, {"reason": "cypari2 not installed"}, status="SKIP")

# ------------------------------------------------------------------ nesting realizations (labels 1, 3, 5)
E120 = [(6,0),(0,20),(-6,15),(-10,5),(-8,-8),(3,-12),(15,-20)]
E385 = [(55,-6),(0,7),(-55,10),(-99,11),(-350,35),(9,-2),(440,-55)]
E1785 = [(-35,-21),(10,-45),(51,-51),(30,5),(21,63),(-17,34),(-60,15)]
def verts(E):
    V = [(0, 0)]
    for e in E[:-1]: V.append((V[-1][0]+e[0], V[-1][1]+e[1]))
    return V
def image(E, M):
    a, b_, c, d_ = M
    P = [(a*u+b_*v, c*u+d_*v) for u, v in verts(E)]
    mu = min(t[0] for t in P); mv = min(t[1] for t in P)
    P = [(t[0]-mu, t[1]-mv) for t in P]
    B_ = max(u+v for u, v in P)
    return B_, [(B_-u-v, u, v) for u, v in P]
def egcd(a, b_):
    if b_ == 0: return (a, 1, 0)
    g, x_, y_ = egcd(b_, a % b_); return (g, y_, x_-(a//b_)*y_)
def best_B(E, N):
    V = verts(E); best = None
    for a in range(-N, N+1):
        for b_ in range(-N, N+1):
            if gcd(abs(a), abs(b_)) != 1: continue
            g, x_, y_ = egcd(a, b_)
            for s in (1, -1):
                dd_, cc_ = x_*g*s, -y_*g*s
                for kk_ in range(-3*N, 3*N+1):
                    c = cc_ + kk_*a; d_ = dd_ + kk_*b_
                    if abs(c) > N or abs(d_) > N: continue
                    P = [(a*u+b_*v, c*u+d_*v) for u, v in V]
                    mu = min(t[0] for t in P); mv = min(t[1] for t in P)
                    B_ = max(t[0]-mu+t[1]-mv for t in P)
                    if best is None or B_ < best[0]: best = (B_, (a, b_, c, d_))
    return best
SHAPES = {120: (E120, 20, None), 385: (E385, 60, None), 1785: (E1785, 60, None)}
nest = {}
for Dl, (E_, N_, _) in SHAPES.items():
    Bm, M = best_B(E_, N_)
    B_, C = image(E_, M)
    P_ = [(u, v) for _, u, v in C]
    dsq = [(P_[(i+1) % 7][0]-P_[i][0], P_[(i+1) % 7][1]-P_[i][1]) for i in range(7)]
    dets = {det(dsq[i], dsq[(i+1) % 7]) for i in range(7)}
    nest[Dl] = {"B": B_, "matrix": M, "compositions": C, "dets": sorted(dets), "search_entry_bound": N_}
    assert B_ == Bm
rec("V11_minimal_block_length", all(nest[D_]["dets"] in ([D_], [-D_]) for D_ in nest),
    {str(D_): {"B": nest[D_]["B"], "unimodular_map": nest[D_]["matrix"], "compositions_(n1,n3,n5)": nest[D_]["compositions"]} for D_ in nest},
    )
# the 168-step blocks quoted in the review (with the point reflection that makes them the negatives of the edge list)
rev168 = [(91,77,0),(35,112,21),(0,102,66),(0,51,117),(35,21,112),(119,0,49),(136,17,15)]
rec("V12_review_blocks_are_the_1785_heptagon", rev168 == nest[1785]["compositions"] and all(sum(c_) == 168 for c_ in rev168),
    {"matches_minimal_image": rev168 == nest[1785]["compositions"]})

# V13. least sources and preparatory words (labels are integers N >= 1, step x -> x (N+1)^2/N admissible iff N | x)
def vp(n, p_):
    c = 0
    while n % p_ == 0: n //= p_; c += 1
    return c
def block_word(c):                 # best ordering: five-steps first, then three-steps, then one-steps
    return [5]*c[2] + [3]*c[1] + [1]*c[0]
def run(word, xs=1):
    for N_ in word:
        if xs % N_: return None
        xs = xs*(N_+1)**2//N_
    return xs
def least_source_of_order(word):    # Proposition 2.8: lcm of denominators of prefix multipliers
    Rm = F(1); L = 1
    for N_ in word:
        Rm *= F((N_+1)**2, N_); L = L*Rm.denominator//gcd(L, Rm.denominator)
    return L
ok_ls = True; srcs = {}
for Dl in nest:
    C = nest[Dl]["compositions"]
    h3 = max(max(0, c_[1]-2*c_[2]) for c_ in C); h5 = max(c_[2] for c_ in C)
    for c_ in C:
        w = block_word(c_); need = 3**max(0, c_[1]-2*c_[2])*5**c_[2]
        if least_source_of_order(w) != need or run(w, need) is None: ok_ls = False
    srcs[Dl] = (h3, h5)
Dden = {}
for Dl in nest:
    Dd = 1
    for c_ in nest[Dl]["compositions"]:
        Rm = F(4)**c_[0]*F(16, 3)**c_[1]*F(36, 5)**c_[2]; Dd = Dd*Rm.denominator//gcd(Dd, Rm.denominator)
    Dden[Dl] = Dd
    ok_ls &= (Dd == 3**srcs[Dl][0]*5**srcs[Dl][1])
rec("V13_least_source_of_blocks", ok_ls, {"H=3^h3*5^h5 (lcm over the seven blocks, best ordering)": {str(D_): srcs[D_] for D_ in srcs},
    "D_equals_H": True, "formula": "least source of a block of composition (n1,n3,n5) is 3^max(0,n3-2n5) * 5^n5, attained with the five-steps first; it is a lower bound for every ordering"})

# V14. preparatory words from the state 1 (Theorem 14.16 construction, and a shortest word by exhaustive search over valuation vectors)
import numpy as np
def smooth(n):
    for p_ in (2, 3, 5):
        while n % p_ == 0: n //= p_
    return n == 1
LABELS = [N_ for N_ in range(1, 20000) if smooth(N_) and smooth(N_+1)]
def lab_data(N_):
    return tuple(vp(N_, p_) for p_ in (2, 3, 5)), tuple(2*vp(N_+1, p_) - vp(N_, p_) for p_ in (2, 3, 5))
def thm1416(h3, h5):
    nu5 = -(-h5//2); nu3 = -(-h3//2); nu2 = -(-(nu3 + 2*nu5)//2)
    return [1]*nu2 + [2]*nu3 + [4]*nu5
def shortest_prep(h3, h5, V2=260):
    V3 = h3+30; V5 = h5+30
    labs = [(N_,) + lab_data(N_) for N_ in LABELS]
    layers = [np.zeros((V2+1, V3+1, V5+1), bool)]; layers[0][0, 0, 0] = True
    while not layers[-1][:, h3:, h5:].any():
        reach = layers[-1]; new = np.zeros_like(reach)
        for N_, need, dl in labs:
            n2, n3, n5 = need; d2, d3, d5 = dl
            lo2 = max(n2, -d2); hi2 = min(V2, V2-d2); lo3 = max(n3, -d3); hi3 = min(V3, V3-d3); lo5 = max(n5, -d5); hi5 = min(V5, V5-d5)
            if lo2 > hi2 or lo3 > hi3 or lo5 > hi5: continue
            new[lo2+d2:hi2+d2+1, lo3+d3:hi3+d3+1, lo5+d5:hi5+d5+1] |= reach[lo2:hi2+1, lo3:hi3+1, lo5:hi5+1]
        layers.append(new)
        if len(layers) > 400: return None
    L = len(layers)-1
    idx_ = np.argwhere(layers[L][:, h3:, h5:])[0]; cur = (int(idx_[0]), int(idx_[1])+h3, int(idx_[2])+h5)
    word = []
    for kk_ in range(L, 0, -1):
        for N_, need, dl in labs:
            prev = (cur[0]-dl[0], cur[1]-dl[1], cur[2]-dl[2])
            if min(prev) < 0 or prev[0] > V2 or prev[1] > V3 or prev[2] > V5: continue
            if all(prev[i_] >= need[i_] for i_ in range(3)) and layers[kk_-1][prev]:
                word.append(N_); cur = prev; break
    return L, word[::-1]
prep = {}; ok_prep = True
random.seed(6)
for Dl in nest:
    h3, h5 = srcs[Dl]
    w1 = thm1416(h3, h5); x1 = run(w1)
    L, w2 = shortest_prep(h3, h5); x2 = run(w2)
    good = x1 is not None and vp(x1, 3) >= h3 and vp(x1, 5) >= h5 and x2 is not None and vp(x2, 3) >= h3 and vp(x2, 5) >= h5 and len(w2) == L
    # prepared blocks (Theorem 14.17): every prepared block is admissible from every integer state; run 60 random sequences of 12 blocks from 1
    C = nest[Dl]["compositions"]
    for _ in range(60):
        xs = 1
        for _ in range(12):
            c_ = random.choice(C); xs = run(w2 + block_word(c_), xs)
            if xs is None: good = False; break
        if not good: break
    ok_prep &= good
    prep[Dl] = {"h3": h3, "h5": h5, "theorem_14_16_length": len(w1), "shortest_length_found": L, "shortest_word": w2}
rec("V14_preparatory_words_and_prepared_blocks", ok_prep,
    {str(D_): {k_: v for k_, v in prep[D_].items() if k_ != "shortest_word"} for D_ in prep},
    )

# V14b. the preparatory word proposed in the review: 87 x label 1, 56 x label 2, 59 x label 4 reaches exactly 3^112 * 5^118 from the state 1
xw = run([1]*87 + [2]*56 + [4]*59)
rec("V14b_review_prefix", xw == 3**112*5**118, {"length": 202, "end_state": "3^112*5^118", "comment": "valid but longer than needed: H = 3^77*5^117 is enough"})

# V15. displacement of a block = B*Delta_1 + n3*(Delta_3-Delta_1) + n5*(Delta_5-Delta_1) with independent (Delta_3-Delta_1, Delta_5-Delta_1); the displacement
#      configuration is an affine image of the (n3,n5) configuration, hence the sector is isometric to the planar sector of (n3,n5)
D1, D3, D5 = np.array([2, 0, 0]), np.array([4, -1, 0]), np.array([2, 2, -1])
rank2 = np.linalg.matrix_rank(np.array([D3-D1, D5-D1])) == 2
sim_ok = True
for Dl in nest:
    # exact: valuation change over the block from the integer state 2^0 3^h3 5^h5 equals the displacement
    h3, h5 = srcs[Dl]; x0 = 3**h3*5**h5
    for c_ in nest[Dl]["compositions"]:
        w = block_word(c_); x1 = run(w, x0)
        disp = c_[0]*D1 + c_[1]*D3 + c_[2]*D5
        if x1 is None or tuple(vp(x1, p_) - vp(x0, p_) for p_ in (2, 3, 5)) != tuple(disp): sim_ok = False
rec("V15_displacements", rank2 and sim_ok, {"displacement_vectors_of_labels_1_3_5": [[2,0,0],[4,-1,0],[2,2,-1]], "affinely_independent": bool(rank2), "exact_valuation_check": sim_ok})

# V16. T38 (exploratory): torsion translates of the base point; which of P+kT are heptagons and with what index
base = addp(G1, mul(T85, 5))
tr = {}
for kt in range(7):
    Pt = addp(base, mul(T85, kt))
    if Pt is None: continue
    if Pt[0] <= 0: tr[kt] = {"X": "<=0 (not a heptagon)"}; continue
    Q = Pt if Pt[1] > 0 else neg(Pt)
    e_, S_ = heptagon_edges((1+1/Q[0])/qq, qq)
    tr[kt] = {"X": str(Q[0]), "index": index_lcm(e_)}
rec("V16_torsion_translates_of_the_base_point_(exploratory)", True, tr, status="INFO")

# ------------------------------------------------------------------ optional: T39
if "--t39" in sys.argv:
    exe = os.path.join(HERE, "hs_trap")
    subprocess.run(["gcc", "-O2", "-ftrapv", "-o", exe, os.path.join(HERE, "asci_i_v006_heptagon_search.c"), "-lm"], check=True)
    found = {}
    for Dl in (1848, 2772, 2100, 3150, 2184, 3276, 2886, 3367, 6734, 10101):
        out = subprocess.run([exe, str(Dl), str(Dl)], capture_output=True, text=True, check=True).stdout
        found[Dl] = re.findall(r"PRIM (\d+)", out)
    rec("V17_T39_primitive_index_search", all(not v for v in found.values()), {str(k_): v for k_, v in found.items()})

json.dump(R, open(os.path.join(HERE, "asci_i_v006_verification.json"), "w"), indent=1, default=str)
bad = [k_ for k_, v in R.items() if v["status"] == "FAIL"]
print("ALL PASS" if not bad else "FAIL: " + ", ".join(bad), "(SKIP/INFO entries are not passes)")
