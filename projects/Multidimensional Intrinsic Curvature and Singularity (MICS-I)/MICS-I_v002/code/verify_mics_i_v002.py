"""Checks of the statements of MICS-I version 002.  Run:  python3 verify_mics_i_v002.py"""
import itertools, json, random, sys, time
from fractions import Fraction as F
from multiprocessing import Pool
from mpmath import mp, mpf
from mics2_core import Config, rank, det
from labels import points, fac
from numeric import Qnorm, coordinates, norm_in, slope, primitive
from mics_core import RankOne, law, relations

RESULTS={}
def report(name,ok,**info):
    RESULTS[name]=dict(status="PASS" if ok else "FAIL",**info)
    print(f"{name:34s} {'PASS' if ok else 'FAIL'}  {info}",flush=True)

def random_config(rng,ranks=(2,3,3,4),extra=(1,2,3),his=(1,2,3,6),weights=None):
    while True:
        r=rng.choice(ranks); l=rng.choice(extra); m=r+1+l; hi=rng.choice(his)
        if (hi+1)**r<m: continue
        W=[]
        while len(W)<m:
            w=[rng.randint(0,hi) for _ in range(r)]
            if w not in W: W.append(w)
        if rank([[1]+w for w in W])<r+1: continue
        k=None if weights is None else [rng.randint(1,weights) for _ in range(m)]
        return Config(W,k)

# ---- 1. circuit expansion and pyramid decomposition -------------------------------------
def decomposition():
    mp.dps=60; rng=random.Random(1); e1=e2=e3=mpf(0); lam_ok=True; count=0
    for r,m in ((2,4),(2,6),(3,6),(3,7),(4,8),(3,8)):
        c=random_config(rng,(r,),(m-r-1,),(3,),weights=9)
        W=[[int(x) for x in w] for w in c.W]; k=[int(x) for x in c.k]
        th=[mpf(rng.random()) for _ in range(r)]
        p,g,Q,pairs=coordinates(W,k,th)
        D=mpf(0); DJ={}
        for I in itertools.combinations(range(m),r+1):
            D+=int(det([[1]+W[i] for i in I]))**2*mp.fprod(p[i] for i in I)
        e3=max(e3,abs(D-mp.det(g)))
        total=mp.matrix(Q.rows,Q.cols); circuit=mp.matrix(Q.rows,Q.cols); sumD=mpf(0); bound=mpf(0)
        for J,a in c.J:
            a={j:mpf(int(v.numerator))/int(v.denominator) for j,v in a.items()}
            M=[[mp.fsum(a[j]*W[j][s]*W[j][t] for j in J) for t in range(r)] for s in range(r)]
            pJ=mp.fprod(p[i] for i in J); PJ=mp.fsum(p[i] for i in J)
            Dj=mp.fsum(int(det([[1]+W[i] for i in I]))**2*mp.fprod(p[i] for i in I) for I in itertools.combinations(J,r+1))
            sumD+=Dj
            for x,(s,t) in enumerate(pairs):
                for y,(u,v) in enumerate(pairs):
                    circuit[x,y]+=pJ*(M[s][u]*M[t][v]-M[s][v]*M[t][u])/(4*D)
            _,gJ,QJ,_=coordinates([W[j] for j in J],[k[j] for j in J],th)
            w=PJ*Dj/D; total+=w*QJ
            omega=Dj/(PJ*D); lam_ok&=bool(-mpf(10)**-40<=omega<=1+mpf(10)**-40)
            bound+=omega*norm_in(gJ,QJ,pairs); count+=1
        e1=max(e1,mp.norm(circuit-Q,mp.inf)); e2=max(e2,mp.norm(total-Q,mp.inf))
        e3=max(e3,abs(sumD-(m-r-1)*D))
        lam_ok&=bool(norm_in(g,Q,pairs)<=bound*(1+mpf(10)**-30))
    report("circuit_expansion",e1<1e-45,max_error=mp.nstr(e1,3))
    report("pyramid_decomposition",e2<1e-45 and e3<1e-45,max_error=mp.nstr(e2,3),subfamilies=count)
    report("pointwise_pyramid_inequality",lam_ok)

