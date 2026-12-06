"""Check the sector envelope against an explicit scalar mixture and deletion replay."""
import sys
sys.tracebacklimit = 0
from itertools import product
import csv
from pathlib import Path
import numpy as np
from reduce import guard, read
from sector_reduce import intervals, envelope

def scalar(data, f, d, cut=None):
    parts=[]
    for chain,blocks in enumerate(data):
        if cut and cut[0]==chain:
            _,start,width=cut
            blocks=np.concatenate([blocks[:start],blocks[start+width:]])
        F,H,S,FS=blocks[:,[f,4+f,8+d,12+4*f+d]].mean(axis=0)
        parts.append(np.array([FS-F*S,F,S,H]))
    return np.stack(parts)

def scalar_intervals(data, f, d):
    pair=scalar(data,f,d)
    err=abs(pair[0]-pair[1])/2
    for width in (4,16):
        var=np.zeros(4)
        for c in (0,1):
            sub=[scalar(data,f,d,(c,j,width)).mean(axis=0) for j in range(0,data.shape[1],width)]
            var+=(len(sub)-1)*np.var(sub,axis=0)
        err=np.maximum(err,np.sqrt(var))
    mid=pair.mean(axis=0)
    return mid-5*err,mid+5*err,mid

guard()
path=Path("sectors/300_1_4_R_00_0.npz")
data=read(path)
est,se=intervals(data,False)
low,en=envelope(est,5*se)
rng=np.random.default_rng(888003)
for f,d in product(range(4),repeat=2):
    truth=[scalar_intervals(sec,f,d) for sec in data]
    lower,upper,mid=map(np.stack,zip(*truth))
    minima=[np.inf,np.inf]
    for i,j in product(range(8),repeat=2):
        fd=[lower[i,1]-upper[j,1],upper[i,1]-lower[j,1]]
        sd=[lower[i,2]-upper[j,2],upper[i,2]-lower[j,2]]
        mixed=[v*w for v,w in product(fd,sd)] if i!=j else [0.]
        for k,(ci,cj,h) in enumerate([(lower[i,0],lower[j,0],min(mixed)),
                                        (-upper[i,0],-upper[j,0],-max(mixed))]):
            # Complete the square. Evaluate its vertex only when it lies inside.
            smallest=min(ci,cj)
            slope=ci-cj+h
            if h<0 and slope<0 and slope-2*h>0:
                smallest=min(smallest,cj+slope*slope/(4*h))
            minima[k]=min(minima[k],smallest)
    np.testing.assert_allclose(minima,low[:,f,d],rtol=1e-8,atol=1e-8)
    np.testing.assert_allclose(upper[:,3].max(),en[f],rtol=1e-9)
    # Point envelope versus direct total covariance under uneven positive mixtures.
    point,energy=envelope(est,0)
    for j in range(25):
        p=rng.dirichlet(np.ones(8)/2)
        cov,F,S,H=mid.T
        actual=(p@(cov+F*S)-(p@F)*(p@S))/np.sqrt(p@H)
        bound=max(0,point[:,f,d].max())/np.sqrt(energy[f])
        if bound>abs(actual)+1e-9:raise RuntimeError("invalid sector envelope")
print("scalar sector replay passed: 16 directions, 64 sector pairs and 400 trial mixtures")
