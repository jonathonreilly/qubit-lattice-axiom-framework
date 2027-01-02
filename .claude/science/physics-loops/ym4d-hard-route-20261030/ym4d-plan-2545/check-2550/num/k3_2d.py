# G2(a): reserve (K3) for SU(2) in 1+1 dimensions, from the Hessian of the marginal.
# One arc with M temporal plaquettes between the frozen row (holonomy angle phi) and the far row (angle psi):
#   Phi_M(phi,psi) = sum_j a_j^M chi_j(phi) chi_j(psi),   a_j = 2 I_{j+1}(beta)/beta  (exact).
# Two incident plaquettes at an interior link: the proof of (K3) then gives, per arc and per unit direction,
#   Hess log Phi >= -beta + beta/2 = -beta/2 .
# Radial direction: (log Phi)''; transverse: cot(phi) (log Phi)'.
import numpy as np
from scipy.special import ive
def scan(beta,M):
    J = 400
    j = np.arange(J); la = np.log(np.maximum(ive(j+1,beta),1e-300)/ive(1,beta))
    w = np.exp(M*la); keep = w>1e-40; j=j[keep]; w=w[keep]
    phi = np.linspace(1e-3,np.pi-1e-3,1200); psi = np.linspace(1e-3,np.pi-1e-3,121)
    n=j+1
    def U(k,x):  # derivatives of chi_j = sin(n x)/sin x
        s=np.sin(x)[:,None]; c=np.cos(x)[:,None]; S=np.sin(np.outer(x,n)); C=np.cos(np.outer(x,n))
        if k==0: return S/s
        if k==1: return (n*C*s-S*c)/s**2
        return (-(n**2)*S)/s-2*n*C*c/s**2+S*(1+c**2)/s**3
    X0,X1,X2 = U(0,phi),U(1,phi),U(2,phi); R = U(0,psi)*w
    F=X0@R.T; F1=X1@R.T; F2=X2@R.T
    scale = np.abs(X0)@np.abs(R).T
    ok = F>1e-9*scale          # keep only points where the alternating sum is resolved
    rad = np.where(ok,F2/np.where(ok,F,1)-(F1/np.where(ok,F,1))**2,np.nan)
    tra = np.where(ok,(np.cos(phi)/np.sin(phi))[:,None]*F1/np.where(ok,F,1),np.nan)
    return np.nanmin(rad)/beta,np.nanmin(tra)/beta,ok.mean()
print("class function on one arc; bound for both columns: >= -0.5")
print("%6s %3s %12s %12s %9s"%("beta","M","min radial","min transv","resolved"))
worst=0
for beta in (0.5,1,2,4,8,16,40,100):
    for M in (2,3,4,6,10):
        a,b,o=scan(beta,M); worst=min(worst,a,b)
        print("%6.1f %3d %12.6f %12.6f %9.3f"%(beta,M,a,b,o))
print("worst value over all cases: %.6f"%worst)
# Exact closed form for a single link chain with M=2 and no gauge average: Phi = I_1(k)/k, k = 2 beta cos(phi/2)
print("\nM=2, no gauge average, closed form: Hess log(I_1(k)/k) at phi=0, divided by beta; bound -0.5")
for beta in (1,4,16,64,256,1024):
    k=2*beta; dl = ive(0,k)/ive(1,k)-2/k      # d/dk log(I_1(k)/k)
    print("  beta=%6d   %.8f"%(beta,dl*(-beta/2)/beta))
