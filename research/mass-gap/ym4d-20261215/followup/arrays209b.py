"""Rational self-tests for AS209b. Standard library only, no Wilson simulation."""
from fractions import Fraction as Q
from itertools import product
from math import prod


def fiber():
    """Check (4) against the unshifted cosine and Poisson formulas."""
    for x in (Q(0), Q(1, 3), Q(5, 7), 1 - Q(1, 10**7)):
        def h(c):
            return 2 * (c - x) / (1 - 2*x*c + x*x)
        for c in [Q(-1), Q(-3, 5), Q(0), Q(5, 13), Q(1)]:
            d = 1 - 2*x*c + x*x
            assert h(c) - h(-1) == 2*(1-x)*(1+c)/((1+x)*d)
            assert 1 + x*h(c) == (1-x*x)/d
            if c > -1:
                assert h(c) > h(-1)
        if x:
            assert h(0) != (1 - x*x)/(1+x*x) - 1  # omitting 1/x
    # A coordinate made larger after a transverse trigger costs at most 2
    # apart from its cosine factor, even at extremely small angles.
    for k in (3, 11, 1000):
        a, b = Q(1, k), Q(1, 2*k)  # sin^2(q/2) at trigger and new coordinate
        for x in (Q(0), Q(1, 4), Q(4, 5), Q(99, 100)):
            if 4*x*a <= (1-x)**2:
                assert 2*(1-x)**2 >= (1-x)**2 + 4*x*b
    x = 1 - Q(1, 1000)
    assert 2*(1-x)**2 < (1-x)**2 + 4*x*Q(1, 4)  # remove the cone


def stencils():
    """An exact stride example including a zero transfer multiplier."""
    # Average independent lattice noises on all 16 corners. Each overlap
    # contributes a 2x2 Gram. The density is G times prod_j(1+cos q_j).
    corners = list(product(range(2), repeat=4))
    def gram(v, u):
        return (v[0]+v[1])*(u[0]+u[1]) + v[1]*u[1]
    def add(a, b):
        return tuple(x+y for x, y in zip(a, b))
    def cov(a, b):
        return prod(max(0, 2-abs(x-y)) for x, y in zip(a, b))*Q(1, 16)
    o = (0,)*4
    assert cov(o, (1, 0, 0, 0)) == Q(1, 2)
    assert cov(o, (2, 0, 0, 0)) == 0
    assert sum((-1)**a[0]*cov(o, a) for a in product((-1, 0, 1), repeat=4)) == 0
    # A positive constant lower density at pi would be false.
    for L in (1, 2, 3):
        grid = list(product(range(L), repeat=4))
        marks = {a: ((-1)**sum(a)*(1+a[2]), 2*a[0]-a[3]-1) for a in grid}
        kernel = sum(gram(marks[a], marks[b])*cov(a, b)
                     for a in grid for b in grid)
        coeff = {}
        for a in grid:
            for u in corners:
                t = add(a, u)
                coeff[t] = add(coeff.get(t, (0, 0)), marks[a])
        noisy = Q(sum(gram(v, v) for v in coeff.values()), 16)
        assert kernel == noisy > 0
        assert sum(cov(a, b) for a in grid for b in grid) == (2*L-1)**4
        if L > 1:
            assert kernel != sum(gram(v, v) for v in marks.values())


def moving_direction():
    """Spectral calculus in (10)-(11) on a finite joint measure."""
    # Two rank-one observations at spatial phases 0 and +/- arccos(99/101).
    # The two different mark directions must be combined before the norm.
    x, c = Q(3, 4), Q(99, 101)
    assert (1-c)/2 <= (1-x)**2/(4*x)
    phase = [Q(1), c]
    for _ in range(8):
        phase.append(2*c*phase[-1]-phase[-2])
    for r in (2, 3, 4):
        g = sum(x**j for j in range(r))
        modulus = sum(phase[abs(i-j)] for i in range(r) for j in range(r))
        assert modulus == r+2*sum((r-i)*phase[i] for i in range(1, r))
        assert r*r*Q(1, 4) < modulus < r*r
        v = (2, -3)
        dirs = [(1, 0), (1, 1)]
        direct = Q(0)
        for n, d in enumerate(dirs):
            for t, u, i, j in product(range(r), repeat=4):
                y = sum(d[a]*v[a] for a in range(2))
                direct += r**4*x**(t+u)*phase[n*abs(i-j)]*y*y
        assert direct == r**4*g*g*(r*r*v[0]**2+modulus*sum(v)**2)
        assert direct != r**6*g*g*(v[0]**2+sum(v)**2)
    # For v=(1, -1) the second direction is invisible even if both diagonal
    # contributions are individually large.
    assert (1-1)**2 != 1**2 + (-1)**2


def contact_and_cone():
    """Adverse cases on scalar sequences, not proposed Wilson models."""
    for L in (16, 32, 64, 128):
        def ratio(d, weight, shorter=True):
            def c(n):
                return weight*Q(1, (n+1)**d)
            a = 1 + (sum(n**3*c(n) for n in range(1, L+1)) if shorter else 0)
            return L**4*c(L)/a
        full, tiny = ratio(2, 1), ratio(2, Q(1, L**4))
        assert full > 1 and tiny < Q(1, L**2)
        # Identical positive-lag ratios, very different contact prices.
        assert ratio(4, 1) < ratio(4, 1, False)
        # Sum of four independent families of axial AR(1) lines.
        x = Q(L-1, L)
        variance_per_site = 4 + 8*sum((L-n)*x**n for n in range(1, L))/L
        a = 4 + sum(n**3*x**n for n in range(1, L+1))
        assert variance_per_site <= 4*L and a >= Q(L**4, 16)
        assert 4*x > (1-x)**2  # transverse momentum pi violates the cone
    # The powers and contact term have different jobs.
    assert ratio(4, 1, False) > Q(9, 10)
    assert ratio(4, 1) < Q(1, 3)


if __name__ == "__main__":
    fiber()
    stencils()
    moving_direction()
    contact_and_cone()
    print("AS209b finite controls passed. No interacting rate or continuum test.")
