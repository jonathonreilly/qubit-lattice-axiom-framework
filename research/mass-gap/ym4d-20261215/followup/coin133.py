"""Deterministic checks for CO133. Python standard library only."""
from fractions import Fraction as F
from math import exp, isclose, log


def logistic_odds(z):
    return z / (1 + z)


def test_threshold():
    count = 0
    for b in (F(1, 2), F(1), F(5, 4), F(3)):
        for n in (2, 4, 8, 16):
            # exp(x/n) = b, a = i/n.
            q = b ** n

            def hit(i):
                return F(i, n) if q == 1 else (b ** i - 1) / (q - 1)

            for i in range(n + 1):
                if 2 * i <= n:
                    assert hit(i) == hit(2 * i) / (1 + b ** i)
                else:
                    r = logistic_odds(b ** (n - i))
                    assert hit(i) == 1 - r + r * hit(2 * i - n)
                assert (hit(i) * logistic_odds(q)
                        + (1 - hit(i)) * logistic_odds(1 / q)
                        == b ** i / (1 + q))
                count += 1
    return count


def test_walk():
    count = 0
    for odds in (F(2, 3), F(1), F(7, 6), F(4, 3)):
        p = logistic_odds(odds)
        for n in range(1, 11):
            # Stop at 0 or 2n, start at n.
            h = [F(i, 2 * n) if odds == 1
                 else (1 - odds ** (-i)) / (1 - odds ** (-2 * n))
                 for i in range(2 * n + 1)]
            t = [F(i * (2 * n - i)) if odds == 1
                 else (2 * n * h[i] - i) / (2 * p - 1)
                 for i in range(2 * n + 1)]
            assert (h[0], h[-1], t[0], t[-1]) == (0, 1, 0, 0)
            for j in range(1, 2 * n):
                assert h[j] == p * h[j + 1] + (1 - p) * h[j - 1]
                assert t[j] == 1 + p * t[j + 1] + (1 - p) * t[j - 1]
            assert h[n] == logistic_odds(odds ** n)
            assert 0 < t[n] <= n * n
            count += 1
    return count


def test_entropy():
    f, h = (0.125, 0.25, 0.625), (0.5, 0.25, 0.25)
    total = 0.0
    for a, b in zip(f, h):
        x = log(a / b)
        w = (0.5 if x == 0 else
             2 * (exp(x) * x - exp(x) + 1) / ((1 + exp(x)) * x * x))
        assert 0 < w <= 1
        total += (a + b) * w * x * x / 2
        for c in (-1, -0.375, 0, 0.25, 1):
            r = c * x / 3
            s, t = exp((-1 + r) / 2), exp((-1 - r) / 2)
            assert isclose(s / (s + t), logistic_odds(exp(r)), rel_tol=1e-14)
    assert isclose(total, sum(a * log(a / b) for a, b in zip(f, h)),
                   rel_tol=1e-14, abs_tol=1e-14)


if __name__ == "__main__":
    print("threshold identities", test_threshold())
    print("walk identities", test_walk())
    test_entropy()
    print("entropy and sign race passed")
