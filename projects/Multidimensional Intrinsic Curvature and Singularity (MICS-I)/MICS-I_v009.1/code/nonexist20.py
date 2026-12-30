"""MICS-I version 009.1: exact verification of the combinatorial and algebraic steps of Theorem 9.14 (no regular realization of type (3^6,7^6)).
(1) the contracted graph of the polytope of type (3^6,7^6) is the cube, free vertices antipodal;
(2) the cyclic pattern O,A,M,C,D,N,F with the stated facet memberships holds for every low heptagon L_k and every ordering (i,j);
(3) the algebra of the proof (symbolic);  (4) the matrix lemma on random matrices."""
import itertools, sys, random
sys.path.insert(0,'.')
import polytope20 as P
def combinatorics():
    V=P.build(); F=P.facets(V); idx={v:i for i,v in enumerate(V)}
    facs={k:[idx[v] for v in f] for k,f in F.items()}
    tri=[k for k,f in facs.items() if len(f)==3]; hep=[k for k,f in facs.items() if len(f)==7]
    assert len(tri)==6 and len(hep)==6
    inT={v:t for t in tri for v in facs[t]}
    free=[i for i in range(len(V)) if i not in inT]; assert len(free)==2
    # edges of the polytope: pairs of vertices sharing two facets
    mem=[set(k for k,f in facs.items() if i in f) for i in range(len(V))]
    E=[(i,j) for i in range(len(V)) for j in range(i+1,len(V)) if len(mem[i]&mem[j])==2]
    assert len(E)==30
    adj={i:set() for i in range(len(V))}
    for i,j in E: adj[i].add(j); adj[j].add(i)
    node=lambda v: ('T',inT[v]) if v in inT else ('F',v)
    nodes=sorted({node(v) for v in range(len(V))},key=str); assert len(nodes)==8
    cadj={n:set() for n in nodes}; multi=0
    cedges=set()
    for i,j in E:
        a,b=node(i),node(j)
        if a!=b:
            assert (a,b) not in cedges and (b,a) not in cedges, "parallel edges"
            cedges.add((a,b)); cadj[a].add(b); cadj[b].add(a)
    assert len(cedges)==12 and all(len(s)==3 for s in cadj.values())
    # cube labelling from the first free vertex
    O=('F',free[0]); Op=('F',free[1]); nb=sorted(cadj[O],key=str)
    def dist(s):
        d={s:0}; q=[s]
        for x in q:
            for y in cadj[x]:
                if y not in d: d[y]=d[x]+1; q.append(y)
        return d
    dO=dist(O); dn=[dist(n) for n in nb]
    bits={n:tuple(int(dn[i][n]<dO[n]) for i in range(3)) for n in nodes}
    assert bits[O]==(0,0,0) and bits[Op]==(1,1,1) and len(set(bits.values()))==8
    for a in nodes:
        for b in cadj[a]: assert sum(x!=y for x,y in zip(bits[a],bits[b]))==1      # cube graph
    return V,facs,tri,hep,mem,adj,inT,free,bits,node,nb
def pattern():
    V,facs,tri,hep,mem,adj,inT,free,bits,node,nb=combinatorics()
    # heptagon <-> cube face: the four nodes it meets
    face_of={}
    for h in hep:
        ns={node(v) for v in facs[h]}; assert len(ns)==4
        b=[bits[n] for n in ns]; fixed=[(c,b[0][c]) for c in range(3) if len({x[c] for x in b})==1]; assert len(fixed)==1
        face_of[fixed[0]]=h                       # (k,0) = L_k, (k,1) = H_k
    tri_at={bits[('T',t)]:t for t in tri}
    # cyclic order inside a heptagon: walk along polytope edges that lie in the facet
    def cyc(h,start,nxt):
        S=set(facs[h]); seq=[start,nxt]
        while len(seq)<7:
            c=[w for w in adj[seq[-1]] if w in S and w!=seq[-2]]; assert len(c)==1; seq.append(c[0])
        return seq
    O=[v for v in free if bits[node(v)]==(0,0,0)][0]
    checked=0
    for k in range(3):
        L=face_of[(k,0)]; i,j=[c for c in range(3) if c!=k]
        for (i,j) in ((i,j),(j,i)):
            ei=tuple(int(c==i) for c in range(3)); ej=tuple(int(c==j) for c in range(3)); eij=tuple(int(c in (i,j)) for c in range(3))
            A=[w for w in adj[O] if w in facs[L] and node(w)==('T',tri_at[ei])]; assert len(A)==1
            seq=cyc(L,O,A[0]); Oo,A_,M,C,D,N,F=seq
            Hi=face_of[(i,1)]; Hj=face_of[(j,1)]
            ok=(node(M)==('T',tri_at[ei]) and Hi in mem[M] and
                node(C)==('T',tri_at[eij]) and Hi in mem[C] and
                node(D)==('T',tri_at[eij]) and Hj in mem[D] and
                node(N)==('T',tri_at[ej]) and Hj in mem[N] and
                node(F)==('T',tri_at[ej]) and F in adj[O])
            assert ok,(k,i,j); checked+=1
    return checked
