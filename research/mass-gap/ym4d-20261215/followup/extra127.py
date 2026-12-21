"""Numerical controls of the Bessel score and a sparse spin comparison in SC127."""
import math
import numpy as np
from scipy.special import ive

checks = 0
for a in np.geomspace(1e-3, 1e4, 91):
    def y(j):
        return j + a*ive(j+1, a)/ive(j, a)
    for l in range(1, 151):
        if ive(l+1, a) < 1e-250:
            continue
        score = y(l+1)-y(1)
        assert -1e-9 <= score <= min(l, 2*l*(l+2)/a)+1e-8
        checks += 1
assert abs(ive(3, 1)*ive(1, 1)-ive(2, 1)**2) > 1e-5
# Hilbert-Schmidt block Gram for two closed cuts with equal weights.
rng = np.random.default_rng(127)
for trial in range(25):
    v = rng.normal(size=(7, 7))
    b = v@v.T
    weights = np.array([ive(i+1, 2) for i in range(7)])
    law = b**2*np.outer(weights, weights)
    law /= law.sum()
    assert np.linalg.eigvalsh(law)[0] >= -1e-13
# Removing operator positivity changes the sign on the centered test.
v = np.array([1., -1.])
assert v@np.array([[0., 1.], [1., 0.]])@v < 0
print(checks, 'Bessel scores, 25 Gram tests and adverse controls passed')
