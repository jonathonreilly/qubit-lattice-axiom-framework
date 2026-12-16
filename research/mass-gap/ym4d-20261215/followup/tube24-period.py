"""PS24 finite numerical/algebraic checks, not analytic proof verification."""
from fractions import Fraction as F
import numpy as np


def mul(a,b):
    return np.r_[a[0]*b[0]-a[1:]@b[1:], a[0]*b[1:]+b[0]*a[1:]+np.cross(a[1:],b[1:])]


def inv(a):
    return a*np.array([1,-1,-1,-1])


rng=np.random.default_rng(24)
P=7
roots=rng.normal(size=(P,4))
roots/=np.linalg.norm(roots,axis=1)[:,None]
a=[np.array([1.,0,0,0])]
for g in roots[:-1]:
    a.append(mul(a[-1],g))
tau=[mul(mul(a[j],roots[j]),inv(a[(j+1)%P])) for j in range(P)]
assert all(np.linalg.norm(g-a[0])<1e-12 for g in tau[:-1])
hol=tau[-1]
axis=hol[1:]/np.linalg.norm(hol[1:])
c=F(19,20)
q=np.r_[float(c),np.sqrt(1-float(c)**2)*axis]
assert all(np.linalg.norm(mul(q,g)-mul(g,q))<1e-12 for g in tau)
# Fixed exterior leaves these root gauges unchanged and map on boundary values invertible.
x=rng.normal(size=(P,4))
x/=np.linalg.norm(x,axis=1)[:,None]
skip=np.arange(P)%3==0
y=np.array([g if s else mul(q,g) for g,s in zip(x,skip)])
back=np.array([g if s else mul(inv(q),g) for g,s in zip(y,skip)])
assert np.max(np.abs(x-back))<1e-12
# Generic nonaligned axis fails at wrap: root holonomy commutation not dispensable.
wrong=np.r_[float(c),np.sqrt(1-float(c)**2),0,0]
assert np.linalg.norm(mul(wrong,hol)-mul(hol,wrong))>1e-4
cost=1+(8*c**4-8*c*c+1)+12*(1-c)
assert cost==F(37921,20000)<2
print("root-aligned wrap commutation, invertible exterior map and static rate",cost)
print("PS24 finite checks passed (not proof verification)")
