"""Z2 finite controls of the path and twist calculation in NL99."""
from itertools import product
import os
import resource
import sys

for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS",
            "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    assert os.environ.get(key) == "1"
assert os.getpriority(os.PRIO_PROCESS, 0) >= 10

import numpy as np

# Two disjoint squares and one link connecting their first vertices.
# The independent loop traces use the SAME endpoint twist as that link.
beta = 0.83
spin = np.array(list(product((1, -1), repeat=4)))
h = np.prod(spin, axis=1)
time = np.exp(beta * (spin @ spin.T - 4)) / 16
half = np.array([np.exp(-weight * beta * (1 - h) / 2) for weight in (1, 2)])
block = {(i, j): half[i, :, None] * time * half[j, None, :]
         for i, j in product(range(2), repeat=2)}
top = [np.linalg.eigvalsh(block[i, i])[-1] for i in range(2)]
rho = np.linalg.norm(block[0, 1], 2) ** 2 / (top[0] * top[1])
assert 0 < rho < 1
print("mixed cell operator ratio %.9g" % rho)
twisted = spin * np.roll(spin, 1, axis=1)
idx = {(tuple(v)): i for i, v in enumerate(spin)}
perms = np.array([[idx[tuple(s * twist)] for s in spin] for twist in twisted])
gauge = np.eye(16)[perms].mean(axis=0)
assert np.linalg.matrix_rank(gauge) == 2
edge = np.array([[1., np.exp(-2*beta)], [np.exp(-2*beta), 1.]]) / 2
edge_top = edge.sum(axis=0)[0]


def traces(path):
    result = np.eye(16)
    for i, j in zip(path, path[1:] + path[:1]):
        result = result @ block[i, j]
    return result[perms, np.arange(16)].sum(axis=1)


def test(period):
    # Direct computation on the entire row with the square root of the sum.
    fields = np.sqrt(np.kron(half[0]**2, half[1]**2) + np.kron(half[1]**2, half[0]**2))
    step = np.kron(time @ gauge, time @ gauge)
    transfer = fields[:, None] * step * fields[None, :] * edge_top
    direct = np.trace(np.linalg.matrix_power(transfer, period))
    # Expand every label path and sum over all twists at the eight vertices.
    power = np.linalg.matrix_power(edge, period)
    line = np.where(spin[:, 0, None] * spin[None, :, 0] > 0, power.trace(), power[::-1].trace())
    fixed, changed = 0., 0.
    for path in product(range(2), repeat=period):
        a, b = traces(path), traces(tuple(1-i for i in path))
        weight = (a[:, None] * line * b[None, :]).mean()
        assert weight > 0
        if len(set(path)) == 1:
            fixed += weight
        else:
            changed += weight
    assert abs(direct / (fixed + changed) - 1) < 2e-12
    assert abs(direct / fixed - 1) > 1e-4
    print("period", period, "path ratio %.12f" % ((fixed + changed) / direct),
          "fraction with changes %.8g" % (changed / direct))


for b in (4, 6, 8):
    test(b)
peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
if sys.platform != "darwin":
    peak *= 1024
print("peak bytes", peak)
assert peak < 2_000_000_000
