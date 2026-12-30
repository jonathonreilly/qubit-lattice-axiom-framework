"""Exact tests of the plane count in a two-state transfer model.

On a zero-field binary ring the conditional mean of one spin given
two others is odd and therefore linear in those two spins. Solve for
the two coefficients using the covariance matrix. Single-site Gibbs
replacement preserves the linear span. Test nonconsecutive sets of
updates, including a sweep that skips the current plane.
"""
from fractions import Fraction as F
from resource import RUSAGE_SELF, getrusage


def check(h, r):
    n, a, b, t = 2*h, 4, 8, h//4
    q = (h-a-b-2*t)//(b-a)
    assert q >= 1
    cov = [(r**i+r**(n-i))/(1+r**n) for i in range(n)]
    inv = (1+r**n)/((1+r**(2*t))*(1+r**(n-2*t)))
    assert 0 < inv <= 1

    def inner(x, y):
        return sum(v*w*cov[i-j] for i, v in x.items() for j, w in y.items())

    def project(i, j):
        c = cov[i-j]
        return {i: (cov[i]-c*cov[j])/(1-c*c),
                j: (cov[j]-c*cov[i])/(1-c*c)}

    f = project(a, h+a)
    assert inner(f, f) == cov[2*a]
    reached, saved = 0, F(0)
    for sites in [(5, 7), (4,), (6,), (3, 5), (2, 7), (4, 6), (1, 5, 7), (6,)]:
        assert all(j < b for j in sites)
        assert all(abs(i-j) > 1 for i in sites for j in sites if i != j)
        reached += int(a+reached in sites)
        v = {}
        for j in sites:
            x = f.get(j, F(0))
            v[j] = x
            for i in (j-1, j+1):
                v[i] = v.get(i, F(0))-x*r/(1+r*r)
        price = inner(v, v)
        slope = inner(f, v)
        if price:
            f = {i: f.get(i, F(0))-slope*v.get(i, F(0))/price
                 for i in f.keys() | v.keys()}
            saved += slope*slope/price
        else:
            assert not slope
        stop = project(a+reached, h+a)
        assert inner(stop, f) == inner(stop, stop)
        assert inner(f, f)+saved == cov[2*a]
        assert saved <= cov[2*a]-inner(stop, stop)
        for i in range(a+reached, h+a+1):
            assert inner({i: 1}, f) == cov[i]
        # Even the lower bound 1-inv for log(1/inv) suffices in these tests.
        assert (a//2)*saved <= reached*(cov[a]-cov[2*a]+4*(1-inv)/q)
        assert getrusage(RUSAGE_SELF).ru_maxrss < 2_000_000_000
    assert reached == b-a
    print(h, r, q, reached, saved)


if __name__ == "__main__":
    for half in (32, 47, 64):
        for rho in (F(0), F(1, 3), F(-3, 5), F(39, 40)):
            check(half, rho)
