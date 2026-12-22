"""Long tori. Compare complete spectra, heat differences and root products."""

from itertools import combinations, product
import os
import resource
import sys

import numpy as np


def modes(n, angle):
    return 4*np.sin((2*np.pi*np.arange(n)+angle)/(2*n))**2


def spatial(s, a):
    x, y, z = (modes(s, theta) for theta in a)
    return (x[:, None, None]+y[None, :, None]+z).ravel()


def check():
    errors, ratios, wrong = [], [], []
    for s, mult in product((4, 5, 7), (1, 2, 9, 40)):
        u = mult*s
        base = spatial(s, (0, 0, 0))
        t0 = modes(u, 0.)
        raw = np.log((base[:, None]+t0).ravel()[1:]).sum()
        omega = 2*np.arcsinh(np.sqrt(base[1:])/2)
        unshifted = 2*np.log(u)+np.sum(u*omega+2*np.log(-np.expm1(-u*omega)))
        errors.append(abs(raw-unshifted))
        for ax in ((0., 0., 0., .23), (.7, 0., 0., 0.), (1., -2., .9, 1.1),
                   (-np.pi, .15, 0., np.pi), (.12/mult, 0., -.1/mult, .3)):
            a, phi = np.array(ax[:3]), ax[-1]
            b = spatial(s, a)
            z = modes(u, phi)
            full = np.log((b[:, None]+z).ravel()).sum()
            w = 2*np.arcsinh(np.sqrt(b)/2)
            by_roots = np.sum(u*w+2*np.log(abs(1-np.exp(-u*w+1j*phi))))
            errors.append(abs(full-by_roots))
            ratios.append(full-raw-np.log(a@a/s**2+phi**2/u**2))
            # On the middle interval dropping the temporal twist lowers the
            # heat difference. Each tested factor uses the full spectrum.
            for v in (s*s, s*u, u*u):
                left = np.sum(np.exp(-v*base))
                right = np.sum(np.exp(-v*b))
                time = np.sum(np.exp(-v*t0))
                other = np.sum(np.exp(-v*z))
                assert left*time-right*other >= left-right-2e-13
                if s < u and v == u*u and np.all(a == 0):
                    wrong.append(left*time-right*other-(left-right))
    assert max(errors) < 2e-8 and min(ratios) > -10 and min(wrong) > 1e-4
    print("log products", len(errors), "max discrepancy", max(errors))
    print("twists", len(ratios), "minimum sample log ratio", min(ratios),
          "minimum temporal change", min(wrong))

    vectors = np.array([[.3, -.5, .1], [.1, .4, .6], [0., .2, .3], [.3, .2, -.55]])
    for R in (1, 2, 13, 365):
        scale = np.array([R**.25]*3+[R**(-.75)])
        assert abs(np.prod(scale)**3-1) < 1e-13
        w = vectors*scale[:, None]
        for i, j in combinations(range(4), 2):
            direct = np.linalg.norm(np.cross(vectors[i], vectors[j]))**2
            new = np.linalg.norm(np.cross(w[i], w[j]))**2
            assert abs(new/direct-(R if j < 3 else 1/R)) < 1e-11
    print("six-pair rescalings", 4*6)
    # The entropy and its dual can be tested independently by maximizing the
    # exponent on a discrete energy grid without any spectrum of Wilson modes.
    p = np.pi**2/15
    for q in (.5, 1., 1.3, 2.):
        y = np.linspace(0, 36, 180001)
        e = 4*p*(y/(3*p))**.75-q*y
        assert abs(e.max()-p*q**(-3)) < 1e-6
        assert abs(y[e.argmax()]-3*p*q**(-4)) < .00021
    print("dual maxima", 4)


if __name__ == "__main__":
    assert __debug__ and os.getpriority(os.PRIO_PROCESS, 0) >= 10
    assert all(os.environ[k] == "1" for k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"))
    check()
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform != "darwin":
        peak *= 1024
    print("peak bytes", peak, "nice", os.getpriority(os.PRIO_PROCESS, 0))
    assert peak < 2_000_000_000
