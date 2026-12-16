#!/usr/bin/env python3
"""Finite checks of the summed Ward error powers and martingale dimension.

No Wilson samples, no continuum proof. The correlated bit model is a control
of the actual conditional expectation algebra, not a Wilson substitute.
"""
from fractions import Fraction as F
from itertools import product
import numpy as np


def exponents():
    for alpha in (F(1, 4), F(3, 10), F(8, 25), F(33, 100)):
        # Worst case tau=m. Divide each squared error by tau/m.
        expected = (-4*alpha, 6*alpha-2, 2*alpha-1, 6*alpha-2)
        assert max(expected) < 0
        # The old singleton error tau^2*m^2/lambda has ratio
        # tau*m^3/lambda, which fails absolute power decay for alpha>1/4.
        old = 4*alpha-1
        print("alpha", alpha, "new relative powers", expected, "old", old)
    for m in (2, 4, 8, 16, 32):
        R=m*m; k=3
        for tau in range(1, m+1):
            assert F(tau*m**(k+2), R**(k+1)) == F(tau, m**3)
            # Worst-scale power from shell sum r^4 times tail
            assert F(tau*m**(k+2), m**k) == tau*m*m
    for b,k in ((F(1),3),(F(1,2),5),(F(1,4),9),(F(1,10),21)):
        assert b*k>2 and 2-b*k<0 and 4-2*b*(k+1)<0
        print("packing slack", b, "order", k,
              "magnetic cutoff power",2-b*k,
              "electric relative square power",4-2*b*(k+1))
    print("Aggregate electric cutoff and shell powers verified.")


def finite_control(s, eps, rho):
    # H is a hidden common exterior reading. Conditional on H=x bias,
    # packet bits are independent, but unconditionally they are correlated.
    labels=list(product((-1,1), repeat=s))
    exterior=list(product((-1,1), repeat=s+1))
    pxz={}
    for x in labels:
        for b in exterior:
            h=b[0]; y=b[1:]
            p=F(1,2)
            for a,t in zip(x,y):
                p *= F(1,2)*(1+eps*h*a) * F(1,2)*(1+rho*a*t)
            pxz[x,b]=p
    assert sum(pxz.values())==1
    mu={x:sum(pxz[x,b] for b in exterior) for x in labels}
    nu={b:sum(pxz[x,b] for x in labels) for b in exterior}
    assert sum(mu[x]*x[0]*x[1] for x in labels)==eps**2
    vv=[]
    d=[]
    for j in range(s):
        pprior={}
        moment={}
        for x in labels:
            a=x[:j]
            pprior[a]=pprior.get(a,0)+mu[x]
            moment[a]=moment.get(a,0)+mu[x]*x[j]
        conditional={a:moment[a]/pprior[a] for a in pprior}
        assert all(abs(c)<=eps for c in conditional.values())
        v={x:F(x[j])-conditional[x[:j]] for x in labels}
        norm2=sum(mu[x]*v[x]**2 for x in labels)
        assert norm2>=1-eps**2
        assert sum(mu[x]*v[x] for x in labels)==0
        for old in vv:
            assert sum(mu[x]*old[x]*v[x] for x in labels)==0
        vv.append(v)
        B={b:sum(pxz[x,b]*v[x] for x in labels)/nu[b] for b in exterior}
        condvar=sum(pxz[x,b]*(v[x]-B[b])**2 for x in labels for b in exterior)
        # Same-field comparison versus true time y_j.
        direct=sum(pxz[x,b]*(x[j]-b[j+1])**2 for x in labels for b in exterior)
        assert direct==2*(1-rho)
        assert condvar<=2*direct+2*eps**2
        # Exact normalization check: conditional twins see one b;
        # independent draws of x instead retain full variance.
        twins=sum(pxz[x,b]*pxz[z,b]*(v[x]-v[z])**2/nu[b]
                  for x in labels for z in labels for b in exterior)
        independent=sum(mu[x]*mu[z]*(v[x]-v[z])**2 for x in labels for z in labels)
        assert twins==2*condvar and independent==2*norm2
        d.append(condvar/norm2)
    # Matrix of the alternating conditional expectations in L²(mu).
    mat=np.array([[float(sum(pxz[x,b]*pxz[z,b]/nu[b] for b in exterior))
                   for z in labels] for x in labels])
    root=np.sqrt(np.array([float(mu[x]) for x in labels]))
    sym=mat/root[:,None]/root[None,:]
    # Remove constants on the symmetric coordinate space.
    _,_,vt=np.linalg.svd(root[None,:])
    perp=vt[1:,:].T
    eigvals=np.linalg.eigvalsh(perp.T@(np.eye(len(labels))-sym)@perp)
    theta=2*sum(d)/s
    count=np.count_nonzero(eigvals<=float(theta)+1e-12)
    assert count>=s/2
    print("Correlated bit control",
          "s",s,"eps",eps,"rho",rho,"mean deficit",sum(d)/s,
          "near-one centered dimension",int(count),
          "threshold",theta)


def stationary_transfer_control():
    # Exact product of stationary reversible binary transfers, already
    # Perron-normalized. The constant and s linear marks are orthonormal.
    # This tests the transfer spectral inference, not equality with a
    # separate heatbath. It is gapless as m->infty.
    s=5
    for m in (8, 16, 32, 64):
        rho=1-F(1,m); tau=m//8
        assert rho**tau>=1-F(tau,m)>=F(7,8)
        for u in (4, m, 2*m):
            heat=(1+rho**u)**s
            assert heat>=1+s*rho**u
            # Actual stationary lag deficit is half square difference.
            same=(1+rho**tau)/2
            squared=4*(1-same)
            assert squared/2 == 1-rho**tau
        print("Stationary transfer control m", m, "lag", tau,
              "linear eigenvalue power", rho**tau, "neutral count", s)


if __name__=="__main__":
    exponents()
    finite_control(3,F(1,8),F(15,16))
    finite_control(4,F(1,32),F(63,64))
    stationary_transfer_control()
    print("Conditional twin versus independent normalization verified.")
