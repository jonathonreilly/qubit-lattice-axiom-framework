"""Exact finite controls for PT134. No Wilson samples or asymptotic tests."""

from fractions import Fraction as Q
from math import comb, log


def tilt():
    # One binary site has action zero or one and uniform reference measure.
    # At x = a log 2 the mean action is 1/(2**a + 1).
    def partition(a):
        return (1 + Q(1, 2**a)) / 2

    def counts(a, n):
        q = Q(1, 1 + 2**a)
        return [comb(n, k) * q**k * (1 - q)**(n-k) for k in range(n+1)]

    # exp((1 + 2**a) R_x(y)). This uses the pressure and the slope at x.
    def tangent(a, b):
        return (partition(b) / partition(a))**(1 + 2**a) * Q(2)**(b-a)

    n = 2**4
    for a, b in ((1, 3), (3, 1), (2, 2), (2, 4)):
        x, y = counts(a, n), counts(b, n)
        d, e = 1 + 2**a, 1 + 2**b
        assert sum(x) == sum(y) == 1
        # Empirical action count is sufficient. Check the likelihood ratio
        # at every count and its expectation using exact rational powers.
        z = partition(b) / partition(a)
        for k, (p, q) in enumerate(zip(x, y)):
            assert p / q == z**n * Q(2)**((b-a)*k)
        mean = sum(k*p for k, p in enumerate(x))
        assert (d * mean).denominator == 1
        exp_d_kl = z**(n*d) * Q(2)**((b-a)*int(d*mean))
        assert exp_d_kl == tangent(a, b)**n
        assert (exp_d_kl > 1) == (a != b)
        # The reverse tangent must use the other mean.
        assert tangent(a, b)**e * tangent(b, a)**d == Q(2)**((b-a)*(e-d))
    # A minus in place of the plus on the energy term gives a negative cost.
    assert (partition(3)/partition(1))**3 * Q(2)**(-2) < 1
    print("Binary sites reproduce both directed costs and reject the reversed sign.")


def corner():
    # Convex pressure of two affine phases. At 1 the active slopes are -1,-2.
    def pressure(x):
        return max(-x, 1-2*x)

    def cost(y, u):
        return pressure(y) - pressure(1) + (y-1)*u

    h = Q(1, 128)
    assert [cost(1+h, u) for u in (1, Q(3, 2), 2)] == [0, h/2, h]
    assert [cost(1-h, u) for u in (1, Q(3, 2), 2)] == [h, h/2, 0]
    print("At a corner, substituting the other phase slope can erase the entire cost.")


def phase_classifier():
    # Classifier with k equiprobable reference labels and exact error p.
    # Distribute the incorrect mass unevenly and compare full relative entropy.
    for k in (2, 3, 8, 32):
        for j in (3, 8, 32, 128, 1024):
            p = 1 / j**2
            law = [1-p] + [2*p*r/(k*(k-1)) for r in range(1, k)]
            assert abs(sum(law)-1) < 1e-13
            entropy = sum(v*log(k*v) for v in law)
            binary = -p*log(p)-(1-p)*log(1-p)
            floor = log(k) - binary - p*log(k-1)
            assert floor <= entropy + 1e-13
            # If the k-1 incorrect reports are uniform, this bound is sharp.
            equal = [1-p] + [p/(k-1)]*(k-1)
            exact = sum(v*log(k*v) for v in equal)
            assert abs(exact-floor) < 1e-13
            if k > 2:
                assert exact < log(k) - binary
    print('Classifier entropy and the cost of an incorrect label agree.')


def scales():
    # First margin in UT34H (10), in beta units, and its two radius costs.
    v = Q(11, 15)
    assert v/2 == Q(11, 30)
    assert -3*v/2 == -Q(11, 10)
    assert v - Q(15, 16) - 1 <= -Q(11, 10)
    assert (1 + 3*v/2)/2 == Q(21, 20)
    # From delta/2 < 4 sqrt(A) + 4 sqrt(A + b^4 R).
    assert (Q(1, 8) - Q(1, 64))**2 - Q(1, 64)**2 > Q(1, 512)
    for w in (4, 16, 64):
        for rho in (Q(1, w), Q(1, w**2), Q(1, w**3)):
            threshold = Q(1, w**4)
            scale = min(Q(1, w**2), threshold / rho)
            assert (scale/2)**2 + (scale/2)*rho < threshold
            assert threshold <= scale**2 + scale*rho
    print("Both spacing regimes, the period margin and the variation slack hold exactly.")


if __name__ == "__main__":
    tilt()
    corner()
    phase_classifier()
    scales()
