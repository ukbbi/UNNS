import json, sys
from partner import *
d=json.load(open('partner_4e8.json'))
def classify(v):
    """why is v not w(n) for an integer n"""
    odd=[(p,e) for p,e in v.items() if e>0 and e%2]
    if odd: return "odd positive exponent at p=%s"%(",".join(str(p) for p,e in odd))
    a=1;b=1
    for p,e in v.items():
        if e<0: a*=p**(-e)
        else: b*=p**(e//2)
    return "a=%d b=%d b-a=%d"%(a,b,b-a) if b!=a+1 else "OK n=%d"%a
rows=[]
for r in d['searches']:
    for (pr,comp) in r.get('completions',[]):
        x,y,g,h,role=r['x'],r['y'],r['g'],r['h'],r['role']
        b0,e0=pr
        Wx,Wy,Wb,We=wv(x),wv(y),wv(b0),wv(e0)
        if role=='long': Wa,Wf,Wbb,Wee,gg,hh=Wx,Wy,Wb,We,g,h
        else: Wa,Wf,Wbb,Wee,gg,hh=Wb,We,Wx,Wy,h,g
        c=gcd(gg,hh);P=gg//c;Q=(hh-gg)//c
        for (A,F,B,E,names) in ((Wa,Wf,Wbb,Wee,'fwd'),(Wf,Wa,Wee,Wbb,'rev')):
            Vv=sub(F,A)
            if any(t%P for t in Vv.values()): rows.append((x,y,names,'V not divisible by P'));continue
            V={p:t//P for p,t in Vv.items()}
            dd=sub(B,A)
            if any(t%Q for t in dd.values()): rows.append((x,y,names,'Q-div'));continue
            U={p:t//Q for p,t in dd.items()}
            C=add(add(A,U,P+Q),V,P); Dd=add(add(A,U,P+Q),V,P+Q)
            rows.append((x,y,names,P,Q,'C: '+classify(C),'D: '+classify(Dd)))
for r in rows: print(r)
