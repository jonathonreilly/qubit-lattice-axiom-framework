"""Floating-point guides for row 2266. No result here is a proof input."""
from functools import lru_cache
from itertools import product
from math import asin, comb, exp, pi, sqrt
import resource

import mpmath as mp
import numpy as np
from scipy.integrate import quad
from scipy.special import ive


def infinite_covariance(dimension, side, separation):
    # Four oriented pairs of parallel sides. Perpendicular sides have zero
    # Feynman-gauge covariance. Sum along each side before integrating in time.
    def integrand(time):
        heat = ive(np.arange(max(side, separation) + 1), 2 * time)
        along = side * heat[0] + 2 * sum((side - n) * heat[n] for n in range(1, side))
        return 4 * along * (heat[0] - heat[side]) * heat[separation] * heat[0] ** (dimension - 3)
    return quad(integrand, 0, np.inf, epsabs=2e-12, limit=160)[0]


def periodic_flux_kernel(length, separations):
    angle = 2 * pi * np.arange(length) / length
    symbol = 2 - 2 * np.cos(angle)
    plane = symbol[:, None] + symbol[None, :]
    kernel = {z: np.zeros_like(plane) for z in separations}
    for j, transverse in enumerate(symbol):
        denominator = plane[:, :, None] + symbol[None, None, :] + transverse
        weights = np.divide(plane[:, :, None], denominator, out=np.zeros_like(denominator),
                            where=denominator != 0).mean(axis=2)
        for z in separations:
            kernel[z] += weights * np.cos(z * angle[j]) / length
    return {z: np.fft.ifft2(values).real for z, values in kernel.items()}


def finite_guides():
    length = 48
    kernel = periodic_flux_kernel(length, (0, 1, 2, 4, 8))

    @lru_cache(None)
    def covariance(dx, dy, z, first_side, second_side):
        return sum(kernel[z][(dx+i-k) % length, (dy+j-l) % length]
                   for i, j in product(range(first_side), repeat=2)
                   for k, l in product(range(second_side), repeat=2))

    for s in (1, 2, 4, 8):
        variance = covariance(0, 0, 0, s, s)
        stacked = covariance(0, 0, s, s, s)
        print(f"48^4 stacked side {s}: variance {variance:.9f}, kappa {stacked/variance:.9f}")

    coarse = [(2*i, 2*j) for i, j in product(range(-3, 5), repeat=2)]
    conditioning = np.array([[covariance(x-u, y-v, 0, 2, 2) for u, v in coarse] for x, y in coarse])
    cross = np.array([[covariance(2-u, 2-v, z, 1, 2) for u, v in coarse] for z in (0, 1)])
    variance = covariance(0, 0, 0, 1, 1)
    paired = covariance(0, 0, 1, 1, 1)
    explained = cross @ np.linalg.solve(conditioning, cross.T)
    conditional = np.array([[variance, paired], [paired, variance]]) - explained
    # Independent conditional replicas have cross-covariance explained[0,1].
    sign = 2/pi * (asin(paired/variance) - asin(explained[0, 1]/variance))
    rho = conditional[0, 1] / sqrt(conditional[0, 0] * conditional[1, 1])
    print(f"64-square proxy: partial kappa {rho:.9f}, mean conditional sign covariance {sign:.9f}")


def toy_ratio(covariance, ref_x, ref_y, p):
    # Integrate each term of the even binomial using a 2x2 determinant.
    precision = mp.diag([1/ref_x, 1/ref_y])
    tilt = (covariance ** -1 - precision) / 2
    final = precision + p * tilt
    if final[0, 0] <= 0 or mp.det(final) <= 0:
        return "outside Lp"
    entry = precision[0, 0] + tilt[0, 0]
    prefactor = (ref_x * entry) ** mp.mpf("-0.5")
    marginal = mp.diag([0, tilt[1, 1] - tilt[0, 1] ** 2 / entry])
    terms = []
    for k in range(p + 1):
        mixed = precision + k * tilt + (p-k) * marginal
        terms.append((-1) ** (p-k) * comb(p, k) * prefactor ** (p-k)
                     * mp.sqrt(mp.det(final) / mp.det(mixed)))
    return f"{float(mp.fsum(terms) ** (mp.mpf(1)/p)):.7f}"


def infinite_and_toy_guides():
    mp.mp.dps = 55
    for dimension in (4, 5):
        variances = [infinite_covariance(dimension, s, 0) for s in (1, 2, 4, 8)]
        print(f"infinite {dimension}D square variances:", *(f"{v:.9f}" for v in variances))
        for j, (small, large) in enumerate(zip(variances, variances[1:])):
            rho = sqrt(large/small)/4
            test = 3*rho/(4-rho*rho) ** 2.5
            print(f"side {2**j} -> {2**(j+1)}: kappa {rho:.9f}, three-colour test {test:.9f}")
            if dimension != 4:
                continue
            sx, sy = mp.mpf(small), mp.mpf(large)
            cov = mp.matrix([[sx, sy/4], [sy/4, sy]])
            running = lambda k: mp.mpf("0.5")/(1 - 22/(48*mp.pi**2)*k*mp.log(2))
            for name, x, y in (("wide", 100*sx, 100*sy), ("running", running(j), running(j+1)),
                               ("marginals", sx, sy)):
                print(name, "r2 r4 r16:", *(toy_ratio(cov, x, y, p) for p in (2, 4, 16)))
            threshold = 7*(1+rho)/8
            grid = 1.01 ** (int(np.floor(np.log(threshold)/np.log(1.01)))+1)
            tested = mp.mpf(1.02*grid)
            print(f"variance multiplier infimum {threshold:.7f}, sampled {float(tested):.7f},",
                  "r16", toy_ratio(cov, tested*sx, tested*sy, 16))
    stacked = infinite_covariance(4, 1, 1)
    print(f"infinite 4D stacked: Green difference {stacked/4:.10f},",
          f"kappa {2*stacked:.9f}, sign mean {2*asin(2*stacked)/pi:.9f}")
    print(f"C4 at D=32 {(1+1/3300)**3*exp(4/50+4/94):.9f};",
          f"C32 {(1+1/3300)**31*exp(32/50+32/94):.9f}")


if __name__ == "__main__":
    finite_guides()
    infinite_and_toy_guides()
    print(f"Peak RSS on macOS: {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // (1024**2)} MiB")
