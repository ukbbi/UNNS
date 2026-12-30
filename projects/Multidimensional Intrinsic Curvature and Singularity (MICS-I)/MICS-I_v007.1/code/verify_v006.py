"""Release verification: exact independent replay of the 22 unique support terms,
recomputed raw saturation candidate sets and quotient-line universe, plus arithmetic controls.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations,combinations_with_replacement
from collections import Counter,defaultdict
from math import gcd,isqrt
import json,random
from ratio_orbits import orbit,R,root_for_x
from par_census import search
from uns_labels import PRIMES
from labels import points
from mics2_core import det,rank,inverse
from complete64 import raw
from uniform64 import determinant
from verify_v005 import extensions,nonpyramid
from regular_extensions import spf,wlabel,BASES
P=Path(__file__).resolve().parent
read=lambda n: json.loads((P/n).read_text())

def witness(A,pr,x):
    W=points(A,pr);r=len(W[0]);u=list(map(F,x['u']));h=[sum(a*b for a,b in zip(v,u)) for v in W];top=max(h);d=[top-z for z in h];B=[];M0=[[1,*w] for w in W]
    for i in sorted(range(len(W)),key=lambda i:(d[i],i)):
        if rank([M0[j] for j in B+[i]])==len(B)+1:B.append(i)
        if len(B)==r+1:break
    assert B==x['basis'];s=tuple(x['support']);J=[J for J in combinations(range(len(W)),r+2) if tuple(map(sum,zip(*(W[i] for i in J))))==s];assert len(J)==1
    J=J[0];A0=[M0[j] for j in J];cof=[(-1)**i*det(A0[:i]+A0[i+1:]) for i in range(len(J))];assert any(cof)
    I=inverse([M0[b] for b in B]);E=[[sum(v[k]*I[k][l] for k in range(r+1)) for l in range(1,r+1)] for v in M0]
    M=[[sum(a*E[j][k]*E[j][l] for a,j in zip(cof,J)) for l in range(r)] for k in range(r)]
    (a,b),(c,e)=x['component'];assert M[a][c]*M[b][e]-M[a][e]*M[b][c]!=0
    V=sum(d[b] for b in B)/2;rho=sum(d[B[i+1]] for i in [a,b,c,e])/2-(sum(d[j] for j in J)-sum(d[j] for j in B));assert rho>0
    assert (V,rho,V/rho)==(F(x['V']),F(x['rho_lower']),F(x['q_upper']));return V/rho

def independent_quotient(base,W):
    o=W[base[0]];a=W[base[1]];b=W[base[2]];pr=sorted(o.keys()|a.keys()|b.keys());A={p:a.get(p,0)-o.get(p,0) for p in pr};B={p:b.get(p,0)-o.get(p,0) for p in pr}
    p,q=next((p,q) for p,q in combinations(pr,2) if A[p]*B[q]-A[q]*B[p]);D=A[p]*B[q]-A[q]*B[p];groups=defaultdict(list)
    for n,w in W.items():
        d={k:w.get(k,0)-o.get(k,0) for k in w.keys()|o.keys()};c=d.get(p,0)*B[q]-d.get(q,0)*B[p];e=A[p]*d.get(q,0)-A[q]*d.get(p,0)
        x={k:v for k in d.keys()|A.keys()|B.keys() if (v:=D*d.get(k,0)-c*A.get(k,0)-e*B.get(k,0))}
        if x:
            g=gcd(*x.values());g=g if x[min(x)]>0 else -g;K=tuple((k,v//g) for k,v in sorted(x.items()))
        else:K=()
        groups[K].append(n)
    plane=groups.pop((),[]);return plane,groups

def main():
    # Brute independent equality search over bounded x and y via algebraic root.
    count=0
    for a in range(2,101):
        for b in range(1,a):
            if gcd(a,b)!=1:continue
            brute=[(x,y) for x in range(1,a) if (y:=root_for_x(a,b,x)) is not None]
            assert orbit(a,b)==brute;count+=1
    assert count==3043
    for x in read('known_orbits.json'):
        q=F(x['ratio']);assert orbit(q.numerator,q.denominator)==[tuple(p) for p in x['pairs']] and len(x['pairs'])==2
    assert orbit(4,3)==[(1,3)]
    print('ratio orbit controls PASS',count,flush=True)
    # Exact rational hashing control for modular enumeration.
    d=defaultdict(list);sol=set();N=500
    for x,y in combinations(range(1,N+1),2):
        q=R(x)*R(y)
        for a,b in d[q]:
            if len({x,y,a,b})==4:sol.add(tuple(sorted(((x,y),(a,b)))))
        d[q].append((x,y))
    assert search(N)['solutions']==sorted(sol)==[((4,450),(32,81))]
    print('small census PASS',flush=True)
    f=read('par_census_15000.json');assert f['products']==112507500 and len(f['solutions'])==5 and f['second_residue_distinct_candidates']==5
    for a,b in f['solutions']:assert R(a[0])*R(a[1])==R(b[0])*R(b[1])
    assert {tuple(sorted(a+b)) for a,b in f['solutions']}==set(BASES)
    s=read('ratio_pool47.json');L=read('labels47.json');assert len(L)==1502 and s['pairs']==1127251 and s['multiplicity_counts']=={'2':4} and not s['triples']
    S=spf(15001);W={n:wlabel(n,S) for n in range(1,15001)};data=read('regular_extensions.json')['report'];assert len(data)==5
    for a,e in zip(BASES,data):
        inside,D=independent_quotient(a,W);assert inside==e['plane_labels'] and len(D)==e['quotient_lines'];assert sorted(x for x in D.values() if len(x)>=2)==sorted(e['outside_groups'])
    assert sum(x['checked'] for x in data)==sum(x['singular'] for x in data)==1
    from mics2_core import Config
    e=next(r for r in data if r['checked'])['results'][0];c=Config(points(e['labels'],e['primes']));u=e['witness']['u'];assert c.rho(u)==2 and c.V(u)==F(17,2)
    print('quotient validation PASS 75000 label/base memberships',flush=True)
    # Bareiss control independent of optimized support algorithm.
    rng=random.Random(601);nchecks=0
    for n in range(2,6):
        for _ in range(50):
            A=[[rng.randrange(-9,10) for j in range(n)] for i in range(n)];assert determinant(A)==det(A);nchecks+=1
    prev=read('verify_v005.json')['rank4_multi'];pr=PRIMES[:6];Flt=extensions(prev['bases'],pr,4);new=[list(A) for A in Flt if nonpyramid(A,pr,4)];rec=read('multiplicity64.json')['results']
    assert len(Flt)==475 and len(new)==64 and new==[x['labels'] for x in rec]
    for i,x in enumerate(rec):
        W,Q,n,g=raw(x['labels'],pr);assert list(map(str,Q))==x['raw_q']
        if Q:assert witness(x['labels'],pr,x['witness'])<min(Q)
        else:assert x['decision']=='raw_support_absent'
        if (i+1)%8==0 or i==len(rec)-1:print('multiplicity certificate replay',i+1,flush=True)
    counts=dict(Counter(x['decision'] for x in rec));assert counts=={'raw_support_absent':42,'uniform_direction':22}
    result=dict(status='PASS',ratio_brute_controls=count,known_global_orbits=10,small_census=500,full_census_products=f['products'],quotient_memberships=75000,bareiss_controls=nchecks,rank4_generated=len(Flt),rank4_checked=len(rec),all_weights_counts=counts,unique_support_terms=22,earlier_full_checks='NOT_RERUN')
    (P/'verify_v006.json').write_text(json.dumps(result,indent=1)+'\n');print(result,flush=True)
if __name__=='__main__':main()
