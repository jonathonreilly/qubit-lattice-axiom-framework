"""UV235. Deterministic finite self-tests only. Run with Python 3.10+."""
from decimal import Decimal as D, getcontext
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, factorial

getcontext().prec = 160
one = D(1)


def haar_link(staple_sum, terms):
    """One free SU(2) link. Six fixed +/-1 staples, Wilson beta=1/3.

    The Haar scalar coordinate has even moments Catalan(n)/4^n.
    X=exp(-(1-q0^2)). The common exp(-6 beta) cancels.
    """
    t = D(staple_sum) / 3
    moments = [D(comb(2*n, n)) / (n+1) / 4**n for n in range(2*terms+1)]
    a = [t**(2*n)/factorial(2*n) for n in range(terms)]
    b = [one/factorial(k) for k in range(terms)]
    z = sum(v * moments[i] for i, v in enumerate(a))
    weighted = sum(v*w*moments[i+k] for i, v in enumerate(a)
                   for k, w in enumerate(b)) / one.exp()
    return z, weighted / z


def wilson_normalization():
    rows = [haar_link(s, 64) for s in (6, -2)]
    for s, row in zip((6, -2), rows):
        assert max(abs(x-y) for x, y in zip(row, haar_link(s, 80))) < D('1e-85')
    (z, u), (w, v) = rows
    # Two independent conditional interiors with one shared equiprobable label.
    # This finite control prescribes the prior. It is not a Gibbs exterior proof.
    mean = (u + v)/2
    s2 = (u*u + v*v)/2 - mean*mean
    assert s2 > D('1e-5')
    assert abs(s2 - (u-v)**2/4) < D('1e-145')
    pooled = (z*u+w*v)/(z+w)
    assert abs(pooled - mean) > D('1e-3')
    print(f"conditional returns    s^2={s2:.9f}  mean={mean:.9f}  pooled={pooled:.9f}")


def determinant(rows):
    value = D(0)
    for perm in permutations(range(len(rows))):
        term = one
        for i, col in enumerate(perm):
            term *= rows[i][col]
            if sum(c > col for c in perm[:i]) % 2:
                term = -term
        value += term
    return value


def centered_laplace(points, k, var):
    """Direct inclusion-exclusion (4) for scaled cross covariance |z-w|^-4."""
    n = len(points)
    d = 1 + 2*var
    total = D(0)
    for s in range(n+1):
        for subset in combinations(points, s):
            mat = [[one if x == y else 2/(d*(k*(x-y))**4) for y in subset]
                   for x in subset]
            det = determinant(mat)
            total += (-1)**s/(det*det.sqrt())
    return total * k**(4*n) * d**n


def pairings(legs):
    if not legs:
        return one
    (x, c), *tail = legs
    return sum((pairings(tail[:i] + tail[i+1:])/(x-y)**4
                for i, (y, b) in enumerate(tail) if c == b and x != y), D(0))


def wick(points):
    return sum(pairings([(x, c) for x, c in zip(points, colors) for _ in range(2)])
               for colors in product(range(3), repeat=len(points)))


def wick_checks():
    for n in (2, 3, 4, 5):
        points = list(range(n))
        expected = wick(points)
        if n == 2:
            assert expected == 6
        if n == 3:
            assert expected == D(24)/16
        for variance in (D('0.2'), D(2), D(80)):
            coarse = centered_laplace(points, 16, variance)
            fine = centered_laplace(points, 64, variance)
            assert abs(fine-expected) < abs(coarse-expected)/100
            assert abs(fine/expected-1) < D('1e-5')
            if n == 3:  # Wrong sign for mu-X fails the third-order test.
                assert abs(-fine-expected) > expected
    print("Wick determinant        n=2..5, three variances, wrong-sign control")


def chebyshev():
    # Independent exact integral of x^n against transformed Gamma(8) is (n+1)^-8.
    prev, cur = [1], [-1, 2]
    for q in range(1, 51):
        cost = sum(abs(a) for a in cur)
        assert cost == abs(sum(a*(-1)**i for i, a in enumerate(cur)))
        assert cost <= 6**q
        if q == 16:
            assert cost > 5**q
        moment = sum(Fraction(a, (r+1)**8) for r, a in enumerate(cur))
        assert abs(moment) <= 1
        nxt = [0]*(q+2)
        for i, a in enumerate(cur):
            nxt[i] -= 2*a
            nxt[i+1] += 4*a
        for i, a in enumerate(prev):
            nxt[i] -= a
        prev, cur = cur, nxt
    stencil = [Fraction(a*b*c, 64) for a,b,c in product((1,-2,1), repeat=3)]
    assert sum(stencil) == 0
    assert sum(x*x for x in stencil) == Fraction(3,8)**3
    print("Chebyshev moments       degrees 1..50, cost and GA30 stencil")


def tail8(z):
    return (-z).exp()*sum(z**h / factorial(h) for h in range(8))


def adverse():
    u = D('0.01')
    lost = 1-tail8(u)
    assert 0 < lost < u**8/factorial(8)
    tiny = D('1e-18')
    for h in (0,1,2,19,1000,10**5):
        free = one/(h+1)**8
        gapped = free * tail8(u*(h+1))/tail8(u)
        assert abs(gapped-free) <= lost
        sticky = (1-tiny)*gapped + tiny
        assert abs(sticky-gapped) <= tiny
    assert gapped < free * D('1e-100')
    assert sticky > free * 10**15
    print("spectral controls       gap, no gap, static late label")


if __name__ == "__main__":
    wilson_normalization()
    wick_checks()
    chebyshev()
    adverse()
