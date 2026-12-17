"""CP57. Finite adverse controls, outside Wilson. Run with python3 -B."""
from itertools import product
from math import cosh, exp, isclose, log, sqrt, tanh

import numpy as np


def gaussian(n, g, beta):
    # Independent construction from initial density and innovations.
    rho = exp(-g)
    s2 = rho / (beta * (1 - rho**2))
    d = np.eye(n) - np.diag(np.full(n - 1, rho), -1)
    invsig = d.T @ np.diag([1 / s2] + [beta / rho] * (n - 1)) @ d
    f = np.ones(n) / sqrt(s2)
    u = np.linalg.solve(invsig, f)
    var, cost = f @ u, u @ u
    loss = 0
    for k in range(2):
        a = np.arange(k, n, 2)
        loss += f[a] @ np.linalg.solve(invsig[np.ix_(a, a)], f[a])
    assert isclose(var, sum(rho**abs(i-j) for i in range(n) for j in range(n)),
                   rel_tol=1e-10)
    assert isclose(loss, (n - 2)*tanh(g) + 2*(1 - rho**2), rel_tol=1e-10)
    assert var**2 <= (1 + 1e-11) * loss * (var + 2*beta*cost)
    C = beta * cost / n**4
    assert g*n >= 1 / (32 + 16*C)
    # This is the mixed coefficient needed by the linear Poisson solve.
    return (var**2 / loss - var) / (beta * cost), C


def rare_score(t, eps):
    # Enumerate all displayed labels, independent of the closed bit formula.
    p = (1-t)*np.array([[1-eps, eps]]*2) + t*np.eye(2)
    joint = p*p.T / np.trace(p@p)
    score = aff = 0
    for i, j, k, h in product(range(2), repeat=4):
        a = joint[i, j] * joint[k, h]
        b = joint[i, h] * joint[k, j]
        score += (a-b)**2 / (2*(a+b))
        aff += sqrt(a*b)
    assert 1-aff <= score+1e-14 <= 2*(1-aff)+2e-14
    return score, aff


for n in (3, 4, 19, 96):
    for g in (0.05, 0.4, 1.25):
        gaussian(n, g, 3.5)
required, _ = gaussian(96, 0.4, 3.5)
assert 1.95 < required < 2  # In particular the coefficient 1 fails.
print(f"Gaussian N=96, g=.4 mixed coefficient needed {required:.6f}")

for m in (8, 32, 128):
    _, fixed = gaussian(m, 1/m, 2.)
    _, hidden = gaussian(m, 1/m**2, 2.)
    assert fixed < .5 and hidden > m/3
    print(f"M={m:3d}  beta*energy/M^4   massive {fixed:.6f}   hidden {hidden:.6f}")

s = 44**-.5
pstar = (1+s**2)/(1+s)**2
x = s + 1e-6
score, aff = rare_score(sqrt(x), 1e-10)
assert 1-pstar < score < .22769 and x*x > 1/44
assert isclose(aff, (1+x*x)/(1+x)**2, abs_tol=2e-14)
print(f"cutoff {1-pstar:.10f}   rare bit {score:.10f}   excess over seed {x*x-1/44:.3g}")
balanced, affinity = rare_score(sqrt(1/8), .5)
assert isclose(balanced, 32/113) and isclose(affinity, 65/81)
assert balanced > 1-pstar and affinity > pstar
for threshold, exception in ((.8, .16), (1.25, 1/16)):
    margin = (1-exception)/cosh(threshold/2) - pstar
    assert margin > .004
    print(f"log bound {threshold}   exception {exception}   purity margin {margin:.7f}")
assert 3*1.257*(1+1/1024) < 3.775 < log(44)
assert 1-tanh(5/2)**1000 > .9999 and (1-exp(-10))**-1000 - 1 > 1/44
