"""Row 2595 guide A (floating point, never a proof step): one-link SU(2) rotor T = V C V.
Tests NOTE (3.2), (3.9)-(3.12), the shape of (3.13), (4.5) at real t >= 1, and the Bessel lemmas."""
import os
for v in ("OPENBLAS_NUM_THREADS","VECLIB_MAXIMUM_THREADS","OMP_NUM_THREADS"):
    os.environ[v]="1"
import numpy as np
from scipy.special import ive
from scipy.linalg import eigh, expm
from scipy.integrate import solve_ivp
rng=np.random.default_rng(2595)

print("== A. rotor toy ==")
NJ=60                                   # 2j = 0..NJ-1
def H_op(M):                            # M * (1 - tr/2) in the character basis
    A=np.zeros((NJ,NJ))
    for n in range(NJ-1): A[n,n+1]=A[n+1,n]=0.5
    return M*(np.eye(NJ)-A)
def c(b):                               # c_j = 2 e^-b I_{2j+1}(b)/b
    n=np.arange(1,NJ+1); return 2*ive(n,b)/b
def cp(b):
    n=np.arange(1,NJ+1); return 2*((ive(n-1,b)+ive(n+1,b))/2-ive(n,b))/b-2*ive(n,b)/b**2
def T_Tp(b,M):
    H=H_op(M); V=expm(-b*H/2); C=np.diag(c(b)); Cp=np.diag(cp(b))
    T=V@C@V; return T, -0.5*(H@T+T@H)+V@Cp@V, V, H
worst=0; worst_id=0; worst_slope=-1e9
for M in (0.5,1.0,3.0):
    for b in (0.05,0.3,1.0,1.6,3.0,8.0,30.0):
        T,Tp,V,H=T_Tp(b,M); lam,U=eigh(T); lam=lam[::-1]; U=U[:,::-1]
        cc=c(b); ccp=cp(b); deta=np.log(cc[0]/cc); detap=ccp[0]/cc[0]-ccp/cc
        def parts(i):
            q=(V@U[:,i])**2; w=cc*q/lam[i]; qt=q/q.sum()
            ok=w>1e-300
            KL=np.sum(w[ok]*np.log(w[ok]/qt[ok])); hh=U[:,i]@H@U[:,i]
            F=KL-np.log(q.sum())+b*hh
            R=np.sum(w*(-b*detap-deta)); return F,R,hh
        F0,R0,h0=parts(0); k0=U[:,0]@Tp@U[:,0]/lam[0]
        th=1.0 if b>=4/np.e else 1/np.log(4/b)
        for i in range(1,8):
            if lam[i]/lam[0]<1e-9: break
            Fi,Ri,hi=parts(i); ki=U[:,i]@Tp@U[:,i]/lam[i]; xi=-np.log(lam[i]/lam[0])
            err=abs((ki-k0)-(xi/b+(F0-Fi)/b+(Ri-R0)/b)); worst_id=max(worst_id,err/(1+abs(ki-k0)))
            # upper bound with E_s=1, |H|<=2M: slope*x + <H>_0 + slope*log(c0/lam0) + 16/(15 b^2)
            ub=th/b*xi+h0+th/b*np.log(cc[0]/lam[0])+(16/(15*b*b) if b>4/np.e else 0)
            worst_slope=max(worst_slope,(ki-k0)-ub)
        for t in (1.0,1.3,2.0,2.7,6.5):
            h=1e-5*max(b,0.1)
            f=lambda bb: np.sum(np.clip(eigh(T_Tp(bb,M)[0])[0],0,None)**t)
            num=(f(b+h)-f(b-h))/(2*h); L=np.clip(lam,0,None)
            ex=t*np.sum(L**(t-1)*np.array([U[:,i]@Tp@U[:,i] for i in range(NJ)]))
            worst=max(worst,abs(num-ex)/(abs(ex)+1e-12))
print("virial identity (3.12), worst relative error  %.1e"%worst_id)
print("upper bound of the (3.7)/(3.13) type, max of (k_i-k_0 - bound) = %.3e (must be <= 0)"%worst_slope)
print("real-time derivative (4.5) at t=1,1.3,2,2.7,6.5, worst relative error %.1e"%worst)
# Bessel lemmas on a grid
m=np.arange(1,40); bad=0; mx=0; d1=0
for b in np.geomspace(1e-2,400,400):
    I=ive(np.arange(0,45),b); r=I[1:]/I[:-1]; u=-np.log(r); g=1+b*(r[1:]-r[:-1])
    um,gm=u[1:40],g[1:40]; good=np.isfinite(um)&(I[2:41]>1e-280)
    bad+=np.sum(gm[good]>=9/8*um[good])+np.sum((gm-um)[good]>=(um**2/(2*m+1))[good])
    mx=max(mx,np.max(((gm-um)*(2*m+1)/um**2)[good])); d1=max(d1,np.max((gm/um)[good]))
print("Bessel lemmas II.1, II.3: violations %d, sup g/u = %.4f (< 9/8), sup (g-u)(2m+1)/u^2 = %.4f (< 1)"%(bad,d1,mx))

