"""FL261. Fixed finite controls, not bounds on Wilson partition ratios."""
from fractions import Fraction as Q
from itertools import product
import math
import numpy as np
from scipy.special import ive

def layer(s):
    active = {(x,y,z) for x,y,z in product(range(s),repeat=3) if (y+z)%2 == 0}
    assert len(active)*2 == s**3
    for x,y,z in active:
        assert (x,(y+1)%s,z) not in active
        assert (x,y,(z+1)%s) not in active
        assert ((x+1)%s,y,z) in active

def angular(H, w, c):
    # Direct Haar integration via angle and the uniform second direction.
    nodes, weights = np.polynomial.legendre.leggauss(240)
    t = (1+nodes)*math.pi/2
    z, r = np.cos(t), np.sin(t)
    k = w*r*math.sqrt(max(0,1-c*c))
    factor = np.ones_like(k)
    nz = k != 0
    factor[nz] = np.sinh(k[nz])/k[nz]
    den = np.dot(weights, r*r*np.exp(H*(z-1)))
    num = np.dot(weights, r*r*np.exp(H*(z-1)+w*c*z)*factor)
    R = math.sqrt(H*H+w*w+2*H*w*c)
    exact = R-H+math.log(ive(1,R)/ive(1,H)*H/R)
    assert abs(math.log(num/den)-exact) < 2e-10
    if c == 1:
        assert exact < w
    for d in (2, 3, 5):
        assert 0 < ive(d,H/2)/ive(1,H/2) < ive(d,H)/ive(1,H) < 1

def tangent():
    # Three ambient relative components, two independent tangent vectors.
    a = np.eye(3)
    d = np.block([[a,0*a],[0*a,a],[-a,a]])
    assert np.linalg.matrix_rank(d) == 6
    assert np.allclose(np.linalg.eigvalsh(d.T@d), [1,1,1,3,3,3])
    # Gaussian exponent for the pinned path of 7 vertices.
    incidence = np.diff(np.eye(7),axis=0)[:,1:]
    mat = np.kron(incidence,d)
    power = Q(int(np.linalg.matrix_rank(mat)), 2*6)
    assert (Q(9,2)-power)/2 == Q(3,4)
    assert (Q(9,2)-Q(9,2))/2 == 0  # false independent components

for s in (4, 6, 8):
    layer(s)
for b in (2, 10, 50):
    for c in (-1, -.6, 0, .75, 1):
        angular(6*b,b,c)
tangent()
print("FL261: edge selection, Haar convolution, multipliers and constrained exponent passed")