def algebra():
    import sympy as sp
    al,be,di,dj,Bij,Bji,Bii,Bjj,cy,dx=sp.symbols('alpha beta d_i d_j B_ij B_ji B_ii B_jj c_y d_x')
    def det(u,v): return u[0]*v[1]-u[1]*v[0]
    def sub(u,v): return (u[0]-v[0],u[1]-v[1])
    A=(1,0);M=(1+al,1);F=(0,1);N=(1,1+be)
    cxs,dys=sp.symbols('cx dy')
    # consecutive doubled areas equal 1: triangle A,M,C and triangle D,N,F
    cx=sp.solve(sp.Eq(det(sub(M,A),sub((cxs,cy),A)),1),cxs)[0]; assert sp.simplify(cx-al*cy)==0
    dy=sp.solve(sp.Eq(det(sub(N,(dx,dys)),sub(F,(dx,dys))),1),dys)[0]; assert sp.simplify(dy-be*dx)==0
    # y_i = d_i + Bii x_i + Bij x_j : y_i(A)=1, y_i(M)=0
    s1=sp.solve([di+Bii-1, di+Bii*(1+al)+Bij],[Bii,Bij],dict=True)[0]
    assert sp.simplify(s1[Bii]-(1-di))==0 and sp.simplify(s1[Bij]-(al*(di-1)-1))==0
    C=(al*cy,cy); eq=sp.expand(di+s1[Bii]*C[0]+s1[Bij]*C[1]); assert sp.simplify(eq-(di-cy))==0   # y_i(C)=0 <=> cy=d_i
    # y_j = d_j + Bji x_i + Bjj x_j : y_j(F)=1, y_j(N)=0
    s2=sp.solve([dj+Bjj-1, dj+Bji*1+Bjj*(1+be)],[Bjj,Bji],dict=True)[0]
    assert sp.simplify(s2[Bji]-(be*(dj-1)-1))==0
    D=(dx,be*dx); eq2=sp.expand(dj+s2[Bji]*D[0]+s2[Bjj]*D[1]); assert sp.simplify(eq2-(dj-dx))==0   # y_j(D)=0 <=> dx=d_j
    # y_i(D)=1 with D=(d_j,beta d_j)
    eq3=sp.expand(di+s1[Bii]*dj+s1[Bij]*be*dj-1)
    rel=sp.expand((di-1)*(dj-1)-be*dj*s1[Bij])        # claimed: beta d_j B_ij = (d_i-1)(d_j-1)
    assert sp.simplify(eq3+rel)==0 or sp.simplify(eq3-rel)==0
    # d_i=1 forces B_ij=-1
    assert sp.simplify(s1[Bij].subs(di,1)+1)==0
    return True
def lemma(trials=200000,seed=1):
    import numpy as np
    rng=np.random.default_rng(seed); found=0
    for _ in range(trials):
        n=int(rng.integers(2,5)); B=rng.normal(size=(n,n)); 
        B=np.where(np.eye(n)==1,-np.abs(B)*3,np.abs(B))       # negative diagonal, nonnegative off-diagonal
        t=np.abs(rng.normal(size=n))+0.05
        if np.all(B@t<0) and abs(np.linalg.det(B))>1e-9:
            Bi=np.linalg.inv(B); assert np.all(Bi<=1e-9),(B,t); found+=1
    return found
if __name__=="__main__":
    print("contracted graph is the cube; patterns checked:",pattern())
    print("algebra of the proof verified symbolically:",algebra())
    print("matrix lemma: random instances with B t<0:",lemma())
