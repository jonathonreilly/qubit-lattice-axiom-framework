"""Finite samples of GO22 constants, not independent proof."""
import math
import numpy as np
from scipy.special import roots_legendre

z,w=roots_legendre(200)
for beta in (1,4,16,64):
    delta=1/beta
    theta=delta*(1+z)/2
    mass=w*np.sin(theta)**2
    mass/=mass.sum()
    l=np.unique(np.r_[np.arange(1,12*beta+1),100*beta])
    a=(np.sin(np.outer(l+1,theta))/((l+1)[:,None]*np.sin(theta)))@mass
    # Explicitly weaker than the small-interval bound; sample only.
    assert (1-a).min() > 1e-5*delta**2
print("Small-ball gauge Fourier gap sampled through large SU(2) degrees: pass")

# Finite invariant ground-law comparison. Cyclic symmetry shift by two.
I=np.eye(4)
S=np.roll(I,2,axis=0)
R=.4*I+.3*np.roll(I,1,axis=0)+.2*S+.1*np.roll(I,3,axis=0)
P=(R+R.T)/2
assert np.max(P/P[S.argmax(axis=1),:])<math.exp(2)
D=I-P
Dg=I-S
assert np.linalg.eigvalsh(2*(math.exp(2)+1)*D-Dg)[0]>=-1e-12
print("Actual common-intermediate transition Dirichlet cost in finite gauge-symmetry control: pass")

# Mixing length arithmetic and failure of massless control.
C=3
g=.01
epsilon=1/(100*512**2)
for beta in (8,32,128):
    u0=math.ceil(10*beta)
    L=math.ceil(2*u0+(C*beta**2+math.log(1/epsilon)+1)*beta**2/g)
    assert C*beta**2-g*(L-2*u0)/beta**2<=math.log(epsilon)
    assert L<=1e6*beta**4
assert 1/(1-math.exp(-4*math.pi*.01))>5
print("Polynomial reference mixing length versus exponential aspect and massless control: pass")