# ---- 2. single-label bound, sharpness, uniform estimate --------------------------------
def bound_and_sharpness():
    rng=random.Random(7); n=eq=strict=0; viol=0; sharp_fail=0; reg_count=0
    for trial in range(500):
        c=random_config(rng,weights=100000)
        for _ in range(25):
            u=[F(rng.randint(-5,5)) for _ in range(c.r)]
            if not any(u): continue
            a=c.rho(u)
            if a is None: continue
            b=c.Phi(u); n+=1; viol+=a>b; eq+=a==b; strict+=a<b
            if b>0 and c.regular_maximiser(u): reg_count+=1; sharp_fail+=a!=b
    report("single_label_upper_bound",viol==0,directions=n,equal=eq,strict=strict)
    report("sharpness_for_regular_maximiser",sharp_fail==0,directions=reg_count)

def uniform():
    mp.dps=250; rng=random.Random(3); worst=0.0
    for trial in range(60):
        c=random_config(rng,(2,3,4),(2,3),(2,3),weights=5)
        W=[[int(x) for x in w] for w in c.W]; k=[int(x) for x in c.k]
        base=[rng.uniform(-1,1) for _ in range(c.r)]
        for scale in (3,8,20,40):
            th=[mpf(b)*scale for b in base]
            val=Qnorm(W,k,th)*mp.e**(-float_phi(c,th))
            worst=max(worst,float(val))
    report("uniform_estimate_constant",worst<1e3,sup_of_norm_times_exp_minus_Phi=round(worst,3))

def float_phi(c,th):
    u=[F(int(mp.floor(t*10**12)),10**12) for t in th]
    p=law([[int(x) for x in w] for w in c.W],[int(x) for x in c.k],th)
    return float(c.Phi(u))

# ---- 3. version 001 exponents recovered --------------------------------------------------
def recover_v001():
    ex={(3,4,5,6,7,8):(F(19,18),F(5)),(1,5,7,9,20,125):(F(7,4),F(8,3)),(1,2,5,7,8,35):(F(3,2),F(2)),
        (1,2,3,4,5):(F(11,10),F(2)),(1,2,3,5,8):(F(5,4),F(2))}
    ok=all(Config(points(list(L))).exponents()[:2]==v for L,v in ex.items())
    report("five_integer_examples",ok)
    rng=random.Random(5); n=0; bad=0
    while n<150:
        c=random_config(rng,(2,3,3,4),(1,),(1,2,3,4))
        W=[[int(x) for x in w] for w in c.W]
        old=RankOne(W).exponents()[:2]; new=c.exponents()[:2]
        n+=1; bad+=old!=new
    report("one_relation_code_agreement",bad==0,circuits=n)

# ---- 4. exponents from the definition on extremal rays -----------------------------------
MULTI={"1,2,3,4,5,8":points([1,2,3,4,5,8]),"1,2,3,4,5,8,9":points([1,2,3,4,5,8,9]),
       "1,2,3,5,8,9,15,24":points([1,2,3,5,8,9,15,24]),"ten 5-smooth labels":points([1,2,3,4,5,8,9,15,24,80])}
def slopes():
    out={}; ok=True
    for name,W in MULTI.items():
        c=Config(W); q,G,uq,uG=c.exponents(); row=dict(q_star=str(q),Gamma=str(G))
        for tag,u in (("q",uq),("G",uG)):
            v=primitive(u); uu=[F(x) for x in v]
            z=[0.137*(i+1)*(-1)**i for i in range(c.r)]
            s=slope(c.W,c.k,v,z); rho=c.rho(uu)
            row["slope_"+tag]=round(s,8); row["rho_"+tag]=str(rho); ok&=abs(s-float(rho))<1e-4
        out[name]=row
    report("slopes_on_extremal_rays",ok,**{"cases":out})

# ---- 5. reduction to pyramids ------------------------------------------------------------
def reduction():
    rng=random.Random(9); n=0; bad=0; strict=0
    while n<150:
        c=random_config(rng,(2,3,3),(2,3),(1,2,3),weights=50)
        q=c.exponents()[0]
        qs=[c.pyramid(J).exponents()[0] for J,_ in c.J]
        qs=[x for x in qs if x is not None]
        m=min(qs) if qs else None
        n+=1
        if q is not None: bad+=(m is None or q<m or q<=1); strict+=(m is not None and q>m)
        else: strict+=m is not None
    report("threshold_reduction",bad==0,configurations=n,strictly_above_minimum=strict)

