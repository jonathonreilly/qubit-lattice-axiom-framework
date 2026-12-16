"""Finite algebra, power and slow-mode diagnostics. No Wilson premise is tested."""
from fractions import Fraction as F
from math import exp, expm1, log1p


def exponent_checks():
    k, eps = 136, F(1, 4)
    q = eps / 16
    assert k * q > 2
    alpha, nu = F(1, 16), F(11, 10)
    first = 3 * (nu - alpha) + 4 * max(2 * alpha - k * q, 13 * alpha / 4 - 1)
    assert first == -F(3, 40)
    results = [first]
    for alpha, nu, extra in [(F(1, 64), F(3, 2), 4),
                             (F(1, 32), F(3, 2), 0),
                             (F(1, 80), F(8, 5), 0)]:
        assert alpha + q < F(1, 4) and 3 * alpha - 1 <= -F(1, 2)
        w = max(2 * alpha - k * q, 4 * alpha - 1)
        outer = max(-F(1, 2), 2 * (alpha + q) - 1)
        results.append(3 * (nu - alpha) + 2 * (2 * w + extra * alpha + outer))
    assert results[1:] == [-F(11, 64), -F(3, 32), -F(3, 80)]
    return results


def polynomial_ward():
    # The centered Gaussian moments through degree four determine five quadrature weights.
    # Recover the mean of a quartic from its values at 0,+-1,+-2.
    def mean(poly):
        return (F(1, 2) * poly(0) + F(1, 6) * (poly(-1) + poly(1))
                + F(1, 12) * (poly(-2) + poly(2)))

    assert [mean(lambda z: z**j) for j in range(5)] == [1, 0, 1, 0, 3]
    # Standard Gaussian z, score r*z, derivative r*d/dz, X=c*z+h, target N(0,v).
    # For g=x^4 the two Stein solutions are psi=x^3+3vx and eta=x^2+5v.
    count = 0
    for r in (F(2, 3), F(3, 2)):
        for c in (F(5, 4), F(7, 8)):
            for h in (F(1, 3), F(2, 5)):
                v = F(1)
                dx, da = r * c - v, r * (c - r)

                def terms(z):
                    x, a = c * z + h, (c - r) * z + h
                    return (a * a * (x * x + 5 * v), da * (x * x + 5 * v),
                            a * dx * 2 * x, dx * (3 * x * x + 3 * v))

                rhs = [mean(lambda z: terms(z)[j]) for j in range(4)]
                lhs = 3 * c**4 + 6 * c**2 * h**2 + h**4 - 3 * v**2
                assert sum(rhs) == lhs and all(term != 0 for term in rhs)
                count += 1
    return count


def slow_control(n):
    # Y_i are refreshed, Z is common with AR correlation exp(-1/n^2).
    # delta^2=1/n, M=n^3. Gaussian determinant for p gives covariance at c.
    m, variance = n**3, 1 + 1 / n
    def covariance(c):
        a = 1 + 2 * variance
        return 0.25 * a**-3 * expm1(-1.5 * log1p(-(2 * c / a)**2))
    common = covariance(1 / n)
    propagated = covariance(exp(-2 / n) / n)  # t=n, pair at lag 2t
    norm = covariance(variance) + (m - 1) * common
    ratio = m * propagated / norm
    assert 0 < ratio <= 1 and covariance(variance) > common
    # limVar(delta^-2 centered conditional p) = Var(|Z|^2)/(4*3^5) = 1/162
    assert abs(n * n * common - 1 / 162) < 1 / n
    return ratio


if __name__ == "__main__":
    print("lambda exponents", *exponent_checks())
    print("exact quartic identities", polynomial_ward())
    response = [slow_control(n) for n in [16, 64, 256, 1024, 4096]]
    assert response == sorted(response) and response[-1] > 0.998
    print("slow uniform response", *(f"{x:.8f}" for x in response))
