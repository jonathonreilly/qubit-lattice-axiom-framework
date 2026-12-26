"""SH214. Exact small binary checks and square-root tensor norm."""
from fractions import Fraction as F
from itertools import product
from math import prod, sqrt
import numpy as np


def signs(n):
    return list(product((-1, 1), repeat=n))


# A binary four-edge patch with independent link noise, common vertex rotations.
r, alpha = F(1, 2), F(1, 5)
for gauges in signs(4):
    joint = {(u,v): F(0) for u,v in signs(2)}
    for x,y in product(signs(4),repeat=2):
        weight = prod((1+r*x[i]*y[i]*gauges[i]*gauges[(i+1)%4])/4 for i in range(4))
        joint[prod(x),prod(y)] += weight
    assert all(joint[u,v] == (1+r**4*u*v)/4 for u,v in signs(2))
a = np.sqrt(np.array([[float(joint[u,v]) for v in (-1,1)] for u in (-1,1)]))
kap = np.linalg.svd(a,compute_uv=False)[0]
assert kap < 1
assert abs(np.linalg.norm(np.kron(a,a),2)-kap**2)<1e-13

# Positive endpoint factors are removed only after the appropriate local flags.
w = {-1:F(2,5),1:F(3,4)}
joint = {(u,v):w[u]*w[v]*(1+r**4*u*v) for u,v in signs(2)}
mass = sum(joint.values())
free = {(u,v):joint[u,v]*alpha/w[u]*alpha/w[v] for u,v in signs(2)}
p = sum(free.values())/mass
assert p >= alpha**2
assert all(free[u,v]/sum(free.values()) == (1+r**4*u*v)/4 for u,v in signs(2))
assert joint[1,1]/mass != free[1,1]/sum(free.values())
aff = sum(sqrt(float(v/mass)/4) for v in joint.values())
assert aff**2 <= 1-float(p)*(1-kap**2)+1e-12

# N=2, one edge. Fix two distinct labels and sum all vertex center rotations.
x,y,left,right = (1,-1),(-1,1),(1,-1),(1,1)
for i,j in product(range(2),repeat=2):
    values=[]
    for h in signs(8):
        a,b,c,d = (h[k:k+2] for k in (0,2,4,6))
        l=sum(left[k]*a[k]*c[k] for k in range(2))
        t=sum(right[k]*b[k]*d[k] for k in range(2))
        values.append(F(x[i]*a[i]*b[i]*t*y[j]*c[j]*d[j]*l,4))
    assert sum(values)/len(values) == (F(x[i]*right[i]*y[i]*left[i],4) if i==j else 0)
    assert sum(v*v for v in values)/len(values)<=F(1,4)
print("free patches, flag weights, tensor norm and center-label scores passed")
