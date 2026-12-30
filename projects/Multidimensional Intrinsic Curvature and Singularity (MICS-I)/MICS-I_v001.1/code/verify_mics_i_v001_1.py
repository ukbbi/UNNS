"""Checks of the statements of MICS-I, version 001.1.  Deterministic; writes verify_mics_i_v001_1.json.

Exact checks use rational arithmetic; numerical checks use mpmath at 60-120 digits.
Run:  python3 verify_mics_i_v001_1.py            (about five minutes on two cores)
"""
import itertools, json, math, random, sys, time
from fractions import Fraction as F
import numpy as np, mpmath as mp
from scipy.optimize import linprog
from mics_core import *
from exponents import *

RES = {}; T0 = time.time()
def record(name, ok, **data):
    RES[name] = dict(passed=bool(ok), **data)
    print(f"[{time.time()-T0:6.1f}s] {name}: {'pass' if ok else 'FAIL'} {data}", flush=True)

def rand_W(r, m, R=3):
    while True:
        W = list({tuple(random.randint(-R, R) for _ in range(r)) for _ in range(m)})
        if len(W) == m and affine_rank(W, list(range(m))) == r: return W
def ev(M): 
    E = mp.eigsy((M + M.T) / 2, eigvals_only=True); return sorted(E[i] for i in range(M.rows))
def S(x): return str(x)

# V01 integer labels: no displacement vector lies in the convex hull of the others ------------
def v01():
    P = [2,3,5,7,11,13,17,19,23,29,31,37,41]; lim = 2_000_000
    sm = {1: [0] * len(P)}
    for i, p in enumerate(P):
        for n, v in list(sm.items()):
            m = n; k = 0
            while m * p <= lim + 1:
                m *= p; k += 1; w = v[:]; w[i] += k; sm[m] = w
    labs = sorted(n for n in sm if n + 1 in sm)
    D = np.array([[2*a - b for a, b in zip(sm[n+1], sm[n])] for n in labs], float)
    rng = np.random.default_rng(1); ext = np.zeros(len(labs), bool)
    for _ in range(400):
        top = np.argmax(rng.standard_normal((4000, len(P))) @ D.T, 1); ext[top] = True
    inner = []
    for i in np.where(~ext)[0]:
        A = np.vstack([np.delete(D, i, 0).T, np.ones(len(labs) - 1)])
        r = linprog(np.zeros(len(labs) - 1), A_eq=A, b_eq=np.append(D[i], 1), method="highs-ds")
        if r.status != 2: inner.append(labs[i])
    record("V01_convex_position", not inner, labels=len(labs), largest_label=max(labs), primes_up_to=41,
           non_extreme=len(inner))
    ex = (F(5,4)**2 == F(25,24) * F(3,2))
    record("V01b_exponent_one_counterexample", ex, identity="(5/4)^2 = (25/24)(3/2)")

# V02 uniform bound |R - 1/4| <= C / lambda_{r-1} -------------------------------------------
def v02():
    mp.mp.dps = 120; random.seed(11); table = {}
    for r, m in ((2,5),(2,7),(3,6),(3,8),(4,7)):
        cfg = [(rand_W(r, m), [random.randint(1, 9) for _ in range(m)]) for _ in range(8)]
        dirs = [[[random.gauss(0, 1) for _ in range(r)] for _ in range(15)] for _ in cfg]
        out = []
        for T in (3, 10, 30):
            worst = mp.mpf(0)
            for (W, k), ds in zip(cfg, dirs):
                for d in ds:
                    nd = sum(x*x for x in d) ** .5
                    p = law(W, k, [mp.mpf(T*x/nd) for x in d]); R, pairs, _ = curvature_operator(W, p)
                    _, lam = levels(W, p)
                    worst = max(worst, opnorm(R - mp.eye(len(pairs))/4) * lam[r-1])
            out.append(float(worst))
        table[f"rank{r}_labels{m}"] = out
    record("V02_uniform_bound", all(max(v) < 50 for v in table.values()), max_norm_times_lambda=table,
           theta_norms=[3,10,30])

