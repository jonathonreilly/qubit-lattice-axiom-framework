"""Two-frame transfer on binary spins, scalar lattice Fourier and end tests."""
from itertools import product
from math import pi

import numpy as np
from scipy.integrate import quad
from scipy.special import ive

from exponent import F, growth
from turns import agree, axial, cap, diamond


def partition(frame, length, width, shift=0):
    """Nearest-neighbor edge weights 4 for equal, 1 for unequal."""
    states = np.array(list(product([-1, 1], repeat=width)))
    pairs = states + np.roll(states, -1, axis=1)
    if frame == 'A':
        half = 2.**np.count_nonzero(pairs, axis=1)
        cross = 4.**((width + states @ states.T)//2)
        transfer = half[:, None]*cross*half[None, :]
    else:
        transfer = np.ones((len(states),)*2)
        for sums in pairs.T:
            equal = 2 + (sums[:, None] + sums[None, :])//2
            transfer *= 4.**equal + 4.**(4-equal)
    perm = np.roll(states, shift, axis=1)
    idx = ((1+perm)//2) @ (2**np.arange(width-1, -1, -1))
    power = np.linalg.matrix_power(transfer, length)
    return np.log(power[np.arange(len(idx)), idx].sum())


def shifts(d):
    z = partition
    b = lambda f, x, y: 2*z(f, x, y)-z(f, 2*x, y)
    u = z('A', d, 2*d)-z('D', d, d)
    v = z('D', d, 2*d)-z('A', 2*d, 2*d)
    w = z('A', 2*d, 4*d)-z('D', 2*d, 2*d)
    agree(z('D', d, d), z('A', d, 2*d, d))
    agree(z('A', 2*d, 2*d), z('D', d, 2*d, d))
    agree(z('D', d, 2*d), z('A', d, 4*d, d))
    assert abs(z('D', d, 2*d)-z('A', d, 4*d, 2*d)) > 1e-5
    square, long = b('D', d, d), b('D', d, 2*d)
    agree(square, b('A', d, 2*d)-2*u-v)
    agree(long, b('A', 2*d, 2*d)+2*v+w)
    assert 0 < square < b('A', d, 2*d)
    assert b('A', 2*d, 2*d) < long < b('A', d, 4*d)+b('A', 2*d, 4*d)/2
    agree(2*square + long, 4*z('D', d, d)-z('D', 2*d, 2*d))
    print("purity costs", d, round(square, 8), round(long, 8))


def kernel(n):
    # Independent lattice heat representation at displacement (n,0,0,0).
    def f(u):
        t = u*n*n
        return pi**2*n**4 * ive(n, 2*t)*ive(0, 2*t)**3/u
    val, err = quad(f, 0, np.inf, epsabs=2e-10, epsrel=2e-10)
    assert err < 1e-8
    print("Fourier ratio", n, round(val, 9))
    return val


def ends():
    # The first inequality of ES (2) tests the row trace cost before tiling.
    for cell in (axial, diamond):
        c = cap(cell, 0, 1, 0)
        a = cell(0, 1, 0, 1)
        w = np.array([[3., -1., 4.], [-3., 1., 1.], [5., -2., 1.]])
        w /= np.linalg.norm(w)
        left, s, right = np.linalg.svd(w)
        big = s > .45
        assert 0 < sum(big) < len(s)
        u = left[:, big]*np.sqrt(s[big])
        v = right.T[:, big]*np.sqrt(s[big])
        small = w - u @ v.T
        assert np.linalg.norm(small, 2) <= .45
        for f in [u, v]:
            gram = f @ f.T
            direct = np.einsum('abca,bc', a, gram)
            agree(direct, np.trace(c @ gram))
            assert direct <= np.trace(c @ c @ c @ c)**.25 * sum(big)**.25
        assert abs(np.einsum('abcd,aecf,bf,de', a, a, small, small)) <= .45**2*np.sum(a*a)

    def bounds(a):
        lo, hi = growth(a)
        return ((7*a-2)*(5*lo**2-4-2*hi)-8, (7*a-2)*(5*hi**2-4-2*lo)-8)

    assert bounds(F(816678, 10**6))[1] < 0 < bounds(F(816679, 10**6))[0]
    assert bounds(F(3, 4))[1] < 0
    # Test the equalized two branches without floating-point rounding.
    for p, q in product(range(8), repeat=2):
        s = F(6*p-2*q, 7)
        assert p-s == F(q, 3)+s/6 == F(2*q+p, 7)
    print("end bounds and rational signs passed")


if __name__ == "__main__":
    assert __debug__
    for d in [1, 2]:
        shifts(d)
    a, b = kernel(16), kernel(64)
    assert abs(b-1) < abs(a-1)/10 < .01
    ends()
