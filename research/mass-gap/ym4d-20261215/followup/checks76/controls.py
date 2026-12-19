"""Short deterministic checks of RC76 and SD76. No stochastic input."""
import math
import os
import resource
import sys

from math import atanh, cos, exp, factorial, fsum, pi, sin, sqrt, tanh


def limits():
    for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS",
                "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
        assert os.environ[key] == "1"
    assert os.getpriority(os.PRIO_PROCESS, 0) > 0
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert rss * (1 if sys.platform == "darwin" else 1024) < 1_000_000_000


def haar(count):
    for j in range(count):
        theta = pi * (j + 0.5) / count
        yield theta, cos(theta), (2 / count) * sin(theta)**2


def harmonics(beta):
    # Independent angular integral of normalized SU(2) characters.
    worst = 0.0
    for n in range(9):
        direct = fsum(w * exp(beta*z) * sin((n+1)*t) / ((n+1)*sin(t))
                      for t, z, w in haar(512))
        series = fsum((beta/2)**(n+2*j) / (factorial(j)*factorial(n+j+1))
                      for j in range(40))
        assert abs(direct - series) < 2e-13
        worst = max(worst, abs(direct - series))
    # w(x) = exp(beta*x_1) - exp(-beta*x_1) solves the ball equation.
    normal = tangent = mass = 0.0
    for _, z, weight in haar(512):
        dw = beta * (exp(beta*z) + exp(-beta*z))
        normal += weight * z*z * dw*dw
        tangent += weight * (1-z*z) * dw*dw
        mass += weight * beta**2 * (exp(beta*z)-exp(-beta*z))**2
    assert normal < tangent + mass
    print(f"beta {beta:g} degrees 0..8 max error {worst:.3g}"
          f" Rellich slack {tangent+mass-normal:.8g}")
    return normal - tangent


# Standard normal quadrature exact through degree nine.
r10 = sqrt(10)
NODES = [(0.0, 8/15)]
for sign in (-1, 1):
    NODES.extend([(sign*sqrt(5-r10), (7+2*r10)/60),
                  (sign*sqrt(5+r10), (7-2*r10)/60)])


def observed(t, scale, m, my, channel):
    # True step sign is conditioned on x,y. The second reading is y itself,
    # E[y|sign] = channel*sign. Average over the observation directly.
    energy = scalar = 0.0
    for sign in (-1, 1):
        for noise, weight in NODES:
            likelihood = scale*t*sign + sqrt(scale*t)*noise
            full = tanh(atanh(my)+likelihood)
            reference = tanh(atanh(m)+likelihood)
            prob = (1+sign*my)*weight/2
            energy += prob * scale * (full-reference)**2
            scalar += prob * scale * (channel*(1-reference**2))**2
    return energy, scalar


def response(beta, bias, field, channel):
    # Two reflected steps are independent signs on a common quaternion axis.
    # Spatial log weight field*x_1. This checks the identities on a smooth
    # starting law, not the density hypothesis for inverse block smoothing.
    h = 0.00002
    total = [0.0] * 10
    norm = 0.0
    for _, z, w in haar(384):
        base = atanh(bias) + beta*z
        m = tanh(base)
        r = 1-z*z
        scale = beta*r
        covariance = scale*(1-m*m)
        for y in (-1, 1):
            my = tanh(base + atanh(channel*y))
            delta = my-m
            prob = w * exp(field*z) * math.cosh(base)**2 * (1+channel*y*m)/2
            norm += prob
            p2 = scale*delta**2
            d = z*delta
            change = scale*(m*m-my*my)
            div = (-3*z+field*r)*delta
            curvature = -z*(field/beta+2*m)-2/beta
            raw = change**2-2*p2*covariance
            signed = (div**2 - 0.5*p2*div + curvature*p2
                      + 2*d*change-3*d*d)
            slope = channel*(1-m*m)
            k2 = scale*slope**2
            e = z*slope
            b = -2*m*scale*slope
            j = (-3*z+field*r)*slope
            scalar_raw = b*b-2*k2*covariance
            scalar_signed = j*j+curvature*k2+2*e*b-3*e*e
            u1, k1 = observed(h, scale, m, my, channel)
            u2, k2h = observed(2*h, scale, m, my, channel)
            values = [raw, signed, (4*u1-u2-3*p2)/(2*h),
                      scalar_raw, scalar_signed, (4*k1-k2h-3*k2)/(2*h),
                      div, y*div, p2*div, 2*d*change-3*d*d]
            for a, value in enumerate(values):
                total[a] += prob*value
    raw, signed, diff, sr, ss, sd, center, cy, wrong_sign, radial = (
        x/norm for x in total)
    assert max(abs(raw-signed), abs(sr-ss), abs(center), abs(cy)) < 2e-12
    assert max(abs(raw-diff), abs(sr-sd)) < 1e-7
    print(f"beta {beta:g} U' {raw:.9g} K' {sr:.9g} "
          f"Bochner error {max(abs(raw-signed),abs(sr-ss)):.3g} "
          f"observation error {max(abs(raw-diff),abs(sr-sd)):.3g}")
    print(f"  errors from reversed cubic {abs(wrong_sign):.8g}"
          f" and omitted normal terms {abs(radial):.8g}")
    assert min(abs(wrong_sign), abs(radial)) > 1e-5


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    limits()
    for beta in (0.5, 1.7, 4.0):
        no_mass = harmonics(beta)
    assert no_mass > 1
    print(f"  overshoot without PDE mass at beta 4 {no_mass:.8g}")
    for case in [(1.3, -0.21, 0.47, 0.72), (2.0, 0.34, -0.68, 0.86)]:
        response(*case)
        limits()
    print("Finite checks passed")
    print("nice", os.getpriority(os.PRIO_PROCESS, 0), "max RSS in OS units",
          resource.getrusage(resource.RUSAGE_SELF).ru_maxrss, file=sys.stderr)
