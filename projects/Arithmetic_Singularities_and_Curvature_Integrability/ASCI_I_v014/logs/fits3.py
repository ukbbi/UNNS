import re,glob,math,numpy as np,json
from scipy.optimize import curve_fit
def load(a):
    f=glob.glob('scan_alpha_%s*.txt'%a)[0]; t=open(f).read()
    d=np.array([(float(m.group(1)),float(m.group(2)),float(m.group(3))) for m in re.finditer(r'eps=([\d.e+-]+) F=([\d.e+-]+) \+-([\d.e+-]+)',t)])
    return d[:,0],d[:,1],d[:,2]
out={}
for a,al in [('0.1',0.1),('0.2',0.2),('0.25',0.25),('0.3',0.3)]:
    e,F,s=load(a)
    for name,mask in [("eps<=3e-3",e<=3e-3),("eps<=1e-4",e<=1e-4)]:
        f=lambda x,A,B,C: A*x**(3*al)*(1+B*x**al)+C*x
        p,c=curve_fit(f,e[mask],F[mask],sigma=s[mask],absolute_sigma=True,p0=[3,-1,0.5],maxfev=100000)
        chi=np.sum(((F[mask]-f(e[mask],*p))/s[mask])**2)/(mask.sum()-3)
        # rel. misfit
        rel=np.abs(F[mask]/f(e[mask],*p)-1).max()
        print("alpha=%s %s: A=%.3f B=%.3f C=%.3f chi2/dof=%.1f max rel misfit=%.4f"%(a,name,*p,chi,rel))
        out[a+name]=dict(A=p[0],B=p[1],C=p[2],chi2=chi,relmis=rel)
json.dump(out,open('scan_fits3.json','w'),indent=1)
