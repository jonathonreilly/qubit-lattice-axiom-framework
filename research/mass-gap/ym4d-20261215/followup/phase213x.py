"""PH213x. Finite checks only. Python 3 and NumPy."""
from fractions import Fraction as Fr
from math import comb, factorial, cosh, tanh, pi, exp
from itertools import product
import numpy as np


def h2(k,d):
    return Fr(factorial(k)**2, factorial(k-d)*factorial(k+d)) if d<=k else Fr(0)


def residual(k,d):
    # Projection of 1 on degree <=k polynomials divisible by (1-z)^d,
    # by rational elimination on coefficient vectors (no determinant input).
    ortho=[]
    for j in range(k-d+1):
        v=[Fr(comb(d,i-j)*(-1)**(i-j)) if j<=i<=j+d else Fr(0)
           for i in range(k+1)]
        for u in ortho:
            fac=sum(a*b for a,b in zip(v,u))/sum(b*b for b in u)
            v=[a-fac*b for a,b in zip(v,u)]
        ortho.append(v)
    return sum(v[0]**2/sum(b*b for b in v) for v in ortho)


def coefficients():
    for k in range(14):
        for d in range(k+2):
            assert residual(k,d)==h2(k,d)
            if d:
                assert float(h2(k,d))<=exp(-2*d*d/(2*k+1))+1e-13
    for a,c in product(range(1,6),repeat=2):
        for n in range(1,6):
            # Off-center binomial determinant and the planted missing shift.
            x=np.array([[comb(a+c,a+i-j) if 0<=a+i-j<=a+c else 0
                         for j in range(n)] for i in range(n)],float)
            det=Fr(1)
            for t in range(n):
                det*=Fr(factorial(t)*factorial(a+c+t),factorial(a+t)*factorial(c+t))
            assert abs(np.linalg.det(x)/float(det)-1)<1e-9
    assert h2(10,3)<residual(10,2)
    print("Exact projection and off-center minors passed")


def update_read(b,r,groups,phases,cut=None):
    # Symmetric Markov signs. Each layer updates non-neighbor sites simultaneously.
    margin=max(b+2,max([abs(i) for layer in groups for i in layer]+[0])+2)
    sites=np.arange(-margin,margin+1)
    weights=np.array(sites==0,complex)
    alpha=r/(1+r*r)
    for layer,z in zip(groups,phases):
        assert min([abs(i-j) for i in layer for j in layer if i!=j]+[2])>=2
        old=weights.copy()
        for i in layer:
            if cut is not None and i>=cut:
                continue
            v=(1-z)*old[i+margin]
            weights[i+margin]-=v
            weights[i+margin-1]+=alpha*v
            weights[i+margin+1]+=alpha*v
    return weights@(r**np.abs(sites-b)),weights,sites


def layers():
    rng=np.random.default_rng(736188)
    for b in [1,2,6,10]:
        for k in [b,b+1,3*b,20]:
            for r in [.3,.9,.99999997]:
                g=[list(range(-5+(i%2),b+6,2)) for i in range(k)]
                rng.shuffle(g)
                x=r**b
                y,v,t=update_read(b,r,g,[0]*k)
                _,w,_=update_read(b,r,g,[0]*k,b)
                cost=sum(n*float(h2(k,n*b+1))**.5 for n in range(1,k+1))
                assert abs(y-x)<=4*cost*(1-x)+2e-13
                upper=2*(2*(1-x))**.5*sum(float(h2(k,n*b+1))**.5 for n in range(1,k+1))
                err=(v-w).conj()@(r**np.abs(t[:,None]-t[None,:]))@(v-w)
                assert err.real<=upper**2+2e-13
                if k<=b:
                    assert np.allclose(v,w)
                for p in [1,3]:
                    D=p*k
                    phases=np.exp(1j*pi*(1+2*np.arange(D+1))/(D+1))
                    vals=np.array([update_read(b,r,g,[z]*k)[0] for z in phases])
                    assert np.max(np.abs(vals))<=1+1e-12
                    assert np.mean(abs(vals)**(2*p))>=x**(2*p)*(1-float(h2(D,b+1)))-1e-11
    # A two-point grid can miss the whole norm after squaring.
    assert np.allclose(1+np.array([1j,-1j])**2,0)
    print("Ordered signs, cut error, relative error and phase heat passed")


def sequential():
    for b in [1,2,3,8,16]:
        g=[[i] for i in range(b+1)]
        for r in [.3,.65,.99]:
            a=r/(1+r*r)
            x=r**b
            e=-a**b*(1-2*a*r)
            for z in [0,-1,.35j,1,np.exp(.32j)]:
                y=update_read(b,r,g,[z]*(b+1))[0]
                assert abs(y-x-e*(1-z)**(b+1))<1e-12
            for h in range(2,b+2):
                z=1-np.exp(1j*pi/(2*h))
                y=update_read(b,r,g,[z]*h+[0]*(b+1-h))[0]
                assert abs(y-(x+1j*e))<1e-12
                assert (abs(z)+abs(1-z))**h<=exp(pi/2)
                assert abs(e)<=2**(1-h)
    b=2
    r=.72
    a=r/(1+r*r)
    x=r**b
    y=x-a**b*(1-2*a*r)
    z=np.exp(.6j)
    shared=x*x+(1-z)**(b+1)*(y*y-x*x)
    separate=(x+(1-z)**(b+1)*(y-x))**2
    assert abs(shared-separate)>1e-3
    for m in [64,160]:
        for energy in [1/m,4/m,.5,3.]:
            x=exp(-m*energy)
            delta=2*tanh(energy)*cosh(energy)**(-m)
            q=exp(-1)+2/(m+1)**.5
            assert x+delta<=q<1
            for j in range(1,16):
                loss=delta*2.**(-m-1)
                # Evaluate the divided difference without subtracting close powers.
                dev=delta*sum(x**(j-1-i)*(x-loss)**i for i in range(j))
                assert x**j+dev<=q**j+1e-12
    print("Shared and separate labels distinguished. Charged and massive bounds passed")


if __name__=="__main__":
    coefficients()
    layers()
    sequential()
