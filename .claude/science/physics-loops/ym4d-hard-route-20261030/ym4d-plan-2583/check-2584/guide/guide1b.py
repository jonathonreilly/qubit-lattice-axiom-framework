"""GUIDE only. Diagnosis of guide1's flags for (4). Uses exact derivatives (Duhamel in the eigenbasis),
moderate spectra, and prints S for each flag. Criterion unchanged: relative violation above 1e-8."""
import numpy as np
rng=np.random.default_rng(2584)
def run(gapscale,trials=3000):
    bad=0;tests=0;worst=0;ex=None;mism=0
    for _ in range(trials):
        n=int(rng.integers(3,9)); D=2*int(rng.integers(3,9))
        # T = exp(X), X = c*ones + scale*A + b*scale*B, evaluated at a random point; T' by divided differences
        c=rng.uniform(*gapscale)/n
        A=rng.normal(size=(n,n)); A=(A+A.T)/2; B=rng.normal(size=(n,n)); B=(B+B.T)/2
        X=c*np.ones((n,n))+0.1*A; w,U=np.linalg.eigh(X); o=np.argsort(-w); w=w[o];U=U[:,o]
        lam=np.exp(w-w[0]); Bt=U.T@B@U
        dw=w[:,None]-w[None,:]
        with np.errstate(divide='ignore',invalid='ignore'):
            K=np.where(np.abs(dw)<1e-9, np.exp((w[:,None]+w[None,:])/2-w[0]), (np.exp(w[:,None]-w[0])-np.exp(w[None,:]-w[0]))/dw)
        d=K*Bt                      # T' in the eigenbasis, normalised by lambda_0
        T=(U*lam)@U.T
        if (T<=0).any(): continue
        S=(lam[1:]**D).sum()
        if S>1: continue
        tests+=1
        p=lam**D/(1+S); k=D*np.diag(d)/lam; kbar=(p*k).sum(); q=lam/(1+S)**(1/D)
        Jc=(d-np.diag(kbar/D*lam))/(1+S)**(1/D)
        m0=D//2
        F2=D*D*((np.outer(q,q)**(m0-1))*np.outer(1-p,1-p)*Jc**2).sum()
        # the finite-period form, through traces at D, 2D, 3D
        L=np.diag(q); P=np.diag(p); a=np.linalg.matrix_power(L,m0-1)
        t0=np.trace(a@Jc@a@Jc); t1=np.trace(P@a@Jc@a@Jc); t2=np.trace(P@a@Jc@P@a@Jc)
        F2t=D*D*(t0-2*t1+t2)
        if abs(F2t-F2)>1e-9*D*D*abs(t0): mism+=1
        V=np.sqrt((lam[1:]**D*(k[1:]-k[0])**2).sum()); F=np.sqrt(F2)
        Sp=(lam[1:]**D*(k[1:]-k[0])).sum()
        r1=V/((1+S)**2.5*F); r2=abs(Sp)/(np.sqrt(S)*(1+S)**2.5*F)
        if max(r1,r2)>worst: worst=max(r1,r2); ex=(n,D,S,r1,r2)
        if max(r1,r2)>1+1e-8: bad+=1
    return tests,bad,mism,worst,ex
for g in [(0.2,1.0),(1.0,3.0)]:
    print("gap scale",g,"tests,violations,(3) mismatches,worst,example:",run(g))
