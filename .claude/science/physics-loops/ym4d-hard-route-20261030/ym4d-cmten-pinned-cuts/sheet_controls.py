"""Two independent controls for the two sheet-exchange cuts. Numerical diagnostics only."""
import itertools
import math
import resource
import sys

import numpy as np


def edges(length, first, second):
    """Each positive edge keeps its initial vertex and can change its end sheet."""
    cuts = {length - 1: first, length // 2 - 1: second}
    for sheet in range(2):
        for t in range(length):
            other = sheet ^ cuts.get(t, 0)
            yield sheet * length + t, other * length + (t + 1) % length


def components(bonds):
    adjacency = {}
    for a, b in bonds:
        adjacency.setdefault(a, []).append(b)
        adjacency.setdefault(b, []).append(a)
    unseen = set(adjacency)
    count = 0
    while unseen:
        stack = [unseen.pop()]
        while stack:
            for v in adjacency[stack.pop()]:
                if v in unseen:
                    unseen.remove(v)
                    stack.append(v)
        count += 1
    return count


def gaussian_matrix(bonds, length, mass_sq):
    matrix = mass_sq * np.eye(2 * length)
    for a, b in bonds:
        matrix[a, a] += 1.0
        matrix[b, b] += 1.0
        matrix[a, b] -= 1.0
        matrix[b, a] -= 1.0
    return matrix


def circle_log(length, mass_sq):
    return -0.5 * math.fsum(
        math.log(mass_sq + 4 * math.sin(math.pi * k / length) ** 2)
        for k in range(length)
    )


def mixed(values):
    return values[0] - values[1] - values[2] + values[3]


def close(observed, expected):
    if abs(observed - expected) > 1e-8:
        raise AssertionError((observed, expected))


def multipliers(corners, graphs, length):
    factor = math.log(1.75)
    for multiplier in ("site", "component"):
        counts = [2 * length if multiplier == "site" else components(g) for g in graphs]
        shifted = [value + n * factor for value, n in zip(corners, counts)]
        fold_shift = (shifted[0] - shifted[1]) - (corners[0] - corners[1])
        mixed_shift = mixed(shifted) - mixed(corners)
        expected = factor if multiplier == "component" else 0.0
        close(fold_shift, expected)
        close(mixed_shift, 2 * expected)
        print(f"{multiplier} log fold shift {fold_shift:.12g}, mixed shift {mixed_shift:.12g}")


def massive(length):
    mass_sq = 1.25
    graphs = [list(edges(length, *cuts)) for cuts in [(0, 0), (1, 0), (0, 1), (1, 1)]]
    h = [gaussian_matrix(g, length, mass_sq) for g in graphs]
    logs = [-sum(np.log(np.diag(np.linalg.cholesky(a)))) for a in h]
    single, double = circle_log(length, mass_sq), circle_log(2 * length, mass_sq)
    for result, reference in zip(logs, (2 * single, double, double, 2 * single)):
        close(result, reference)
    delta, epsilon = h[1] - h[0], h[2] - h[0]
    close(np.max(abs(h[3] - h[0] - delta - epsilon)), 0)
    nodes, weights = np.polynomial.legendre.leggauss(24)
    integral = 0.0
    for s, u in zip((nodes + 1) / 2, weights / 2):
        for t, v in zip((nodes + 1) / 2, weights / 2):
            current = h[0] + s * delta + t * epsilon
            g0 = np.linalg.solve(current, delta)
            g1 = np.linalg.solve(current, epsilon)
            integral += u * v * np.einsum("ij,ji", g0, g1) / 2
    close(integral, mixed(logs))
    close(integral, 2 * (2 * single - double))
    print(f"massive L={length} log fold {2*single-double:.12g}, mixed corner {mixed(logs):.12g}, covariance integral {integral:.12g}")
    multipliers(logs, graphs, length)


def slow_chain(length, eigenvalue):
    graphs = [list(edges(length, *cuts)) for cuts in [(0, 0), (1, 0), (0, 1), (1, 1)]]
    same, different = (1 + eigenvalue) / 2, (1 - eigenvalue) / 2
    logs = []
    for graph in graphs:
        total = math.fsum(
            math.prod(same if spin[a] == spin[b] else different for a, b in graph)
            for spin in itertools.product((0, 1), repeat=2 * length)
        )
        logs.append(math.log(total))
    x = eigenvalue**length
    for observed, expected in zip(logs, (2 * math.log1p(x), math.log1p(x*x),
                                           math.log1p(x*x), 2 * math.log1p(x))):
        close(observed, expected)
    fold = math.exp(logs[0] - logs[1])
    close(fold, (1 + x)**2 / (1 + x*x))
    close(mixed(logs), 2 * math.log(fold))
    print(f"spin L={length} single-step={eigenvalue:g} x={x:.12g} fold={fold:.12g} mixed={mixed(logs):.12g}")
    if eigenvalue == 1:
        close(fold, 2)
        multipliers(logs, graphs, length)


if __name__ == "__main__":
    for period in (5, 8):
        massive(period)
    for ratio in (0.3, 0.9, 0.999, 1.0):
        slow_chain(5, ratio)
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    peak_bytes = peak if sys.platform == "darwin" else 1024 * peak
    print(f"peak resident bytes {peak_bytes}")
    if peak_bytes >= 2_000_000_000:
        raise MemoryError("2 GB budget exceeded")