# V03 exact component identity for one relation ----------------------------------------------
def v03():
    mp.mp.dps = 120; random.seed(5); worst = mp.mpf(0); mf = lambda x: mp.mpf(x.numerator)/x.denominator
    for _ in range(40):
        r = random.choice((2,3,4)); W = rand_W(r, r+2)
        p = law(W, [random.randint(1,4) for _ in W], [mp.mpf(random.uniform(-6,6)) for _ in range(r)])
        B, lam = levels(W, p); y = [j for j in range(len(W)) if j not in B][0]; e = lagrange(W, B)
        rows = [[W[B[l]][k] - W[B[0]][k] for k in range(r)] for l in range(1, r+1)]
        U = [[mf(x[0]) / mp.sqrt(lam[k+1]) for x in solve(rows, [[int(l == k)] for l in range(r)])] for k in range(r)]
        g, T = moments(W, p); gi = g**-1
        m = [[e[k+1][y]*e[l+1][y] - (e[k+1][y] if k == l else 0) for l in range(r)] for k in range(r)]
        G = 1 + sum(mf(e[k][y])**2 * p[y]/lam[k] for k in range(r+1))
        T3 = {(x,z,q): mp.fsum(U[x][i]*U[z][j]*T[i,j,q] for i in range(r) for j in range(r))
              for x in range(r) for z in range(r) for q in range(r)}
        gh = [[mp.fsum(U[x][i]*U[z][j]*g[i,j] for i in range(r) for j in range(r)) for z in range(r)] for x in range(r)]
        for k, l in itertools.combinations(range(r), 2):
            for a, b in itertools.combinations(range(r), 2):
                Rv = -mp.fsum(gi[s,t]*(T3[k,a,s]*T3[l,b,t] - T3[k,b,s]*T3[l,a,t]) for s in range(r) for t in range(r))/4
                lhs = Rv - (gh[k][a]*gh[l][b] - gh[k][b]*gh[l][a])/4
                rhs = p[y]/(4*G*mp.sqrt(lam[k+1]*lam[l+1]*lam[a+1]*lam[b+1])) * mf(m[k][a]*m[l][b] - m[k][b]*m[l][a])
                worst = max(worst, abs(lhs-rhs)/(abs(rhs)+1))
    record("V03_component_identity", worst < 1e-60, max_relative_error=float(worst), configurations=40)

# V04/V05 two-level theorem and growth formula against the arrangement enumeration ------------
def v04():
    out = []; bad2 = badg = badq = 0
    for r, m, N, R_, seed in ((2,4,600,2,1),(3,5,800,2,2),(3,5,400,20,3),(3,6,150,2,8),(4,6,200,1,4),
                              (4,6,150,9,5),(5,7,60,2,6)):
        random.seed(seed)
        for _ in range(N):
            W = rand_W(r, m, R_) if m == r+2 else None
            if W is None:      # one relation and more labels than r+2 cannot occur: use a pyramid
                base = rand_W(r-1, r+1, R_); W = [w + (0,) for w in base] + [(0,)*(r-1) + (1,)]
            s = RankOne(W); q, G = s.exponents()[:2]
            bad2 += (q, G) != two_level(s)
            a = [int(x) for x in s.a]; supp = sum(x != 0 for x in a)
            if r >= 3 and supp >= 4: badg += G != gamma_formula(a)
            if r >= 3 and supp == r+2: badq += q != q_from_relation(a)
        out.append([r, m, N, R_])
    record("V04_two_level_theorem", bad2 == 0, disagreements=bad2, samples=out)
    record("V05_growth_formula", badg == 0, disagreements=badg)
    record("V05b_threshold_from_relation", badq == 0, disagreements=badq)

# V06 four-label lemma, exhaustive ------------------------------------------------------------
def v06():
    rows = []; bad = 0
    for m, R in ((5,12),(6,9),(7,7),(8,6),(9,5),(10,4),(12,3)):
        vals = [x for x in range(-R, R+1) if x]; n = exc = 0
        for c in itertools.combinations_with_replacement(vals, m):
            if sum(c): continue
            n += 1; e = exceptional(c); exc += e; bad += four_label_witness(c) == e
        rows.append(dict(labels=m, bound=R, relations=n, exceptional=exc))
    record("V06_four_label_lemma", bad == 0, counterexamples=bad, tables=rows)

