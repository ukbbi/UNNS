"""MICS-I version 009.1: exact exponents along the ray u=(0,0,-1) for configurations whose unique top vertex has a first layer
that is a strictly convex polygon with >=4 vertices (Proposition 9.17).  Uses the frozen circuit evaluator."""
import sys; sys.path.insert(0,'.')
from fractions import Fraction as F
import mics2_core as MC
CASES={
 'octahedron (square first layer)':[(0,0,0),(1,1,1),(1,-1,1),(-1,1,1),(-1,-1,1),(0,0,2)],
 'skew quadrilateral first layer':[(0,0,0),(1,0,1),(0,1,1),(-2,0,1),(0,-1,1),(0,0,2)],
 'pentagon first layer, two later vertices':[(0,0,-1),(2,0,0),(1,2,0),(-1,2,0),(-2,0,0),(0,-2,0),(0,1,2),(1,0,3)],
 'pentagon pyramid':[(0,0,-1),(2,0,0),(1,2,0),(-1,2,0),(-2,0,0),(0,-2,0)],
 'hexagon first layer (H_1 shape), later vertex':[(0,0,-1),(0,0,0),(1,0,0),(2,1,0),(2,2,0),(1,2,0),(0,1,0),(1,1,2)],
 'quadrilateral first layer, lower point off axis':[(0,0,0),(1,1,1),(1,-1,1),(-1,1,1),(-1,-1,1),(1,2,3)],
}
WTS=([1]*8,[2,3,5,7,11,13,17,19],[19,17,13,11,7,5,3,2])
def run():
    out={}
    for name,W in CASES.items():
        u=(0,0,-1); res=[]
        for k in WTS:
            C=MC.Config(W,k[:len(W)] if len(k)>=len(W) else [1]*len(W)); rho=C.rho(u); V=C.V(u); res.append((str(rho),str(V)))
        out[name]=res
        print(name,res)
    return out
if __name__=="__main__":
    import json; json.dump(run(),open('../data/firstlayer_out.json','w'),indent=1)
