# GUIDE: hot box, time side 1.  Leading (one-loop) static covariance Cov(E(r),B(0)) = sum_{i<j,c} [second-order response of <E(r)> to the
# classical field A = <A(y) F_ij(0)>], E(r) = (1/2) sum_i |D_i phi|^2, phi = A_0.  Charged scalar in a weak abelian field, lattice S^3, mass mu as regulator.
import numpy as np
S=12; mu2=0.02
idx=np.arange(S**3).reshape(S,S,S); k=2*np.pi*np.fft.fftfreq(S)
K=np.array(np.meshgrid(k,k,k,indexing='ij')); L=(4*np.sin(K/2)**2).sum(0); L[0,0,0]=np.inf
G=np.fft.ifftn(1/L).real
sh=lambda f,i,s: np.roll(f,-s,axis=i)       # f(y+s e_i)
def EofA(h,A):
    n=S**3; M=np.zeros((n,n),complex); M[np.arange(n),np.arange(n)]=6+mu2; U=[np.exp(1j*h*A[i]) for i in range(3)]
    for i in range(3):
        a=idx.ravel(); b=sh(idx,i,1).ravel(); u=U[i].ravel()
        M[a,b]-=u; M[b,a]-=u.conj()
    X=np.linalg.inv(M); d=X[np.arange(n),np.arange(n)].real.reshape(S,S,S); E=np.zeros((S,S,S))
    for i in range(3):
        a=idx.ravel(); b=sh(idx,i,1).ravel(); hop=(U[i].ravel()*X[b,a]).real.reshape(S,S,S)
        E+=.5*(d+sh(d,i,1)-2*hop)
    return E,d
tot=np.zeros((S,S,S)); nd=np.zeros((S,S,S)); h=.3
for (i,j) in ((0,1),(0,2),(1,2)):
    # F_ij(0)=A_j(e_i)-A_j(0)-A_i(e_j)+A_i(0);  <A_m(y)A_n(0)>=delta G(y)
    A=[np.zeros((S,S,S)) for _ in range(3)]
    A[j]+=sh(G,i,-1)-G; A[i]-=sh(G,j,-1)-G
    E0,d0=EofA(0,A); E1,d1=EofA(h,A); tot+=(E1-E0)/h**2; nd+=(d1-d0)/h**2
print("sum over r of the response of E: %.3e (0 expected up to mu^2 terms)   largest value of n2: %.2e (diamagnetic: <=0)"%(tot.sum(),nd.max()))
c=lambda x:min(x,S-x)
print("r   Cov(E(r),B(0)) on the axis (averaged over the 3 axes and both directions)   r^4*Cov")
for r in range(0,S//2+1):
    v=np.mean([tot[r,0,0],tot[-r,0,0],tot[0,r,0],tot[0,-r,0],tot[0,0,r],tot[0,0,-r]]); print(r,"%+.3e  %+.3e"%(v,v*r**4))
