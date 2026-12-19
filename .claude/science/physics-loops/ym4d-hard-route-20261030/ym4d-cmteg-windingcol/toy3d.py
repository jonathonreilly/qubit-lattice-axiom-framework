"""Floating-point GUIDE (not a proof step). 3D SU(2) Wilson column with h=2: after peeling,
the open square {0,1}^2 (one spatial plaquette, 4 links) times the time circle.
Gauge-invariant states: chi_j(U) of the plaquette holonomy, j = twice the spin.
B = z^4 diag(r_j^4) (each link has one temporal plaquette per step);
V = multiplication by w(U) = z sum_k d_k r_k chi_k(U); chi_k chi_j = sum_{l=|k-j|,step 2}^{k+j} chi_l.
Checks: C(m) from partition functions equals log(1+S)+m log((1+E_a)/(1+E_b)); gap vs beta."""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"; os.environ["OMP_NUM_THREADS"]="1"
import numpy as np
from scipy.special import ive
from numpy.linalg import eigh, matrix_power

def model(beta,J=160):
    r=np.array([ive(j+1,beta)/ive(1,beta) for j in range(2*J+2)])
    d=np.arange(1,2*J+3)
    # V_{l j} = sum_k d_k r_k N^l_{kj}, truncated to l,j < J (coefficients of w/z)
    V=np.zeros((J,J))
    for j in range(J):
        for l in range(J):
            # k ranges with |k-j|<=l<=k+j, parity l = k+j mod 2
            for k in range(abs(l-j),l+j+1,2):
                V[l,j]+=d[k]*r[k]
    b=r[:J]**4
    sb=np.sqrt(b)
    T=sb[:,None]*V*sb[None,:]           # symmetric, similar to V B (z factors dropped)
    return T,V,b

def check(beta,h=2,ms=(4,8,12)):
    T,V,b=model(beta)
    lam,phi=eigh(T)
    idx=np.argsort(lam)[::-1]; lam=lam[idx]; phi=phi[:,idx]
    rho=lam/lam[0]
    # open-end vector: v^{1/2} in the symmetric frame. Z_open(t) = <1,(VB)^{t-1} V 1>.
    # In the frame T = B^{1/2} V B^{1/2}: (VB)^{t-1}V = B^{-1/2} T^{t-1} B^{-1/2} V ... use direct matrices.
    VB=V*b[None,:]
    one=np.zeros(len(b)); one[0]=1.0
    vvec=V@one                         # coefficients of w/z
    out=[]
    for m in ms:
        def logZopen(t): return np.log(one@matrix_power(VB,t-1)@vvec)
        p=np.log(np.trace(matrix_power(VB,h*m)))
        C_direct=p-m*(logZopen(h*(m-1))-logZopen(h*(m-2)))
        S=np.sum(rho[1:]**(h*m))
        # c_i via symmetric frame: Z_open(t)=<u, T^{t-1} u'> with u = B^{1/2} e_0, u' = B^{-1/2}... use eigen-decomp of VB
        out.append((m,C_direct,np.log1p(S)))
    return -np.log(rho[1]),out

for beta in (1.0,2.0,4.0,8.0,16.0,32.0,64.0):
    g,out=check(beta)
    print(f"beta={beta:5.1f} gap per fine step -log rho1={g:.4f}  " +
          "  ".join(f"m={m}: C={C:.3e} log(1+S)={L:.3e}" for m,C,L in out))
