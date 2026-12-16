"""KT27T: exact finite node amplitude stationarity and marked matrix control."""
import numpy as np
import math
from decoded27 import B, Bq, Hq, L, A, eta, bound, G, rng
ix=np.flatnonzero(G)
B=B[np.ix_(ix,ix)]; Bq=Bq[np.ix_(ix,ix)]
Hq=Hq[np.ix_(ix,ix)]; L=L[np.ix_(ix,ix)]
vals,vec=np.linalg.eigh(B)
r=vals[-1]; psi=np.abs(vec[:,-1]); pi=psi**2
assert np.all(psi>0) and abs(sum(pi)-1)<1e-12
R=B*psi[None,:]/(r*psi[:,None])
assert np.allclose(R.sum(axis=1),1)
for mode in range(4):
    if mode==3:
        f=np.zeros_like(psi); f[np.argmin(pi)]=1
    else:
        f=np.exp(rng.uniform(-3,3,len(pi)))
        if mode==2: f[::3]=0
    f/=math.sqrt(pi@(f*f)); Rf=R@f; C_f=pi@(f*Rf)
    D=np.sqrt(f/Rf)
    nu=f*Rf*pi/C_f
    phi=np.sqrt(nu)
    Q=R*f[None,:]/Rf[:,None]
    Bf=D[:,None]*B*D[None,:]/r
    Bfq=D[:,None]*Bq*D[None,:]/r
    Hfq=D[:,None]*Hq*D[None,:]/r
    Lf=D[:,None]*L*D[None,:]/r
    assert np.allclose(Bf@phi,phi) and abs(np.linalg.eigvalsh(Bf)[-1]-1)<1e-11
    assert np.allclose(nu@Q,nu)
    assert np.linalg.eigvalsh(A*Bf-Bfq).min()>-1e-11
    assert phi@Hfq@phi<=eta*A*(1+1e-12)
    assert phi@(Hfq@Bf@Hfq)@phi<=(eta*A)**2*(1+1e-12)
    assert phi@Lf@phi<=bound*(1+1e-12)
    # The actual tilted law on support, not original R with a changed initial marg.
    jj=np.flatnonzero(f>0)
    assert np.allclose(Q[np.ix_(jj,jj)],Bf[np.ix_(jj,jj)]*phi[jj][None,:]/phi[jj][:,None])
    if mode==3:
        assert abs(nu.max()-1)<1e-12 and np.count_nonzero(f)==1
        assert abs(C_f-R[np.argmin(pi),np.argmin(pi)])<1e-12
print("KT27T tilt Doob transform, exact invariant law, own temporal marks and rare killed singleton: PASS")
