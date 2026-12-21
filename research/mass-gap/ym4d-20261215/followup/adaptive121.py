"""Deterministic diagnostics for AD121. No Wilson data or spectral estimate."""
from itertools import product
from math import cos, erf, exp, fsum, pi, sin, sqrt

BETA = 3.0
SIGMA = 1 / (2 * sqrt(BETA))


def cdf(x, mu):
    return 0.5 * (1 + erf((x - mu) / (sqrt(2) * SIGMA)))


def density(x, y, u):
    mu = cos(x) * u[1] + sin(x) * u[2]
    return (2 * BETA / pi) * exp(-2 * BETA * ((x-u[0])**2 + (y-mu)**2))


def simpson(f, a, b, n=256):
    assert n % 2 == 0
    h = (b-a)/n
    terms = ((2 + 2*(i % 2))*f(a+i*h) for i in range(1, n))
    return (f(a) + f(b) + fsum(terms))*h/3


def test_transcript():
    # Observe coordinate one, then cos(first) times the second plus
    # sin(first) times the third. Identity of the second query is adaptive.
    u, v = (0.3, 0.8, 0.15), (-0.1, -0.2, 0.6)
    lo, hi = -5, 5
    mass = simpson(lambda x: simpson(lambda y: density(x, y, u), lo, hi),
                   lo, hi)
    assert abs(mass - 1) < 1e-10
    # Given the first answer, y's residual is centered. This is not an
    # assertion that the second answer is independent of the first.
    exy = simpson(lambda x: simpson(lambda y: x*y*density(x, y, u),
                                   lo, hi), lo, hi)
    exact = exp(-SIGMA**2/2) * (
        u[1] * (u[0]*cos(u[0]) - SIGMA**2*sin(u[0]))
        + u[2] * (u[0]*sin(u[0]) + SIGMA**2*cos(u[0])))
    assert abs(exy - exact) < 1e-10
    # Different deterministic means, evaluated at the very same transcript.
    for x, y in product((-0.9, 0.2, 0.5), repeat=2):
        a = cos(x) * u[1] + sin(x) * u[2]
        b = cos(x) * v[1] + sin(x) * v[2]
        r = (x-u[0])**2 + (y-a)**2
        d = (u[0]-v[0])**2 + (a-b)**2
        assert density(x, y, v) >= density(x, y, u)*exp(-2*BETA*(r + 2*d))
    print("adaptive transcript: mass and mixed moment agree within 1e-10")


def test_residual():
    # On either branch the raw second answer has conditional mean x + 2*u_j
    # and conditional variance 4*SIGMA**2. Subtract x and divide by two.
    u = (0.3, -0.4, 0.9)
    cut = -0.1
    left = cdf(cut, u[0])
    exact = left * cdf(0, u[1]) + (1-left) * cdf(0, u[2])
    total = 0
    for a, b, j in [(-5, cut, 1), (cut, 5, 2)]:
        def term(x):
            def raw_density(z):
                return (BETA / pi) * exp(-2*BETA*(
                    (x-u[0])**2 + ((z-x)/2 - u[j])**2))
            return simpson(raw_density, -16, x, 512)
        total += simpson(term, a, b, 512)
    assert abs(total - exact) < 1e-7
    # Re-reading exactly the first direction gives identical answers.
    # Pretending they have fresh independent noise would give positive
    # probability of observing different signs.
    p = cdf(0, u[0])
    assert 2*p*(1-p) > 0.1
    print("adaptive residual: branch probability agrees within 1e-7")


def test_gaussian_comparison():
    # Two independent discrete unit quaternion blocks. The two output
    # coordinates may also be viewed as a function on two seed outcomes.
    blocks = [tuple(sign * int(i == j) for i in range(4))
              for sign in (-1, 1) for j in range(4)]
    rows = [(1, 0, -1, 2, 1, -1, 0, 1), (2, -1, 0, 1, -2, 1, 1, 0)]

    def dot(a, b):
        return sum(x*y for x, y in zip(a, b))

    a, b = dot(rows[0], rows[0]), dot(rows[1], rows[1])
    c = dot(rows[0], rows[1])
    squares = [sum(dot(row, x+y)**2 for row in rows)
               for x, y in product(blocks, repeat=2)]
    assert sum(squares) == len(squares)*(a+b)/4
    for t in (0.001, 0.005, 0.01):
        assert 2*t*(a+b) < 1
        det = (1-2*t*a)*(1-2*t*b) - (2*t*c)**2
        assert 0 < det < 1
        assert fsum(exp(t*q) for q in squares) / len(squares) < 1/sqrt(det)
    print("finite quadratic comparison: 64 block pairs, 3 tilts")


if __name__ == "__main__":
    test_transcript()
    test_residual()
    test_gaussian_comparison()
