"""MICS-I version 011: fixed-prefix transfer to source 1.  A legal prefix V from state 1 ending at a multiple of N_min(1) makes every padded word V.x admissible
at 1, hence N_min(m)=1 for all m (Theorem 10.10 / Corollary 10.11 applied to the padded grammar); endpoints translate by Delta(V)."""
import sys,itertools; sys.path.insert(0,'.')
import grammar as G, gen_check as GC, simplereg as SR
def prefix_state(V):
    N=1
    for n in V:
        assert N%n==0; N=N*(n+1)**2//n
    return N
def padded(words,V): return [tuple(V)+tuple(x) for x in words]
def study(L=(1,2,4,6),V=(1,1,2)):
    prism=G.product_words([[L[0],L[1],L[2]],[L[0],L[3]]]); pyr=G.product_words([[L[0],L[1]],[L[2],L[3]]])+[(L[0],L[0])]
    out={'letters_independent':G.affinely_independent(list(L)),'prefix_state':prefix_state(V)}
    ps=G.primes_of(set(L)|set(V))
    for nm,ws in (('prism',prism),('pyramid',pyr)):
        Nm=[G.min_state_formula(ws,m)[0] for m in (1,2,3)]
        pw=padded(ws,V); Np=[G.min_state_formula(pw,m)[0] for m in (1,2,3)]
        adm=[G.admissible_everywhere(1,pw,m) for m in (1,2,3,4)]
        E0=G.endpoints(ws,ps); E1=G.endpoints(pw,ps); dV=tuple(sum(c) for c in zip(*[G.wvec(n,ps) for n in V]))
        trans=sorted(tuple(a+b for a,b in zip(e,dV)) for e in E0)==sorted(E1)
        out[nm]=dict(N_min_unpadded=Nm,N_min_padded=Np,admissible_at_1=adm,translated=trans,block_length_unpadded=len(ws[0]),block_length_padded=len(pw[0]),divides=(prefix_state(V)%Nm[0]==0))
    return out
if __name__=="__main__":
    import json; r=study(); print(json.dumps(r,indent=1)); json.dump(r,open('../data/source1.json','w'),indent=1)
