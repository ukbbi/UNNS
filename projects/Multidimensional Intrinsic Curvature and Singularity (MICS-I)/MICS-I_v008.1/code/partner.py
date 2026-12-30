"""MICS-I v008: height-free partner search.  For every odd-content pair (x,y) (content g divisible by an odd prime)
find ALL pairs (b,e), of any height, with w(e)-w(b) = h*D (D = primitive direction of w(y)-w(x)), for every h with
g<h<2g (odd pair plays the long edge) and g/2<h<g (odd pair plays the diagonal), then test the hexagon completion."""
import sys, json, itertools, time
from math import gcd
from sympy import factorint
from divorbit import orbit
sys.setrecursionlimit(10000)
def wv(n):
    d={}
    for p,e in factorint(n).items(): d[p]=d.get(p,0)-e
    for p,e in factorint(n+1).items(): d[p]=d.get(p,0)+2*e
    return {p:e for p,e in d.items() if e}
def sub(u,v):
    d=dict(u)
    for p,e in v.items(): d[p]=d.get(p,0)-e
    return {p:e for p,e in d.items() if e}
def add(u,v,c=1):
    d=dict(u)
    for p,e in v.items(): d[p]=d.get(p,0)+c*e
    return {p:e for p,e in d.items() if e}
def content(u):
    g=0
    for e in u.values(): g=gcd(g,abs(e))
    return g
def inverse_label(v):
    if any(e>0 and e%2 for e in v.values()): return None
    a=1;b=1
    for p,e in v.items():
        if e<0: a*=p**(-e)
        else: b*=p**(e//2)
    return a if b==a+1 else None
def complete(Wa,Wf,Wb,We,g,h):
    """long-edge pair (A,F) content g, diagonal pair (B,E) content h, g<h<2g, try both orientations"""
    c=gcd(g,h); P=g//c; Q=(h-g)//c; out=[]
    for (A,F,B,E) in ((Wa,Wf,Wb,We),(Wf,Wa,We,Wb)):
        Vv=sub(F,A)
        if any(x%P for x in Vv.values()): continue
        V={p:x//P for p,x in Vv.items()}
        d=sub(B,A)
        if any(x%Q for x in d.values()): continue
        U={p:x//Q for p,x in d.items()}
        ps=set(U)|set(V)
        if not any(U.get(p,0)*V.get(q,0)!=U.get(q,0)*V.get(p,0) for p in ps for q in ps): continue
        if add(add(A,U,Q),V,P+Q)!=E: continue   # (B,E) must really be B, B+(P+Q)V
        C=add(add(A,U,P+Q),V,P); Dd=add(add(A,U,P+Q),V,P+Q)
        out.append((P,Q,inverse_label(C),inverse_label(Dd)))
    return out
def partner(D,hh):
    a=1;b=1;fa={};fb={}
    for p,e in D.items():
        if e>0: a*=p**(hh*e); fa[p]=hh*e
        else: b*=p**(-hh*e); fb[p]=-hh*e
    if a<b: a,b,fa,fb=b,a,fb,fa
    return a,b,orbit(a,b,fa,fb)
if __name__=="__main__":
    fn=sys.argv[1]; res=[]; tot=0; hexes=[]
    seen=set()
    for line in open(fn):
        x,y,L=map(int,line.split())
        if (x,y) in seen: continue
        seen.add((x,y))
        Wx,Wy=wv(x),wv(y); d=sub(Wy,Wx); g=content(d); D={p:e//g for p,e in d.items()}
        for hh,role in [(h,'long') for h in range(g+1,2*g)]+[(h,'diag') for h in range(g//2+1,g) if h>=2]:
            t0=time.time()
            a,b,orb=partner(D,hh)
            rec=dict(x=x,y=y,l=L,g=g,h=hh,role=role,orbit=orb,sec=round(time.time()-t0,1))
            res.append(rec); tot+=len(orb)
            for (b0,e0) in orb:
                if len({x,y,b0,e0})<4: continue
                Wb,We=wv(b0),wv(e0)
                if role=='long': comp=complete(Wx,Wy,Wb,We,g,hh)
                else: comp=complete(Wb,We,Wx,Wy,hh,g)
                rec.setdefault('completions',[]).append(((b0,e0),comp))
                for c in comp:
                    if c[2] and c[3]: hexes.append((x,y,b0,e0,role,c))
    print("odd pairs",len(seen),"partner searches",len(res),"partner pairs found",tot,"bounded integer asymmetric hexagons",len(hexes),hexes)
    json.dump(dict(searches=res,hexagons=hexes),open(sys.argv[2],"w"))
