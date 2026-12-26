"""Row 2264. Floating-point guide on a two-dimensional Wilson torus.

Run from this directory with
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 python3 -B guide.py
"""

import math
import os
import resource
import sys


def bessel_i(order, beta):
    term = (beta / 2) ** order / math.factorial(order)
    terms = [term]
    k = 0
    while term > 1e-18 * max(terms):
        k += 1
        term *= (beta / 2) ** 2 / (k * (order + k))
        terms.append(term)
    return math.fsum(terms)


def slab_deficit(weights, area):
    terms = [n * n * u**area for n, u in enumerate(weights, start=1)]
    return 2 * math.fsum(terms[1::2]) / math.fsum(terms)


def guide(period, beta, dimensions=64, angles=512):
    trivial = bessel_i(1, beta)
    weights = [bessel_i(n, beta) / trivial for n in range(1, dimensions + 1)]
    coeff = [u ** (period * period) for u in weights]
    torus_deficit = 2 * math.fsum(coeff[1::2]) / math.fsum(coeff)
    gaps = [slab_deficit(weights, period * (period // m)) - torus_deficit
            for m in (1, 2)]
    # Haar sin(theta)^2 cancels the denominator of each squared character.
    samples = []
    for i in range(angles):
        theta = math.pi * (i + 0.5) / angles
        terms = [v * math.sin(n * theta) ** 2
                 for n, v in enumerate(coeff, start=1)]
        samples.append((4 * math.cos(theta) ** 2 - 1,
                        math.fsum(terms[::2]), math.fsum(terms[1::2])))
    differences = []
    for strength in (0, 0.5, 2, 8):
        weighted = [(adj, math.exp(strength * (adj - 3)) * even,
                     math.exp(strength * (adj - 3)) * odd)
                    for adj, even, odd in samples]
        ze = math.fsum(even for _, even, _ in weighted)
        zo = math.fsum(odd for _, _, odd in weighted)
        ae = math.fsum(adj * even for adj, even, _ in weighted)
        ao = math.fsum(adj * odd for adj, _, odd in weighted)
        differences.append(2 * (ae * zo - ao * ze) / ((ze - zo) * (ze + zo)))
    # At zero pin SU(2) fusion gives this mean difference without angle quadrature.
    even = math.fsum(coeff[::2])
    odd = math.fsum(coeff[1::2])
    fusion_difference = -2 * odd / ((even - odd) * (even + odd))
    if not math.isclose(differences[0], fusion_difference, rel_tol=1e-10):
        raise ArithmeticError("Zero-pin quadrature disagrees with character fusion.")
    return gaps, differences


def main():
    if os.getpriority(os.PRIO_PROCESS, 0) < 1:
        raise RuntimeError("Run at positive niceness.")
    print("P beta Rtor-Rflat(m=1,2) twisted-minus-untwisted(K=0,0.5,2,8)")
    values = [[], [], []]
    for period in (2, 4, 8):
        for beta in (0.1, 0.816, 2, 6, 20):
            gaps, differences = guide(period, beta)
            print(period, beta, *(f"{v:.12g}" for v in gaps + differences))
            values[0].append(gaps[0])
            values[1].append(gaps[1])
            values[2].extend(-v for v in differences)
    for name, data in zip(("m=1", "m=2", "K-order"), values):
        print(name, "correct beyond tolerance", sum(v > 1e-9 for v in data),
              "unresolved", sum(abs(v) <= 1e-9 for v in data),
              "violations", sum(v < -1e-9 for v in data))
    print("Zero-pin quadrature agrees with character fusion at all 15 points.")
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    print("nice", os.getpriority(os.PRIO_PROCESS, 0),
          "peak MiB", math.ceil(rss / (2**20 if sys.platform == "darwin" else 1024)))


if __name__ == "__main__":
    main()
