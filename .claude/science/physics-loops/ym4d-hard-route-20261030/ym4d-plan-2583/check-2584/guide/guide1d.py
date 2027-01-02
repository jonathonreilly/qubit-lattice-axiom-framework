"""GUIDE diagnosis: replay guide1's own draws; for each flagged case compare its computed diagonal of J
with q_i (k_i - kbar)/D, which is an identity in exact arithmetic."""
import numpy as np
rng=np.random.default_rng(2584)
def fam(n,rng,scale=0.3):
    A=rng.normal(size=(n,n)); A=(A+A.T)/2; B=rng.normal(size=(n,n)); B=(B+B.T)/2
    C=np.ones((n,n))*rng.uniform(0.5,3)
    def T(b):
        w,U=np.linalg.eigh(C+scale*A+b*scale*B); return (U*np.exp(w))@U.T
    return T
flag=0; small=0; rel=[]; smin=[]
for trial in range(400):
    n=rng.integers(3,9); T=fam(n,rng); b=rng.uniform(-1,1); M=T(b); h=1e-5; M1=(T(b+h)-T(b-h))/(2*h)
    if (M<=0).any(): continue
    lam,U=np.linalg.eigh(M); o=np.argsort(-lam); lam=lam[o]; U=U[:,o]; D=2*int(rng.integers(3,9))
    r=lam/lam[0]; S=(np.abs(r[1:])**D).sum()
    if S>1: continue
    ZD=(lam**D).sum(); d=U.T@M1@U; c=np.trace(np.linalg.matrix_power(M,D-1)@M1)/ZD
    J=M1-c*M; q=lam/ZD**(1/D); p=q**D; Jc=U.T@J@U/ZD**(1/D); k=D*np.diag(d)/lam
    ident=q*(k-D*c)/D
    e=np.max(np.abs(np.diag(Jc)-ident)[1:]/np.maximum(1e-300,np.abs(ident[1:])))
    V=np.sqrt((r[1:]**D*(k[1:]-k[0])**2).sum()); m0=D//2
    om=1-p; om[0]=S/(1+S)
    F=np.sqrt(D*D*((np.outer(np.abs(q),np.abs(q))**(m0-1))*np.outer(om,om)*Jc**2).sum())
    a1=V/((1+S)**2.5*F) if F>0 else np.inf
    if a1>1+1e-8:
        flag+=1; rel.append(a1); smin.append(abs(r[1:]).min())
        if flag<=6: print("flag a1=%.6f S=%.2e min r=%.2e  k0-Dc=%.3e  identity rel err=%.2e  c=%.3f"%(a1,S,abs(r[1:]).min(),k[0]-D*c,e,c))
print("flags",flag,"median S?",np.median(smin))
