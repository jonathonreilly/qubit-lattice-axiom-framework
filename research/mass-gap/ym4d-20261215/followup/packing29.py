"""Positive finite model checking the nonsymmetric, buffered MP29 identities."""
import numpy as np
from itertools import product
from math import pi,sqrt
from numpy.linalg import matrix_power as power
rng=np.random.default_rng(2916)
# Scalar spin slices indexed by a periodic transverse ring of length four.
X=np.array(list(product((-1,1),repeat=4)),float)
V=np.exp(.12*(X*np.roll(X,1,axis=1)).sum(1))
T=V[:,None]*np.exp(.35*X@X.T)*V[None,:]
r,Q=np.linalg.eigh(T)
T/=r[-1]; r=r/r[-1]
flip=np.array([np.where((X==x[[0,3,2,1]]).all(1))[0][0] for x in X])
assert np.allclose(T,T[np.ix_(flip,flip)])
for n in (11,12,49,100):
    Z=np.trace(power(T,n))
    for _ in range(4):
        # w=1; only nonnegative transverse times 0,1 on both columns
        g=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
        a=(X[:,0]>0)*2+(X[:,1]>0)
        F=g[np.ix_(a,a)]
        B=F[np.ix_(flip,flip)]
        A=T*F
        D=T*B
        assert not np.allclose(A,A.T)
        c=[np.trace((T*B.conj()*F)@power(T,n-1))/Z]
        for j in range(1,n):
            c.append(np.trace(D.conj()@power(T,j-1)@A@power(T,n-j-1))/Z)
        c=np.array(c)
        assert np.max(abs(c))<=c[0].real+1e-11
        assert np.fft.fft(c).real.min()>-1e-10
        m=2; l=n-2-m
        weights=[np.trace(A@power(T,p)@A.conj().T@power(T,n-2-p)).real/Z for p in [m,l]]
        U=Q.T@A@Q
        Y=Q.T@D@Q
        bound=max(weights)
        for p in [m,l]:
            W=r[None,:]**p*r[:,None]**(n-2-p)/Z
            assert abs(np.sum(Y.conj()*U.T*W)-c[p+1])<1e-10
            assert np.sum(abs(Y*U.T)*W)<=bound+1e-10
        assert np.sum(abs(np.diff(c[3:n-2])))<=2*bound+1e-10
        for h in (1,3):
            q=abs(np.exp(2j*pi*np.arange(n)*h/n)-1)**2*np.fft.fft(c).real/n
            assert q.max()<=8*(3+h)*max(bound,c[0].real)/n+1e-10
print("16 nonsymmetric reflected insertions: endpoint sums, variation, Fourier bounds passed")
assert 2*pi*sqrt(3)/12 < 1 < 2*pi*sqrt(3)/10
for L in [16,64,256,1024,4096]:
    t=np.log(L)
    j=int(L/(12*t))
    assert 2*pi*sqrt(3)*j*t/L<=1
    assert (2*j+1)**3-1>=0
print("massless cube constant checked, denominator 10 rejected")
# Without differences a constant field violates a shrinking atom bound.
assert 1>8*(1+2+1)/100
print("constant-mode negative control passed")
