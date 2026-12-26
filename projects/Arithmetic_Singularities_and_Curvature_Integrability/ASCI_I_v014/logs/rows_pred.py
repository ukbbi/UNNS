import numpy as np, json
from scipy.special import betaln, gammaln, comb
def pi_k(al,B,K=None):
    k=np.arange(0,B+1) if K is None else np.arange(0,K+1)
    return np.exp(gammaln(B+1)-gammaln(k+1)-gammaln(B-k+1)+betaln(al+k,2*al+B-k)-betaln(al,2*al))
def E3(al,B):
    p=pi_k(al,B); assert abs(p.sum()-1)<1e-8
    return np.sum(4*p**3*(1-p)+p**4)
res=json.load(open('finiteB.json'))
print("alpha  B   measured P(deg)   3*E3 (rows lower-bound estimate)  ratio")
out={}
for al in (0.2,0.25,1/3,0.5,1.0,2.0):
    for B in (100,300,1000,3000):
        m=res['%g_%d'%(al,B)]['deg']; p=3*E3(al,B)
        print("%.4f %5d  %.5f   %.5f   %.3f"%(al,B,m,p,m/p)); out['%g_%d'%(al,B)]=(m,p)
json.dump(out,open('rows_pred.json','w'))
# asymptotic constant 12 (G(3a)/G(2a))^3 S(a)
from scipy.special import gamma as G
for al in (0.2,0.25,1/3,0.5):
    k=np.arange(0,2_000_000); t=np.exp(gammaln(al+k)-gammaln(al)-gammaln(k+1))
    S=np.sum(t**3)  # converges for al<2/3 (tail ~ k^{3(al-1)})
    print("alpha=%.4f  S=%.4f  predicted limit of P(deg)*B^{3a} = %.3f"%(al,S,12*(G(3*al)/G(2*al))**3*S))
