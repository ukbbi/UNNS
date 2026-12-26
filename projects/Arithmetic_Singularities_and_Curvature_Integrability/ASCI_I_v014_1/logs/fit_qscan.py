import re,json,numpy as np
from scipy.optimize import least_squares
out={}
def load(a):
    rows=[]
    N=None
    for l in open(f'qscan_alpha_{a}.txt'):
        m=re.match(r'alpha=\S+ N=(\d+)',l)
        if m: N=int(m.group(1))
        m=re.match(r'Q=(\S+) G=(\S+) \+-(\S+) Q\^2G=(\S+)',l)
        if m: rows.append((float(m.group(1)),float(m.group(2)),float(m.group(3)),N))
    return rows
for a in ['0.03','0.05','0.08','0.1','0.125','0.15','0.2']:
    al=float(a); rows=[r for r in load(a) if r[0]<=1280 and r[1]*r[3]>=100]
    Q=np.array([r[0] for r in rows]); y=Q**2*np.array([r[1] for r in rows]); e=Q**2*np.array([max(r[2],1e-30) for r in rows])
    res={}
    # fixed-exponent two-term fit
    ex=1-8*al
    if abs(ex)<1e-9: X=np.log(Q)
    else: X=Q**ex
    A=np.vstack([np.ones_like(Q),X]).T/e[:,None]
    c,rs,_,_=np.linalg.lstsq(A,y/e,rcond=None)
    cov=np.linalg.inv(A.T@A); chi2=float(np.sum((A@c-y/e)**2))
    res['fixed']=dict(c0=c[0],c1=c[1],c1_err=float(np.sqrt(cov[1,1])),chi2=chi2,dof=len(Q)-2)
    # free exponent
    f=lambda p:(p[0]+p[1]*Q**p[2]-y)/e
    best=None
    for e0 in (ex,0.1,0.3,-0.3):
        try:
            s=least_squares(f,[c[0],max(abs(c[1]),1e-3),e0] if abs(ex)>1e-9 else [y[0],0.003,0.01])
            if best is None or s.cost<best.cost: best=s
        except Exception as ex_: pass
    J=best.jac; cov=np.linalg.pinv(J.T@J)
    res['free']=dict(c0=best.x[0],c1=best.x[1],exp=best.x[2],exp_err=float(np.sqrt(cov[2,2])),chi2=2*best.cost,n=len(Q))
    out[a]=dict(predicted_exponent=ex,**res,Q=Q.tolist(),Q2G=y.tolist(),err=e.tolist())
    print(a,"pred exp %.3f"%ex,"fixed: c0=%.4f c1=%.5g+-%.2g chi2/dof=%.2f/%d"%(c[0],c[1],res['fixed']['c1_err'],chi2,len(Q)-2)," free exp=%.3f+-%.3f chi2=%.2f"%(best.x[2],res['free']['exp_err'],res['free']['chi2']))
json.dump(out,open('qscan_fits.json','w'),default=float)
