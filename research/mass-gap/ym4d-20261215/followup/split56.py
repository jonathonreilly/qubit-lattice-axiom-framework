"""Fixed-size falsification tests for DS56, no trajectory sampling."""
from fractions import Fraction as F
from math import log, sin, cos, pi
from itertools import product
from collections import Counter

# Spatial direction 0. Build incident plaquettes without an adjacency template.
def shift(x, mu, n, d=1):
    y = list(x)
    y[mu] += d
    if mu != 3:
        y[mu] %= n
    return tuple(y)

def incidence(e, n):
    x, mu = e
    for nu in range(4):
        if mu == nu:
            continue
        for y in (x, shift(x, nu, n, -1)):
            yield frozenset(((y, mu), (y, nu),
                             (shift(y, nu, n), mu), (shift(y, mu, n), nu)))

for n in (4, 5, 6):
    centers = [((0,0,0,k),0) for k in range(1,33)]
    neighbors = [(shift(x,i,n,d),0) for (x,mu),i,d in
                 product(centers[::2], (1,2), (-1,1))]
    faces = Counter(p for e in neighbors for p in incidence(e,n))
    assert len(neighbors) == 64 and max(faces.values()) == 1
    assert all(len(set(incidence(e,n)) & set(faces)) in (0,4) for e in centers)
    assert all(sum(bool(set(p)&set(centers)) for p in incidence(e,n))==1 for e in neighbors)
    # A shift at the next time would introduce a quadratic correction.
    g = (shift(neighbors[0][0],3,n),0)
    assert len(set(incidence(g,n)) & set(faces)) == 2
    u = centers[4]
    for x in (u[0],shift(u[0],3,n,-1)):
        changed = [p for p in incidence((x,3),n) if set(p) & set(centers)]
        assert len(changed) == 1 and len(set(changed[0]) & set(centers)) == 2
    print("side",n,"distinct shifted faces",len(faces),"adjacent-time defect detected")

r = F(1,6)
gain = (r-3*r*r)*F(3,4)
assert 64*gain-2-F(32,100) == F(42,25)
assert 32*gain-2-F(16,100) < 0
for i in range(1,1001):
    t = i*pi/1001
    jac = (1-r*cos(t))*(sin(t-r*sin(t))/sin(t))**2
    assert jac >= (1-r)**3-1.e-12
print("average gain per shift",gain,"block surplus",64*gain-2-F(32,100))
e, t = F(1,1024),F(1,2048)
assert (4*e*e+t) < F(1,40)**2
assert 4*e+2*F(1,40)+4*e*e+t < F(1,2)
assert 2*(4*e)**2 < (F(1,100)-t)**2
assert (F(49,100)-F(2,49))/2 > F(1,5)
assert 32*12 < 4096//2
assert log(1025+(6/5)**192)/36 < 2
print("propagation and exponential moment constants valid")
# The imaginary part alone does not fix a quaternion.
assert sin(0)==0 and abs(sin(pi))<1.e-14 and cos(0)-cos(pi)==2
print("wrong scalar branch at equal imaginary part detected")
