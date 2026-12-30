from pathlib import Path
from fractions import Fraction as F
from mics2_core import inverse
import json
P=Path(__file__).resolve().parent

def section(W,p,i=0,j=1):
    r=len(W[0]);mu=[sum(q*w[k] for q,w in zip(p,W)) for k in range(r)];X=[[F(w[k])-mu[k] for k in range(r)] for w in W]
    G=[[sum(q*v[a]*v[b] for q,v in zip(p,X)) for b in range(r)] for a in range(r)];I=inverse(G)
    def T(a,b):return [sum(q*v[a]*v[b]*v[k] for q,v in zip(p,X)) for k in range(r)]
    def ip(a,b):return sum(x*y*I[k][l] for k,x in enumerate(a) for l,y in enumerate(b))
    return (ip(T(i,j),T(i,j))-ip(T(i,i),T(j,j)))/(4*(G[i][i]*G[j][j]-G[i][j]**2))

def main():
    assert section([[0,0],[1,0],[0,1]],[F(1,3)]*3)==F(1,4)
    W=[[0,0,0],[1,0,0],[0,1,0],[1,1,0],[F(1,2),F(1,2),1]];out=[]
    for e in [F(1,2),F(1,10),F(1,100),F(1,1000),F(1,10000)]:
        K=section(W,[(1-e)/4]*4+[e]);assert K==-e/(4*(1-e));out.append(dict(off_mass=str(e),K=str(K)))
    print(out,flush=True);(P/'face_limit.json').write_text(json.dumps(dict(status='PASS',face_K=0,values=out),indent=1)+'\n')
if __name__=='__main__':main()

