"""Independent seam contraction and small-field controls for LF168i."""
from itertools import product

import numpy as np
from scipy.special import roots_chebyu
from scipy.stats import ncx2

from turns import axial, diamond, pins, triangle


def check(frame):
    worst = 0.
    wrong = 0
    for s, l, t in product(pins, repeat=3):
        h = triangle(frame, s, l, t)
        for leg in range(3):
            mat = np.moveaxis(h, leg, 0).reshape(h.shape[leg], -1)
            worst = max(worst, np.linalg.norm(mat, 2)**2 / np.sum(h*h))
        for k in pins:
            u = frame(s, l, t, k)
            # Original increasing edges of the four separate cells on the torus.
            z = np.einsum('abcd,edfb,cgah,fheg->', u, frame(l, s, k, t),
                          frame(k, t, l, s), frame(t, k, s, l), optimize=True)
            o = u.transpose(0, 2, 1, 3).reshape(9, 9)
            assert np.isclose(z, np.sum((o @ o.T)**2), rtol=1e-11, atol=0)
            assert z < np.sum(u*u)**2
            adjacent = u.reshape(9, 9)
            if not np.isclose(z, np.sum((adjacent @ adjacent.T)**2), rtol=1e-6):
                wrong += 1
    print(frame.__name__, 'largest single-list weight', round(worst, 9),
          'sensitive to grouping', wrong)
    assert worst < 1


def distinguish_pairings():
    # One symmetric plaquette can be blind to the grouping. Couple the
    # oriented pairs meeting at each vertex, preserving both reflections.
    a, b, c, d = np.indices((3,)*4)
    count = sum((theta % 3 == 0).astype(int)
                for theta in (a+b, b-c, c+d, a-d))
    u = axial(0, 0, 0, 0) * 2.**count
    z = np.einsum('abcd,edfb,cgah,fheg->', u, u, u, u, optimize=True)
    opposite = u.transpose(0, 2, 1, 3).reshape(9, 9)
    adjacent = u.reshape(9, 9)
    assert np.isclose(z, np.sum((opposite @ opposite.T)**2), rtol=1e-11, atol=0)
    ratio = np.sum((adjacent @ adjacent.T)**2)/z
    print('corner contrast, adjacent / torus', round(ratio, 9))
    assert abs(ratio - 1) > 1e-4


if __name__ == '__main__':
    assert __debug__
    check(axial)
    check(diamond)
    distinguish_pairings()
    s, w = roots_chebyu(80)
    w /= w.sum()
    # Zero fields, real Haar overlap. The slope tends to E s^2 = 1/4.
    b = .001
    slope = (s * np.exp(b*s)) @ w / (np.exp(b*s) @ w) / b
    assert abs(slope - .25) < 1e-7
    # Resolve the tilted missing mass, avoiding 1 minus nearly one.
    for b in (1., 3., 10.):
        missing = ncx2.sf(36*b, 4, 2*b*(1-s))
        ratio = np.max(missing) / ((1+8*b)*np.exp(-8*b))
        assert 0 < ratio < 1
        print('beta', b, 'largest sampled tail / envelope', round(ratio, 9))
