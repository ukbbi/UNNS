import re,numpy as np,json
pred={0.1:4.75289,0.2:8.89917,0.25:15.25374}
out={}
for a,c in pred.items():
    d=[(float(m.group(1)),float(m.group(2))) for l in open(f'scan_alpha_{a}.txt') for m in [re.match(r'eps=(\S+) F=(\S+)',l)] if m]
    e=np.array([x for x,_ in d]); y=np.array([f/x**(3*a) for x,f in d])
    res={}
    for name,exps in (('a,2a',[a,2*a]),('a,2a,1-3a',[a,2*a,1-3*a])):
        ex=sorted(set(np.round(exps,6)))
        for k0 in (2,4):
            A=np.vstack([np.ones_like(e)]+[e**p for p in ex]).T[k0:]
            sol=np.linalg.lstsq(A,y[k0:],rcond=None)[0]; res[f'{name} from#{k0}']=round(float(sol[0]),4)
    out[a]=dict(predicted=c,raw_last=float(y[-1]),fits=res)
    print(a,c,"last",round(float(y[-1]),4),res)
json.dump(out,open('cfit.json','w'),indent=1)
