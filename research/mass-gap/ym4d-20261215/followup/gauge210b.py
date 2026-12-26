"""GL210b. Deterministic diagnostics in Python 3 with NumPy."""
from itertools import product
from math import exp
import numpy as np


def mul(a, b):
    return np.r_[a[0]*b[0]-a[1:]@b[1:],
                 a[0]*b[1:]+b[0]*a[1:]+np.cross(a[1:], b[1:])]


def bar(a):
    return a*np.array([1,-1,-1,-1])


for v in np.eye(4):
    lap = sum(mul(mul(q,v),bar(q)) for q in np.eye(4))
    assert np.array_equal(lap,4*v[0]*np.eye(4)[0])
v = np.array([0,1,2,3])
q = np.array([1,2,3,4])
assert np.array_equal(sum(mul(mul(q+h,v),bar(q+h)) +
                          mul(mul(q-h,v),bar(q-h)) for h in np.eye(4)),
                      8*mul(mul(q,v),bar(q)))
tested=0
for derivatives in product((-1,0,1),repeat=8):
    if sum(derivatives)==0:
        assert max(np.cumsum(sorted(derivatives)))==0
        tested+=1
assert max(np.cumsum([1,-1,0,0,0,0,0,0]))>0
# The independent temporal noise must leave half the coupling.
for X,Y,H in [(0.5,-0.3,1.0),(.25,.75,-.4),(-1.,1.,0.)]:
    m=(X+Y)/2
    a=(X-Y)**2/2+(H-m)**2
    b=(X-Y)**2/4+((H-X)**2+(H-Y)**2)/2
    assert abs(a-b)<1e-14
# Perfectly correlated physical losses cannot be bounded by the largest diagonal.
d=32
B=np.ones((d,d))
e=np.linalg.eigvalsh(B)
assert e[-1] > d/2 and (e<=2*np.mean(e)).sum()>=d//2
print("star orderings", tested, "harmonic, conditional noise and trace controls passed")
