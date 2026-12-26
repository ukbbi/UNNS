"""Build heptagon classes from the admissible pairs (u g v h) of height<=400 (v011 logs/pairs400.txt).
 e0=(1,0), e1=(0,1), v010 Lemma (den) formulas; keep the root(s) giving a closed strictly convex heptagon with e_i^e_{i+1}=1, a_i>0."""
import sys, json
from fractions import Fraction as F
from math import isqrt, gcd
sys.path.insert(0,'code')
import asci_i_v015_lib as L

def frac_sqrt(x):
    x=F(x)
    if x<0: return None
    n,d=x.numerator,x.denominator
    a,b=isqrt(n),isqrt(d)
    return F(a,b) if a*a==n and b*b==d else None

def heptagons(p,q):
    lam=q*(p+1)/(p*(q+1)); A=lam*(p*q-1); B=1-A-p*lam
    Dd=B*B+4*A; r=frac_sqrt(Dd)
    if r is None: return []
    out=[]
    for sg in (1,-1):
        S=(-B+sg*r)/(2*A); T=lam*S
        e=[(F(1),F(0)),(F(0),F(1)),(q*0-1, q),(1-S,(S-1)*q-1),(S-p*T,T-q*S),((T-1)*p-1,1-T),(p,F(-1))]
        if sum(x for x,_ in e)!=0 or sum(y for _,y in e)!=0: continue
        if not all(L.det(e[i],e[(i+1)%7])==1 for i in range(7)): continue
        a=[L.det(e[i-1],e[(i+1)%7]) for i in range(7)]
        if all(x>0 for x in a): out.append((e,a))
    return out

if __name__=="__main__":
    classes={}
    npairs=0; nfail=0
    for line in open('logs/pairs400.txt'):
        u,g,v,h=map(int,line.split()[:4]); p=F(u,g); q=F(v,h)
        H=heptagons(p,q)
        if not H: nfail+=1; continue
        npairs+=1
        for e,a in H:
            key=L.canon(a)
            ent=classes.setdefault(key,{'pairs':set()})
            ent['pairs'].add((u,g,v,h))
    print("pairs",npairs,"nofit",nfail,"classes",len(classes))
    res=[]
    for key,ent in classes.items():
        a=list(key)
        # rebuild edges from canonical coefficients
        e=L.edges_from_coeffs(a)
        if e is None: print("bad",key); continue
        E,D=L.L_coordinates(e)
        V=L.vertices(E)
        hts=min(max(max(abs(u),abs(g)),max(abs(v),abs(h))) for (u,g,v,h) in ent['pairs'])
        res.append(dict(a=[str(x) for x in key],D=D,V=V,E=E,minH=hts,npairs=len(ent['pairs']),
                        minuG=min((u+g)*(v+h) for (u,g,v,h) in ent['pairs'])))
    res.sort(key=lambda r:(r['D'],r['minH']))
    json.dump(res,open('logs/classes400.json','w'))
    print("n classes",len(res)); 
    for r in res[:25]: print(r['D'],r['minH'],r['npairs'],r['a'])
