# Exact check of Gamma_* = max_u 2 rho^+/delta_* for four-label sectors, via rays of the level-tie fan.
import itertools, random, math, json
from fractions import Fraction as F
def cross(o,a,b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
def hull_facets(pts):
    """return list of facets (as frozenset of label indices), each hull edge incl. collinear labels on it"""
    n=len(pts); fac=[]
    for i in range(n):
        for j in range(n):
            if i==j: continue
            # directed edge i->j with all points on left or on the line
            s=[cross(pts[i],pts[j],pts[k]) for k in range(n)]
            if all(x>=0 for x in s) and any(x>0 for x in s):
                I=frozenset(k for k in range(n) if s[k]==0)
                if I not in fac: fac.append(I)
    return fac
def rho4(s):  # four labels, sorted desc
    t=sorted(s,reverse=True); return t[0]-t[1]-t[2]+t[3]
def gamma_dir(pts,fac,u):
    s=[F(u[0])*p[0]+F(u[1])*p[1] for p in pts]
    top=max(s)
    rho=rho4(s)
    if rho<=0: return F(0)
    I={k for k in range(len(pts)) if s[k]==top}
    best=None
    for G in fac:
        if I<=G:
            out=[s[k] for k in range(len(pts)) if k not in G]
            d=top-max(out) if out else None
            if d is not None and (best is None or d>best): best=d
    assert best is not None and best>0
    return 2*rho/best
def Gamma_star(pts):
    fac=hull_facets(pts); n=len(pts); best=F(0)
    rays=set()
    for i in range(n):
        for j in range(i+1,n):
            d=(pts[j][0]-pts[i][0],pts[j][1]-pts[i][1])
            for sg in (1,-1):
                rays.add((sg*(-d[1]),sg*d[0]))
    # generic directions between consecutive rays also (ratio linear fractional -> extremes at rays; add perturbations to be safe)
    ang=sorted(rays,key=lambda r: math.atan2(r[1],r[0]))
    cand=list(ang)
    for k in range(len(ang)):
        a=ang[k]; b=ang[(k+1)%len(ang)]
        cand.append((a[0]/math.hypot(*a)+b[0]/math.hypot(*b), a[1]/math.hypot(*a)+b[1]/math.hypot(*b)))
    for u in cand:
        u=(F(u[0]).limit_denominator(10**6),F(u[1]).limit_denominator(10**6)) if not isinstance(u[0],int) else u
        g=gamma_dir(pts,fac,u)
        if g>best: best=g
    return best
def relation(pts):
    a=[]
    for i in range(4):
        o=[pts[j] for j in range(4) if j!=i]
        d=cross(o[0],o[1],o[2]); a.append((-1)**i*d)
    return a
def predicted(pts):
    a=relation(pts); assert sum(a)==0
    absa=[abs(x) for x in a]
    pos=sum(1 for x in a if x>0)
    if pos in (1,3): return F(2)
    return 2*(1-F(min(absa),max(absa)))
if __name__=="__main__":
    random.seed(20261225)
    n=0;bad=0;stats={'convex':0,'interior':0,'parallelogram':0}
    for trial in range(6000):
        R=random.choice([3,5,8,15])
        pts=[(random.randint(-R,R),random.randint(-R,R)) for _ in range(4)]
        if len(set(pts))<4: continue
        a=relation(pts)
        if 0 in a: continue
        g=Gamma_star(pts); p=predicted(pts)
        n+=1
        pos=sum(1 for x in a if x>0)
        kind='interior' if pos in (1,3) else ('parallelogram' if p==0 else 'convex')
        stats[kind]+=1
        if g!=p: bad+=1; print("MISMATCH",pts,a,g,p)
    print("tested",n,"mismatches",bad,stats)
    # the two v001 examples
    ex1=[(2,0),(-1,0),(0,2),(0,-1)]; ex2=[(-3,0),(1,0),(0,1),(0,-1)]
    for ex in (ex1,ex2): print(ex,relation(ex),Gamma_star(ex),predicted(ex))
