"""DY38 geometric and spectral controls. No Wilson simulation."""
from itertools import product
from math import exp, log1p, cosh, sinh, isclose
import numpy as np

def boost(v):
    r = np.linalg.norm(v)
    if not r:
        return np.eye(4)
    u = v / r
    matrix = np.eye(4)
    matrix[0, 0] = cosh(r)
    matrix[0, 1:] = matrix[1:, 0] = sinh(r) * u
    matrix[1:, 1:] += (cosh(r) - 1) * np.outer(u, u)
    return matrix

points = np.vstack((np.zeros(3), np.eye(3), np.ones(3)))
def map_points(x, k):
    v = np.zeros(3)
    v[:k - 1] = x[1:k]
    z = np.column_stack((np.zeros(k), x[k:].reshape(k, 3)))
    return (z @ boost(v).T + [x[0], 0, 0, 0]).ravel()

for k in range(1, 5):
    x = np.r_[np.zeros(k), points[:k].ravel()]
    h = 1e-5
    J = np.array([(map_points(x+h*d, k) - map_points(x-h*d, k))/(2*h)
                  for d in np.eye(4*k)]).T
    assert np.linalg.matrix_rank(J) == 4*k
    assert abs(abs(np.linalg.det(J)) - 1) < 1e-8
    if k == 4:
        x[-3:] = [1., 1., 0.]
        J = np.array([(map_points(x+h*d, k) - map_points(x-h*d, k))/(2*h)
                      for d in np.eye(4*k)]).T
        assert np.linalg.matrix_rank(J, tol=1e-8) == 15
print("Common tilts give ranks 4, 8, 12, 16. Coplanar four give 15.")

P = np.column_stack((np.zeros(5), points)) @ boost(np.array([.1, -.2, .3])).T
def volume(P):
    return abs(np.linalg.det(P[1:] - P[0]))
assert volume(P) < 1e-12
P[-1, 0] += .1
assert volume(P) > .09
print("Fifth point has zero common volume. Independent time moves it off-plane.")

r = .3
for u in product([-1., 0., 1.], repeat=3):
    v = np.array(u)
    if not v.any():
        continue
    v = v / np.linalg.norm(v)
    B = boost(r*v)
    assert np.allclose(B.T @ np.diag([1,-1,-1,-1]) @ B,
                       np.diag([1,-1,-1,-1]))
    for h in [-1., 0., 1.]:
        E = (B @ np.r_[1., h*v])[0]
        assert exp(-r)-1e-13 <= E <= exp(r)+1e-13
assert (boost(np.array([r,0.,0.])) @ [1.,1.,0.,0.])[0] > 1
print("Boost bounds hold including null momenta. An edge with no boost margin fails.")

def log_return(m, T, t):
    return -m*t - 2*log1p(t/(1+T))
def defect(m, T, t):
    return log_return(m,T,2*t)-2*log_return(m,T,t)
for T in [0, 1, 10**6]:
    for m in [0., .25]:
        t = 1.
        s = -log_return(m,T,t)
        for j in range(34):
            x = (2**j)*t
            D = defect(0.,T,x)
            if j <= 10:
                assert abs(D-defect(m,T,x)) < 1e-12
            s -= D/(2*x)
        assert abs(s-m) < 4e-9
assert exp(log_return(0,10**6,1)) > .99999
assert exp(log_return(.25,10**6,1)) < .78
print("Summed slopes recover 0 and 1/4 despite identical normalized defects.")

# The regularized series sum_{j<=n} e_j has no unbuffered norm limit.
# The inverse buffer on a compact external band costs at most exp(tau * E).
tau = .5
energies = np.arange(1., 161.)
psi = np.ones_like(energies)
chi = np.where(energies <= 4., energies, 0.)
buffered = psi * np.exp(-tau*energies)
restored = chi * np.exp(tau*energies)
assert np.linalg.norm(restored) <= exp(4*tau)*np.linalg.norm(chi)
assert isclose(np.dot(restored, buffered), np.dot(chi, psi))
assert np.linalg.norm(buffered[80:]) < 1e-15 and np.linalg.norm(psi[80:]) > 8
print("Buffered limit survives a divergent raw norm. Band pairing restored.")