# ---- 6. weights can change the exponents -------------------------------------------------
EIGHT=[[0,0,0],[0,0,1],[0,1,0],[0,1,1],[1,0,0],[1,0,1],[2,0,0],[2,0,1]]
GEN=[3,7,11,2,13,5,17,19]
def cancellation():
    a=Config(EIGHT); b=Config(EIGHT,GEN); u=[F(0),F(1),F(0)]
    ea,eb=a.exponents()[:2],b.exponents()[:2]
    s1=slope(EIGHT,[1]*8,[0,1,0],[0.21,-0.13,0.34]); s2=slope(EIGHT,GEN,[0,1,0],[0.21,-0.13,0.34])
    ok=(ea==(None,0) and eb==(2,1) and a.rho(u)==0 and b.rho(u)==F(1,2) and abs(s1)<1e-4 and abs(s2-0.5)<1e-4)
    prod=[x*z for x in (3,7,11,2) for z in (5,13)]          # weights of product form
    ep=Config(EIGHT,prod).exponents()[:2]; ok&=ep==(None,0)
    report("weight_cancellation_example",ok,product_weights=[str(ep[0]),str(ep[1])],unit=[str(ea[0]),str(ea[1])],generic=[str(eb[0]),str(eb[1])],slopes=[round(s1,6),round(s2,6)])

# ---- 7. a pyramid not built on the most probable basis -----------------------------------
PLANE=[[3,2],[1,0],[0,2],[1,1],[1,2]]
def nonfundamental():
    c=Config(PLANE); u=[F(2),F(1)]
    d=c.data(u)[2]; B=c.data(u)[3]
    ranks=[]
    for y in range(c.m):
        if y not in B:
            J=sorted(B+[y]); a=dict(c.J).get(tuple(J)); ranks.append(sum(1 for v in a.values() if v)-2)
    rho=c.rho(u); s=slope(PLANE,[1]*5,[2,1],[0.3,-0.2])
    ok=max(ranks)==1 and rho>0 and abs(s-float(rho))<1e-4
    q,G=c.exponents()[:2]
    report("non_fundamental_pyramid",ok,basis=[PLANE[b] for b in B],rho=str(rho),slope=round(s,6),Phi=str(c.Phi(u)),q_star=str(q),Gamma=str(G))

# ---- 8. constant curvature 1/4 ------------------------------------------------------------
def constant_curvature():
    mp.dps=60; rng=random.Random(11); ok=True; nj=nz=0
    joins=[[[0,0,0],[1,0,0],[3,0,0],[0,1,0],[0,0,1],[0,2,-1]],
           [[0,0,0,0],[1,0,0,0],[2,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1],[0,0,3,-2]],
           [[0,0],[2,0],[5,0],[7,0],[0,1]]]
    for W in joins:
        c=Config(W); ok&=c.circuits_rank()==1
        for _ in range(3):
            th=[mpf(rng.uniform(-2,2)) for _ in W[0]]
            ok&=bool(Qnorm(W,[rng.randint(1,9) for _ in W],th)<mpf(10)**-40); nj+=1
    while nz<40:
        c=random_config(rng,(2,3),(1,2),(2,3),weights=9)
        W=[[int(x) for x in w] for w in c.W]
        th=[mpf(rng.uniform(-1,1)) for _ in range(c.r)]
        val=Qnorm(W,[int(x) for x in c.k],th)
        ok&=bool((val<mpf(10)**-40)==(c.circuits_rank()==1)); nz+=1
    report("constant_curvature_classification",ok,join_tests=nj,random_tests=nz)

