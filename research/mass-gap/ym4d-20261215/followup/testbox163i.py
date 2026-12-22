"""Test PL and BX on finite positive row transfers, outside Wilson."""
import os
import resource
from fractions import Fraction as Q
from itertools import product
from math import comb

assert os.getpriority(os.PRIO_PROCESS, 0) >= 10
for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS",
            "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    assert os.environ[key] == "1"
import numpy as np


def verify_interpolation():
    for n in range(1, 31):
        # Denominators at nodes 2n,...,3n-1 and value at zero.
        weights = [(-1)**i*comb(2*n+i-1, i)*comb(3*n-1, n-i-1)
                   for i in range(n)]
        assert sum(abs(w) for w in weights) <= 16**n
        for j in range(n):
            assert sum(w*(2*n+i)**j for i, w in enumerate(weights)) == int(j == 0)
        assert sum(w*(2*n+i)**n for i, w in enumerate(weights)) != 0
    print("PL integer extrapolation 30 node sets passed")


def norm2(a):
    return np.linalg.svd(a, compute_uv=False)[..., 0]


def all_paths():
    # The unrestricted Rayleigh optimum on each event uses the entire
    # path as input. The nonzero eigenvalues can be computed on two rows.
    n = 3
    paths = np.array(list(product(range(2), repeat=n+1)))
    masks = np.arange(1, 2**len(paths), dtype=np.uint32)
    keep = ((masks[:, None] >> np.arange(len(paths))) & 1).astype(float)
    checks = 0
    worst = 0.
    for p, stay in [(1.e-7, .91), (.39, .3), (.5, .99)]:
        pi = np.array([1-p, p])
        root = np.sqrt(pi)
        raw = stay*np.eye(2)+(1-stay)*pi[None, :]
        r = raw*root[:, None]/root[None, :]
        off = np.prod(raw[paths[:, :-1], paths[:, 1:]], axis=1)
        joint = pi[paths[:, 0]]*off
        assert abs(joint.sum()-1) < 1e-14
        # Build the matrix of each event from all forward path probabilities.
        entries = np.zeros((len(paths), 2, 2))
        entries[np.arange(len(paths)), paths[:, 0], paths[:, -1]] = off
        marks = (keep @ entries.reshape(len(paths), 4)).reshape(-1, 2, 2)
        marks *= root[:, None]/root[None, :]
        # Derive the Gram bound independently using the initial-row
        # representation of paths, without the terminal projection.
        row = np.eye(2)[paths[:, 0]] * np.sqrt(joint)[:, None]/root[None, :]
        gram = (keep @ (row[:, :, None]*row[:, None, :]).reshape(-1, 4))
        gram = gram.reshape(-1, 2, 2)
        for t in (1, 2, 3, 7, 30, 150):
            u = np.linalg.matrix_power(r, t//2)
            cost = norm2(u @ marks @ u)
            half = np.outer(root, root)
            half += (np.eye(2)-half)*stay**(t/2)
            left = np.linalg.eigvalsh(half @ gram @ half)[:, -1]
            upper = (np.sqrt(cost)+np.sqrt(2*n/(t+1)))**2
            assert np.max(left-upper) < 1.e-12
            worst = max(worst, float(np.max(left-cost)))
            checks += len(left)
            for index in (0, 15, 5000, len(left)-1):
                included = keep[index].astype(bool)
                m = row[included]
                full = m @ np.linalg.matrix_power(r, t) @ m.T
                assert abs(np.linalg.eigvalsh(full)[-1]-left[index]) < 1.e-12
    assert worst > .1
    print("BX supports and gaps, largest failure without time cost", checks, worst)


def exit_event():
    p, rho = Q(1, 10**10), Q(1, 2)
    w = (1-p)*(1-rho)
    # Two outer legs of b steps and one gap of b steps.
    trans = [[rho*(i == j)+(1-rho)*a for j, a in enumerate((1-p, p))]
             for i in range(2)]
    runs = {(i, j, k, l): (1-p, p)[i]*trans[i][j]*trans[j][k]*trans[k][l]
            for i, j, k, l in product(range(2), repeat=4)}
    mass = sum(a for (i, j, k, l), a in runs.items() if k == 1 and l == 0)
    assert mass == p*w
    ret = runs[0, 1, 1, 0]/mass
    assert ret == w*(p+(1-p)*rho)
    normsq = w*w*p/(1-p)
    assert ret > Q(1, 5) and normsq < Q(1, 10**10)
    print("BX exit mass, reflected return, insertion norm squared",
          float(mass), float(ret), float(normsq))


if __name__ == "__main__":
    for case in (verify_interpolation, all_paths, exit_event):
        case()
        peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        assert peak < 1_800_000_000
    print("peak bytes on Darwin", peak)
