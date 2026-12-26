import re,glob,math,numpy as np,json
from scipy.optimize import curve_fit
def load(a):
    f=glob.glob('scan_alpha_%s*.txt'%a)[0]; t=open(f).read()
    d=np.array([(float(m.group(1)),float(m.group(2)),float(m.group(3))) for m in re.finditer(r'eps=([\d.e+-]+) F=([\d.e+-]+) \+-([\d.e+-]+)',t)])
    return d[:,0],d[:,1],d[:,2]
out={}
for a,al in [('0.1',0.1),('0.2',0.2),('0.25',0.25),('0.3',0.3)]:
    e,F,s=load(a); m=e<=3e-3
    # model: F = A e^{3a}(1 + B e^{g}) + C e  ; g free; p fixed
    def f(x,A,B,g,C): return A*x**(3*al)*(1+B*x**g)+C*x
    best=None
    for g0 in [al,2*al,0.5*al,1-3*al,0.5]:
        try:
            p,c=curve_fit(f,e[m],F[m],sigma=s[m],absolute_sigma=True,p0=[3,-1,g0,1],maxfev=200000)
            chi=np.sum(((F[m]-f(e[m],*p))/s[m])**2)/(m.sum()-4)
            if best is None or chi<best[0]: best=(chi,p)
        except Exception as ex: pass
    # model with free p, no corrections: F = A e^p
    def g2(x,A,p): return A*x**p
    p2,c2=curve_fit(g2,e[m][-4:],F[m][-4:],sigma=s[m][-4:],absolute_sigma=True,p0=[3,3*al])
    # pure power-law fit with Richardson-type extrapolation of local slope: slope(k)=p-D*r^k
    print("alpha=%s pred p=%.3f | fixed-p 4-param fit: chi2/dof=%.2f A=%.3f B=%.3f g=%.3f C=%.3f"%(a,3*al,best[0],*best[1]), "| free-p last 4 pts: p=%.4f"%p2[1])
    out[a]=dict(chi2=best[0],A=best[1][0],B=best[1][1],g=best[1][2],C=best[1][3],p_last4=p2[1])
json.dump(out,open('scan_fits2.json','w'),indent=1)
