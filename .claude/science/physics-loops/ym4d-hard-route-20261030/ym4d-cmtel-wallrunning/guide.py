"""Floating-point GUIDE for equal-aspect Wilson wall curvatures, row 2312.

Run with python3 -B guide.py. The pinned momentum sums are in
.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmte-slabkernel/.
All computations here are numerical diagnostics.
"""

import math
import os
from pathlib import Path
import resource
import sys

sys.dont_write_bytecode = True
for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                 "VECLIB_MAXIMUM_THREADS"):
    os.environ[variable] = "1"

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ym4d-cmte-slabkernel"))
import gauge_trace
import modes
import numpy as np
from scipy.special import ive


def two_step_check():
    # For two Wilson steps, the harmonic lift gives S_alpha=2-2t cos(alpha/2),
    # t=cos(rho). Haar density is proportional to sin(rho)^2.
    angle = np.pi * np.arange(1, 513) / 513
    t = np.cos(angle)
    z = 1 - t
    maximum_error = 0.0
    print("two-link b,b^2*(H_prime-1/2),absolute_Ward_Bessel_difference")
    for b in (2, 8, 32, 128):
        weights = np.sin(angle)**2 * np.exp(-2 * b * z)
        weights /= sum(weights)
        w = b * z**2 - 1.5 * z
        cov_tw = weights @ ((t - weights @ t) * (w - weights @ w))
        ward = -(weights @ z**2) / 4 - cov_tw / 2
        # d(I2/I1)/dx = 1 - (I2/I1)^2 - 3(I2/I1)/x, x=2b.
        mean_t = ive(2, 2 * b) / ive(1, 2 * b)
        derivative = (mean_t - 1) / 2 + b * (1 - mean_t**2 - 3 * mean_t / (2 * b))
        error = abs(derivative - ward)
        maximum_error = max(maximum_error, error)
        print(f"{b},{b**2 * ward:.10f},{error:.3g}")
    if maximum_error > 1e-9:
        raise ArithmeticError("Compact radial quadrature and Bessel response disagree.")


def main():
    priority = os.getpriority(os.PRIO_PROCESS, 0)
    if priority < 10:
        os.nice(10 - priority)
    print(f"nice={os.getpriority(os.PRIO_PROCESS, 0)}, BLAS/OpenMP threads=1")
    print("side,F_SU2,F_U1,SU2_previous_step_per_log,U1_previous_step_per_log")
    previous = None
    max_difference = 0.0
    for side in (4, 8, 16, 32, 64):
        result = gauge_trace.evaluate(side, side)
        if side <= 16:
            # Temporal gauge in physical link variables versus midpoint
            # background gauge with the ghost cancellation in gauge_trace.
            alternate = modes.evaluate(side, side, [])
            for group in ("F", "U1"):
                max_difference = max(max_difference, abs(result[group] - alternate[group]))
        slopes = ["", ""] if previous is None else [
            f"{(previous[group] - result[group]) / math.log(side / previous['n']):.10f}"
            for group in ("F", "U1")]
        print(f"{side},{result['F']:.10f},{result['U1']:.10f}," + ",".join(slopes))
        previous = result
    print(f"maximum cross-gauge discrepancy through side 16={max_difference:.3g}")
    if max_difference > 1e-7:
        raise ArithmeticError("The two Gaussian implementations disagree.")
    # Analytic interpolation at fixed alpha. This check directly counts the
    # active electric plaquettes and uses the Wilson cosine by finite difference.
    alpha = 0.01
    for dimension in (4, 5):
        values = []
        for side in (4, 8, 16):
            # 1-cos(x) = 2 sin(x/2)^2 avoids loss of small increments.
            curvature = 4 * side**dimension * math.sin(alpha / (2 * side**2))**2 / alpha**2
            values.append(f"{curvature:.8g}")
        print(f"tree H/beta, d={dimension}, sides 4,8,16: " + ", ".join(values))
    coefficient = 11 / (3 * math.pi**2)
    kappa = 1 / (4 * math.log(2))
    print(f"g1={coefficient:.10f}, kappa={kappa:.10f}, margin={(coefficient-kappa)/2:.10f}")
    two_step_check()
    print("bare beta,Gaussian probability of the even principal-coordinate event")
    for b in (25, 100, 400):
        side = math.ceil(math.exp(math.sqrt(b)))
        variance = side * (1 - side**-3) / (3 * b)
        print(f"{b},{math.erf(math.pi / math.sqrt(2 * variance)):.10f}")
    print("per_element: Evaluated the interpolated Wilson cosine on the active electric plaquettes.")
    print("per_site: Evaluated the even interval probability for one rooted Gaussian wall component.")
    print("per_mode: Used the physical zero sector and the complete weighted spatial momentum grid.")
    print("per_block: Compared Haar quadrature and a Bessel derivative in the two-time-step chain.")
    print("lattice_wide: Summed both quadratic wall responses on periodic spatial cubes up to side 64.")
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    print(f"peak RSS bytes={rss if sys.platform == 'darwin' else 1024 * rss}")


if __name__ == "__main__":
    main()
