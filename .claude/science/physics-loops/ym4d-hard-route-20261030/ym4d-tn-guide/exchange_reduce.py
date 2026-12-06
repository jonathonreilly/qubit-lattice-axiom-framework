"""Physical-level ratios with pre-set replica-exchange diagnostics."""
import sys
sys.tracebacklimit = 0
import re
import numpy as np
from reduce import OUT, guard, fixed, typical, write, DIRECTIONS, FEATURES

rows=[]
draws={}
for path in sorted((OUT/"exchange").glob("*.npz"))+sorted((OUT/"exchange-long").glob("*.npz")):
    guard()
    with np.load(path) as archive:
        data=archive["moments"]
        hist=np.array([list(map(int,m.split())) for m in re.findall(r"counts ([0-9 ]+)",str(archive["receipt"]))])
        runs=re.findall(r"trips (\d+) min_accept ([.0-9e+-]+) counts",str(archive["receipt"]))
    if len(runs)!=2:raise ValueError("missing exchanges")
    trips=min(int(n) for n,_ in runs)
    accept=min(float(p) for _,p in runs)
    sign_diff=np.max(abs(np.diff(data[:,:,-3:].mean(axis=1),axis=0)))
    if hist.shape!=(2,8) or np.any(hist.sum(axis=1)!=16*data.shape[1]):raise ValueError("bad sector counts")
    tv=abs(hist[0]-hist[1]).sum()/(32*data.shape[1])
    ok=trips>=2 and accept>=.05 and sign_diff<.30 and tv<=.25
    b,n,l=map(int,path.stem.split("_")[:3])
    if path.stem.split("_")[3]=="T":
        draws.setdefault((b,n,l),[]).append((ok,data,trips,accept,sign_diff,tv))
        continue
    r,se,starts,chain_se=fixed(data)
    for f,d in np.ndindex(4,4):
        if se[f,d]==0:continue
        z=abs(starts[0,f,d]-starts[1,f,d])/np.hypot(*chain_se[:,f,d])
        lower=max(0,abs(r[f,d])-5*se[f,d])
        rows.append(dict(beta=b,N=n,L=l,f=FEATURES[f],v=DIRECTIONS[d],
            R=r[f,d],SE=se[f,d],sweeps=16*data.shape[1],low=lower,usable=bool(ok and z<=3),start_z=z,
            trips=trips,accept=accept,sign_diff=sign_diff,tv=tv))
if rows:write("exchange.tsv",rows)

typ_rows=[]
for (b,n,l),group in draws.items():
    if len(group)!=24:continue
    ok,data,trips,accept,diff,tv=zip(*group)
    both={}
    for side in ("far","near"):
        r,se=typical(np.stack(data),side=="near")
        low=np.maximum(0,abs(r)-5*se)
        best=max(np.ndindex(4,4),key=lambda ix:(low[ix],abs(r[ix])))
        both.update({side+"_low":low[best],side+"_R":r[best],side+"_SE":se[best],
                     side+"_f":FEATURES[best[0]],side+"_v":DIRECTIONS[best[1]]})
    typ_rows.append(dict(beta=b,N=n,L=l,usable=all(ok),passing_draws=sum(ok),trips=min(trips),
                    accept=min(accept),sign_diff=max(diff),tv=max(tv),**both,
                    product4=4*both["far_low"]*both["near_low"]))
if typ_rows:write("exchange-typical.tsv",typ_rows)
