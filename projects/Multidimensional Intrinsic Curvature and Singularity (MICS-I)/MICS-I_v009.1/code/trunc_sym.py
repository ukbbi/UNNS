"""MICS-I version 009: (i) equal-cut truncated simplices are regular for every cut and rank (Theorem 9.4), (ii) unequal cuts, exhaustive grid,
(iii) symmetric simple polytopes: permutohedron Pi_3, truncated cube, rhombic-type checks, via the exact tests T, X, C."""
import sys, itertools, json
from fractions import Fraction as Fr
sys.path.insert(0,'.')
import simplereg as SR, families as FM
out={}
# (i) equal cuts, rank 2..5 (rank 2: hexagon)
res=[]
for r in (2,3,4):
    for lam in (Fr(1,7),Fr(1,5),Fr(1,4),Fr(1,3),Fr(2,5),Fr(3,7)):
        W=FM.truncated_simplex(r,[lam]*(r+1)); o=SR.analyse(W)
        assert o['simple'] and o['T'] and o['X'] and o['C'],(r,lam)
        res.append((r,str(lam),len(W)))
out['equal_cut_regular']=res
# (ii) unequal cuts: lambda_i from a grid; regular iff all equal?
grid=[Fr(1,5),Fr(1,4),Fr(1,3),Fr(2,5)]
stat={}
for r in (2,3):
    n_eq=n_uneq=0; bad=[]
    for lams in itertools.product(grid,repeat=r+1):
        o=SR.analyse(FM.truncated_simplex(r,list(lams)))
        reg=o['T'] and o['X'] and o['C']; assert o['theorem_consistent']
        if len(set(lams))==1: n_eq+=1; assert reg
        else:
            n_uneq+=1
            if reg: bad.append([str(x) for x in lams])
    stat[r]=dict(equal=n_eq,unequal=n_uneq,regular_unequal=bad)
out['unequal_cut_grid']=stat
print("equal-cut regular:",len(res),"cases;  unequal grid:",stat,flush=True)
# (iii) symmetric solids, exact
def perms(v): return sorted(set(itertools.permutations(v)))
sym={}
Pi3=[p[:3] for p in itertools.permutations((1,2,3,4))]      # affine projection of the permutohedron of rank 3
sym['permutohedron Pi_3 (truncated octahedron)']=[tuple(Fr(x) for x in p) for p in Pi3]
sym['truncated cube, cut 1/2']=[tuple(Fr(x) for x in p) for p in set(q for s in itertools.product((1,-1),repeat=3) for base in perms((1,1,Fr(1,2))) for q in [tuple(a*b for a,b in zip(base,s))])]
sym['cube']=[tuple(Fr(x) for x in p) for p in itertools.product((0,1),repeat=3)]
sym['4-cube']=[tuple(Fr(x) for x in p) for p in itertools.product((0,1),repeat=4)]
rows=[]
for n,W in sym.items():
    o=SR.analyse(W); rows.append((n,len(W),o['rank'] if 'rank' in o else None,o['simple'],o['T'],o['X'],o['C'])); print(rows[-1],flush=True)
out['symmetric']=rows
json.dump(out,open('trunc_sym_out.json','w'),indent=1,default=str)
