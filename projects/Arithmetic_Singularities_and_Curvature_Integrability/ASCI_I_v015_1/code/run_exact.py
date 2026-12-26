import json,subprocess,sys,math
from math import gamma
import os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
c=json.load(open('logs/classes400.json'))[0]
V=sum([[x,y] for x,y in c['V']],[]); alpha=float(sys.argv[1])
for B in map(int,sys.argv[2:]):
    out=subprocess.run(['code/exactP',str(alpha),str(B)]+[str(v) for v in V]+['1'],capture_output=True,text=True).stdout.split()
    P=float(out[2]); K=3*math.factorial(7)*(gamma(3*alpha)/gamma(alpha)**3)**7
    print(B,out[1],P,"P*B^(14a)/K =",P*B**(14*alpha)/K,flush=True)
