"""OS40. OpenAI GPT-6.3 Astra max. Deterministic checks with no Wilson data."""
from fractions import Fraction as Q
from math import exp, log
import numpy as np


# Exponents of lambda. On [1/2, 3/4] each expression is affine or
# a maximum of affine forms. Check both endpoints for each upper bound.
half, large = Q(1, 2), Q(3, 4)
for r in half, large:
    d = r - half
    s, t, b = 2*d, (r + half)/2, 2*large - 2
    costs = (
        max(-d, Q(-1,3), t-1, 1-2*t),
        max(-4*r/3 + 3*d/2, d-r, b, 3*d/2-1, -2*r+2*d),
        max(-s/2, r-1),
        max(b, 3*s/2-1, -2*r+2*s, s-1),
        max(-r, b),
    )
    assert d <= r/2 and s <= half and half <= t <= Q(2,3)
    assert max(costs)+r-1 == -half
    assert max(-2*r, -1-r, large-2, Q(-1), r-2, t-2) <= -1
    print("far radius", r, "normalized powers", *costs)
assert b+2*large-1 == 0
assert large-1 > -half  # far absolute-error estimate fails
print("annular reset at endpoint", b+2*large-1, "without far saving", large-1)
for i, r in ((0,0), (0,half), (half,half)):
    pair = (i-r-1, -1-r/2, -1, (i-r)/2-1)
    assert max(pair) == -1
    if i == 0 and r == half:
        assert r-i-1 > -1  # pricing the larger shell by its full residual
    if i == r == half:
        assert i-r-1+r > -1  # charging K_3 in place of the curl
assert 4*large == 3 and 3*large/2 == Q(9, 8)
print("all core vertices at most -1; both altered estimates lose a power")


# A Wilson-weighted single SU(2) variable q=(a,b,c,d) at lambda=2.
# X acts by the first imaginary generator on the left. X a=-b, X b=a.
# Score field lambda*b, test (lambda*b)^2. Given a=cos(theta),
# b/sin(theta) is uniform on [-1,1]. Integrate theta by periodic trapezoids.
def compact_pair(n):
    angle = 2*np.pi*np.arange(n)/n
    a, ss = np.cos(angle), np.sin(angle)**2
    w = ss*np.exp(4*(a-1))
    w /= np.sum(w)
    ab2 = np.dot(w, a*ss/3)
    b4 = np.dot(w, ss**2/5)
    return 16*b4-4*ab2, 8*ab2, 16*b4, 4*ab2


small, full = compact_pair(64), compact_pair(256)
np.testing.assert_allclose(small, full, rtol=0, atol=1e-13)
left, right, no_product, no_coefficient = full
assert abs(left-right) < 1e-13 and abs(right)>0.01
assert min(abs(left-no_product), abs(left-no_coefficient)) > 0.01
print("compact pair, derivative, no correction, half derivative",
      *(f"{v:.10f}" for v in full))


# One oriented plaquette. Rotate the input color into the inner
# frame and sum the three derivatives, also on inverse occurrences.
def mul(p, q):
    return np.r_[p[0]*q[0]-p[1:]@q[1:],
                 p[0]*q[1:]+q[0]*p[1:]+np.cross(p[1:],q[1:])]


def unit(t, axis):
    u = np.array(axis, dtype=float)
    return np.r_[np.cos(t), np.sin(t)*u/np.linalg.norm(u)]


def inv(q):
    return q*np.array([1,-1,-1,-1])


def rot(q, v):
    return mul(mul(q, np.r_[0.,v]), inv(q))[1:]


h = np.array([3.,-1.,2.,1.])
axes = [[1,2,3],[-1,1,0],[4,0,1],[3,-1,2]]
C = np.array([1.,-2.,.5])
P = unit(.7,[3,4,-1])
frame = np.array([rot(P,e) for e in np.eye(3)])
coef = frame@C
curl = h@[1,1,-1,-1]
target = curl*C


def face(eps, a, step):
    edges = []
    for k in range(4):
        base = unit((k+1)*eps, axes[k])
        axis = rot(unit((k-1)*eps,axes[(k+1)%4]), frame[a])
        edges.append(mul(unit(h[k]*step,axis),base))
    return mul(mul(edges[0],edges[1]),mul(inv(edges[2]),inv(edges[3])))[1:]


def contact(eps, c):
    step = 1e-6
    return sum(c[a]*(face(eps,a,step)-face(eps,a,-step))/(2*step)
               for a in range(3))


np.testing.assert_allclose(contact(0.,coef),target,rtol=0,atol=1e-9)
assert np.linalg.norm(contact(0.,C)-target)>1
assert np.linalg.norm(h.sum()*C-target)>1
err = [np.linalg.norm(contact(e,coef)-target) for e in (1e-3,1e-4)]
assert 9 < err[0]/err[1] < 11
print("oriented contact", *target, "reset error ratio", f"{err[0]/err[1]:.5f}")


# Two states above vacuum. The small absolute weight survives a long wait.
L = 4096
def ratio(t):
    def ret(s):
        return exp(-s)+L**(-8)*exp(-s/L)
    return ret(t+1)/ret(t)


early, late = ratio(0), ratio(16*log(L))
assert early<.4 and late>.999
print("unit-increment ratios before and after wait", f"{early:.8f}",f"{late:.8f}")
