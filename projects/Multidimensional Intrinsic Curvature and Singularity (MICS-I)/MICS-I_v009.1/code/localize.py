"""MICS-I version 009.1 (corrected: the simple triangular prism is excluded from the non-simple classes; version 009 included it and reported one exception): where do the positive critical rays of non-simple classes point?  For each non-simple grid class, the set of
rays u with rho(u)>0 is split by the top set of u: a single vertex (which is non-simple / simple), an edge, or a facet."""
import sys, os, json, collections
from fractions import Fraction as Fr
sys.path.insert(0,'.')
import mics2_core as M, simplereg as SR
def classify(W):
    W=[tuple(Fr(x) for x in w) for w in W]; C=M.Config(W); Fc=SR.facets(W); fl=list(Fc)
    deg=[len([f for f in fl if i in f]) for i in range(len(W))]
    cnt=collections.Counter(); nsv=False; anyp=False
    for u in C.rays():
        rho=C.rho(u)
        if rho is None or rho<=0: continue
        anyp=True
        h=[sum(a*b for a,b in zip(w,u)) for w in W]; top=max(h); T=[i for i,x in enumerate(h) if x==top]
        if len(T)==1:
            k='vertex, non-simple' if deg[T[0]]>3 else 'vertex, simple'
            if deg[T[0]]>3: nsv=True
        else: k='top set of %d vertices'%len(T) if len(T)<=2 else 'top set of >=3 vertices'
        cnt[k]+=1
    return anyp,nsv,cnt
if __name__=="__main__":
    tot=collections.Counter(); n=0; allhave=True; ex=[]
    for k in (5,6):
        for row in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data',f'census_{k}.json'))):
            if SR.analyse([tuple(x) for x in row['S']])['simple']: continue      # the triangular prism is simple
            anyp,nsv,cnt=classify([tuple(x) for x in row['S']]); n+=1
            allhave&=nsv
            for a,b in cnt.items(): tot[a]+=b
            if not nsv: ex.append(row['S'])
    print("non-simple classes:",n,"every class has a positive ray topped by a single non-simple vertex:",allhave,"; counts:",dict(tot),"; exceptions:",len(ex))
    json.dump(dict(classes=n,all=allhave,counts=dict(tot),exceptions=ex),open('localize_out.json','w'),indent=1)
