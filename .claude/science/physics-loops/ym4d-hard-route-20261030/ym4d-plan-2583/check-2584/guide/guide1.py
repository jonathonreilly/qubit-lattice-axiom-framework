"""GUIDE only (not a proof step). Criteria fixed before the run:
 a violation is any inequality of PLAN (3),(4),(5)-(9),(8),(11),(17) failing by more than 1e-8 relative
 on the random finite families below. Small values prove nothing."""
import numpy as np
rng=np.random.default_rng(2584)
def fam(n,rng,scale=0.3):
    # smooth family of symmetric positive definite matrices with positive entries
    A=rng.normal(size=(n,n)); A=(A+A.T)/2; B=rng.normal(size=(n,n)); B=(B+B.T)/2
    C=np.ones((n,n))*rng.uniform(0.5,3)
    def H(b): return -(C+scale*A+b*scale*B)
    def T(b):
        w,U=np.linalg.eigh(H(b)); return (U*np.exp(-w))@U.T
    return T
def dT(T,b,h=1e-5): return (T(b+h)-T(b-h))/(2*h)
bad=0; tests=0; worst=0
for trial in range(400):
    n=rng.integers(3,9); T=fam(n,rng); b=rng.uniform(-1,1)
    M=T(b); M1=dT(T,b)
    if (M<=0).any(): continue
    lam,U=np.linalg.eigh(M); o=np.argsort(-lam); lam=lam[o]; U=U[:,o]
    D=2*int(rng.integers(3,9))
    r=lam/lam[0]; S=(r[1:]**D).sum()
    if S>1: continue
    tests+=1
    ZD=(lam**D).sum(); Z2=(lam**(2*D)).sum(); Z3=(lam**(3*D)).sum()
    d=U.T@M1@U
    c=np.trace(np.linalg.matrix_power(M,D-1)@M1)/ZD
    J=M1-c*M
    def Uv(v,l): return np.trace(np.linalg.matrix_power(M,l-1)@J@np.linalg.matrix_power(M,v-l-1)@J)/(lam**v).sum()
    m0=D//2
    F2=D*D*(Uv(D,m0)-2*Z2/ZD**2*Uv(2*D,m0)+Z3/ZD**3*Uv(3*D,3*m0))
    q=lam/ZD**(1/D); p=q**D; Jc=U.T@J@U/ZD**(1/D)
    F2s=D*D*((np.outer(q,q)**(m0-1))*np.outer(1-p,1-p)*Jc**2).sum()
    if abs(F2-F2s)>1e-6*max(1e-12,abs(F2s)): bad+=1; print("spectral form mismatch",F2,F2s)
    k=D*np.diag(d)/lam
    V=np.sqrt((r[1:]**D*(k[1:]-k[0])**2).sum()); F=np.sqrt(max(F2s,0))
    Sp=(r[1:]**D*(k[1:]-k[0])).sum()
    a1=V/((1+S)**2.5*F); a2=abs(Sp)/(np.sqrt(S)*(1+S)**2.5*F); worst=max(worst,a1,a2)
    if a1>1+1e-8 or a2>1+1e-8: bad+=1; print("violation (4)",a1,a2)
print("tests (3),(4):",tests,"violations:",bad,"largest ratio:",worst)

# (8)-(9): narrow avoided crossing, integrated excess must be bounded uniformly in the width eps
def excess(eps,n,D=6,N=200001):
    # three levels: vacuum 1, two excited crossing at beta=0 with off-diagonal eps
    I=0.5; b=np.linspace(-I,I,N)
    r0=np.exp(-2.0/D)
    e1=r0*np.exp(b/D); e2=r0*np.exp(-b/D)
    # rotate by an avoided crossing: 2x2 block [[e1,eps],[eps,e2]]
    m=(e1+e2)/2; dl=(e1-e2)/2; R=np.sqrt(dl**2+eps**2); l1=m+R; l2=m-R
    de1=e1/D; de2=-e2/D
    dm=(de1+de2)/2; dd=(de1-de2)/2
    # T' = dm I + dd sigma_z ; off-diagonal element in eigenbasis = dd*eps/R (up to sign)
    off=dd*eps/R
    Z=1+l1**D+l2**D
    q1=l1/Z**(1/D); q2=l2/Z**(1/D); p1=q1**D; p2=q2**D
    ex=2*D*D*(1+l1**D+l2**D)*(q1*q2)**(D/2-1)*(off/Z**(1/D))**2*(1-(p1-p2)**2)**n
    return np.trapezoid(ex,b) if hasattr(np,'trapezoid') else np.trapz(ex,b)
print("integrated close-level excess (rows: eps; columns: n)")
for eps in [1e-1,1e-2,1e-3,3e-4]:
    print(eps,[float('%.3e'%excess(eps,n)) for n in (0,10**2,10**4,10**6)])
