# GUIDE. (1) sigma(t) = sum_{p in (2 pi) Z^3} (1-t|p|/3) e^{-t|p|}  (space side 1) against its Poisson form (4t/(3 pi^2)) sum_n n^2/(t^2+n^2)^3
#        (2) the same number read off from the full quadratic Hamiltonian in a constant non-abelian background C (temporal gauge)
#        (3) zero of Var W + (1/2)<r^2>(sigma^2-1)
import numpy as np
from scipy.optimize import brentq
def grid(M):
    r=np.arange(-M,M+1); a=np.array(np.meshgrid(r,r,r,indexing='ij')).reshape(3,-1).T; return a
A=grid(24); n2=(A**2).sum(1).astype(float); nn=np.sqrt(n2)
def sig_p(t): k=2*np.pi*nn; return ((1-t*k/3)*np.exp(-t*k)).sum()
def sig_n(t):
    M=24.0; s=(4*t/(3*np.pi**2))*(n2/(t*t+n2)**3).sum()
    return s
for t in (.1,.15,.2,.3,.5,1.): print("t/S=%.2f sigma(momentum)=%.6f  sigma(Poisson, cut at 24)=%.6f"%(t,sig_p(t),sig_n(t)))
vW,r2=1.69935,3.90143
F=lambda t: vW+.5*r2*(sig_p(t)**2-1)
rt=brentq(F,.08,.4); print("Phi(0+)=%.5f   zero at t/S=%.4f   Phi(.1)=%.4f Phi(.15)=%.4f Phi(.2)=%.4f Phi(.5)=%.4f"%(vW-r2/2,rt,F(.1),F(.15),F(.2),F(.5)))
# (2) full quadratic form: a_i^a(p), curl_C a = (ip_j+ad C_j)a_k-(k<->j);  <e b^+>(t>0) = -(1/2) e^{-sqrt(M)t} curl^+   (g=1, V=1)
eps=np.zeros((3,3,3))
for i,j,k in ((0,1,2),(1,2,0),(2,0,1)): eps[i,j,k]=1; eps[i,k,j]=-1
ad=lambda v: np.array([[sum(eps[a,c,b]*v[c] for c in range(3)) for b in range(3)] for a in range(3)])   # (v x w)_a = eps_{acb} v_c w_b
def corr(C,t,M=5):
    tot=np.zeros((9,9),complex); adC=[ad(C[i]) for i in range(3)]; pairs=((0,1),(0,2),(1,2))
    for n in grid(M):
        D=[1j*2*np.pi*n[i]*np.eye(3)+adC[i] for i in range(3)]
        cu=np.zeros((9,9),complex)
        for q,(j,k) in enumerate(pairs): cu[3*q:3*q+3,3*k:3*k+3]+=D[j]; cu[3*q:3*q+3,3*j:3*j+3]-=D[k]
        w,U=np.linalg.eigh(cu.conj().T@cu); w=np.sqrt(np.maximum(w,0))
        tot+=-.5*(U*np.exp(-t*w))@U.conj().T@cu.conj().T
    return tot
rng=np.random.default_rng(1); C=rng.normal(size=(3,3)); pairs=((0,1),(0,2),(1,2))
for t in (.3,.5):
    h=1e-3; lin=(corr(h*C,t)-corr(-h*C,t))/(2*h)
    T=np.zeros((9,9))
    for q,(j,k) in enumerate(pairs):
        T[3*k:3*k+3,3*q:3*q+3]+=ad(C[j]); T[3*j:3*j+3,3*q:3*q+3]-=ad(C[k])
    # prediction (1/2) sigma(t) T
    c=(lin.real*T).sum()/(T*T).sum(); print("t=%.1f fitted sigma/2=%.6f  predicted %.6f   residual %.1e   zeroth order %.1e"%(t,c,sig_p(t)/2,abs(lin-c*T).max(),abs(corr(0*C,t)).max()))
