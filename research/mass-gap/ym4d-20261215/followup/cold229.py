"""Finite rechecks for CL229. No uniform coupling or spectral assertion tested."""
from math import pi, sin, cos
import numpy as np
from itertools import product, combinations

for R in (2, 3, 5, 12, 101):
    ell = 2*R
    b = [0.] + [sin(pi*i/ell)**2 for i in range(ell+1)] + [0.]
    db = np.diff(b)
    ddb = np.diff(db)
    d = 1-cos(2*pi/ell)
    assert np.isclose(np.dot(b,b),3*ell/8)
    assert np.isclose(db@db,ell*d/4)
    assert ddb@ddb <= ell*d*d/2+1.e-14
    assert 4*d/6 <= pi*pi/(3*R*R)

# Identity pin on the vertices of [0,2]^4.
# Exterior fixed faces each add a diagonal unit at their sole included edge.
V = list(product(range(3),repeat=4))
def step(x,i):
    return tuple(v+(k==i) for k,v in enumerate(x))
E = [(x,i) for x in V for i in range(4) if x[i]<2]
B = np.zeros((len(E),)*2)
for x in V:
    for i,j in combinations(range(4),2):
        if x[i]<2 and x[j]<2:
            w = np.zeros(len(E))
            for e,a in [((x,i),1),((step(x,i),j),1),
                        ((step(x,j),i),-1),((x,j),-1)]:
                w[E.index(e)] = a
            B += np.outer(w,w)
assert min(np.diag(B))<6
assert np.linalg.matrix_rank(B) < len(E)-1
B += np.diag(6-np.diag(B))
assert np.linalg.matrix_rank(B)==len(E)-1
j = E.index(((0,1,1,1),0))
S = np.delete(np.eye(len(E)),j,axis=1)
C = B@S@np.linalg.solve(S.T@B@S,S.T@B)
assert np.allclose(C,B)
assert np.isclose(C[j,j],6)
print("CL229 scalar slice, edge count, rank, covariance error",len(E),len(E)-1,np.max(abs(C-B)))
