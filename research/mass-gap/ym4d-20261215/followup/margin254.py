"""DM254. Small controls, not evidence of a continuum limit."""
from itertools import product
from math import comb, cos, exp, log, sin

import numpy as np
from scipy.special import i1e


def comparison():
    # Both rows admit the common cap, on which the bare masses agree.
    # Swapping the direction of the normalized assertion gives a false lower.
    a = np.array([1., 1.])
    b = np.array([1., .02])
    assert a[0] == b[0] and a.sum() > b.sum()
    p, q = a/a.sum(), b/b.sum()
    assert q[0] >= p[0] >= 0.5 and p[0] < .6*q[0]
    # Check the sizes of the shell choices, fixed-disk costs and mask family.
    for h in range(1, 100):
        assert sum(1/r for r in range(2*h+1, 4*h+1)) >= .5
        assert log(2*h) <= h**4
    for size in (4, 9, 29, 100):
        for k in range(1, size+1):
            assert log(sum(comb(size, j) for j in range(k+1))) <= (
                k*log(exp(1)*size/k) + 1.e-10)
    print("orientation of the stationary densities and mask costs passed")


def central():
    # One SU(2) chain, times -1,0,1 and fixed ends. Integrate both side
    # quaternions analytically and the central quaternion by independent
    # quadrature. All input vectors are in the first two real coordinates.
    beta, k = 3., 16.
    def unit(a):
        return np.array([cos(a), sin(a)])

    def grid(order):
        angles = np.arange(1, order+1)*np.pi/(order+1)
        z, w = np.polynomial.legendre.leggauss(order)
        x = np.stack([np.repeat(np.cos(angles), order),
                      np.outer(np.sin(angles), z).ravel()], axis=1)
        weights = np.outer(np.sin(angles)**2/(order+1), w).ravel()
        assert abs(sum(weights)-1) < 1.e-11
        assert np.allclose((x.T*weights) @ x, .25*np.eye(2))
        def law(shift):
            a, b, c, d, e = shift
            value = k*beta*(x @ unit(c))
            for end, site in ((a, b), (e, d)):
                v = k*unit(site) + unit(end)
                h = beta*np.sqrt(1 + v@v + 2*(x@v))
                value += h+np.log(2*i1e(h)/h)
            p = weights*np.exp(value-max(value))
            return p/p.sum()
        p = law(np.zeros(5))
        def cost(shift):
            q = law(shift)
            ratio = np.log(p/q)
            forward, reverse = p@ratio, -q@ratio
            assert min(forward, reverse) > -1.e-13
            assert abs(forward+reverse - (p-q)@ratio) < 1.e-12
            return (p-q)@ratio
        return cost
    coarse, fine = grid(50), grid(90)
    vals = []
    for j in (2, 3, 4):
        shift = .06*np.eye(5)[j]
        value = fine(shift)
        assert abs(value-coarse(shift)) < 1.e-10
        assert 3.98 < value/fine(shift/2) < 4.02
        vals.append(value)
    assert vals[0] > vals[1] > vals[2] > 1.e-9
    # Central field held fixed in the second test. Ignoring the neighbors
    # predicts exactly zero there, and ignoring both ends fails in the third.
    print("spherical central costs for center, neighbor, end", vals)


def obstruction():
    # Enumerate the conditioned row, retaining individual sign probabilities.
    n, alpha = 5, .3
    rows = list(product((-1, 1), repeat=2*n))
    score = np.array([sum(x[i]*x[n+i] for i in range(n)) for x in rows])
    signs = np.sign(score)
    prob = np.array([np.prod([(1+s*x[i]*x[n+i]*alpha)/4 for i in range(n)])
                     for s, x in zip(signs, rows)])
    prob /= sum(prob)
    assert abs(prob@signs) < 1.e-12 and np.min(prob) > 0
    for prefix in product((-1, 1), repeat=n):
        given = np.array([x[:n] == prefix for x in rows])
        assert abs(sum(prob[given])-2.**(-n)) < 1.e-12
        assert abs(prob[given]@signs[given]) < 1.e-12
    # If products off the free bit already fix the sign, the remaining
    # conditional is just a biased bit, even on a rare exterior.
    lookup = dict(zip(rows, prob))
    for x, s, a in zip(rows, signs, score):
        y = (-x[0], *x[1:])
        if abs(a-x[0]*x[n]) > 1:
            actual = lookup[x]/(lookup[x]+lookup[y])
            assert abs(actual-(1+s*x[0]*x[n]*alpha)/2) < 1.e-12
    m, b, k = 23, 22, 16
    for r in [exp(-1/m**2), exp(-1/m)]:
        mark = np.array([1., -1.])
        t = (1 + r*np.outer(mark, mark))/2
        circle = np.trace(np.linalg.matrix_power(t, k*b))
        hit = np.linalg.matrix_power(t, b)[0, 0]**k
        assert abs((hit/circle)**(1/k) -
                   (1+r**b)/(2*(1+r**(k*b))**(1/k))) < 1.e-13
    print("long pair obstruction, conditional bit and closed divisor passed")


if __name__ == "__main__":
    comparison()
    central()
    obstruction()
