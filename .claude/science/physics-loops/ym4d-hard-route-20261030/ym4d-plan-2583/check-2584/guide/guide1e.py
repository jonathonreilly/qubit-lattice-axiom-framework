"""GUIDE audit: replay guide1's own 400 draws in normalised form (T/lambda_0, exact derivative of exp,
1-p_0 = S/(1+S)). Counts NaN or infinite values explicitly, so that a silent NaN cannot hide a flag.
Criteria fixed before the run: (4) flagged if a ratio exceeds 1+1e-8; (3) flagged if the two sides differ
by more than 1e-9 of the largest of the three terms."""
import numpy as np
rng=np.random.default_rng(2584)
tests=bad4=bad3=nonfin=0; worst=0.; smallS=0; skipped=0
for trial in range(400):
    n=int(rng.integers(3,9))
    A=rng.normal(size=(n,n)); A=(A+A.T)/2; B=rng.normal(size=(n,n)); B=(B+B.T)/2
    C=np.ones((n,n))*rng.uniform(0.5,3); b=rng.uniform(-1,1)
    X=C+0.3*A+b*0.3*B; Y=0.3*B
    w,U=np.linalg.eigh(X); o=np.argsort(-w); w=w[o]; U=U[:,o]
    if (((U*np.exp(w))@U.T)<=0).any(): skipped+=1; continue
    D=2*int(rng.integers(3,9)); v=w-w[0]; lam=np.exp(v)
    S=np.exp(D*v[1:]).sum()
    if S>1: skipped+=1; continue
    tests+=1; smallS+= S<1e-14
    dv=v[:,None]-v[None,:]
    K=np.where(np.abs(dv)<1e-9,np.exp((v[:,None]+v[None,:])/2),
               np.exp((v[:,None]+v[None,:])/2)*np.sinh(dv/2)/np.where(np.abs(dv)<1e-9,1,dv/2))
    d=K*(U.T@Y@U); p=np.exp(D*v)/(1+S); q=lam/(1+S)**(1/D); m0=D//2
    kr=D*np.diag(d)/lam                      # k_i
    rel=kr-kr[0]; kb=(p*rel).sum()           # kbar - k_0
    Jc=(d-np.diag(np.diag(d)))/(1+S)**(1/D)+np.diag(q*(rel-kb)/D)
    om=1-p; om[0]=S/(1+S)
    W=np.outer(q,q)**(m0-1)*Jc**2
    F2=D*D*(W*np.outer(om,om)).sum()
    t=[W.sum(),(W*p[:,None]).sum(),(W*np.outer(p,p)).sum()]
    F2t=D*D*(t[0]-2*t[1]+t[2])
    V=np.sqrt((np.exp(D*v[1:])*rel[1:]**2).sum()); Sp=abs((np.exp(D*v[1:])*rel[1:]).sum()); F=np.sqrt(F2)
    a=[V/((1+S)**2.5*F),Sp/(np.sqrt(S)*(1+S)**2.5*F)]
    if not np.all(np.isfinite(a+[F2,F2t])): nonfin+=1; continue
    worst=max(worst,*a); bad4+= max(a)>1+1e-8; bad3+= abs(F2t-F2)>1e-9*D*D*t[0]
print("draws 400 tests",tests,"skipped",skipped,"tests with S<1e-14",smallS)
print("non-finite",nonfin,"flags (4)",bad4,"flags (3)",bad3,"largest ratio in (4) %.7f"%worst)
