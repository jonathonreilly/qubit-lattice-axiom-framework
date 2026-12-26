"""Midpoint quadrature for the bare one- and two-link falsifier, as a guide."""

from itertools import product
from math import cos, exp, log, pi, sin, sinh
import os
import resource
import sys


def star_counts(side, second=None):
    first = (0, 0, 0, 0)
    counts = [0, 0, 0]
    for site in product(range(side), repeat=4):
        for axis in range(3):
            other = list(site)
            other[axis] = (other[axis] + 1) % side
            vertical = (site, tuple(other))
            tag = int(first in vertical) + 2 * int(second in vertical)
            if tag:
                counts[tag - 1] += 1
    return counts


def log_integral(counts, beta, nodes=96):
    left, right, shared = counts
    angles = [(i + 0.5) * pi / nodes for i in range(nodes)]
    grid = [(cos(a), sin(a), 2 * sin(a) ** 2 / nodes) for a in angles]
    value = 0.0
    for c, s, weight in grid:
        for d, t, weight2 in grid:
            argument = beta * shared * s * t
            axes = sinh(argument) / argument if argument else 1.0
            energy = left * (1 - c) + right * (1 - d) + shared * (1 - c * d)
            value += weight * weight2 * exp(-beta * energy) * axes
    return log(value)


def main():
    beta = 0.2
    step = 0.0001
    for side in (4, 8):
        one = star_counts(side)
        print(f'side {side}, beta {beta}, log single {log_integral(one, beta):.12f}')
        for distance in (2, 1):
            counts = star_counts(side, (distance, 0, 0, 0))

            def connected(coupling):
                return log_integral(counts, coupling) - 2 * log_integral(one, coupling)

            slope = (connected(step) - connected(-step)) / (2 * step)
            print(f'  distance {distance}, connected {connected(beta):.12f}, slope at zero {slope:.9f}')


if __name__ == '__main__':
    if os.getpriority(os.PRIO_PROCESS, 0) <= 0:
        os.nice(10)
    print(f'nice {os.getpriority(os.PRIO_PROCESS, 0)}, '
          f'OPENBLAS_NUM_THREADS={os.environ.get("OPENBLAS_NUM_THREADS")}, '
          f'OMP_NUM_THREADS={os.environ.get("OMP_NUM_THREADS")}')
    main()
    peak_rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    rss_bytes = peak_rss if sys.platform == 'darwin' else 1024 * peak_rss
    print(f'peak RSS {rss_bytes} bytes')
