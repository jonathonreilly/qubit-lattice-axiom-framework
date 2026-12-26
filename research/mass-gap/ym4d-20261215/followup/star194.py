"""Finite diagnostics for IS194. Run with python3 -B -W error star194.py."""
import math
import numpy as np

# The S^3 conditional radial weight is sin(theta)^2 dtheta.
theta = (np.arange(65536)+0.5)*math.pi/65536
x = np.cos(theta)
g = np.sin(theta)**2
for k in (0.2, 4., 30., 160.):
    L, A = 3., .92
    a = A/(1+np.exp(L-k*(1-x)/2))
    da = -.5*k*a*(1-a/A)
    w = np.exp(k*(x-1))*g
    w /= w.sum()
    for t in (0., .2, .51, .91):
        # u = exp(-tkx), absorb the square into the probability measure
        b = k*(1-2*t)
        w = np.exp(b*x-abs(b))*g
        w /= w.sum()
        lhs = (t*k)**2*np.dot(w, g)
        square = np.dot(w, k*k*g*(a-t)**2)
        field = k*((k*a*(1-a)+da)*g-3*a*x)
        assert np.isclose(lhs, square+np.dot(w, field), rtol=1e-11, atol=2e-11)
        if k == 4 and t == 0:
            # Changing the dimension in Delta x violates this identity.
            assert abs(lhs-square-np.dot(w, field+k*a*x)) > .01

def largest(s):
    return max(np.linalg.eigvalsh(
        [[min(i,s+6-i),math.sqrt(3*i)],[math.sqrt(3*i),3.]])[-1]
        for i in range(1,7))

s0 = (3+math.sqrt(41))/4
assert abs(largest(s0)-3*s0) < 1e-13
assert largest(s0-.01) > 3*(s0-.01)
assert all(largest(s) < 3*s for s in np.linspace(s0+.001,6,300))
# Six independent groups, each with a common center and three private edges.
B = np.zeros((6,19))
B[:,0] = 1
for j in range(6):
    B[j,1+3*j:4+3*j] = 1
assert np.allclose(np.linalg.eigvalsh(B @ B.T), [3]*5+[9])
# Constant noncommuting pair, derivative in a single link angle.
for beta in (100., 10000., 1e8):
    t = beta**(-.25)
    # Four aligned staples, two conjugations by the second link.
    aligned = 4+2*(math.cos(t)**2+math.sin(t)**2*math.cos(2*t))
    force = 2*math.cos(t)*math.sin(t)*(1-math.cos(2*t))
    s = math.hypot(aligned, force)
    assert beta*force**2 <= 16/math.sqrt(beta)
    assert beta*force**2/(s+aligned) < 4*math.log(beta)
    assert -4*beta*math.sin(t)**2 < -3*math.sqrt(beta)
print("IS194 conditional square, wrong dimension, star cutoff, weak force passed")
