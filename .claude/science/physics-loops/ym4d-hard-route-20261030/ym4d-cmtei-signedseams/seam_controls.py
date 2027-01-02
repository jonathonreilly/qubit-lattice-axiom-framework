"""Numerical guide to the sign and normalization of the two-cut identity.

Compare direct two-replica Ising score averages to single-replica transfer
products. These finite spin systems are controls, not Wilson proof inputs.
"""

from collections import defaultdict
from itertools import product
from math import atanh, exp, fsum, log
import os
import resource
import sys


def dot(left, right):
    return sum(a * b for a, b in zip(left, right))


def spatial_energy(layer, coupling):
    return coupling * layer[0] * layer[1] if len(layer) == 2 else 0.0


def one_period_matrix(layers, bonds, spatial):
    size = len(layers)
    matrix = [[float(i == j) for j in range(size)] for i in range(size)]
    for coupling in bonds:
        step = [
            [exp(spatial_energy(a, spatial) + coupling * dot(a, b)) for b in layers]
            for a in layers
        ]
        matrix = [
            [fsum(row[k] * step[k][j] for k in range(size)) for j in range(size)]
            for row in matrix
        ]
    return matrix


def replica_histogram(layers, bonds, spatial):
    n = len(bonds)
    paths = []
    for path in product(layers, repeat=n):
        action = fsum(spatial_energy(x, spatial) + bonds[u] * dot(x, path[(u+1) % n])
                      for u, x in enumerate(path))
        paths.append((path, exp(action)))
    histogram = defaultdict(float)
    for a, wa in paths:
        for b, wb in paths:
            changes = []
            for u in (0, n // 2):
                v = (u + 1) % n
                crossed = dot(a[u], b[v]) + dot(b[u], a[v])
                straight = dot(a[u], a[v]) + dot(b[u], b[v])
                changes.append(crossed - straight)
            histogram[tuple(changes)] += wa * wb
    return [(l * bonds[0], r * bonds[n // 2], weight)
            for (l, r), weight in histogram.items()]


def moments(histogram, s, t):
    rows = [(l, r, w * exp(s*l + t*r)) for l, r, w in histogram]
    mass = fsum(w for _, _, w in rows)
    left = fsum(w*l for l, _, w in rows) / mass
    right = fsum(w*r for _, r, w in rows) / mass
    cross = fsum(w*(l-left)*(r-right) for l, r, w in rows) / mass
    sum_variance = fsum(w*((l-left)+(r-right))**2 for l, r, w in rows) / mass
    return cross, sum_variance


def mixed_integral(histogram, panels):
    weights = [1] + [4 if i % 2 else 2 for i in range(1, panels)] + [1]
    return fsum(wi * wj * moments(histogram, i/panels, j/panels)[0]
                for i, wi in enumerate(weights) for j, wj in enumerate(weights)) / (3*panels)**2


def check_case(name, columns, bonds, spatial):
    layers = list(product((-1, 1), repeat=columns))
    matrix = one_period_matrix(layers, bonds, spatial)
    trace = fsum(row[i] for i, row in enumerate(matrix))
    double_trace = fsum(matrix[i][j]*matrix[j][i]
                        for i in range(len(layers)) for j in range(len(layers)))
    expected = 2 * log(trace**2 / double_trace)
    histogram = replica_histogram(layers, bonds, spatial)
    first = mixed_integral(histogram, 32)
    second = mixed_integral(histogram, 64)
    _, sum_variance = moments(histogram, 0.5, 0.5)
    print(f"{name}: transfer={expected:.11f} mixed64={second:.11f} "
          f"errors32,64={abs(first-expected):.2e},{abs(second-expected):.2e} "
          f"midpoint_var_sum={sum_variance:.7f}")
    assert abs(second - expected) < 2e-5 and sum_variance > 0.01
    if expected > 0.01:
        assert abs(second - expected) < abs(first - expected) / 4


def main():
    if os.getpriority(os.PRIO_PROCESS, 0) <= 0:
        os.nice(10)
    priority = os.getpriority(os.PRIO_PROCESS, 0)
    if priority <= 0 or any(os.environ.get(v) != "1" for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS")):
        raise RuntimeError("The guide requires positive niceness and one thread.")
    print(f"GUIDE only; nice={priority}, BLAS/OMP threads=1")
    check_case("adjacent cuts, coupled columns", 2, [0.48]*3, 0.37)
    check_case("disjoint cuts, coupled columns", 2, [0.48]*4, 0.37)
    bond = atanh(2**(-1/6))
    check_case("gapless sequence at D=6", 1, [bond]*6, 0.0)
    check_case("independent slabs", 1, [bond, 0, bond, bond, 0, bond], 0.0)
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    peak_bytes = peak if sys.platform == "darwin" else 1024*peak
    print(f"peak_RSS_bytes={peak_bytes}")
    assert peak_bytes < 2 * 1024**3
    print("per_element: Spin-bond exchanges used the straight and crossed weights on both marked cuts.")
    print("per_site: The one-column controls measured the response of their sole transverse site.")
    print("per_mode: Checked and not executed — the spin guide used traces and did not diagonalize a Wilson transfer.")
    print("per_block: The independent-slab control measured the cross response and sum-of-scores variance separately.")
    print("lattice_wide: The spin quadrature and the transfer traces used every placement on each finite cut.")


if __name__ == "__main__":
    main()
