"""Small exhaustive sign experiments for LW151i, on finite reversible chains."""
from itertools import product
import os
import resource
import sys

assert os.getpriority(os.PRIO_PROCESS, 0) > 0
assert all(os.getenv(k) == "1" for k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"))
import numpy as np


def run():
    rng = np.random.default_rng(42151)
    err, bands, trials, bad = [], 0, 0, []
    for size, n in ((5, 4), (7, 6), (10, 8)):
        x = np.linspace(-1., 1., size)
        raw = np.exp(-5*(x-x[:, None])**2-.13*(x+x[:, None])**2)+.25*np.eye(size)
        lam, vec = np.linalg.eigh(raw)
        lam /= lam[-1]
        top = abs(vec[:, -1])
        pi = top**2
        step = raw*top
        step /= step.sum(axis=1, keepdims=True)
        signs = np.array(list(product((-1., 1.), repeat=n)))
        for _ in range(5):
            marks = rng.normal(size=(size, n))
            marks[:, 1] = marks[:, 0]
            marks -= pi @ marks
            marks *= .94/np.max(abs(marks), axis=0)
            coin = np.prod((1+signs[None, :, :]*marks[:, None, :])/2, axis=2)
            ps = pi @ coin
            # Enumerate every sign list and every prefix.
            pred = np.empty_like(signs)
            for j in range(n):
                block = 2**(n-j)
                for first in range(0, len(ps), block):
                    sl = slice(first, first+block)
                    pred[sl, j] = ps[sl] @ signs[sl, j]/sum(ps[sl])
            diff = signs-pred
            v = marks-coin @ pred
            err.append(np.max(abs(pi @ (marks*(coin @ pred))-ps @ (pred**2))))
            gram = diff.T @ (diff*ps[:, None])
            err.append(np.max(abs(gram-np.diag(np.diag(gram)))))
            assert np.linalg.eigvalsh(v.T @ (pi[:, None]*v))[-1] <= 1+1e-12
            bad.append(np.linalg.eigvalsh(marks.T @ (pi[:, None]*marks))[-1])
            coeff = vec.T @ (top[:, None]*v)
            for j in range(size-1):
                sub = coeff[j:min(j+2, size-1)]
                assert np.sum(sub**2) <= len(sub)+1e-12
                bands += 1
            for lag in (1, 2, 4, 8, 16):
                joint = pi[:, None]*np.linalg.matrix_power(step, lag)
                observed = coin.T @ joint
                info = np.sum(observed*np.log(observed/np.outer(ps, pi)))
                left = np.sum((observed @ v)*diff)
                right = np.sum((lam[:, None]**lag)*coeff**2)
                heat = np.sum(lam**(2*lag))
                err.extend((abs(left-right), abs(sum((joint**2/np.outer(pi, pi)).ravel())-heat)))
                assert left*left <= 8*n*info+1e-11 and info <= np.log(heat)+1e-11
                trials += 1
    print("waits", trials, "band traces", bands, "max identity error", max(err),
          "largest raw Gram eigenvalue", max(bad))
    assert max(err) < 1e-11 and max(bad) > 1.05


if __name__ == "__main__":
    run()
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    peak *= 1 if sys.platform == "darwin" else 1024
    assert peak < 1_500_000_000
    print("PASS LW151i finite controls, peak bytes", peak)
