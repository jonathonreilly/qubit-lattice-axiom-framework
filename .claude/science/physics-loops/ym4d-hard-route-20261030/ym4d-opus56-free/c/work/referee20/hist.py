# equal-weight / histogram look at time series near the transition
import sys
from math import *
for fn in sys.argv[1:]:
    v=[float(l) for l in open(fn) if l[0] not in "#T"]
    lo,hi,nb=0.22,0.60,38; h=[0]*nb
    for x in v:
        k=int((x-lo)/(hi-lo)*nb)
        if 0<=k<nb:h[k]+=1
    # crossings between phases with hysteresis thresholds
    s=None;cr=0
    for x in v:
        t=0 if x<0.35 else 1 if x>0.46 else None
        if t is not None:
            if s is not None and t!=s: cr+=1
            s=t
    print(fn,"n",len(v),"fraction e>0.40: %.3f"%(sum(x>0.40 for x in v)/len(v)),"passages",cr)
    print("   "," ".join("%.2f:%d"%(lo+(k+0.5)*(hi-lo)/nb,h[k]) for k in range(nb) if h[k]))
