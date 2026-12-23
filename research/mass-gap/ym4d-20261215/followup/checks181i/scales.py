"""Author controls for CW, FS and the two angular tests. No asymptotic fit."""
from decimal import Decimal as D, localcontext
from fractions import Fraction as R
from itertools import product
import numpy as np


def margins():
    # Powers of K before any logarithm. Endpoint powers alone do not give
    # the strict column gain. Use the strict running range for that one.
    A, H, M = R(19, 2), R(51, 25), R(14, 5)
    H0, M0, R0 = R(5, 2), R(49, 10), R(501, 100)
    assert (A+R(1, 2))/(2*A) == R(10, 19)
    assert (-A+3*(A+R(1, 2))/4) == -2
    checks = {
        'first walk tail': M0-2*H0,
        'last rectangle': 3*H0/4-M0+3,
        'product term': -A+4*H0-M0+3,
        'local variation': -A+M0/2+4+H0,
        'measurement routes': -A+M0/2+6,
        'real recovery': -A+4+2*H0,
        'contact': 4+M/2+H-A+2,
        'small box tail': M-3,
        'smoothed gradient': R(3, 4)-M+2-M/2+1,
        'smoothed transverse': R(3, 4)-M+2-M+1,
        'transported column': 2-9*A/10+2*H+1,
        'cut': 2-H,
        'nonlocal trace': -A+3+R0+1,
        'Schur': 1+R0-A+3,
        'cubic': R(1, 2)-A+2+R0+1,
        'outer': 2-R(1, 8)-2*A/(A+R(1, 2)),
    }
    assert max(checks.values()) < 0
    failed = [4-A+2*H+2, 3-H, R(1, 2)-A+2+R0+3]
    assert min(failed) > 0
    print('largest tested error exponent relative to target', max(checks.values()))
    print('full area, full collar, crude HS would give', *failed)


def angular():
    # Monotone endpoint bounds. Decimal fractional powers use high precision
    # with an explicit slack here. This is a numerical cross-check only.
    with localcontext() as ctx:
        ctx.prec = 60
        low, high = D('0.7848701287'), D('0.7848701288')
        u, v = D('0.45818585'), D('0.45818587')
        c0, c1 = 2/high, 2/low
        q0 = (1+c0)/(2*(D(2)**high-1))
        q1 = (1+c1)/(2*(D(2)**low-1))
        d0, d1 = (c0-1)*u**high, (c1-1)*v**low
        z0, z1 = 3*(1+c0)/4-q1/2, 3*(1+c1)/4-q0/2
        assert D('0.8390') < d0 < d1 < D('0.8391')
        assert D('1.4341') < z0 < z1 < D('1.4342')
        assert 2*q1*(D(2)**(high/2)-1) < D('1.535')
        assert (z0-d1)/4 > D('0.1487')
        print('d, z, jump lower', float(d0), float(z0), float((z0-d1)/4))
    # A pair of positive operators can each supply one window at distinct
    # pins. Compare a projection test on the average without assuming that
    # the projections commute with the other operator.
    random = np.random.default_rng(181)
    rot, _ = np.linalg.qr(random.normal(size=(31, 31)))
    c = np.diag([2.]*3 + [.01]*28)
    d = (rot * np.array([1.]*19 + [.02]*12)) @ rot.T
    avg = .2*c + .8*d
    assert np.linalg.norm(c @ d - d @ c) > .1
    for rank, weight, mat in [(3, .2, c), (19, .8, d)]:
        eig, vec = np.linalg.eigh(mat)
        sel = vec[:, -rank:]
        trace = np.trace(sel.T @ avg @ sel)
        assert trace >= weight * eig[-rank:].sum()
        assert trace <= np.linalg.eigvalsh(avg)[-rank:].sum() + 1e-11
        assert np.trace(np.linalg.matrix_power(avg, 4)) >= trace**4 / rank**3
    print('pin average fourth, average fourth',
          np.trace(np.linalg.matrix_power(avg, 4)),
          sum(b*np.trace(np.linalg.matrix_power(x, 4)) for b, x in [(.2, c), (.8, d)]))


def routes():
    def route(x):
        return tuple((i, 1 if k > 0 else -1) for i, k in enumerate(x)
                     for _ in range(abs(k)))
    longest = 0
    for x in product(range(-2, 3), repeat=4):
        for direction, sign in product(range(4), (-1, 1)):
            y = list(x)
            y[direction] += sign
            path = list(route(x)) + [(direction, sign)]
            count = 0
            j = len(path)-1
            while j and path[j-1][0] > direction:
                path[j-1], path[j] = path[j], path[j-1]
                count += 1
                j -= 1
            if j and path[j-1] == (direction, -sign):
                del path[j-1:j+1]
            assert tuple(path) == route(y)
            assert count <= 3*max(map(abs, x))
            longest = max(longest, count)
    print('ordered bond moves tested', 5**4*8, 'max swaps', longest)


def filter_test():
    # Count stencil coefficients by a real-space walk, then independently
    # evaluate the Fourier multiplier, including the axial frequencies.
    n, k, tau = 16, 3, .05
    def diff(f, axis):
        return np.roll(f, -1, axis=axis)-f
    def green(f, axes):
        y = np.zeros_like(f)
        for _ in range(k):
            y += tau * f
            f = f + tau * sum(diff(f, a) + np.roll(f, 1, axis=a) - f for a in axes)
        return y
    delta = np.zeros((n,)*4)
    delta[0, 0, 0, 0] = 1
    out = green(green(diff(delta, 2), range(1, 4)), range(4))
    out = np.roll(out, -1, axis=0) - np.roll(out, 1, axis=0)
    q = 2*np.pi*np.fft.fftfreq(n)
    wave = np.meshgrid(q, q, q, q, indexing='ij', sparse=True)
    lap = [4*np.sin(v/2)**2 for v in wave]
    def multiplier(x):
        return tau*sum((1-tau*x)**j for j in range(k))
    symbol = ((2j*np.sin(wave[0]))*(np.exp(1j*wave[2])-1)
              * multiplier(sum(lap[1:])) * multiplier(sum(lap)))
    residual = abs(np.fft.fftn(out) - symbol).max()
    assert residual < 2e-15
    assert abs(np.sum(out**2) - np.mean(abs(symbol)**2)) < 1e-17
    print('walk Fourier residual', residual, 'squared coefficient sum', np.sum(out**2))


if __name__ == '__main__':
    margins()
    angular()
    routes()
    filter_test()