# ---- 9. faces -------------------------------------------------------------------------------
def facets_regular():
    rng=random.Random(13); n=0; bad=0
    for _ in range(150):
        c=random_config(rng,(2,3,3,4),(2,3),(2,3),weights=20)
        for f in c.facets():
            pts=sorted(f); base=c.W[pts[0]]
            for u in c.rays():
                h,top,d,B=c.data(u)
                if all(d[i]==0 for i in f):
                    r=c.rho(u); n+=1; bad+=(r is not None and r>0)
    report("facet_normals_bounded",bad==0,facet_directions=n)
    import faces
    fc=faces.c; fs=fc.facets()
    table={}
    aff=lambda S: rank([[1]+fc.W[i] for i in S])-1
    edges={A&B for A,B in itertools.combinations(fs,2) if len(A&B)>=2 and aff(A&B)==1}
    for kind,items in (("facet",fs),("edge",edges),("vertex",[{v} for v in range(fc.m)])):
        for G in items:
            rm,q,Gm=faces.local(G)
            table[kind+" "+",".join(str(faces.labs[i]) for i in sorted(G))]=[str(rm),str(q),str(Gm)]
    sing=sum(1 for k,v in table.items() if k.startswith("edge") and v[1]!="None")
    vq=[F(v[1]) for k,v in table.items() if k.startswith("vertex") and v[1]!="None"]
    report("face_table_123458",len(fs)==8 and len(edges)==12 and min(vq)==F(15,14),facets=len(fs),edges=len(edges),singular_edges=sing,table=table)

def codimension_two():
    rng=random.Random(17); n=sing=0; bad=0
    for _ in range(150):
        c=random_config(rng,(2,3,3,4),(1,2),(2,3),weights=1000)
        for u in c.rays():
            h,top,d,B=c.data(u)
            G=[i for i in range(c.m) if d[i]==0]
            if rank([[1]+c.W[i] for i in G])!=c.r-1: continue
            rho=c.rho(u); e=c.frame(B); n+=1
            tr=[k for k,b in enumerate(B[1:]) if d[b]>0]
            if len(tr)!=2: bad+=1; continue
            d1,d2=d[B[1+tr[0]]],d[B[1+tr[1]]]
            cand=[y for y in range(c.m) if y not in B and e[y][tr[0]] and e[y][tr[1]] and d[y]<d1+d2]
            if rho is not None and rho>0: sing+=1; bad+=not cand
            reg=[d1+d2-d[y] for y in cand if e[y][tr[0]]+e[y][tr[1]]!=1]
            if reg and len(reg)==len(cand): bad+=rho!=max(reg)
    report("codimension_two_criterion",bad==0,directions=n,singular=sing)

# ---- 10. products ----------------------------------------------------------------------------
def products():
    P=[[0,0],[3,0],[0,3],[1,0],[0,1]]; W=[p+[z] for p in P for z in (0,1)]
    a=Config(P).exponents()[:2]; b=Config(W).exponents()[:2]
    report("product_with_segment",a[0]==b[0] and a[0] is not None,factor=[str(x) for x in a],product=[str(x) for x in b])

# ---- 11. integer alphabets of rank three -------------------------------------------------------
def _one(S):
    W=points(list(S))
    if len(W[0])!=3: return None
    q,G,_,_=Config(W).exponents()
    return S,q,G
def smooth(P,lim=200000): return [N for N in range(1,lim) if fac(N,P) is not None and fac(N+1,P) is not None]
def alphabets():
    rows={}
    with Pool() as pool:
        for P in ((2,3,5),(2,3,7),(2,3,11),(2,3,13),(2,3,17),(2,3,19)):
            L=smooth(P)
            subs=[S for k in range(5,len(L)+1) for S in itertools.combinations(L,k)]
            res=[r for r in pool.map(_one,subs,chunksize=4) if r]
            qs=[q for _,q,_ in res if q is not None]
            rows[str(P)]=dict(labels=L,full_rank_alphabets=len(res),q_min=str(min(qs)),q_max=str(max(qs)),
                              bounded=sum(1 for _,q,_ in res if q is None),Gamma_values=sorted({str(G) for _,_,G in res}),
                              argmin=[list(S) for S,q,_ in res if q==min(qs)][:2])
    ok=all(set(v["Gamma_values"])<= {"0","2","1"} or max(F(x) for x in v["Gamma_values"])<=2 for v in rows.values())
    ok&=rows["(2, 3, 5)"]["labels"]==[1,2,3,4,5,8,9,15,24,80] and rows["(2, 3, 5)"]["full_rank_alphabets"]==638
    report("rank_three_integer_alphabets",ok,table=rows)

