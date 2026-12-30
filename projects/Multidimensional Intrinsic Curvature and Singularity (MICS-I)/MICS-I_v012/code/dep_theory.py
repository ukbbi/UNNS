"""MICS-I version 012: ray bound for the basis-plus-one-direction family and numerical checks of the tube asymptotics."""
import itertools, math
from fractions import Fraction as F
import mpmath as mp
def ray_bound(d):
    """min over index triples (i,j,k), sign choices z=+-1 of 1+|z-D|/(2|d_k|) subject to |z-D|<=|d_k|, zD != 1, after sign normalisation |d|; None if fewer than 3 nonzero entries"""
    a=[abs(x) for x in d]; nz=[i for i,x in enumerate(a) if x>0]
    if len(nz)<3: return None
    best=None
    for k in nz:
        for i,j in itertools.permutations([t for t in nz if t!=k],2):
            if a[i]<a[j]: continue
            D=a[i]-a[j]
            for z in (-1,1):
                if abs(z-D)<=a[k] and z*D!=1:
                    v=1+F(abs(z-D),2*a[k])
                    if best is None or v<best: best=v
    return best
def gauss_K(d,eta):
    """K_ij and data from the logits eta=(eta_1..eta_r,eta_0) (mpmath)"""
    r=len(d); ee=[mp.exp(e) for e in eta]; p=[x/(1+x) for x in ee]; h=[x/(1+x)**2 for x in ee]; s=[(1-x)/(1+x) for x in ee]   # stable at large |eta|
    h0,s0=h[r],s[r]; S=1+h0*sum(mp.mpf(d[k])**2/h[k] for k in range(r))
    return p,h,s,S
def tube_test(d,i,j,k,z,ts=(10,20,40,80),dps=60):
    """x=t u with u_i=1,u_j=-1,u_k=(z-D)/d_k: returns |K_ij|e^{-t}, density e^{+Vt}sqrt(det g) with V=(2+|u_k|)/2"""
    mp.mp.dps=dps; r=len(d); D=d[i]-d[j]; u=[mp.mpf(0)]*r; u[i]=1; u[j]=-1; u[k]=mp.mpf(z-D)/d[k]
    out=[]
    for t in ts:
        eta=[u[m]*t for m in range(r)]; eta.append(sum(d[m]*u[m] for m in range(r))*t)
        p,h,s,S=gauss_K(d,eta); h0,s0=h[r],s[r]
        num=h0*d[i]*d[j]*(s[i]*s[j]-s0*(d[i]*s[j]+d[j]*s[i])); den=4*S*(h[i]*h[j]+h0*(d[i]**2*h[j]+d[j]**2*h[i]))
        K=num/den; det=S
        for m in range(r): det*=h[m]
        V=(2+abs(u[k]))/2
        out.append((t,float(abs(K)*mp.exp(-t)),float(mp.sqrt(det)*mp.exp(V*t)),float(S)))
    return out
if __name__=="__main__":
    for d in ((1,1,1),(1,1,2),(1,2,2),(2,2,2),(1,2,3),(2,3,4),(1,1,3),(1,1,4),(1,1,5),(1,3,3),(2,2,3),(1,3,4),(3,3,3),(1,2,4),(2,2,5)):
        print(d,ray_bound(d))

# ---- pair tubes (version 012): a ray supported on two coordinates of d keeps the three-segment exponent
import compose as _K
def pair_bound(d):
    """min over pairs of nonzero entries of the three-segment exponent q(|d_i|,|d_k|) (None if every pair is regular)"""
    a=[abs(x) for x in d if x]; best=None
    for i in range(len(a)):
        for k in range(i+1,len(a)):
            q=_K.Qformula(a[i],a[k])
            if q is not None and (best is None or q<best): best=q
    return best
def beta_star(d):
    v=[x for x in (ray_bound(d),pair_bound(d)) if x is not None]
    return min(v) if v else None
def ray_test(d,u,rho,V,i,j,ts=(10,20,40,80),dps=60):
    """x=t u: |K_ij| e^{-rho t} and sqrt(det g) e^{V t} (both should converge to positive constants)"""
    mp.mp.dps=dps; r=len(d); out=[]
    for t in ts:
        eta=[mp.mpf(u[m])*t for m in range(r)]; eta.append(sum(d[m]*mp.mpf(u[m]) for m in range(r))*t)
        p,h,s,S=gauss_K(d,eta); h0,s0=h[r],s[r]
        num=h0*d[i]*d[j]*(s[i]*s[j]-s0*(d[i]*s[j]+d[j]*s[i])); den=4*S*(h[i]*h[j]+h0*(d[i]**2*h[j]+d[j]**2*h[i]))
        det=S
        for m in range(r): det*=h[m]
        out.append((t,float(abs(num/den)*mp.exp(-rho*t)),float(mp.sqrt(det)*mp.exp(V*t))))
    return out
