import sys, json
sys.path.insert(0,'.')
import exactcurv as EC
cs=EC.CASES4(); out=[]
for n in sys.argv[2:]:
    out.append(EC.run(n,cs[n])); json.dump(out,open(sys.argv[1],'w'),indent=1)
