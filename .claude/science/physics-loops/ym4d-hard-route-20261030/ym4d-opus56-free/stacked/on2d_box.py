import numpy as np, sys
sys.path.insert(0,'work')
from on2d import setup,cov
def line(Lt,Ls,m):
    beta,G=setup(Lt,Ls,m*m); EE,BB,EB=cov(G)
    h=Lt//2
    tot=EB.sum(axis=1)                       # summed over space
    k=EB[1:h+1,0].argmin()+1
    print("Lt=%3d Ls=%3d m=%.3f beta=%7.3f | on axis: min %.2e at t=%d, t=Lt/2: %+.2e (rho %+.3f) | space sum t=Lt/2: %+.2e"%(
        Lt,Ls,m,beta,EB[1:h+1,0].min(),k,EB[h,0],EB[h,0]/np.sqrt(abs(EE[h,0]*BB[h,0])),tot[h]))
print("cubic boxes, from large to small in units of the correlation length")
for m in (1.,.3,.1,.03,.01,.003,.001): line(32,32,m)
print("long boxes"); 
for m in (.3,.1,.03,.01,.003,.001): line(64,8,m)
print("hot wide boxes")
for m in (1.,.3,.1,.03,.01,.003,.001): line(8,128,m)
