"""Exact verification and bounded structured searches for MICS-I v005.

Input censuses are frozen data from 004.1, not fresh full censuses. Every
negative classification here is by an exact certificate (direction witness
or necessary exponent-support test), or is explicitly reported unresolved.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, prod
from pathlib import Path
import json
from labels import points
from uns_labels import PRIMES, storm_labels, displacement, val
from mics2_core import Config, rank, det, inverse
from tail import Tail, dot
from one_rel import pair

P=Path(__file__).resolve().parent
read=lambda n:json.loads((P/n).read_text(encoding='utf-8'))
def log(*x): print(*x,flush=True)
def serial(q):return str(q) if q is not None else None
def q_witness(W, limit, radius=2):
    c=Config(W); r=len(W[0]); U=sorted((u for u in product(range(-radius,radius+1),repeat=r) if any(u)),key=lambda u:(sum(abs(x) for x in u),u))
    for u in U:
        rho=c.rho(u)
        if rho is not None and rho>0:
            q=c.V(u)/rho
            if q<limit:return dict(u=list(u),q_upper=str(q))
    return None

def full_dim_forms(W, target=None):
    """Necessary full-dimensional saturation: V and a surviving form proportional.
    Enumerate all bases/tops, even if the associated greedy chamber is empty.
    This overcount is safe for exclusion, not evidence for attainability.
    """
    t=Tail(W); r=len(W[0]); out=set()
    for B0 in t.bases:
        sums=[sum(W[b][j] for b in B0) for j in range(r)]
        for top in B0:
            B=[top]+[b for b in B0 if b!=top]
            V=tuple(F((r+1)*W[top][j]-sums[j],2) for j in range(r))
            if not any(V):continue
            if target is not None:
                if tuple(x/target for x in V) in t.forms(B):return {target}
            else:
                j=next(i for i,x in enumerate(V) if x)
                for f in t.forms(B):
                    if f[j]==0:continue
                    q=V[j]/f[j]
                    if q>1 and all(x==q*y for x,y in zip(V,f)):out.add(q)
    return out

def square_basis(A,W):
    for B in combinations(range(len(A)),4):
        n=prod(A[i] for i in B)
        if isqrt(n)**2==n and rank([[1]+W[i] for i in B])==4:return True
    return False

def exclude_q2(A, primes):
    W=points(A,primes); assert len(W[0])==3
    witness=q_witness(W,F(2))
    if witness:return dict(labels=list(A),decision='direction',**witness)
    if not square_basis(A,W):return dict(labels=list(A),decision='square_basis_absent')
    if not full_dim_forms(W,F(2)):return dict(labels=list(A),decision='critical_form_absent')
    q,k=Tail(W).critical_pair_exact()
    return dict(labels=list(A),decision='candidate' if (q,k)==(F(2),3) else 'exact_pair',q=serial(q),k=k)

def independent_basis(ls,W,r):
    B=[]
    for n in ls:
        if rank([[1,*W[x]] for x in B+[n]])==len(B)+1:B.append(n)
        if len(B)==r+1:return B
    raise ValueError('rank deficiency')

def containing_flat(B, W, labels):
    """Exact affine membership; all arithmetic is rational or integer."""
    r=len(B)-1; o=W[B[0]]; D=[[x-y for x,y in zip(W[b],o)] for b in B[1:]]
    pick=next((c for c in combinations(range(len(o)),r) if det([[v[i] for i in c] for v in D])),None)
    if pick is None:return None
    inv=inverse([[v[i] for i in pick] for v in D]); result=[]
    for n in labels:
        X=[x-y for x,y in zip(W[n],o)]
        a=[sum(X[pick[i]]*inv[i][j] for i in range(r)) for j in range(r)]
        if all(sum(a[j]*D[j][i] for j in range(r))==X[i] for i in range(len(o))):result.append(n)
    return tuple(result)

def extensions(bases, primes, r):
    L=storm_labels(primes); W={n:displacement(n,primes) for n in L}; out=set()
    for A in bases:
        if not set(A)<=W.keys():continue
        B=independent_basis(A,W,r-1)
        for n in L:
            if n in A:continue
            Flt=containing_flat(B+[n],W,L)
            if Flt and len(Flt)>=r+3:out.add(Flt)
    return sorted(out,key=lambda a:(len(a),a[-1],a))

def nonpyramid(A,pr,r):
    W=points(A,pr)
    return len(W[0])==r and all(rank([[1,*w] for j,w in enumerate(W) if j!=i])==r+1 for i in range(len(W)))

def rank4_exclude(A,pr):
    W=points(A,pr); C=full_dim_forms(W)
    if not C:return dict(labels=list(A),decision='critical_form_absent',possible_q=[])
    witness=q_witness(W,min(C),radius=1)
    if witness:return dict(labels=list(A),decision='direction',possible_q=[str(q) for q in sorted(C)],**witness)
    # The general fan can be expensive. A necessary-condition survivor is
    # retained honestly, rather than counted as excluded by a timeout.
    return dict(labels=list(A),decision='unresolved',possible_q=[str(q) for q in sorted(C)])

def integer_prisms(primes):
    L=storm_labels(primes); R={n:F((n+1)**2,n) for n in L}; D=defaultdict(list)
    for a,b in combinations(L,2):D[R[b]/R[a]].append((a,b))
    groups=[(q,ls) for q,ls in D.items() if len(ls)>=3]
    witnesses=[]; checked=0
    for q,ls in groups:
        for pairs in combinations(ls,3):
            A=sorted({n for p in pairs for n in p})
            if len(A)!=6:continue
            checked+=1
            if len(points(A,primes)[0])==3:witnesses.append(dict(ratio=str(q),pairs=pairs))
    return dict(primes=list(primes),labels=len(L),pairs=len(L)*(len(L)-1)//2,repeat3_groups=len(groups),triples_checked=checked,prisms=witnesses)

def verify_prism():
    labels=[(1,1),(8,3),(8,5),(3,1),(9,2),(10,3)]
    vals=[F((a+b)**2,a*b) for a,b in labels]
    assert all(vals[i+3]/vals[i]==F(4,3) for i in range(3))
    W=[tuple(2*val(a+b,p)-val(a,p)-val(b,p) for p in (2,3,5,11,13)) for a,b in labels]
    assert rank([[1,*w] for w in W])==4
    assert all(tuple(x-y for x,y in zip(W[i+3],W[i]))==(2,-1,0,0,0) for i in range(3))
    V=[[0,0,0],[1,0,0],[0,1,0],[0,0,1],[1,0,1],[0,1,1]]
    # All vertices have smooth corners in the sense of MICS-I 003.1.
    for i,v in enumerate(V):
        edges=[j for j in range(6) if j!=i and ((j//3==i//3) or j%3==i%3)]
        D=[[a-b for a,b in zip(V[j],v)] for j in edges]
        I=inverse(D)
        for w in V:
            x=[a-b for a,b in zip(w,v)]
            c=[sum(x[j]*I[j][k] for j in range(3)) for k in range(3)]
            assert all(a in (0,1) for a in c)
    assert Tail(V).critical_pair_exact()==(None,0)
    assert Tail(V,[1,2,3,4,5,6]).critical_pair_exact()==(None,0)
    return dict(labels=labels,r_values=[str(x) for x in vals],coordinates=W,ratio='4/3',rank=3,q=None,all_positive_weights='PROVED by smooth corners')

def main():
    R=read('rank3_census_13.json'); P2=read('rank2_census_29.json'); R4=read('rank4_recovered.json')
    # Reverify complete recovered one-relation sample.
    for o in R4:
        assert pair(points(o['labels'],PRIMES[:5]))==(F(o['q']),o['k']) and o['k']<=3
    log('rank-four one-relation sample PASS',len(R4))
    C=verify_prism(); log('rational prism PASS',C['rank'])
    S=sorted({a for o in R if len(o['labels'])>=6 for m in range(6,len(o['labels'])+1) for a in combinations(o['labels'],m)},key=lambda a:(len(a),a))
    results=[]
    for i,A in enumerate(S):
        results.append(exclude_q2(A,PRIMES[:6]))
        if (i+1)%100==0:log('rank-three subalphabets',i+1,len(S))
    log('rank-three screening',Counter(o['decision'] for o in results)); assert len(results)==671
    assert Counter(o['decision'] for o in results)=={'direction':669,'square_basis_absent':1,'critical_form_absent':1}
    (P/'rank3_screen.json').write_text(json.dumps(results,indent=1)+'\n',encoding='utf-8')
    # Broaden prime support via existing planar relations. This is not a full rank-three census.
    base2=[tuple(o['labels']) for o in P2]
    ext3=extensions(base2,PRIMES[:7],3)
    # Prioritize genuinely expanded support, and nonpyramidal configurations.
    new3=[a for a in ext3 if any(n%17==0 or (n+1)%17==0 for n in a) and nonpyramid(a,PRIMES[:7],3)]
    sample3=new3[:24]; out3=[exclude_q2(a,PRIMES[:7]) for a in sample3]
    log('rank-three expanded search',len(ext3),len(new3),Counter(o['decision'] for o in out3))
    assert (len(ext3),len(new3))==(50,7) and all(x['decision']=='direction' for x in out3)
    # Deterministic finite extension of the 12 smallest stored multi-relation rank-three flats.
    b3=sorted([tuple(o['labels']) for o in R if len(o['labels'])>=6],key=lambda a:(len(a),a[-1],a))[:12]
    ext4=extensions(b3,PRIMES[:6],4)
    new4=[a for a in ext4 if nonpyramid(a,PRIMES[:6],4)]
    sample4=new4[:12];out4=[]
    for a in sample4:
        x=rank4_exclude(a,PRIMES[:6]);out4.append(x);log('rank-four multi-relation',x)
    assert (len(ext4),len(new4))==(475,64) and Counter(o['decision'] for o in out4)=={'critical_form_absent':10,'direction':2}
    I=integer_prisms(PRIMES[:10]);log('integer prism search',I)
    assert (I['labels'],I['pairs'],I['repeat3_groups'])==(345,59340,0)
    res=dict(status='PASS',recovered_rank4=300,prism=C,rank3_stored=dict(total=len(S),decisions=dict(Counter(o['decision'] for o in results))),expanded_rank3=dict(primes=list(PRIMES[:7]),extensions=len(ext3),expanded_nonpyramidal=len(new3),sample=out3),rank4_multi=dict(primes=list(PRIMES[:6]),bases=b3,extensions=len(ext4),nonpyramidal=len(new4),sample=out4),integer_prisms=I)
    (P/'verify_v005.json').write_text(json.dumps(res,indent=2)+'\n',encoding='utf-8');log('PASS',res['rank3_stored'])

if __name__=='__main__':main()
