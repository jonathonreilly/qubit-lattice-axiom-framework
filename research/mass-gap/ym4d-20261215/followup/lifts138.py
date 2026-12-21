"""FD138 finite identities. Standard library only, exact rational arithmetic."""
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb, factorial, prod

T = Q(5, 4)


def signed_terms(a):
    n = len(a)
    for s in permutations(range(n)):
        inv = sum(s[i] > s[j] for i in range(n) for j in range(i + 1, n))
        yield s, (-1)**inv * prod(a[i][j] for i, j in enumerate(s))


def det(a):
    return sum(term for _, term in signed_terms(a))


def gram(a):
    z = sum(t*t for row in a for t in row)
    return [[Q(sum(row[i]*row[j] for row in a), z) for j in range(len(a[0]))]
            for i in range(len(a[0]))]


def characteristic(c):
    """Independent three-by-three characteristic polynomial by explicit minors."""
    a, b, d = c[0]
    _, e, f = c[1]
    g = c[2][2]
    return [Q(1), a + e + g, a*e + a*g + e*g - b*b - d*d - f*f,
            a*e*g + 2*b*d*f - a*f*f - e*d*d - g*b*b]


def moments(a, k):
    """Sum over actual iid paired observations, including repeated symbols."""
    support = [(i, j) for i, row in enumerate(a) for j, h in enumerate(row) if h]
    z = sum(a[i][j]**2 for i, j in support)
    mean = second = noisy = sym = Q(0)
    for paired in product(support, repeat=k):
        m = [[a[x][y] for _, y in paired] for x, _ in paired]
        diagonal = prod(a[x][y] for x, y in paired)
        prob = Q(diagonal**2, z**k)
        terms = list(signed_terms(m))
        w = Q(sum(v for _, v in terms), diagonal)
        mean += prob * w
        second += prob * w*w
        sym += prob * Q(sum(v for _, v in terms)**2, sum(v*v for _, v in terms))
        # Independent mean-one factors with second moment 5/4 off the diagonal.
        # Contract two full permutations rather than use the partial-minor bound.
        by_count = [0]*(k + 1)
        for s, u in terms:
            for t, v in terms:
                overlap = sum(j == t[i] and j != i for i, j in enumerate(s))
                by_count[overlap] += u*v
        noisy += sum(Q(v, z**k) * T**r for r, v in enumerate(by_count))
    return mean, second, noisy, sym


def finite_table(a, full=True):
    c = gram(a)
    coef = characteristic(c)
    d = sum((-T)**k * x for k, x in enumerate(coef))
    signed = Q(0)
    for k in range(4):
        u, v, noisy, sym = moments(a, k)
        assert u == sym == factorial(k) * coef[k]
        assert v <= factorial(k)
        if full:
            assert v == factorial(k)**2 * coef[k]
        elif k == 2:
            assert v < factorial(k)**2 * coef[k]
        assert v <= noisy <= factorial(k)*T**k
        # Common exp(-5/2) and exp(5/2) cancel in this exact Poisson series.
        signed += Q(5, 2)**k / factorial(k) * Q(-1, 2)**k * u
    assert signed == d
    assert d == det([[int(i == j) - T*c[i][j] for j in range(3)] for i in range(3)])
    return d


def errors():
    # A planted common error makes the product of off-diagonal entries biased.
    w = [[1, Q(2, 3)], [Q(3, 7), 1]]
    noise = (Q(1, 2), Q(3, 2))
    def value(u, v):
        return det([[1, w[0][1]*u], [w[1][0]*v, 1]])
    assert sum(value(u, v) for u in noise for v in noise)/4 == det(w)
    assert sum(value(u, u) for u in noise)/2 != det(w)
    # An ordered entry estimate cannot be substituted in a nonlinear score.
    assert sum(2*x/(1+x*x) for x in noise)/2 < 1
    # Poisson second-moment majorants after dividing out exp(5/2).
    assert 1/(1-Q(5, 8)) == Q(8, 3)
    assert 1/(1-Q(5, 8)*T) == Q(32, 7)
    assert Q(5, 2)**2 == Q(25, 4)
    # e^(1/5) < 1/(1-1/5) by termwise comparison from the second order.
    for k in range(2, 8):
        assert Q(1, 5)**k/factorial(k) < Q(1, 5)**k