# ---- 12. inverse-square bound in rank three ----------------------------------------------------
def _in_hull(p,pts,r):
    """is p a convex combination of an affinely independent subset of pts (Caratheodory), exactly"""
    for k in range(1,r+2):
        for S in itertools.combinations(pts,k):
            A=[[F(1)]*k+[F(1)]]+[[F(S[j][i]) for j in range(k)]+[F(p[i])] for i in range(r)]
            piv=0
            for c in range(k):
                pr=next((i for i in range(piv,len(A)) if A[i][c]),None)
                if pr is None: break
                A[piv],A[pr]=A[pr],A[piv]; A[piv]=[x/A[piv][c] for x in A[piv]]
                for i in range(len(A)):
                    if i!=piv and A[i][c]: A[i]=[x-A[i][c]*y for x,y in zip(A[i],A[piv])]
                piv+=1
            if piv<k or any(A[i][k] for i in range(k,len(A))): continue
            if all(A[i][k]>=0 for i in range(k)): return True
    return False
def rank_three_bound():
    rng=random.Random(12); done={True:0,False:0}; target={True:150,False:40}
    ratio={True:F(0),False:F(0)}; gam={True:F(0),False:F(0)}
    while done[True]<target[True] or done[False]<target[False]:
        m=rng.randint(5,8)
        W=sorted(set(tuple(rng.randint(0,4) for _ in range(3)) for _ in range(m))); W=[list(w) for w in W]
        if len(W)<5 or rank([[1]+w for w in W])<4: continue
        cvx=all(not _in_hull(w,[v for v in W if v!=w],3) for w in W)
        if done[cvx]>=target[cvx]: continue
        done[cvx]+=1; c=Config(W)
        for u in c.rays():
            _,_,d,B=c.data(u); lv=sorted(d[b] for b in B)
            ratio[cvx]=max(ratio[cvx],F(lv[-2])/c.delta_boundary(u))
        gam[cvx]=max(gam[cvx],c.exponents()[1])
    report("rank_three_inverse_square",ratio[True]<=1 and gam[True]<=2 and gam[False]>2,
           convex_position=dict(configurations=done[True],max_level_ratio=str(ratio[True]),max_Gamma=str(gam[True])),
           not_convex_position=dict(configurations=done[False],max_level_ratio=str(ratio[False]),max_Gamma=str(gam[False])))

# ---- 13. the integer examples are not free joins or products ------------------------------------
def indecomposable():
    ok=True; rows={}
    for S in ([1,2,3,4,5,8],[1,2,3,4,5,8,9],[1,2,3,5,8,9,15,24],[1,2,3,4,5,8,9,15,24,80]):
        W=points(S); c=Config(W); par=list(range(c.m))
        def root(i):
            while par[i]!=i: i=par[i]
            return i
        for J,a in c.J:
            sup=[j for j,v in a.items() if v]
            for j in sup[1:]: par[root(j)]=root(sup[0])
        comps=len({root(i) for i in range(c.m)})
        diffs=[tuple(x-y for x,y in zip(W[i],W[j])) for i,j in itertools.permutations(range(c.m),2)]
        distinct=len(set(diffs))==len(diffs); ok&=comps==1 and distinct
        rows[",".join(map(str,S))]=dict(matroid_components=comps,distinct_differences=distinct)
    report("integer_examples_indecomposable",ok,table=rows)

if __name__=="__main__":
    t=time.time()
    for f in (decomposition,bound_and_sharpness,uniform,recover_v001,slopes,reduction,cancellation,nonfundamental,
              constant_curvature,facets_regular,codimension_two,products,alphabets,rank_three_bound,indecomposable):
        f()
    RESULTS["all_passed"]=all(v["status"]=="PASS" for v in RESULTS.values())
    print("all passed:",RESULTS["all_passed"],"seconds",round(time.time()-t))
    json.dump(RESULTS,open("verify_mics_i_v002.json","w"),indent=1,default=str)
