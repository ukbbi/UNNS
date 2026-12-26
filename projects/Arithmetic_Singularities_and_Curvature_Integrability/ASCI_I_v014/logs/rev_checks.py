# Checks of the final review of v013: (1) hexagon gauge and A0=22/9, J=11/90; (2) rho<=delta_* with collinear triples; (3) weight independence in general position.
import numpy as np, itertools, random, math
from fractions import Fraction as F
from scipy import integrate
rng=np.random.default_rng(1)
# (1a) N(u,v)=h(u)+h(v), h=(|u1|+|u2|+|u1+u2|)/2 versus v013 definition
def Nold(u,v):
    m1=-np.minimum(u[:,0],0)-np.minimum(v[:,0],0); m2=-np.minimum(u[:,1],0)-np.minimum(v[:,1],0)
    s=u.sum(1); t=v.sum(1); M3=np.maximum.reduce([np.zeros(len(u)),s,t,s+t]); return m1+m2+M3
h=lambda u:(abs(u[:,0])+abs(u[:,1])+abs(u.sum(1)))/2
u=rng.normal(size=(10**6,2)); v=rng.normal(size=(10**6,2))
print("max |N_old-(h(u)+h(v))| =",np.abs(Nold(u,v)-h(u)-h(v)).max())
# (1b) inner integral formula: int_H |det(u,v)| dv for u in the triangle sector, by exact polygon clipping
def poly_int_absdet(u,verts):
    # integrate |det(u,v)| over polygon with given vertices (ccw), splitting by the line through 0 with direction u
    def clip(poly,keep_pos):
        out=[];n=len(poly)
        f=lambda p:(u[0]*p[1]-u[1]*p[0])*(1 if keep_pos else -1)
        for i in range(n):
            a,b=poly[i],poly[(i+1)%n];fa,fb=f(a),f(b)
            if fa>=0: out.append(a)
            if (fa>0 and fb<0) or (fa<0 and fb>0):
                tt=fa/(fa-fb); out.append((a[0]+tt*(b[0]-a[0]),a[1]+tt*(b[1]-a[1])))
        return out
    tot=0
    for sgn in (True,False):
        P=clip(verts,sgn)
        if len(P)<3: continue
        # integral of linear function g over polygon = area*g(centroid)
        A=0;cx=0;cy=0
        for i in range(len(P)):
            x0,y0=P[i];x1,y1=P[(i+1)%len(P)];c=x0*y1-x1*y0;A+=c;cx+=(x0+x1)*c;cy+=(y0+y1)*c
        A/=2
        if abs(A)<1e-16: continue
        cx/=6*A;cy/=6*A
        tot+=abs(A)*abs(u[0]*cy-u[1]*cx)
    return tot
Hv=[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]
worst=0
for _ in range(2000):
    x,y=rng.random(2)
    if x+y>1: x,y=1-x,1-y
    w=poly_int_absdet((x,y),Hv); f=x+y+(x*x+y*y)/(3*(x+y)); worst=max(worst,abs(w-f))
print("max error of inner formula:",worst)
val,err=integrate.dblquad(lambda y,x:x+y+(x*x+y*y)/(3*(x+y)),0,1,0,lambda x:1-x)
print("int over triangle =",val,"11/27 =",11/27,"A0 =",6*val,"22/9 =",22/9,"J=A0/20 =",6*val/20,"11/90 =",11/90)
# (1c) direct MC of A0 over uniform H x H (area 3)
def sample_H(n):
    # H = union of 6 unit triangles; sample uniformly via parallelogram [0,1]^2 trick in lattice basis: H={|u1|,|u2|,|u1+u2|<=... } rejection from box
    pts=rng.uniform(-1,1,(4*n,2)); pts=pts[h(pts)<=1]; return pts[:n]
a=sample_H(4*10**6); b=sample_H(4*10**6); n=min(len(a),len(b)); a=a[:n]; b=b[:n]
d=np.abs(a[:,0]*b[:,1]-a[:,1]*b[:,0]); print("A0 MC =",9*d.mean(),"+-",9*d.std()/math.sqrt(n),"(22/9=%.5f)"%(22/9))
# (2) rho <= delta_* for label sets with collinear triples (circuits with Pi_J != 0 only)
def cross(o,a,b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
def facets(pts):
    n=len(pts);fac=[]
    for i in range(n):
        for j in range(n):
            if i==j: continue
            s=[cross(pts[i],pts[j],pts[k]) for k in range(n)]
            if all(x>=0 for x in s) and any(x>0 for x in s):
                I=frozenset(k for k in range(n) if s[k]==0)
                if I not in fac: fac.append(I)
    return fac
def rho_delta(pts,u):
    n=len(pts); s=[u[0]*p[0]+u[1]*p[1] for p in pts]
    tri=[T for T in itertools.combinations(range(n),3) if cross(pts[T[0]],pts[T[1]],pts[T[2]])!=0]
    hB=max(sum(s[i] for i in T) for T in tri)
    circ=[J for J in itertools.combinations(range(n),4) if all(cross(pts[a],pts[b],pts[c])!=0 for a,b,c in itertools.combinations(J,3))]
    hQ=max(sum(s[i] for i in J) for J in circ) if circ else None
    hP=max(s)
    if hQ is None: return None
    rho=hQ+2*hP-2*hB
    fac=facets(pts); top=max(s)
    delta=max(top-max([s[k] for k in range(n) if k not in G] or [top]) for G in fac)
    return rho,delta
random.seed(5);bad=0;tested=0;col=0
for _ in range(3000):
    n=random.choice([5,6,7]); R=random.choice([2,3,4])
    pts=list({(random.randint(0,R),random.randint(0,R)) for _ in range(n)})
    if len(pts)<5: continue
    if all(cross(pts[0],pts[1],p)==0 for p in pts): continue
    if any(cross(*T)==0 for T in itertools.combinations(pts,3)): col+=1
    for _ in range(6):
        u=(random.uniform(-1,1),random.uniform(-1,1))
        r=rho_delta(pts,u)
        if r is None: continue
        tested+=1
        if r[0]>r[1]+1e-9: bad+=1;print("VIOLATION",pts,u,r)
print("rho<=delta_* tests:",tested,"violations:",bad,"(sets with collinear triples:",col,")")
# (3) general position: rho(u)=s(1)-s(2)-s(3)+s(4) of the top four levels (descending), no weights involved
random.seed(8);bad=0;tested=0
for _ in range(3000):
    n=random.choice([5,6,7]); pts=list({(random.randint(0,6),random.randint(0,6)) for _ in range(n)})
    if len(pts)<5 or any(cross(*T)==0 for T in itertools.combinations(pts,3)): continue
    for _ in range(4):
        u=(random.uniform(-1,1),random.uniform(-1,1)); r=rho_delta(pts,u)
        s=sorted([u[0]*p[0]+u[1]*p[1] for p in pts],reverse=True); top4=s[0]-s[1]-s[2]+s[3]
        tested+=1; bad+=abs(r[0]-top4)>1e-9
print("general position: rho = top-four formula in",tested-bad,"of",tested)
