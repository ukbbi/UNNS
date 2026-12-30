"""MICS-I version 009.1: truncated simplices with independent cuts lambda_i at the vertices e_i (model v_ij=(1-lambda_i)e_i+lambda_i e_j, 0<lambda_i<1/2).
(1) symbolic: the doubled areas of the consecutive triples of the hexagon cut from a triangle;  (2) exact grids in rank 2,3 and a random sample in rank 4:
regular (T,X,C) iff all cuts are equal."""
import sys, itertools, json, random
from fractions import Fraction as Fr
sys.path.insert(0,'.')
import simplereg as SR, families as FM
def symbolic():
    import sympy as sp
    a,b,c=sp.symbols('a b c',positive=True)               # cuts at e_a, e_b, e_c
    v=lambda i,j,li,lj=None: None
    def pt(i,li,j):                                        # (1-li) e_i + li e_j in barycentric coordinates (x_a,x_b,x_c)
        x=[0,0,0]; x[i]+=1-li; x[j]+=li; return x
    H=[pt(0,a,1),pt(1,b,0),pt(1,b,2),pt(2,c,1),pt(2,c,0),pt(0,a,2)]      # v_ab, v_ba, v_bc, v_cb, v_ca, v_ac in cyclic order
    A=[sp.factor(sp.Matrix([H[i-1],H[i],H[(i+1)%6]]).det()) for i in range(6)]
    # areas of the triples centred at v_ab, v_ba (positions 0,1):  a(1-a-b), b(1-a-b) up to the common sign
    assert sp.simplify(A[0]-a*(1-a-b))==0 or sp.simplify(A[0]+a*(1-a-b))==0
    s=1 if sp.simplify(A[0]-a*(1-a-b))==0 else -1
    assert sp.simplify(A[0]-s*a*(1-a-b))==0 and sp.simplify(A[1]-s*b*(1-a-b))==0
    # by the cyclic symmetry the same holds for the pairs (b,c) and (c,a)
    assert sp.simplify(A[2]-s*b*(1-b-c))==0 and sp.simplify(A[3]-s*c*(1-b-c))==0
    assert sp.simplify(A[4]-s*c*(1-c-a))==0 and sp.simplify(A[5]-s*a*(1-c-a))==0
    return [str(x) for x in A]
def grids(seed=3):
    grid=[Fr(1,7),Fr(1,5),Fr(1,4),Fr(1,3),Fr(2,5)]; out={}
    for r,mode in ((2,'all'),(3,'all')):
        eq=une=0; bad=[]
        for lams in itertools.product(grid,repeat=r+1):
            o=SR.analyse(FM.truncated_simplex(r,list(lams))); reg=o['T'] and o['X'] and o['C']
            assert o['simple'] and o['theorem_consistent']
            if len(set(lams))==1: eq+=1; assert reg
            else:
                une+=1
                if reg: bad.append([str(x) for x in lams])
        out[str(r)]=dict(equal=eq,unequal=une,regular_unequal=bad)
    rng=random.Random(seed); eq=une=0; bad=[]
    for _ in range(40):
        lams=[rng.choice(grid) for _ in range(5)]
        if len(set(lams))==1: continue
        o=SR.analyse(FM.truncated_simplex(4,lams)); reg=o['T'] and o['X'] and o['C']; une+=1
        if reg: bad.append([str(x) for x in lams])
    out['4']=dict(equal=0,unequal=une,regular_unequal=bad)
    return out
if __name__=="__main__":
    A=symbolic(); print("symbolic doubled areas of the six consecutive triples:",A)
    G=grids(); print(G)
    assert all(not v['regular_unequal'] for v in G.values())
    json.dump(dict(areas=A,grids=G),open('../data/unequalcuts_out.json','w'),indent=1)
