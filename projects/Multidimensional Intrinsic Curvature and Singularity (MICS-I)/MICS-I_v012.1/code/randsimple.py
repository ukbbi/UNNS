"""Random simple polytopes by truncating vertices of a start polytope (exact): used to test the equivalence T <=> X <=> C."""
import itertools, random, sys
from fractions import Fraction as Fr
sys.path.insert(0,'.')
import simplereg as SR
def adjacency(W):
    # simple polytope: neighbours via facets
    F=SR.facets(W); fl=list(F); m=len(W)
    inc=[set(f for f in fl if i in f) for i in range(m)]
    r=len(W[0])
    adj=[[j for j in range(m) if j!=i and len(inc[i]&inc[j])==r-1] for i in range(m)]
    assert all(len(a)==r for a in adj)
    return adj
def truncate(W,choose,ts):
    """truncate vertices in `choose` (pairwise non-adjacent) with ts[v] = list of r fractions"""
    adj=adjacency(W); out=[]
    for i,w in enumerate(W):
        if i in choose:
            for j,t in zip(adj[i],ts[i]):
                out.append(tuple(a+t*(b-a) for a,b in zip(w,W[j])))
        else: out.append(w)
    return out
def random_simple(rng,start,rounds):
    W=[tuple(Fr(x) for x in w) for w in start]
    for _ in range(rounds):
        adj=adjacency(W); m=len(W); order=list(range(m)); rng.shuffle(order)
        choose=set(); 
        for v in order:
            if all(u not in choose for u in adj[v]) and rng.random()<0.5: choose.add(v)
        if not choose: choose={order[0]}
        r=len(W[0])
        ts={v:[Fr(rng.choice([1,2,3]),rng.choice([4,5,6,7])) if rng.random()<0.5 else Fr(1,3) for _ in range(r)] for v in choose}
        ts={v:[min(t,Fr(1,3)) for t in tt] for v,tt in ts.items()}
        W=truncate(W,choose,ts)
    return W
if __name__=="__main__":
    rng=random.Random(9)
    starts3={'simplex':[(0,0,0),(1,0,0),(0,1,0),(0,0,1)],'cube':list(itertools.product((0,1),repeat=3)),'prism':[(0,0,0),(1,0,0),(0,1,0),(0,0,1),(1,0,1),(0,1,1)]}
    starts4={'simplex4':[(0,0,0,0),(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)]}
    tot=0; stats={}
    for name,S in list(starts3.items())*60:
        W=random_simple(rng,S,rng.choice([1,2]))
        if len(W)>26: continue
        o=SR.analyse(W); assert o['simple']
        key=(o['T'],o['X'],o['C']); stats[key]=stats.get(key,0)+1; tot+=1
        assert o['theorem_consistent'],(name,W,o)
    print("rank 3 random simple polytopes:",tot,stats)
    for name,S in list(starts4.items())*25:
        W=random_simple(rng,S,1)
        if len(W)>24: continue
        o=SR.analyse(W); assert o['simple']
        key=(o['T'],o['X'],o['C']); stats[key]=stats.get(key,0)+1; tot+=1
        assert o['theorem_consistent'],(name,W,o)
    print("with rank 4:",tot,stats)
