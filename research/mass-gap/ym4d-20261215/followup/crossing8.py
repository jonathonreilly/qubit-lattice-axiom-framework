"""Finite normalization and kernel checks for crossing8.md."""
from math import exp, factorial
import numpy as np

rng = np.random.default_rng(204)
for beta in (.01, .8, 4.0):
    for _ in range(16):
        x, y = rng.normal(size=(2, 4))
        x /= np.linalg.norm(x)
        y /= np.linalg.norm(y)
        rates = np.array([beta/2*(1+s*i)*(1+s*j)
                          for i, j in zip(x, y) for s in (-1, 1)])
        assert abs(rates.sum()-beta*(4+x@y)) < 1.e-12
        count = exp(-5*beta)
        for z in rates:
            count *= sum(float(z)**k/factorial(k) for k in range(96))
        assert abs(count/exp(beta*(x@y-1))-1) < 1.e-12
print("48 positive Poisson expansions passed")

for n in (3, 5, 8):
    # Cyclic intertwiner with two feature orbits and one spatial orbit.
    C = np.concatenate([np.array([np.roll(row, j) for j in range(n)])
                        for row in rng.random((2, n))], axis=1)
    T, R = C@C.T, C.T@C
    for m in (1, 2, 4):
        for i in range(1, n):
            g = np.roll(np.arange(n), i)
            h = np.r_[g, n+g]
            assert np.allclose(C[g][:, h], C)
            tp = np.linalg.matrix_power(T, 2*m)
            ref = np.trace(tp[g])/np.trace(tp)
            J = np.linalg.matrix_power(R, m)**2
            J /= J.sum()
            assert abs(np.sqrt(J*J[:, h]).sum()-ref) < 1.e-12
f = np.array([[2., 1.], [1., 2.]])
residual = f.T@f/2 - np.outer(f.mean(0), f.mean(0))
assert residual[0, 1] < 0
print("39 translated Gram equalities and signed residual passed")
