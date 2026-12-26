# Zero-momentum correlator of T_12.  Free photon: C(t) = int dw rho(w) e^{-wt}, rho = w^4/(10 (4 pi)^2) per colour component (checked below against
# a direct mode sum), glueball 2++ of SU(2): M = 5.35 sqrt(sigma), strength by duality: 3 gluons up to w0 = half way to the next state (7.22).
import numpy as np, itertools
from math import pi, exp
from scipy.integrate import quad
c=1/(10*(4*pi)**2); M=5.35; w0=(5.35+7.22)/2
G=3*c*w0**5/5
print("rho coefficient",c," glueball strength / M^5 =",G/M**5)
# direct check of the coefficient by a mode sum: T_12 = -(E_1 E_2 + B_1 B_2); two-photon states (k,-k) in a box L, amplitude from polarisation sums
def modesum(L,wmax):
    n=int(wmax*L/(4*pi))+1; tot={}
    R=range(-n,n+1)
    for v in itertools.product(R,R,R):
        k2=v[0]**2+v[1]**2+v[2]**2
        if k2==0: continue
        w=4*pi*np.sqrt(k2)/L
        if w>wmax: continue
        k=np.array(v)*2*pi/L; kk=np.linalg.norm(k); kh=k/kk
        a=np.array([1.,0,0]) if abs(kh[0])<.9 else np.array([0,1.,0]); e1=np.cross(kh,a); e1/=np.linalg.norm(e1); e2=np.cross(kh,e1)
        e=[e1,e2]
        # state a^+_{k,i} a^+_{-k,j}|0>: E ~ i sqrt(k/2V) e, B ~ i khat x e sqrt(k/2V)
        s=0
        for i in range(2):
            for j in range(2):
                Ei,Ej=e[i],e[j]; Bi,Bj=np.cross(kh,e[i]),np.cross(-kh,e[j])
                A=(Ei[0]*Ej[1]+Ei[1]*Ej[0]+Bi[0]*Bj[1]+Bi[1]*Bj[0])*kk/2   # times V/V
                s+=A*A
        tot[round(w,9)]=tot.get(round(w,9),0)+s/2/L**3      # /2: (k,-k) counted twice; /V: density correlator integrated over space
    return tot
L=30.0; t=modesum(L,8.0); W=sum(t.values()); print("mode sum of the weight up to w=8:",W," integral:",quad(lambda w:c*w**4,0,8)[0])
for L in (3.9,6.0,8.0):
    t=sorted(modesum(L,8.0).items()); print("L sqrt(sigma)=%.1f: first two-photon level %.2f sqrt(sigma), weight/glueball weight = %.4f"%(L,t[0][0],t[0][1]/G),
      "; share of photon pairs in C(t) at t sqrt(sigma)=0.5,1,1.5:",["%.3f"%(sum(q*exp(-w*x) for w,q in t if w<w0)/(G*exp(-M*x))) for x in (.5,1,1.5)])
