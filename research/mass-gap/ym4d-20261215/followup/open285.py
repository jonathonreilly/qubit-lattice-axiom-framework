"""OP285 finite check. Python and NumPy."""
import numpy as np

r = np.array([[1., .15, .21], [.15, .6, .12], [.21, .12, .41]])
r /= np.linalg.eigvalsh(r)[-1]
for a in [r, np.kron(r, np.diag([1., .999999]))]:
    n = len(a)
    u = np.eye(n*n).reshape(n, n, n*n).transpose(1, 0, 2).reshape(n*n, n*n)
    for m in [2, 4, 6]:
        t = np.linalg.matrix_power(a, m)
        k = np.kron(t, t)
        h = (k - k @ u)/2
        assert np.isclose(np.linalg.norm(h, 2), np.linalg.eigvalsh(t)[-2])
        assert np.isclose((k*k).sum(), np.trace(t @ t)**2)
        # Flip an output coin with imperfect readout, Jensen upper.
        d = np.linspace(.01, .04, n**4).reshape(n*n, n*n)
        err = k*d
        estimate = h - err + err @ u
        assert np.linalg.norm(estimate - h)**2 <= 4*((k*k)*d**2).sum()+1e-14
        print(n, m, np.linalg.norm(h, 2))
