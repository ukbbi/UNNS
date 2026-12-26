import re,glob,math,numpy as np
from scipy.optimize import curve_fit
def load(a):
    f=glob.glob('scan_alpha_%s*.txt'%a)[0]; t=open(f).read()
    d=np.array([(float(m.group(1)),float(m.group(2)),float(m.group(3))) for m in re.finditer(r'eps=([\d.e+-]+) F=([\d.e+-]+) \+-([\d.e+-]+)',t)])
    return d[:,0],d[:,1],d[:,2]
res={}
print("Model 1: F = A eps^{3a} + B eps  (fixed exponent 3a), eps<=1e-3  [alpha<1/3]")
for a,al in [('0.1',0.1),('0.2',0.2),('0.25',0.25),('0.3',0.3)]:
    e,F,s=load(a); m=e<=1e-3
    f=lambda x,A,B,g=3*al:A*x**g+B*x
    p,c=curve_fit(f,e[m],F[m],sigma=s[m],absolute_sigma=True,p0=[1,1])
    chi=np.sum(((F[m]-f(e[m],*p))/s[m])**2)/(m.sum()-2)
    # free exponent three-parameter fit  F = A eps^g + B eps
    f3=lambda x,A,g,B:A*x**g+B*x
    p3,c3=curve_fit(f3,e[m],F[m],sigma=s[m],absolute_sigma=True,p0=[1,3*al,1],maxfev=20000)
    chi3=np.sum(((F[m]-f3(e[m],*p3))/s[m])**2)/(m.sum()-3)
    print("alpha=%s fixed g=%.3f: A=%.4f B=%.3f chi2/dof=%.2f | free: g=%.4f+-%.4f A=%.4f B=%.3f chi2/dof=%.2f"%(a,3*al,p[0],p[1],chi,p3[1],math.sqrt(c3[1,1]),p3[0],p3[2],chi3))
    res[a]=dict(A=p[0],B=p[1],chi2=chi,gfree=p3[1],gerr=math.sqrt(c3[1,1]))
print("alpha=1/3: F/eps = a ln(1/eps)+b")
e,F,s=load('0.3333'); y=F/e; x=np.log(1/e); m=e<=1e-3
cf=np.polyfit(x[m],y[m],1); print(" fit slope=%.4f intercept=%.3f"%tuple(cf)," residual max=%.3f"%np.abs(y[m]-np.polyval(cf,x[m])).max())
cf2=np.polyfit(x[m],y[m],2); print(" quadratic coeff in ln:",cf2)
res['third']=dict(a=cf[0],b=cf[1])
import json; json.dump(res,open('scan_fits.json','w'),indent=1)
