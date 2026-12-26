import re,glob,math
rows={}
for f in sorted(glob.glob('scan_alpha_*.txt')):
    t=open(f).read()
    m0=re.search(r'alpha=([\d.e-]+)',t)
    if not m0 or 'eps=1e-06' not in t: continue
    a=float(m0.group(1))
    d=[(float(m.group(1)),float(m.group(2)),float(m.group(3))) for m in re.finditer(r'eps=([\d.e+-]+) F=([\d.e+-]+) \+-([\d.e+-]+)',t)]
    rows[a]=d
out=[]
for a in sorted(rows):
    d=rows[a]; pred=min(1,3*a)
    sl=[]
    for i in range(len(d)-2):
        # slope over a decade-ish: eps[i] -> eps[i+2] (factor ~10)
        sl.append(math.log(d[i][1]/d[i+2][1])/math.log(d[i][0]/d[i+2][0]))
    out.append((a,pred,sl))
    print("alpha=%.4f pred=%.3f slopes(eps 1e-2..1e-6, factor~10 windows):"%(a,pred)," ".join("%.3f"%s for s in sl))