# V07 thresholds over small relations ---------------------------------------------------------
def v07():
    rows = []; ok = True
    for m, R in ((5,14),(6,7),(7,6),(8,4),(9,3)):
        vals = [x for x in range(-R, R+1) if x]; n = 0; best = {}
        for c in itertools.combinations_with_replacement(vals, m):
            if sum(c) or math.gcd(*c) != 1 or tuple(sorted(-x for x in c)) < c: continue
            q = q_from_relation(c); n += 1
            ok &= (q == F(7,4)) if exceptional(c) else (1 < q <= F(3,2))
            pos = sum(x > 0 for x in c); key = f"({min(pos,m-pos)},{max(pos,m-pos)})"
            if key not in best or q > best[key]: best[key] = q
        rows.append(dict(labels=m, bound=R, circuits=n, largest={k: S(v) for k, v in sorted(best.items())}))
    record("V07_threshold_bounds", ok, tables=rows)
    fam = {}
    for r in range(3, 8):
        fam[f"centroid_rank{r}"] = S(q_from_relation([r+1] + [-1]*(r+1)))
    for k in (3,4,5): fam[f"balanced_{k}"] = S(q_from_relation([1]*k + [-1]*k))
    for k in (2,3): fam[f"exceptional_{k}"] = S(q_from_relation([2]*k + [-1]*(2*k)))
    fam["rank5_(2,2,2,-3,-1,-1,-1)"] = S(q_from_relation([2,2,2,-3,-1,-1,-1]))
    ok = (all(F(fam[f"centroid_rank{r}"]) == 1 + F(3, 2*(r+1)) for r in range(3,8))
          and all(fam[f"balanced_{k}"] == "3/2" for k in (3,4,5))
          and all(fam[f"exceptional_{k}"] == "7/4" for k in (2,3)) and fam["rank5_(2,2,2,-3,-1,-1,-1)"] == "3/2")
    record("V07b_named_families", ok, values=fam)

# V08 integer alphabets -----------------------------------------------------------------------
PR = (2,3,5,7)
def v08():
    want = {(3,4,5,6,7,8): ("19/18","5"), (1,4,5,6,7,8): ("13/12","45/14"),
            (1,5,7,9,20,125): ("7/4","8/3"), (1,2,5,7,8,35): ("3/2","2"), (1,2,3,4,5): ("11/10","2"),
            (1,2,3,5,8): ("5/4","2")}
    ok = True; out = {}
    for T, (qw, gw) in want.items():
        D = [displacement(N, (2,3,5,7)) for N in T]; W = lattice_coordinates(D); s = RankOne(W)
        q, G = s.exponents()[:2]; out[S(T)] = dict(relation=[int(x) for x in s.a], q=S(q), gamma=S(G))
        ok &= S(q) == qw and S(G) == gw
    record("V08_integer_examples", ok, values=out)
    labs = [N for N in range(1, 20001) if all(p in PR for p in factor(N*(N+1)))]
    D = {N: displacement(N, PR) for N in labs}; n = above = 0; gmax = F(0); arg = None; both = True
    for T in itertools.combinations(labs, 6):
        W = [tuple(D[N]) for N in T]
        if affine_rank(W, list(range(6))) < 4: continue
        a = [int(x) for x in relations(W)[0]]
        if any(x == 0 for x in a): continue
        n += 1; pos = sum(x > 0 for x in a); both &= 2 <= pos <= 4
        G = gamma_formula(a); above += G > 2
        if G > gmax: gmax, arg = G, T
    record("V08b_six_label_integer_circuits", both, labels=len(labs), circuits=n, gamma_above_two=above,
           largest_gamma=S(gmax), attained_by=list(arg), every_sign_class_at_least_two=both)

