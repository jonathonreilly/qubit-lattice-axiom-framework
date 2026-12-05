"""GUIDE: check the exponents in C = log(1+S(hm)) + m log[(1+E(h(m-2)-1))/(1+E(h(m-1)-1))]
on the 3D h=2 toy, with E(s)=sum_{i>=1} (c_i/c_0) rho_i^s, c_i=<v^{1/2},phi_i>^2 in the symmetric frame."""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np
from numpy.linalg import eigh, matrix_power
from toy3d import model
h=2
for beta in (2.0,8.0,32.0):
    T,V,b=model(beta)
    VB=V*b[None,:]
    one=np.zeros(len(b)); one[0]=1.0
    vvec=V@one
    # Z_open(t) = <1,(VB)^{t-1} V 1> = <B^{1/2}1, T^{t-1} B^{-1/2} V 1>; B^{1/2}1 = 1 (b_0=1) and
    # B^{-1/2}V1 = B^{-1/2} vvec. Symmetric statement: Z_open(t) = <x, T^{t-1} y> with x=e0, y=B^{-1/2}vvec.
    from scipy.linalg import eig
    lam,L,R=eig(VB,left=True,right=True)
    lam=lam.real; idx=np.argsort(lam)[::-1][:60]; lam=lam[idx]; L=L[:,idx].real; R=R[:,idx].real
    nrm=np.einsum('ij,ij->j',L,R)
    c=(one@R)*(L.T@vvec)/nrm
    rho=lam/lam[0]
    for m in (3,4,5):
        def logZopen(t): return np.log(one@matrix_power(VB,t-1)@vvec)
        p=np.log(np.trace(matrix_power(VB,h*m)))
        Cd=p-m*(logZopen(h*(m-1))-logZopen(h*(m-2)))
        S=np.sum(rho[1:]**(h*m))
        E=lambda s: np.sum((c[1:]/c[0])*rho[1:]**s)
        Cf=np.log1p(S)+m*np.log((1+E(h*(m-2)-1))/(1+E(h*(m-1)-1)))
        print(f"beta={beta} m={m}: direct={Cd:.6e} formula={Cf:.6e} min c_i/c_0 (i<10)={np.min(c[1:10]/c[0]):.3e}")
