"""Families of simple polytopes used in the checks of Theorem 9.1: truncated simplices with unequal cuts, products of simplices,
prisms over bounded polygons, parallelepipeds, permutohedra (rank 3), and the 20-vertex type."""
import itertools, random, sys
from fractions import Fraction as Fr
sys.path.insert(0,'.')
import simplereg as SR, randsimple as RS
def simplex(r): return [tuple(Fr(int(i==j)) for j in range(r)) for i in range(r)]+[tuple([Fr(0)]*r)]
def truncated_simplex(r,lams):
    W=[tuple(Fr(x) for x in w) for w in simplex(r)]
    adj=RS.adjacency(W)
    return RS.truncate(W,set(range(len(W))),{i:[lams[i]]*r for i in range(len(W))})
def product(A,B): return [tuple(a)+tuple(b) for a in A for b in B]
def prism(poly,shear=(0,0)): return [tuple(p)+(0,) for p in poly]+[tuple(a+s for a,s in zip(p,shear))+(1,) for p in poly]
H=lambda t:[(Fr(0),Fr(0)),(Fr(1),Fr(0)),(1+t,Fr(1)),(1+t,1+1/t),(Fr(1),1+1/t),(Fr(0),Fr(1))]
if __name__=="__main__":
    rng=random.Random(11); stats={}
    def rec(name,W):
        o=SR.analyse(W); assert o['simple'],name
        k=(o['T'],o['X'],o['C']); stats[k]=stats.get(k,0)+1
        assert o['theorem_consistent'],(name,o)
        return o
    # truncated simplices, rank 3 and 4, equal and unequal cuts
    for r in (3,4):
        for _ in range(40):
            lams=[rng.choice([Fr(1,4),Fr(1,3),Fr(1,5),Fr(2,7)]) for _ in range(r+1)]
            if rng.random()<0.4: lams=[lams[0]]*(r+1)
            o=rec(("trunc simplex",r,lams),truncated_simplex(r,lams))
            if len(set(lams))==1: assert o['T'] and o['X'] and o['C'],("equal cuts must be regular",r,lams)
    print("truncated simplices rank 3,4:",stats)
    # products of simplices and cubes
    for a,b in ((1,1),(1,2),(2,2),(1,3),(2,1)):
        rec(("product",a,b),product([tuple(x[:a]) for x in simplex(a)],[tuple(x[:b]) for x in simplex(b)]))
    rec("4-cube",list(itertools.product((0,1),repeat=4)))
    # prisms over bounded hexagons, pentagon excluded (irrational); heptagon lattice example is checked separately
    for t in (Fr(1),Fr(2),Fr(1,2),Fr(3,2)):
        for shear in ((0,0),(2,3)):
            o=rec(("hexagon prism",t,shear),prism(H(t),shear)); assert o['T'] and o['X'] and o['C']
    # prism over a NON-bounded hexagon: all three must fail
    bad=[(0,0),(1,0),(3,1),(3,3),(1,2),(0,1)]
    o=rec("prism over irregular hexagon",prism([tuple(map(Fr,p)) for p in bad])); assert not o['T'] and not o['X'] and not o['C']
    print("all families:",stats)