# V09 growth of the curvature norm along the extremal ray for {3,...,8} -------------------------
def v09():
    mp.mp.dps = 120
    T = (3,4,5,6,7,8); W = [tuple(displacement(N, PR)) for N in T]; d = [2,5,0,5,5,2]
    rows = [[W[i][k]-W[2][k] for k in range(4)] for i in (0,1,3,4)]
    u = [x[0] for x in solve(rows, [[-(d[i]-d[2])] for i in (0,1,3,4)])]
    h = [sum(u[k]*w[k] for k in range(4)) for w in W]; assert [max(h)-x for x in h] == d
    fac = facets(W); prev = None; slopes = []
    for t in (4,8,16,32,48):
        p = law(W, [1]*6, [t*mp.mpf(x.numerator)/x.denominator for x in u])
        R, pairs, _ = curvature_operator(W, p)
        cur = (mp.log(opnorm(R-mp.eye(len(pairs))/4)),
               -mp.log(mp.sqrt(min(mp.fsum(p[j] for j in range(6) if j not in G) for G in fac))))
        if prev: slopes.append(float((cur[0]-prev[0])/(cur[1]-prev[1])))
        prev = cur
    record("V09_growth_exponent_five", abs(slopes[-1]-5) < 1e-8, local_exponents=slopes)

# V10 duality, signature, joins ----------------------------------------------------------------
def v10():
    mp.mp.dps = 100; random.seed(9); w = [mp.mpf(0)]*4; sig = 0; tol = mp.mpf(10)**-50
    for _ in range(40):
        r = random.choice((2,3,3,4)); W = rand_W(r, r+2); a = [int(x) for x in relations(W)[0]]
        kap = [mp.mpf(random.randint(1,5)) for _ in W]; th = [mp.mpf(random.uniform(-2,2)) for _ in range(r)]
        p = law(W, kap, th); R, pairs, g = curvature_operator(W, p)
        M = mp.matrix([[sum(a[i]*W[i][k]*W[i][l] for i in range(len(W))) for l in range(r)] for k in range(r)])
        Sa = mp.fsum(a[i]**2/p[i] for i in range(len(W))); Li = mp.cholesky(g)**-1
        kap_ = ev(Li*M*Li.T/(2*mp.sqrt(Sa))); e = ev(R - mp.eye(len(pairs))/4)
        pred = sorted(kap_[i]*kap_[j] for i, j in pairs); sc = 1+max(abs(x) for x in e)
        w[0] = max(w[0], max(abs(x-y) for x, y in zip(e, pred))/sc)
        n1 = sum(x > 0 for x in a); n2 = sum(x < 0 for x in a)
        sig += (sum(x > tol for x in kap_), sum(x < -tol for x in kap_)) not in ((n1-1,n2-1),(n2-1,n1-1))
        if all(a):
            W2 = [tuple(-c for c in v) for v in W]; q = law(W2, [a[i]**2/kap[i] for i in range(len(W))], th)
            w[1] = max(w[1], max(abs(q[i]-a[i]**2/p[i]/Sa) for i in range(len(W))))
            R2, _, g2 = curvature_operator(W2, q); Dm = g2 - M*g**-1*M/Sa
            w[2] = max(w[2], max(abs(Dm[i,j]) for i in range(r) for j in range(r)))
            e2 = ev(R2 - mp.eye(len(pairs))/4)
            pr = sorted(1/(16*x) for x in e if abs(x) > tol)
            if len(pr) == len(pairs): w[3] = max(w[3], max(abs(x-y)/(1+abs(x)) for x, y in zip(e2, pr)))
    record("V10_duality_and_signature", max(w) < 1e-40 and sig == 0, max_errors=[float(x) for x in w],
           signature_mismatches=sig)
    worst = mp.mpf(0)
    for _ in range(20):
        r1 = random.choice((2,2,3)); r2 = random.choice((0,1,2)); W1 = rand_W(r1, r1+2)
        W2 = [()] if r2 == 0 else rand_W(r2, r2+random.choice((1,2)))
        W = [v+(0,)*r2+(0,) for v in W1] + [(0,)*r1+v+(1,) for v in W2]; r = r1+r2+1
        p = law(W, [1]*len(W), [mp.mpf(random.uniform(-2,2)) for _ in range(r)])
        R, pairs, _ = curvature_operator(W, p); e = ev(R); pred = []
        for Wf, lo, hi in ((W1,0,len(W1)), (W2,len(W1),len(W))):
            if len(Wf[0]) < 2: continue
            mass = mp.fsum(p[lo:hi]); Rf, _, _ = curvature_operator(Wf, [x/mass for x in p[lo:hi]])
            pred += [mp.mpf(1)/4 + (x-mp.mpf(1)/4)/mass for x in ev(Rf)]
        pred = sorted(pred + [mp.mpf(1)/4]*(len(pairs)-len(pred)))
        worst = max(worst, max(abs(x-y)/(1+abs(x)) for x, y in zip(e, pred)))
    record("V10b_join_spectrum", worst < 1e-40, max_relative_error=float(worst))

