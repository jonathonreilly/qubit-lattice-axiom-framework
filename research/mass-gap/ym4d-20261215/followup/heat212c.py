"""HT212c. Gaussian and Haar tests for the interpolation and local heat force."""
import numpy as np
from math import exp, log, sqrt, pi
delta=log(8065)/168
s=(np.arange(100000)+.5)/200000
c=np.mean(1/(1+12*s*s+166*s*(1-s)))/2
assert abs(np.mean(1/(1+12*s*s))/2-pi/(6*sqrt(3)))<1e-10
for t in (delta+.001,.1,.3,2):
    gain=(exp(-168*(t-delta))-exp(-168*t))/336
    assert gain>=-12*np.log1p(-exp(-168*t))
    # A time shift of 1/168 would not pay the displayed upper.
    assert (exp(1)-1)/336<12
for E in (.01,.2,.65,1):
    r=exp(-E)
    v=1/(2*np.sinh(E))
    # Linear conditional variance ratio on a Gaussian bridge
    z=v*((1-s)**2+s**2+2*s*(1-s)*r)+s*(1-s)
    g=v*(1-s+s*r)**2/z
    assert np.allclose(g,(1-s*(1-r))/(1+s*(1/r-1)),atol=1e-13)
    assert abs(.5*np.mean((1-s+s*r)**2/(z*z)*v/g)-E)<1e-8
    assert min(2,1/r-1,1/r+1)>E
# Single Haar plaquette, four free links, class-functions basis.
# Polar Haar weights cancel the two sin(theta) denominators.
N=8192
th=(np.arange(N)+.5)*pi/N
i=np.arange(9)
j=np.arange(300)
E=lambda i:4*i*(i+2)
def basis(j):
    return np.sin(np.outer(j+1,th))
f=basis(i)
g=basis(j)
H=np.exp(1j*th)
d=(i+1)[:,None]*np.cos(np.outer(i+1,th))-f/np.tan(th)
M=g@(f*H).T*(2/N)
D=g@(-4j*d*np.conj(H)).T*(2/N)
gap=E(j)[:,None]-E(i)[None,:]
assert np.max(abs((gap*M)[:9]-(D[:9].T-D[:9]).conj()))<1e-8
assert np.max(abs((gap*abs(M)**2).sum(axis=0)-4))<.0002
m2=(abs(gap*M[:,0:9])**2).sum(axis=0)
assert 79<m2[0]<80.01
assert np.max(abs((gap*abs(M)**2).sum(axis=0)-1))>2
print("Pair and Haar diagnostics consistent. c =", c, "time shift =", delta)
