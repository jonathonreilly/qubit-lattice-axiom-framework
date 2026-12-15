"""Deterministic controls for H1–H3. NumPy, no Wilson limit asserted."""
import numpy as np
from math import pi, sqrt, asin, cos, log


def check(T, m):
    assert np.min(T)>=0 and np.allclose(T,T.T)
    eig=np.linalg.eigvalsh(T)
    assert eig.min()>=-1.e-11
    T=T/eig[-1]
    powers=[np.linalg.matrix_power(T,j) for j in range(2*m+1)]
    M=np.trace(powers[-1])
    G=log(np.trace(powers[m])/M)
    U=powers[m]/np.sqrt(np.diag(powers[-1]))[:,None]
    C=np.clip(U@U.T,0,1)
    np.fill_diagonal(C,1)
    angles=np.arange(2*m)*pi/m
    weights=np.cos(angles)/(2*m)
    probs=np.array([powers[j]*powers[2*m-j].T/M for j in range(2*m)])
    assert np.allclose(probs.sum(axis=(1,2)),1.)
    bit=(probs*(2/pi*np.arcsin(C))).sum(axis=(1,2))
    P=weights@bit
    eps=3.e-10
    for h in (1,2,3,5,11,31):
        F=(probs*C**h).sum(axis=(1,2))
        a=-np.diff(F[:m+1])
        c=-np.diff(np.r_[a,0])
        k=np.arange(1,m+1)
        d=1-F[m]
        B=weights@F
        assert np.min(c)>-eps
        assert np.allclose(F[:m+1],F[m]+np.maximum(k-np.arange(m+1)[:,None],0)@c)
        assert abs(B-c@(np.sin(k*pi/(2*m))/np.sin(pi/(2*m)))**2/(2*m))<eps
        assert d*d<=pi*pi/2*m*a[0]*B+eps
        assert -eps<=B<=d+eps
        if h==1:
            L1=2*a[0]
            L=2*d
            assert P>=2*B/pi-eps
            assert L*L<=pi**3/2*m*L1*P+eps
            assert m*L1<=4*G+eps and P<=sqrt(max(0.,d))+eps
    return L,P,G

rng=np.random.default_rng(40988)
for n in (2,3,5,13):
    for m in (2,3,6,13,35):
        for scale in (.0001,.01,.4,5):
            A=rng.random((n,n))
            check(np.eye(n)+scale*(A@A.T),m)
for T in (np.eye(4),np.ones((3,3)),np.diag([2,1])):
    check(T,4)
print('Time convexity, tensor harmonics and shared Gaussian signs passed on 83 transfers.')

# Exact profile comparison for the high-rank example, including a dense small case.
for m in (2,3,12,40,120):
    N=4**m+1
    rho=.5
    c=(1-rho**(2*m))/2
    p=np.array([.5+(N-1)/(2*N)*(rho**j+rho**(2*m-j)) for j in range(2*m)])
    L=2*(1-c)*(1-p[m])
    P=(1-2/pi*asin(c))*(N-1)*(1-rho*rho)*(1-rho**(2*m))/(4*m*N*(1-2*rho*cos(pi/m)+rho*rho))
    G=log((1+2**m)/2)
    assert abs(P-np.cos(np.arange(2*m)*pi/m)@(p+(1-p)*2/pi*asin(c))/(2*m))<1.e-12
    if m<=3:
        T=rho*np.eye(N)+(1-rho)*np.ones((N,N))/N
        assert np.allclose(check(T,m),(L,P,G))
    print(f'm={m}, opposite loss={L:.6f}, first sign power={P:.6f}, G times power={G*P:.6f}')
assert abs(L-.5)<1.e-10 and abs(m*P-.5)<.001
