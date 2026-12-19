"""Finite spectral checks for round 78. Only the Python standard library."""

from cmath import exp as cexp
from itertools import combinations, product
from math import asinh, cos, cosh, exp, expm1, fsum, log, log1p, pi, prod, sinh, sqrt


def close(x, y, tol=1e-11):
    assert abs(x-y) < tol, (x, y)


def radial():
    # Direct radial integral of the squared likelihood under a 3D normal.
    # The angular average of exp(z cos(theta)) is sinh(z)/z.
    step = 1/4096
    grid = [(k+0.5)*step for k in range(12*4096)]
    for t in (0.01, 0.04, 0.2, 0.6):
        def integrand(r):
            z = sqrt(t)*r
            ratio = exp(-t/2)*sinh(z)/z
            return sqrt(2/pi)*r*r*exp(-r*r/2)*(ratio-1)**2

        value = step*fsum(integrand(r) for r in grid)
        close(value, sinh(t)/t-1)
        assert 0.16*t*t < value < 0.18*t*t < expm1(t)
        print(f"FG78/AX78 squared shift {t}, radial chi-square {value:.10f}, "
              f"unaveraged {expm1(t):.10f}")


def inverse_column(s, size, position):
    # Eliminate from left then substitute back, with zero values outside.
    diagonal, right = [], []
    for row in range(size):
        d, b = 2+s, int(row == position)
        if row:
            d -= 1/diagonal[-1]
            b += right[-1]/diagonal[-1]
        diagonal.append(d)
        right.append(b)
    result = [0.0]*(size+1)
    for row in reversed(range(size)):
        result[row] = (right[row]+result[row+1])/diagonal[row]
    return result[:-1]


def entropy():
    error = 0.0
    for p in ((0.12, -0.17, 0.04), (-0.3, 1.2, 0.44), (pi, -2, 0.1)):
        x, y, z = (cexp(1j*t)-1 for t in p)
        a, b, c = (abs(w)**2 for w in (x, y, z))
        s = a+b+c
        e = 2*asinh(sqrt(s)/2)
        cross = y*z.conjugate()
        det_b = (a+b)*(a+c)-abs(cross)**2
        det_d = (1-b/s)*(1-c/s)-abs(cross/s)**2
        close(log(det_b)+log(det_d), 2*log(a))
        for j in (1, 2, 5):
            u, v = 150, 150+j
            left, right = (inverse_column(s, v+151, i) for i in (u, v))
            for i, column in ((u, left), (v, right)):
                for k in (u, v):
                    close(column[k], exp(-e*abs(i-k))/(2*sinh(e)))
            single = log(det_b)+2*log(left[u])
            pair = 2*log(det_b)+2*log(left[u]*right[v]-right[u]*left[v])
            value = 1.5*(2*single-pair)
            predicted = -3*log1p(-exp(-2*j*e))
            error = max(error, abs(value-predicted))
    assert error < 1e-11
    print(f"ME78 nine inverse and entropy tests, largest rate error {error:.3g}")


def twists():
    worst = 0.0
    for n, t in product((2, 3, 4, 11, 29), (0.032, 0.17, 0.55, 2.1)):
        def spectrum(theta):
            return prod(2*cosh(t)-2*cos((2*pi*m+theta)/n) for m in range(n))

        base = spectrum(0)
        for theta in (0, 0.05, 0.7, pi, 5.3):
            value = spectrum(theta)
            assert value >= base*(1-1e-12)
            worst = max(worst, abs(value/(exp(n*t)*abs(1-cexp(-n*t+1j*theta))**2)-1))
    assert worst < 1e-11
    print(f"TP78 100 twist products, largest relative error {worst:.3g}")


def bareiss(matrix):
    # Integer determinants of positive definite matrices without pivoting.
    a = [row.copy() for row in matrix]
    denominator = 1
    for k in range(len(a)-1):
        pivot = a[k][k]
        assert pivot > 0
        for i in range(k+1, len(a)):
            for j in range(k+1, len(a)):
                a[i][j], r = divmod(pivot*a[i][j]-a[i][k]*a[k][j], denominator)
                assert r == 0
        denominator = pivot
    return a[-1][-1]


def relative_curl(periodic):
    # Spatial paths of four vertices. Either another path or a time circle of two.
    shape = (4, 4, 4, 2 if periodic else 4)
    vertices = list(product(*(range(n) for n in shape)))
    growing = range(3 if periodic else 4)

    def shift(x, d, step=1):
        y = list(x)
        y[d] = (y[d]+step) % shape[d]
        return tuple(y)

    def interval(x, d):
        return d not in growing or x[d] < shape[d]-1

    interior = [x for x in vertices if all(x[i] in (1, 2) for i in growing)]
    tree = {(shift(x, 0, -1), 0) for x in interior}
    relative = [(x, d) for x in vertices for d in range(4)
                if interval(x, d) and all(i == d or x[i] in (1, 2) for i in growing)]
    assert tree <= set(relative)
    chords = {e: k for k, e in enumerate(e for e in relative if e not in tree)}
    q = [[0]*len(chords) for _ in chords]
    for x in vertices:
        for i, j in combinations(range(4), 2):
            if not (interval(x, i) and interval(x, j)):
                continue
            boundary = [((x, i), 1), ((shift(x, i), j), 1),
                        ((shift(x, j), i), -1), ((x, j), -1)]
            row = [(chords[e], sign) for e, sign in boundary if e in chords]
            for (a, u), (b, v) in product(row, repeat=2):
                q[a][b] += u*v
    direct = bareiss(q)
    # D*D on a path has eigenvalues 1 and 3. The circle has 0 and 4.
    spectra = [(1, 3) if d in growing else (0, 4) for d in range(4)]
    det_zero = prod(sum(v) for v in product(*spectra))
    det_one = 1
    for d in range(4):
        modes = spectra.copy()
        if d in growing:
            modes[d] += (0,)
        det_one *= prod(sum(v) for v in product(*modes))
    assert direct > 0 and direct*det_zero**2 == det_one
    assert direct*det_zero != det_one
    print(f"TP78 {shape} direct {len(q)}-dimensional tree minor, "
          "exact equality with two vertex factors")


def continuum():
    step = 1/2048
    for decay, count, target in ((2, 3, pi*pi/240), (1, 6, pi*pi/15)):
        grid = ((k+0.5)*step for k in range(40*2048))
        value = -count*step*fsum(r*r*log1p(-exp(-decay*r)) for r in grid)/(2*pi*pi)
        close(value, target, 1e-9)
        print(f"ME78/TP78 decay {decay}, radial integral {value:.11f}, "
              f"absolute error {abs(value-target):.3g}")


if __name__ == "__main__":
    radial()
    entropy()
    twists()
    relative_curl(False)
    relative_curl(True)
    continuum()
