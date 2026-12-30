"""MICS-I version 009: exact exponents for non-simple examples (pyramids over bounded polygons, bipyramid) and weight checks."""
import sys, json, time
from fractions import Fraction as Fr
sys.path.insert(0,'.')
import mics2_core as M, families as FM, exactcurv as EC
def pyr(poly,apex=(0,0,1)): return [tuple(p)+(0,) for p in poly]+[apex]
sq=[(0,0),(1,0),(1,1),(0,1)]
cases={
 'square pyramid, apex over corner':pyr(sq),
 'square pyramid, apex (3,5,1)':pyr(sq,(3,5,1)),
 'pyramid over H_1':pyr(FM.H(Fr(1))),
 'pyramid over H_2':pyr(FM.H(Fr(2))),
 'triangular bipyramid':[(0,0,1),(0,0,-1),(2,0,0),(-1,1,0),(-1,-1,0)],
 'weighted square pyramid (kappa=1,2,3,5,7)':(pyr(sq),[1,2,3,5,7]),
}
wcases={
 'cube, weights 1,2,3,5,7,11,13,17':([(a,b,c) for a in (0,1) for b in (0,1) for c in (0,1)],[1,2,3,5,7,11,13,17]),
 'truncated tetrahedron 1/3, weights 1..12':(FM.truncated_simplex(3,[Fr(1,3)]*4),[1,2,3,5,7,11,13,17,19,23,29,31]),
 'prism over H_2 sheared, weights 1..12':(FM.prism(FM.H(Fr(2)),(2,3)),[2,3,5,7,11,13,17,19,23,29,31,37]),
 'truncated tetrahedron, one cut different, weights 1..12':(FM.truncated_simplex(3,[Fr(1,3)]*3+[Fr(1,4)]),[1,2,3,5,7,11,13,17,19,23,29,31]),
}
if __name__=="__main__":
    out=[]
    for n,W in cases.items():
        w=None
        if isinstance(W,tuple): W,w=W
        out.append(EC.run(n,W,w))
    for n,(W,w) in wcases.items(): out.append(EC.run(n,W,w))
    json.dump(out,open('nonsimple_out.json','w'),indent=1)
