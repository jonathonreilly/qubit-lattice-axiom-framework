"""Compare real-space cyclic Gaussian integration with mode formulas."""
from resource import RUSAGE_SELF, getrusage
import numpy as np


def covariance(n, mass, i):
    t = np.eye(n)
    lap = (2+mass**2)*t - np.roll(t, 1, axis=0) - np.roll(t, -1, axis=0)
    cut = [0, i]
    return np.linalg.inv(lap)[np.ix_(cut, cut)]


def divergence(p, q):
    m = np.linalg.solve(q, p)
    return (np.trace(m)-2-np.log(np.linalg.det(m)))/2


errors = []
for n in [8, 10, 16]:
    a, b = n//2-1, n//2+1
    for mass in [.025, .09, .21, .4, .73]:
        Q = covariance(n, mass, a)
        P = covariance(2*a, mass, a)
        R = covariance(2*b, mass, b)
        change = (np.linalg.inv(P)-np.linalg.inv(R))[0]/2
        score = change @ Q @ change
        omega = 2*np.arcsinh(mass/2)
        xi = (np.sinh(omega)/np.sinh(n*omega/2))**2
        price = -np.log1p(-xi)
        expected = 2*np.sinh(omega)*xi/((1-xi)*np.tanh(n*omega/2))
        errors += [abs(2*divergence(Q, gamma)-price) for gamma in (P, R)]
        errors.append(abs(score/expected-1))
assert max(errors) < 2.e-9
print("15 cyclic Laplacians. Largest scaled residual", max(errors))
print("maxrss (platform units)", getrusage(RUSAGE_SELF).ru_maxrss)
