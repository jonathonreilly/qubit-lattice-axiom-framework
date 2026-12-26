"""Finite controls for hot conditional weights and the geometric resolvent."""
import numpy as np
from math import log

def check(N):
    n=N-1
    T, tau, alpha, width = 1.5, 2.4, 2.3, 0.23
    t=T*alpha
    r=np.exp(-t)
    freq=1+width/N*2.**-np.arange(1,N+1)
    states=np.arange(2**N)
    bits=(states[:,None] >> np.arange(N)) & 1
    levels=bits.sum(axis=1)
    energy=bits@freq
    assert len(np.unique(energy))==len(states)
    # Each transition pair uses the first bit and one further bit.
    W=np.zeros_like(energy)
    src,dst=[],[]
    for j in range(1,N):
        x=states[bits[:,0]+bits[:,j]==0]
        y=x+1+2**j
        W[x]+=r*(1+t-T*(energy[y]-energy[x]))
        W[y]-=1
        src.extend(x)
        dst.extend(y)
    x,y=np.array(src),np.array(dst)
    exact=np.bincount(x,W[x]-W[y],minlength=len(W)).max()
    assert exact>=n*n/4
    def probs(a):
        return a/a.sum()
    hot,cold=probs(np.exp(-T*energy)),probs(np.exp(-tau*energy))
    group=lambda a:np.bincount(levels,weights=a,minlength=N+1)
    Y=group(hot*W)/group(hot)
    A=np.zeros((N+1,N+1))
    np.add.at(A,(levels[x],levels[y]),hot[x]/group(hot)[levels[x]])
    Q=A-np.diag(A.sum(axis=1))
    M=max(0,max(-Q@Y))
    assert M<5*n
    lam=.72
    v=np.linalg.solve(np.eye(N+1)-lam*r*Q,Y)
    assert np.min(v-Y+lam*r*M)>-1e-12
    z=lam*r*n/(1+lam*r*n)
    P=np.eye(N+1)+Q/n
    u=np.zeros_like(v)
    for _ in range(100):
        u=(1-z)*Y+z*P@u
    assert max(abs(u-v))<1e-12
    tilted=probs(hot*np.exp(lam*v[levels]))
    assert abs(tilted@(W-Y[levels]))<1e-12
    bad=group(cold*W)/group(cold)
    assert abs(tilted@(W-bad[levels]))>1e-9
    assert tilted@v[levels]<=1e-12
    J=cold@np.log(cold/hot)
    assert J>=lam*group(cold)@v-1e-12
    p=group(hot*bits[:,0])/group(hot)
    assert np.all(np.diff(p)>=-1e-12)
    assert max(np.diff(p))<=np.exp(T*width/N)/N+1e-12
    print(N,exact,M)
for N in (5,8,11,14): check(N)
print("weighted bins, tilted law, signed costs and resolvent passed")