# V11 closed form of one sectional curvature of the family {0, N e_i, (1,1,1)} -----------------
def v11():
    mp.mp.dps = 80; worst = mp.mpf(0)
    for N in (4,5,9):
        W = [(0,0,0),(N,0,0),(0,N,0),(0,0,N),(1,1,1)]
        for t in (1,7,23):
            s = mp.e**-t; y = s**(mp.mpf(N)/3)
            K = mp.mpf(1)/4 + (1+3*y+s)/(4*y*(3+(N-3)**2*y+N**2*y/s))
            p = law(W, [1]*5, [-mp.mpf(t)/3]*3); g, T = moments(W, p); gi = g**-1
            u = [1,-1,0]; v = [1,1,-2]
            def c(a,b): return [mp.fsum(a[i]*b[j]*T[i,j,q] for i in range(3) for j in range(3)) for q in range(3)]
            def pair(x,y_): return mp.fsum(x[i]*gi[i,j]*y_[j] for i in range(3) for j in range(3))
            ip = lambda a,b: mp.fsum(a[i]*g[i,j]*b[j] for i in range(3) for j in range(3))
            num = -(pair(c(u,u),c(v,v)) - pair(c(u,v),c(v,u)))/4
            Kd = num/(ip(u,u)*ip(v,v)-ip(u,v)**2)
            worst = max(worst, abs(K-Kd)/abs(K))
    record("V11_closed_form", worst < 1e-30, max_relative_error=float(worst), N=[4,5,9], t=[1,7,23])

# V12 tail law of a pyramid over a flat square (apex independent) ----------------------------
def v12():
    mp.mp.dps = 50; random.seed(12); W = [(0,0,0),(1,0,0),(0,1,0),(1,1,0),(0,0,1)]; e1 = e2 = mp.mpf(0)
    for _ in range(25):
        th = [mp.mpf(random.uniform(-3, 3)) for _ in range(3)]
        p = law(W, [1]*5, th); t = p[4]; R, pairs, g = curvature_operator(W, p)
        for i in range(R.rows): R[i,i] -= mp.mpf(1)/4
        e1 = max(e1, abs(opnorm(R) - 1/(4*(1-t))))
        base = mp.mpf(1)
        for a in th[:2]: s = 1/(1+mp.e**-a); base *= s*(1-s)
        e2 = max(e2, abs(mp.det(g) - t*(1-t)**3*base))
    tail = lambda s: mp.pi**2 * mp.quad(lambda x: mp.sqrt(x/(1-x)), [0, min(1/(4*s), 1)])
    lim = [tail(mp.mpf(10)**k) * mp.mpf(10)**(1.5*k) for k in (4, 6, 8)]
    ok = e1 < 1e-35 and e2 < 1e-35 and abs(lim[-1] - mp.pi**2/12) < 1e-6 and abs(tail(mp.mpf(1)/4) - mp.pi**3/2) < 1e-20
    record("V12_flat_square_pyramid_tail", ok, norm_error=float(e1), volume_element_error=float(e2),
           scaled_tail=[float(x) for x in lim], pi2_over_12=float(mp.pi**2/12))

for f in (v01, v02, v03, v04, v06, v07, v08, v09, v10, v11, v12): f()
RES["summary"] = dict(all_passed=all(v["passed"] for v in RES.values()), seconds=round(time.time()-T0))
json.dump(RES, open("verify_mics_i_v001_1.json", "w"), indent=1)
print(RES["summary"])
