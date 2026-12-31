"""Finite proof controls for HV307. Standard library, no measured inputs."""
from fractions import Fraction as Q
from itertools import product
from math import asinh, exp, isclose, pi, sin, sinh


def add(*matrices):
    return [[sum(a[i][j] for a in matrices) for j in (0, 1)] for i in (0, 1)]


def multiply(a, b):
    return [[sum(a[i][k] * b[k][j] for k in (0, 1)) for j in (0, 1)]
            for i in (0, 1)]


def chain_failure(p, retention, depth):
    """Exact probability kernels on observed segments, integrating every gap."""
    stationary = (1-p, p)
    kernel = [[retention * (i == j) + (1-retention) * stationary[j]
               for j in (0, 1)] for i in (0, 1)]
    marks = [[[kernel[i][j] * (i == b) for j in (0, 1)] for i in (0, 1)]
             for b in (0, 1)]
    probabilities = [p]
    for k in range(depth):
        gap = add(*marks)
        assert all(sum(row) == 1 for row in gap)
        assert gap[1][1] - gap[0][1] == retention ** (5**k)
        parents = [[], []]
        for a, b, c in product((0, 1), repeat=3):
            # Observe A, skip one interval, observe B, skip one, observe C.
            word = marks[a]
            for segment in (gap, marks[b], gap, marks[c]):
                word = multiply(word, segment)
            parents[int(a + b + c >= 2)].append(word)
        marks = [add(*terms) for terms in parents]
        probabilities.append(sum(stationary[i] * sum(marks[1][i])
                                 for i in (0, 1)))
    return probabilities


def vote_test():
    p, r = Q(1, 100000), Q(1, 64)
    errors = chain_failure(p, r, 4)
    # Direct enumeration of the first five observed sites, no kernel products.
    enumerated = Q(0)
    for xs in product((0, 1), repeat=5):
        if sum(xs[::2]) < 2:
            continue
        mass = p if xs[0] else 1-p
        for x, y in zip(xs, xs[1:]):
            mass *= r * (x == y) + (1-r) * (p if y else 1-p)
        enumerated += mass
    assert enumerated == errors[1]
    assert errors[1] > 3*p*p  # Dropping the covariance term would fail.
    q = Q(1, 60)
    for k, (old, new) in enumerate(zip(errors, errors[1:])):
        rho = Q(1, 60*5**k)
        assert r**(5**k) <= rho
        assert new <= 3*old*(old + rho)
        q = 3*q*(q + rho)
        assert new <= q <= Q(1, 60*10**(k+1)*5**(k*(k+1)//2))
    frozen = chain_failure(p, Q(1), 2)
    assert all(x == p for x in frozen)
    n = 625
    slow = Q(1) - Q(1, n*n)
    assert slow**n > Q(99, 100)
    assert chain_failure(p, slow, 1)[1] > 3*p*(p + Q(1, 60))
    return [float(x) for x in errors]


def odd_test():
    # Single transfer mode with correlation r^|j| and two opposite spatial shifts.
    for ell in (2, 6, 10):
        for r in (Q(1, 3), Q(127, 128)):
            def covariance(n):
                return r**abs(n)
            def odd(n):
                return sum(a*b*covariance(n + (a-b)*ell)
                           for a in (-1, 1) for b in (-1, 1))
            assert odd(0) == 2*(1-r**(2*ell))
            for n in range(2*ell, 4*ell+1):
                assert odd(n) == -r**(n-2*ell)*(1-r**(2*ell))**2 < 0
            assert 2*sum(-odd(n) for n in range(2*ell, 4*ell+1)) <= 4*ell*odd(0)
            assert covariance(2*ell) > 0  # Oddness cannot be omitted.


def scalar_test():
    # Shell [1/m,2/m]^3. At the outer corner the return integrand is least.
    # Evaluate the reflected sum directly and compare the spectral multiplier.
    table = {}
    for mu in (0, 1):
        values = []
        for m in (8, 32, 128):
            w = 2*asinh((mu**2/m**2 + 12*sin(1/m)**2)**0.5/2)
            assert 1 < m*w < 4
            direct = sum(exp(-w*(m+i+j)) for i in range(m) for j in range(m))
            geometric = exp(-m*w)*((1-exp(-m*w))/(1-exp(-w)))**2
            assert isclose(direct, geometric, rel_tol=1e-12)
            shell_lower = direct/(2*m*sinh(w)) / (2*pi*m)**3
            assert m*shell_lower >= exp(-12)/(16*(2*pi)**3)
            values.append(m*shell_lower)
        # An extra inverse power at the first scale's normalization fails.
        assert values[-1] > values[0]*8/128
        table[mu] = values
    return table


def sheet_test():
    # Conditional identity with cosine c, before and after the subtraction.
    for x, c in product((Q(0), Q(3, 5), Q(127, 128)),
                        (Q(-1), Q(0), Q(7, 9), Q(1))):
        den = 1 - 2*x*c + x*x
        diff = 2*(c-x)/den + 2/(1+x)
        assert diff == 2*(1-x)*(1+c)/((1+x)*den)
        assert diff >= 0
    # Dyadic envelope in (9)-(10), with logs in base two.
    for j, k, n in product((0, 3, 8, 24), (0, 7, 32), (4, 10, 20, 56)):
        D, B, delta = 2**j, 2**(j+k), 2.0**(-n)
        through = delta**2 * min(1, D*delta) * min(1, B*delta)
        annulus = delta
        for i in range(3, 128):
            v = 2.0**(-i)
            z = min(delta, v)
            octave = (z/v)*min(1, D*z)*min(1, B*z)/(1+min(i, j))
            through += min(1, delta/v)*octave
            annulus += min(1, delta/v)*min(1, (v/delta)**2)/(1+i)
        scale = min(1, B*delta)*min(1, D*delta)*(1+max(0, j-n))/(1+j)
        assert through <= 32*scale
        assert annulus <= 32/(1+n)
    # Without the time difference even a normalized block of small octaves
    # can carry order-one mass, each individual octave below its logarithmic cap.
    n = 128
    weights = [Q(1, 1+i) for i in range(n, 2*n)]
    assert Q(1, 2) <= sum(weights) < 1
    assert sum(w*Q(1, 4**i) for i, w in enumerate(weights)) < Q(2, n)


if __name__ == "__main__":
    odd_test()
    sheet_test()
    print("Exact vote probabilities, displayed as floats", vote_test())
    print("m times a shell lower bound at m = 8, 32, 128", scalar_test())
