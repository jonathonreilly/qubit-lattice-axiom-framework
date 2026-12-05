"""Outward-rounded fixed-point intervals and SU(2) character sums."""
from decimal import Decimal, localcontext
from fractions import Fraction
from math import factorial

S = 10 ** 290


def ceil(a, b):
    return -((-a) // b)


class Box:
    def __init__(self, lo, hi):
        assert lo <= hi
        self.lo, self.hi = lo, hi

    def __add__(self, other):
        y = box(other)
        return Box(self.lo + y.lo, self.hi + y.hi)

    __radd__ = __add__

    def __neg__(self):
        return Box(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-box(other))

    def __rsub__(self, other):
        return box(other) - self

    def __mul__(self, other):
        y = box(other)
        if self.lo >= 0 and y.lo >= 0:
            return Box(self.lo * y.lo // S, ceil(self.hi * y.hi, S))
        z = [a * b for a in (self.lo, self.hi) for b in (y.lo, y.hi)]
        return Box(min(z) // S, ceil(max(z), S))

    __rmul__ = __mul__

    def __truediv__(self, other):
        y = box(other)
        assert y.lo > 0
        return self * Box(S*S // y.hi, ceil(S*S, y.lo))

    def __pow__(self, n):
        assert n >= 0
        if n == 0:
            return box(1)
        half = self ** (n // 2)
        return half * half * (self if n % 2 else 1)

    def display(self, digits=6):
        # Round the decimal endpoints outwards even when the interval is negative.
        def fmt(v, upper):
            if not v:
                return "0"
            places = max(0, len(str(abs(v))) - digits)
            unit = 10 ** places
            u = ceil(v, unit) if upper else v // unit
            with localcontext() as ctx:
                ctx.prec = digits + 2
                return format(Decimal(u * unit) / Decimal(S), ".%dE" % (digits-1))
        return "[" + fmt(self.lo, False) + ", " + fmt(self.hi, True) + "]"


def box(x):
    if isinstance(x, Box):
        return x
    q = Fraction(x) * S
    return Box(q.numerator // q.denominator, ceil(q.numerator, q.denominator))


def up(x):
    return Box(0, box(x).hi)


def pm(x):
    v = box(x).hi
    return Box(-v, v)


def log1(x):
    """For Z near one, log Z = 2 atanh((Z-1)/(Z+1))."""
    y = (x-1)/(x+1)
    a = Box(0, max(abs(y.lo), abs(y.hi)))
    assert a.hi < S//8
    y2 = y*y
    p = y
    acc = box(0)
    for j in range(18):
        acc += p/(2*j+1)
        p = p*y2
    return 2*acc + pm(3*a**37)


def coeffs(b, nmax):
    def bess(n):
        # Positive defining series, twice the next term bounds the tail for b<=2.
        term = (b/2)**n / factorial(n)
        ans = term
        for k in range(1, 120):
            term *= (b/2)**2 / (k*(n+k))
            ans += term
        nxt = term * (b/2)**2 / (120*(n+120))
        return box(ans) + up(2*nxt)
    den = bess(1)
    return [box(1)] + [bess(n+1)/den for n in range(1, nmax+1)], 2*den/box(b)


def envelope(r, power, start):
    # GL4 for b<=2 gives the term ratio <= ((n+2)/(n+1))^2/(n+2)^power.
    # All callers use power>=3 and start>=1.
    return 2*(start+1)**2*r[start]**power


def sumdim(r, power, lo=1, stop=12):
    return (sum((n+1)**2*r[n]**power for n in range(lo, stop))
            + up(envelope(r, power, stop)))


def fusion(r, i, j):
    return sum((l+1)*r[l] for l in range(abs(i-j), i+j+1, 2))


def loop_overlap(r, a):
    stop = 12
    total = box(0)
    for i in range(stop):
        j = i+1
        total += (i+1)*(j+1)*(r[i]**a*r[j]**(6-a) + r[j]**a*r[i]**(6-a))
    return total + up(4*(stop+2)**2*r[stop]**6)