def proposals():
    # One quaternion. Integrate the polynomial reference by Haar moments,
    # then independently from the tilted radial beta law at one corner.
    def scalar_moment(k):
        if k % 2:
            return Q(0)
        return Q(comb(k, k//2), (1 + k//2) * 2**k)

    def power_moment(l):
        return sum(comb(l, j)*scalar_moment(j) for j in range(l+1))

    def tilted_radial(b, l):
        return prod(Q(2*b+3+2*j, 2*b+6+2*j) for j in range(l))

    for b in (0, 1, 6):
        for r in (3, 8):
            phi = sum(power_moment(b+k)/factorial(k) for k in range(r+1))
            expected = sum(Q(2**k, factorial(k))*tilted_radial(b, k) for k in range(r+1))
            assert phi/power_moment(b) == expected
    # The two correction series multiply to (1-z)^(-2) before the two
    # geometric success probabilities. Verify the coefficients independently.
    a = [Q(comb(2*i, i), 4**i) for i in range(32)]
    for k in range(len(a)):
        assert sum(a[j]*a[k-j] for j in range(k+1)) == 1
        assert sum((2*j+1)*a[j]*a[k-j] for j in range(k+1)) == k+1
        assert (2*k+1)*a[k]**2 <= 1
    c = Q(7, 8)
    assert (2-c)**2 < Q(25, 16)*c and 2/c == Q(16, 7)
    # Test both ends of the softmax approximation and its denominator.
    eps = Q(1, 144)
    for v in [(Q(1), Q(1, 2)), (Q(3, 4), Q(1, 64))]:
        for scale in product([1-eps, Q(1)], repeat=2):
            y = [x*r for x, r in zip(v, scale)]
            z = sum(y)
            for num, exact in zip(y, v):
                p = (1-eps)*num/2*sum((1-z/2)**i for i in range(16))
                assert (1-eps)**3 <= p*sum(v)/exact <= 1
    assert 1-18*eps == c


def strips():
    # Raw stationary binary strips. Integrate all four endpoints independently
    # of the spectral prediction for the two omitted gaps.
    for rho in (Q(0), Q(3, 4), Q(999, 1000), Q(1)):
        for width, period, earlier in ((3, 16, 8), (7, 32, 16)):
            gap = period//2 - width
            first = second = cross = absolute = Q(0)
            for x, u, y, v in product((-1, 1), repeat=4):
                mass = (1 + rho**width*x*u)*(1 + rho**width*y*v)/16
                a, b = 1 + rho**gap*u*y, 1 + rho**gap*v*x
                first += mass*a
                second += mass*a*a
                cross += mass*a*b
                absolute += mass*abs(a-b)
            assert first == 1 and second == 1 + rho**(2*gap)
            assert cross == 1 + rho**period
            assert absolute**2 <= 2*(second-cross)
            assert second-cross <= Q(2*width, 2*gap-earlier+1)*rho**earlier
            if 0 < rho < 1:
                assert second > cross  # replacing the gap by the half-period fails


def adverse():
    # Spectral controls at the actual threshold. The third level buys slack.
    p = (Q(81, 100), Q(19, 200), Q(19, 200))
    assert sum(p) == 1 and prod(1-T*x for x in p) < 0
    s2, a3 = sum(x**2 for x in p), 6*prod(p)
    assert s2 < Q(17, 25) < s2 + Q(5, 13)*a3
    assert p[0]*Q(9, 10) + sum(p[1:])*Q(31, 100) < Q(9, 10)
    # On all spectra on a rational simplex, a positive score forces p > .8.
    for cuts in combinations(range(1, 25), 3):
        ends = (0,) + cuts + (25,)
        c = [Q(b-a, 25) for a, b in zip(ends, ends[1:])]
        score = sum(x*x for x in c) + Q(30, 13)*sum(prod(t) for t in combinations(c, 3))
        assert (prod(1-T*x for x in c) < 0) == (max(c) > Q(4, 5))
        if score > Q(17, 25):
            assert max(c) > Q(4, 5)
    assert Q(16, 25) + Q(5, 13)*Q(13, 125) == Q(17, 25)
    # A rare vacuum coordinate. Orthogonal eigenvectors are (n,1) and (1,-n).
    for n in (1, 100000):
        for q in (Q(1, 4), Q(1, 2), Q(999, 1000), Q(1)):
            a = [[n*n + q, n*(1-q)], [n*(1-q), 1 + q*n*n]]
            c = gram(a)
            d = det([[int(i == j)-T*c[i][j] for j in range(2)] for i in range(2)])
            assert d == (1-T/(1+q*q))*(1-T*q*q/(1+q*q))
            assert (d < 0) == (q < Q(1, 2))
    # Sharing one sign on both arcs leaves a charged square behind.
    for a in (Q(0), Q(3, 8)):
        k = [Q(1, 16) + a*(int(j == 0)-Q(1, 8)) for j in range(8)]
        two = sum(x*y for x in k for y in k)/64
        shared = sum(x*x for x in k)/8
        assert two == Q(1, 256)
        assert shared - two == 7*a*a/64
    # If both records omit the same fair binary row then TV is 1/2.
    assert sum(abs(Q(i == j, 2)-Q(1, 4)) for i, j in product(range(2), repeat=2))/2 == Q(1, 2)


def run():
    assert __debug__
    assert finite_table([[5, 1, 2], [1, 4, 1], [2, 1, 7]]) > 0
    assert finite_table([[10**6, 1, 1], [1, 51, 1], [1, 1, 2]]) < 0
    assert finite_table([[1, 1, 1]]*3) == -Q(1, 4)
    assert finite_table([[1, 0, 0], [0, 1, 0], [0, 0, 1]], full=False) > 0
    errors()
    proposals()
    strips()
    adverse()
    print("FD138 exact determinant, iid-noise contractions and adverse controls passed")


if __name__ == "__main__":
    run()
