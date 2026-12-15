"""Finite diagnostics for the graph-tilt obstruction. Python, NumPy, SciPy."""
from math import pi, log, sqrt, exp, cosh
import numpy as np
from scipy.special import ive
from scipy.integrate import quad

for beta in (.1, 1, 5):
    z=6*beta
    q=4*beta/(1+4*beta)
    def coeff(l):
        return quad(lambda t: np.exp(z*(np.cos(t)-1))*np.sin((l+1)*t)*np.sin(t)/(l+1),
                    0,pi,epsabs=1e-13)[0]
    for l in range(1,11):
        a=coeff(l)/coeff(0)
        assert abs(a-ive(l+1,z)/ive(1,z))<1e-10
        assert a<=q**l+1e-10
    d=int(12*(1+4*beta))
    y=q**d
    departure=(1+y)/(1-y)**3-1
    assert sum((l+1)**2*(ive(l+1,z)/ive(1,z))**d for l in range(1,21))<=departure+1e-12
print('SU(2) character integration and product bounds passed.')

# Projection calculation for a positive finite system, using the actual joint
# chi-square cost rather than the Wilson estimate on that cost.
rng=np.random.default_rng(7301)
for n in (5,9,13):
    for m in (2,4,7):
        A=rng.random((n,n))
        T=A@A.T+4*np.eye(n)
        T/=np.linalg.eigvalsh(T)[-1]
        W=np.linalg.matrix_power(T,m)
        P=W**2/np.sum(W**2)
        mu=P.sum(axis=1)
        U=np.sqrt(P/mu[:,None])
        s=(P*(U@U.T)).sum(axis=1)/mu
        joint=T*np.linalg.matrix_power(T,2*m-1)/np.sum(W**2)
        assert np.allclose(joint.sum(axis=1),mu)
        L1=(joint*((U[:,None,:]-U[None,:,:])**2).sum(axis=2)).sum()
        for r in range(2,n):
            H=np.eye(r)[np.arange(n)%r]
            mass=mu@H
            obs=H.T@joint
            prior=mass[:,None]*mu[None,:]
            chi=((obs-prior)**2/prior).sum()
            proj=(mu*s)@H/mass-mu@s
            assert sqrt(mass@(proj**2))<=3*sqrt(L1)+sqrt(chi)+1e-10
            for j in range(r):
                # Conditioning on an exact graph value costs -log p.
                assert abs(proj[j]) <= sqrt((mass@(proj**2))/mass[j])+1e-10
print('Periodic projection calculation passed.')

# The entropy term controls amplification by conditioning. The probability
# domain here is independent of the full Wilson models.
for p in (1.e-10,1.e-7,1.e-4):
    for v in (.01,.2,.5,1.):
        K=v*log(v/p)+((1-v)*log((1-v)/(1-p)) if v<1. else 0.)
        b=sqrt(p*(1-p))
        t=sqrt(b)
        assert abs(v-p)<=t+(K+log(2))/(2*log(t/b))
print('Rare-event entropy inequality passed.')

for m in (2,5,16):
    n=10*m
    E=2*np.arcsinh(np.sin(pi/n))
    I=np.eye(2*m)
    cov=np.linalg.inv(2*cosh(E)*I-np.roll(I,1,axis=0)-np.roll(I,-1,axis=0))
    r=cov[0,m]/cov[0,0]
    assert abs(r-1/cosh(m*E))<1.e-12
    bound=(1+r*r/4)**(-.5)
    assert bound<26/27
    for x in (0.,1.,-5.):
        # Standardize the conditional draw before quadrature.
        def integrand(v):
            z=r*x+sqrt(1-r*r)*v
            return exp(-v*v/2-r*r*(x-z)**2/(8*(1-r*r)))/sqrt(2*pi)
        avg=quad(integrand,-np.inf,np.inf)[0]
        assert avg<=bound+1.e-10
        if x==0.: assert abs(avg-bound)<1.e-10
print('Massless Gaussian antipodal law and uniform score obstruction passed.')
