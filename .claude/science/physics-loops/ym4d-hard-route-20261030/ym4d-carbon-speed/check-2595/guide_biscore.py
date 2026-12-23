"""Row 2595 guide C (floating point, never a proof step): the bi-centred block score identity.
Random positive definite, entrywise positive symmetric families T(beta) on 3..7 states.
All beta-derivatives are exact (perturbation formulas), no finite differences.
(*) m r^m (k_i-k_0)/D = E[N F_i(X_0)F_i(X_m)] + 2 r^m <(1-Q)(1+Q)^{-1} a, F_i^2>_nu ,  Q = P^m."""
import os
os.environ["OPENBLAS_NUM_THREADS"]=os.environ["VECLIB_MAXIMUM_THREADS"]="1"
import numpy as np
rng=np.random.default_rng(2595)
w=dict(cent=0,var=0,star=0,div=0,sumrule=0); floor=True; minr=1
for trial in range(400):
    n=int(rng.integers(3,8)); b=rng.uniform(0.3,2.0); m=int(rng.integers(1,7)); D=12
    g=rng.normal(size=(n,n)); P=g@g.T; P/=np.sqrt(np.outer(np.diag(P),np.diag(P))); v=rng.uniform(0,1,n)
    G=P-np.add.outer(v,v); T=np.exp(b*G); Tp=G*T
    lam,U=np.linalg.eigh(T); lam=lam[::-1]; U=U[:,::-1]; U[:,0]=np.abs(U[:,0]); O=U[:,0]
    if lam[-1]<=1e-13*lam[0]: continue
    X=U.T@Tp@U; l0p=X[0,0]; Op=sum(U[:,j]*X[j,0]/(lam[0]-lam[j]) for j in range(1,n))
    A=T/lam[0]; Ap=Tp/lam[0]-A*l0p/lam[0]; pw=[np.eye(n)]
    for _ in range(m): pw.append(pw[-1]@A)
    Am=pw[m]; Amp=sum(pw[j]@Ap@pw[m-1-j] for j in range(m))
    a=Op/O; p=Am*O[None,:]/O[:,None]; M=Amp/Am+a[None,:]-a[:,None]; nu=O**2; J=nu[:,None]*p; I=np.eye(n)
    R=np.linalg.inv(I+p); gg=2*R@a; ff=-p@gg; N=M-ff[:,None]-gg[None,:]; LQ=(I-p)@R@a
    w['cent']=max(w['cent'],np.abs((p*N).sum(1)).max(),np.abs((J*N).sum(0)/nu).max())
    EM,EN=(J*M**2).sum(),(J*N**2).sum(); V=4*(nu*a*LQ).sum()
    w['var']=max(w['var'],abs(EM-EN-V)/EM); floor&=V>=4*(nu*((I-p)@a)**2).sum()*(1-1e-12)
    k=np.array([D*X[i,i]/lam[i] for i in range(n)]); r=lam/lam[0]; t=2.0*m+1; dS=0; rhsS=0
    kap=np.zeros((n,n)); rho=np.zeros(n)
    for i in range(1,n):
        F=U[:,i]/O; E1=(J*N*np.outer(F,F)).sum(); L1=(nu*LQ*F**2).sum()
        e=abs(m*r[i]**m*(k[i]-k[0])/D-E1-2*r[i]**m*L1); w['star']=max(w['star'],e)
        if r[i]**m>1e-3: w['div']=max(w['div'],e/r[i]**m)
        kap+=r[i]**(t-m)*np.outer(F,F); rho+=r[i]**t*F**2; dS+=t/D*r[i]**t*(k[i]-k[0])
    rhsS=t/m*(J*N*kap).sum()+2*t/m*(nu*LQ*rho).sum(); w['sumrule']=max(w['sumrule'],abs(dS-rhsS)/(1+abs(dS)))
print("N centred given either endpoint, worst       %.1e"%w['cent'])
print("variance split E M^2 = E N^2 + 4<a,(1-Q)/(1+Q)a> %.1e"%w['var'])
print("identity (*), undivided, worst absolute       %.1e"%w['star'])
print("identity (*), divided by r^m where r^m>1e-3   %.1e"%w['div'])
print("summed form for dS(t)/dbeta at t=2m+1         %.1e"%w['sumrule'])
print("new floor >= NOTE floor (2.12) in every trial:",bool(floor))
