"""Finite exact controls for PS221.  Run python3 -I matching221.py."""
from fractions import Fraction as Q
from math import comb, factorial, prod


def conjugate(q):
    return (q[0], -q[1], -q[2], -q[3])


def multiply(q, r):
    a, b, c, d = q
    e, f, g, h = r
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def word(*items):
    out = (1, 0, 0, 0)
    for item in items:
        out = multiply(out, item)
    return out


def transported(path, loop):
    return word(path, loop, conjugate(path))[1:]


def check_reflection():
    # Transverse links on two rows, then the normal links at the two ends.
    a, c, b, d, g = (
        tuple(Q(x, 5) for x in q)
        for q in [(3, 4, 0, 0), (3, 0, 4, 0), (3, 0, 0, 4),
                  (4, 3, 0, 0), (4, 0, 3, 0)]
    )
    low = word(a, d, conjugate(c), conjugate(b))
    reflected = word(c, conjugate(d), conjugate(a), b)
    assert all(word(q, conjugate(q)) == (1, 0, 0, 0)
               for q in (a, b, c, d, g, low, reflected))
    target = tuple(-x for x in transported(g, reflected))
    assert transported(word(g, conjugate(b)), low) == target
    assert transported(g, low) != target  # Omitting the normal base change.


def check_nonlinear():
    for k in (2, 4):
        # U and -V independent with equal conditional laws.  Symmetrize.
        law = [(-3, Q(1, 4)), (1, Q(1, 2)), (4, Q(1, 4))]
        pairs = [(s*x, -s*y, p*q/2) for x, p in law for y, q in law
                 for s in (1, -1)]
        f = lambda x: x if k == 2 else x*abs(x)
        pair = sum(p*f(x)*f(y) for x, y, p in pairs)
        assert pair == -sum(p*f(x) for x, p in law)**2 < 0
        assert sum(p*x**k for x, y, p in pairs) <= (
            (1 if k == 2 else 4)*sum(p*(x-y)**k for x, y, p in pairs)
        )
    # Linear sign alone allows arbitrarily bad fourth-moment comparisons.
    for n in (12, 120):
        pairs = [(1, -1, Q(n*n, n*n+1)), (n, n, Q(1, n*n+1))]
        assert sum(p*x*y for x, y, p in pairs) == 0
        assert sum(p*x*abs(x)*y*abs(y) for x, y, p in pairs) > 0
        price = sum(p*x**4 for x, y, p in pairs) / sum(
            p*(x-y)**4 for x, y, p in pairs
        )
        assert price == Q(n*n+1, 16) > 4


def check_wick():
    pairs = [(1, -2, Q(1, 3)), (3, 1, Q(2, 3))]
    moment = lambda i, j: sum(p*x**i*y**j for x, y, p in pairs)
    a, b, c = Q(1, 2), Q(1, 2), Q(-1, 7)
    x, y, xy = moment(2, 0), moment(0, 2), moment(1, 1)
    h4 = moment(2, 2) - a*y-b*x-4*c*xy+a*b+2*c*c
    result = 2*c*c+4*c*(xy-c)+h4-(x-a)*(y-b)
    assert result == moment(2, 2)-x*y
    assert result != 2*c*c and result != result-4*c*(xy-c)
    assert Q(2*3*6, 12**2) == Q(1, 4)


def cutoff(t, q):
    # Integral from 0 to q of 8 z^t (1-z)^7.  The t here is unshifted.
    return sum(8*(-1)**k*comb(7, k)*q**(t+k+1)/(t+k+1) for k in range(8))


def check_spectrum():
    for t in (0, 1, 7, 48):
        assert cutoff(t, Q(1)) == Q(factorial(8), prod(range(t+1, t+9)))
    for r in (5, 8, 12):
        q, m = 1-Q(1, r), r**3
        for t in (0, 1, r, 2*r):
            assert 0 < cutoff(t, Q(1))-cutoff(t, q) <= Q(1, r**8)
        mass = cutoff(2*m, q)
        assert mass >= q**(2*m+1)/(m*r**7)
        assert cutoff(3*m, q) <= q**m*mass
        slow_z, weight = 1-Q(1, m*m), q**(4*m)
        ratio = ((cutoff(3*m, q)+weight*slow_z**(3*m)) /
                 (mass+weight*slow_z**(2*m)))
        assert slow_z**m >= 1-Q(1, m)
        assert ratio <= q**m+weight/mass < Q(1, 100)
        static = Q(1, r**8)
        assert (cutoff(3*m, q)+static)/(mass+static) > Q(99, 100)
        # Taking the invariant mass out restores the true successive ratio.
        assert (mass+static)-static == mass


if __name__ == "__main__":
    check_reflection()
    check_nonlinear()
    check_wick()
    check_spectrum()
    print("PS221 exact controls passed: orientation, odd test, Wick, spectral losses")
