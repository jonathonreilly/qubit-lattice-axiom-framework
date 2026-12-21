"""One-link tests and exact constants for BL, SW, PW132i."""

from fractions import Fraction as F
from math import asinh, cos, exp, expm1, fsum, isqrt, log, pi, sin
import os
import resource
import sys


def budget():
    assert __debug__ and sys.platform == "darwin"
    for var in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS",
                "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
        assert os.environ[var] == "1"
    nice = os.getpriority(os.PRIO_PROCESS, 0)
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert nice > 0 and 0 < rss < 1_000_000_000
    return nice, rss


def constants():
    assert F(611, 500)**11 > 9 and 2*F(47, 50)**11 > 1
    q = F(611, 2000)*(2+F(47, 50)+F(3, 20)*(1+F(47, 50)))
    assert q < 1
    assert 6-F(113, 32)*F(4, 3) > 0
    # Even moments on the unit three-sphere by integration by parts.
    m = [F(1)]
    for k in range(3):
        m.append(m[-1]*F(2*k+1, 4+2*k))
    assert (4*m[2], 4*m[2]-(2*m[1])**2, 4*m[3]-(4*m[2])**2) == (
        F(1, 2), F(1, 4), F(1, 16))
    v = 4*(m[1]-m[2])/3
    assert (v, 4*(m[2]-m[3])/3-v**2) == (F(1, 6), F(5, 144))
    print("PW coefficient ceiling", q, "and SW harmonic constants")


def spectrum(t, last):
    # Backward Bessel continued fraction, with a second truncation.
    def solve(depth):
        r = 0.
        logs = [0.]*(last+1)
        for i in range(depth, 0, -1):
            r = t/(2*(i+1)+t*r)
            if i <= last:
                logs[i] = log(r)
        return logs
    inc = solve(2*t+last+80)
    other = solve(3*t+last+160)
    values = [0.]
    for i in range(1, last+1):
        assert abs(inc[i]-other[i]) < 1e-13
        assert -asinh((i+1)/t)-1e-12 <= inc[i] <= -asinh((i+.5)/t)+1e-12
        values.append(values[-1]+inc[i])
    return values


def angular(r, angle, m, points):
    # Direct Haar quadrature, after integrating the transverse sphere.
    weights, data = [], []
    for k in range(points):
        t = pi*(k+.5)/points
        a = 2*r*sin(t)*sin(angle)
        avg = -expm1(-a)/a if a else 1.
        weights.append(sin(t)**2*exp(-2*r*sin((t-angle)/2)**2)*avg)
        data.append(cos(m*t))
    norm = fsum(weights)
    mean = fsum(w*x for w, x in zip(weights, data))/norm
    return fsum(w*(x-mean)**2 for w, x in zip(weights, data))/norm


def test(beta):
    m = isqrt(beta)
    last = 3*beta+2*m
    coeff = spectrum(beta, last)
    wide = spectrum(2*beta, last)
    # Compare low labels with independent integration of the characters.
    steps = 128+16*m
    theta = [pi*(k+.5)/steps for k in range(steps)]
    weight = [exp(-2*beta*sin(t/2)**2)*sin(t) for t in theta]
    norm = fsum(w*sin(t) for w, t in zip(weight, theta))
    for j in range(1, 2*m+1):
        integral = fsum(w*sin((1+j)*t) for w, t in zip(weight, theta))
        assert abs(integral/((j+1)*norm)-exp(coeff[j])) < 1e-11
    high = max(2*coeff[i]-wide[i]-coeff[i+2*m] for i in range(3*beta+1))
    # Numerical ceiling only on the sampled range of labels and fields.
    assert 0 < high < 14
    variance = []
    for r in (0, 1, beta, 6*beta):
        for angle in (0, .7/m, .8, pi/2, pi-.3/m):
            a = angular(r, angle, m, steps)
            b = angular(r, angle, m, 2*steps)
            assert abs(a-b) < 1e-10 and b > 1e-5
            variance.append(b)
    if beta >= 64:
        assert angular(6*beta, 0, 1, steps) < min(variance)/10
        assert -coeff[beta] > high
    print(beta, m, f"{high:.6f}", f"{min(variance):.8f}")


if __name__ == "__main__":
    budget()
    constants()
    print("beta m max_sampled_log_ratio min_sampled_variance")
    for value in (1, 3, 4, 15, 16, 64, 256, 1024, 4096):
        test(value)
        budget()
    print("nice, peak RSS bytes", budget(), file=sys.stderr)
