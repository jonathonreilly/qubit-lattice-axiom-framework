"""Exact finite-difference checks of EX151i (5) and its support constraint."""
import os
import resource
import sys

assert os.getpriority(os.PRIO_PROCESS, 0) > 0
assert all(os.getenv(k) == "1" for k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"))
import numpy as np


def forward(a, j):
    return np.roll(a, -1, j)-a


def laplace(a, axes):
    return sum(2*a-np.roll(a, 1, i)-np.roll(a, -1, i) for i in axes)


def test(a):
    # Three positive bonds, then three ordered faces. Coordinates t,x,y,z.
    h = laplace(a, (1, 2, 3))
    return np.stack([forward(h[..., k-1], j)-forward(h[..., j-1], k)
                     for j, k in ((1, 2), (1, 3), (2, 3))], axis=-1)


def run():
    rng = np.random.default_rng(66151)
    shape = (15, 15, 15, 15)
    d = np.max(abs(np.indices(shape)-7), axis=0)
    for radius in (1, 2, 3):
        mask = (d <= radius)[..., None]
        u = rng.integers(-12, 13, size=shape+(3,), dtype=np.int64)
        a = np.zeros_like(u)
        a[7] = rng.integers(-8, 9, size=shape[1:]+(3,))
        # Use arbitrary potentials to test the residual identity algebraically.
        v = laplace(u*mask, range(4))-a
        direct = laplace(test(u*mask), range(4))-test(a)
        assert np.array_equal(direct, test(v))
        wrong = laplace(test(u)*mask, range(4))-test(a)
        assert np.any(wrong != direct)
        lifted = test(u*mask)
        assert np.all(lifted[d > radius+2] == 0)
        assert np.all(np.sum(lifted, axis=(1, 2, 3)) == 0)
        # Discrete curl has zero outgoing exterior derivative.
        assert not np.any(forward(lifted[..., 2], 1)-forward(lifted[..., 1], 2)
                          + forward(lifted[..., 0], 3))
        print("radius", radius, "exact scalar comparisons", direct.size,
              "changed by moving cut", np.count_nonzero(wrong != direct))


if __name__ == "__main__":
    run()
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    peak *= 1 if sys.platform == "darwin" else 1024
    assert peak < 1_500_000_000
    print("PASS EX151i finite controls, peak bytes", peak)
