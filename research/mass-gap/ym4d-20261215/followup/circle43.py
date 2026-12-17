"""Finite checks for AH43 and DY43. The matrices are algebraic controls."""
import numpy as np
from math import exp, sin, cos, atanh, log2, cosh, sinh
rng=np.random.default_rng(623714)
T=rng.uniform(.1, .5,(7,7))
T=T@T.T+.4*np.eye(7)
e,V=np.linalg.eigh(T)
e=e/e[-1]
def d(a):
    return (V*(e**a))@V.T
def sch(M,q):
    return np.linalg.norm(np.linalg.svd(M,compute_uv=False),ord=q)
count=odd=0
for n in range(4,41):
    for r in range(1,n//2+1):
        q=2**int(log2(n/r))
        a=n/q-r
        Z=sum(e**n)
        X=rng.uniform(-.5,.5,(7,7))
        H=X-X.T
        assert np.max(abs(H))<=1
        for t in (0.04,0.31,1.4):
            D=d(a/2)
            C=d(r)*np.sinh(t*H)
            assert sch(D@C@D,q)<=sinh(t)*Z**(1/q)+1e-10
            A=d(r)*np.exp(t*H)
            assert sch(D@A@D,q)<=Z**(1/q)*exp(2.5*t*t)+1e-10
            m=n//(2*r)
            mgf=np.trace(np.linalg.matrix_power(A,m)@d(n-m*r))/Z
            assert 1-1e-10<=mgf<=exp(5*m*t*t)+1e-10
            count+=1
            odd+=int(a!=int(a))
print("skew trace cases, fractional paddings",count,odd)
# A non-odd mark need not have a quadratic cost at the origin.
assert exp(.01)>exp(5*.01**2)
count=0
for theta in (0.25,0.1,0.001):
    for x in np.linspace(-1,1,35):
        for y in np.linspace(-1,1,35):
            ratio=((1+theta*y)*(1-theta*x))/((1+theta*x)*(1-theta*y))
            z=(atanh(theta*y)-atanh(theta*x))/theta
            assert abs(z)+1e-12>=abs(y-x)
            assert abs(exp(2*theta*z)-ratio)<1e-12
            count+=1
print("exact monotone tilt evaluated at",count,"pairs")
