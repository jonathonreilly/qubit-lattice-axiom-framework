"""Deterministic checks for TP202. Python 3, NumPy. No Wilson simulation."""
from math import exp, log
import numpy as np

# Non-symmetric marked transfer in the physical eigenbasis.
for rate in (.2, .6, 1.7):
    R = np.diag([1., exp(-rate), exp(-2*rate)])
    A = np.array([[.5, -.3, .2], [.1, .2, .1], [0., .4, .1]])
    assert np.linalg.norm(A, 2) < 1
    t, a, ell = .2, 2, 3
    C, W = np.linalg.matrix_power(R, a), np.linalg.matrix_power(R, ell)
    J = (A @ C - C @ A)/2
    U = W @ (R @ C + t*J) @ W
    d = (1+t)*exp(-2*ell*rate)
    r = max(np.linalg.norm(U[0, 1:]), np.linalg.norm(U[1:, 0]))
    assert U[0, 0] == 1 and 0 < r < 1 and d < 1
    for n in (1, 3, 16, 320):
        vals = [np.linalg.matrix_power(V.T @ V, n)[0, 0] for V in [U, U.T]]
        assert (1+r*r)**n <= max(vals)+1e-10
        assert max(vals) <= (1+r*r/(1-d))**(2*n)+1e-10
    # Direct static sum can be nonconstant but the difference response vanishes.
    assert np.linalg.norm(np.diag([1., -1., -1.]) @ C -
                          C @ np.diag([1., -1., -1.])) == 0
    for weight in [1., .001]:
        growth = log(1-weight+weight*max(vals))/(2*n)
        assert growth >= .5*log(1+r*r)+log(weight)/(2*n)-1e-12

# Finite rectangular variance / adjacent-block covariance in a product Gaussian.
for m in (3, 12, 64):
    for r in (.5, exp(-1/m), -.4):
        c = (1+r)/(1-r)
        raw = sum(r**abs(i-j) for i in range(m) for j in range(m))/(m*c)
        near = sum(r**(m+i-j) for i in range(m) for j in range(m))/(m*c)
        assert abs(raw - (1-2*r*(1-r**m)/(m*(1-r*r)))) < 2e-12
        v = near*raw**3
        assert abs(v - raw**3*r*(1-r**m)**2/(m*(1-r*r))) < 2e-12
        if r > 0:
            assert 0 < v <= 1-raw**4+1e-12
        else:
            assert v < 0
print("TP202 alternating column, static and separated cube comparisons OK")
