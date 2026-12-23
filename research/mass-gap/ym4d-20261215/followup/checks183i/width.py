"""WD183i controls via full path covariances, not the two-tip determinant."""

from math import log, log1p, pi, sinh, sqrt, tanh

import numpy as np
from scipy.integrate import quad


def circle(n, omega):
    step = np.eye(n) - np.roll(np.eye(n), -1, axis=0)
    precision = step.T @ step + 4 * sinh(omega / 2)**2 * np.eye(n)
    return np.linalg.inv(precision)


def divergence(p, q):
    chol = np.linalg.cholesky(q)
    half = np.linalg.solve(chol, p)
    eig = np.linalg.eigvalsh(np.linalg.solve(chol, half.T))
    return (eig - 1 - np.log(eig)).sum() / 2


def test(n, i, omega):
    c = n - i
    ref = circle(2 * i, omega)
    pins = [0, i]
    ref_pins = ref[np.ix_(pins, pins)]
    true_pins = circle(n, omega)[np.ix_(pins, pins)]
    lift = np.linalg.solve(ref_pins, ref[pins]).T
    changed = ref + lift @ (true_pins - ref_pins) @ lift.T
    total = divergence(true_pins, ref_pins)
    a = lambda r: sinh(omega) / tanh(r * omega)
    b = lambda r: sinh(omega) / sinh(r * omega)
    diff = a(c) - a(i)
    cross = b(c) - b(i)
    xi = (a(i) + a(c)) * (sinh((n/2-i)*omega) / sinh(n*omega/2))**2
    error = [abs(total - divergence(changed, ref))]
    missing = []
    last = 0
    for h in range(1, i + 1):
        outer = slice(h, 2*i - h + 1)
        removed = total - divergence(changed[outer, outer], ref[outer, outer])
        assert last - 1e-12 < removed <= total + 1e-12
        last = removed
        q = 2 * a(h)
        expected = (xi/q + log1p(diff/q) - diff/q) / 2
        error.append(abs(removed - expected))

        # Apply the translation and dilation to all erased rows.
        r = sqrt(1 + diff/q)
        w = np.zeros(2 * i)
        w[0] = r - 1
        w[i] = -cross / (q*r)
        for tip in (h, 2*i - h):
            w[tip] += (1 - 1/r) * b(h) / q
        taper = np.array([sinh(max(h-min(t, 2*i-t), 0)*omega) / sinh(h*omega)
                          for t in range(2*i)])
        move = np.eye(2*i) + np.outer(taper, w)
        moved = move @ changed @ move.T
        work = np.trace(np.linalg.solve(ref, changed - moved)) / 2
        error.extend([abs(removed - (work + log(r))),
                      abs(divergence(moved, ref) - (total - removed))])
        missing.append(abs(work - removed))
    return max(error), max(missing)


def main():
    runs = [(i, test(n, i, z/n)) for n in (12, 24, 36)
            for i in (n//2 - 1, n//2 + 1, n//4, 3*n//4) for z in (0.45, 2, 5)]
    error, missing = np.max([result for _, result in runs], axis=0)
    print("widths", sum(i for i, _ in runs), "max error", error, "omitting dilation", missing)
    assert error < 1e-10 and missing > 0.05

    # Integrate after the change y=exp(-x). No large hyperbolic arguments.
    def radial(y, t):
        power = y**(2*t)
        width = (1-power) / (1+power)
        return log(y)**4 / (1-y)**2 * width * (
            (1+y)/(1-y) - 2*y*width/(1-y)**2)

    mass = quad(lambda y: log(y)**4 / (1-y)**2, 0, 1, epsrel=1e-10)[0]
    profile = np.array([quad(radial, 0, 1, args=(t,), epsrel=1e-10)[0] / mass
                        for t in np.linspace(0, 0.5, 9)])
    print("erased fractions", profile)
    print("retained fraction", 1-profile[-1])
    assert abs(6*mass/pi**2 - 8*pi**2/5) < 1e-8
    assert np.all(np.diff(profile) > 0) and np.all(np.diff(profile, n=2) < 0)
    assert abs(profile[-1] - 15/16) < 1e-9


if __name__ == "__main__":
    main()
