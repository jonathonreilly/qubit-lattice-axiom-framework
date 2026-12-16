"""Finite diagnostic for TW24, not independent/proof verification."""
import math
import numpy as np

q = 11
for rho in [.25,1e-6]:
    pi = np.r_[np.full(q,(1-rho)/q),np.full(q,rho/q)]
    Q = np.zeros((2*q,2*q))
    Q[:q,:q] = 1/q
    Q[q:,q:] = np.eye(q)
    lam=.999
    R = lam*Q+(1-lam)*np.tile(pi,(2*q,1))
    u=7
    Ru=np.linalg.matrix_power(R,u)
    J=pi[:,None]*Ru
    phi=np.exp(2j*math.pi*np.arange(q)/q)
    f=np.r_[np.zeros(q),phi/math.sqrt(rho)]
    amp=abs(f)
    C=amp@J@amp
    d=1-np.vdot(f,J@f).real
    assert 1 >= C-1e-12 and C>=1-d-1e-12
    assert abs(C-(lam**u+rho*(1-lam**u)))<1e-12
    Jtilde=amp[:,None]*amp[None,:]*J/C
    S=.5*(amp[:,None]**2+amp[None,:]**2)*J
    assert abs(S.sum()-1)<1e-12
    pre=.5*(amp[:,None]**2+amp[None,:]**2)
    accept=np.divide(amp[:,None]*amp[None,:],pre,out=np.zeros_like(pre),where=pre>0)
    assert accept.max() <= 1+1e-12
    assert np.allclose(S*accept,C*Jtilde)
    for k in range(1,q):
        phase=np.r_[np.zeros(q),phi**k]
        fk=phase*amp
        signal=np.vdot(phase,Jtilde@phase).real
        assert abs(signal-np.vdot(fk,J@fk).real/C)<1e-12
        assert signal >= max(0,1-k*k*d)-1e-12
    assert abs(pi@amp**4-1/rho)<1e-9
    assert np.allclose(Jtilde.sum(axis=0)[q:],1/q)
print("weighted pair normalization, rejection acceptance, phase signal and rare state-preparation cost pass")
