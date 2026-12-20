"""Exact controls for CR120. Binary transfers and exponents only."""
from fractions import Fraction as Q
from itertools import product


def log_bounds(x, count=16):
    assert x > 0
    z = (x - 1) / (x + 1)
    ans = 2 * sum(z ** i / i for i in range(1, 2 * count, 2))
    rem = 2 * abs(z) ** (2 * count + 1) / ((2 * count + 1) * (1 - z * z))
    return ans - rem, ans + rem


def circle(length, width):
    """Use T=[[3,1],[1,3]], normalized eigenvalues 1, 1/2."""
    lam = Q(1, 2)
    half = length // 2
    short = half - 2 * width
    assert short >= 2
    lags = range(2 * width, length - 2 * width + 1)
    weights = dict.fromkeys(lags, 0)
    mass = 0
    law = {}
    for row in product([-1, 1], repeat=length):
        same = sum(x == y for x, y in zip(row, row[1:] + row[:1]))
        prob = 3 ** same
        mass += prob
        odd = row[width] - row[-width]
        for t in lags:
            weights[t] -= prob * odd * (row[(t+width) % length] - row[t-width])
        a = (row[-width], row[0], row[width])
        d = (row[half-width], row[half], row[half+width])
        law[a, d] = law.get((a, d), 0) + prob
    assert mass == 4 ** length + 2 ** length
    z = Q(mass, 4 ** length)
    c = {t: Q(weights[t], mass) for t in lags}
    for t in lags:
        rhs = (1 - lam**(2*width))**2 * (
            lam**(t-2*width) + lam**(length-t-2*width)
        ) / z
        assert c[t] == rhs and c[t] > 0
        if t-1 in lags and t+1 in lags:
            assert c[t]**2 <= c[t-1]*c[t+1]
    # Dropping the reflected sign reverses positivity.
    assert -c[half] < 0
    marginal_a, marginal_d0 = {}, {}
    for (a, d), weight in law.items():
        marginal_a[a] = marginal_a.get(a, 0) + weight
        marginal_d0[a[1], d] = marginal_d0.get((a[1], d), 0) + weight
    low = high = Q(0)
    for (a, d), weight in law.items():
        ratio = Q(weight * (mass // 2), marginal_a[a] * marginal_d0[a[1], d])
        l, u = log_bounds(ratio)
        low += Q(weight, mass) * l
        high += Q(weight, mass) * u
    assert low >= c[half]**2 / 32
    assert high <= 2 * log_bounds((1 + lam**short) / z)[0]
    # The normalization cancels when taking twice the pressure difference.
    doubled = 4 ** (2*length) + 2 ** (2*length)
    exact = Q(mass**2, doubled)
    assert exact == z*z / (1 + lam**(2*length))
    assert 1 <= exact <= z*z
    assert exact != z*z  # dropping the longer heat would change it


def powers():
    for exponent in [Q(22, 3)+Q(1, 100), Q(15, 2), Q(8)]:
        errors = [1-Q(6, 11)*exponent, -Q(5, 11)*exponent, 1-12, -36]
        assert max(errors) < -3  # o(m/B^4) despite fixed log factors
    assert 1-Q(6, 11)*Q(25, 4) > -3  # pressure alone insufficient
    assert Q(25, 4) > 6
    for ratio in range(2, 65):
        # H/G for the reference p^-3 curve with B=2*m*ratio
        h = Q(ratio, ratio-1)**3 - 1
        assert 3 <= h*ratio <= 3 + Q(22, ratio)
    for n in [8, 32, 128]:
        for d in [32, 64]:
            r, k = d*n, 3
            error = Q(n**(k+2), r**(k+4))
            assert r**4 * error == Q(n*n, d**k)
            assert r**2 * error == Q(1, d**(k+2))


if __name__ == "__main__":
    for length, width in [(10, 1), (12, 1), (12, 2), (14, 2)]:
        circle(length, width)
    powers()
    print("CR120 binary doubling, skew signs, information, cutoff and pressure powers pass")
