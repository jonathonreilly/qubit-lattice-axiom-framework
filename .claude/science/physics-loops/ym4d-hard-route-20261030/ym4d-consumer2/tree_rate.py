"""Rational enclosures for the covering-tree renewal. No path samples.

Run from the lane with python3 -IB ym4d-consumer2/tree_rate.py.
The note gives the analytic radius and separate hand bounds.
"""

from fractions import Fraction as Q
from math import factorial
from resource import RUSAGE_SELF, getrusage
from sys import platform


ORDER = 5
SCALE = 10**16
RSS_LIMIT = 2 * 1024**(3 if platform == 'darwin' else 2)


def rounded(x, upper):
    n = x.numerator * SCALE
    k = -(-n // x.denominator) if upper else n // x.denominator
    return Q(k, SCALE)


def product(p, q):
    out = [Q(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i+j] += a*b
    return out


def power(p, n):
    out = [Q(1)]
    for _ in range(n):
        out = product(out, p)
    return out


def integral(p, j):
    # Integral of (1-s) s^j p(s) from 0 to 1.
    return sum(a / ((i+j+1)*(i+j+2)) for i, a in enumerate(p))


def cavity(z, p, upper):
    p5 = power(p, 5)
    out = [Q(1)]
    for j in range(1, ORDER+1):
        out.append(z**(2*j) * integral(p5, j-1) / (factorial(j)*factorial(j-1)))
    if upper:
        out[-1] /= 1 - z*z/(ORDER*(ORDER+1))
    return out


def spine(z, p4, h, upper):
    weight = product(p4, h)
    out = [5*z*z**(2*j)*integral(weight, j)/factorial(j)**2 for j in range(ORDER+1)]
    if upper:
        out[-1] /= 1 - z*z/(ORDER+1)**2
    return out


def test_polynomials(z, upper):
    # A finite polynomial supersolution bounds the least fixed point from
    # above. A subsolution in the contraction interval bounds it from below.
    assert 0 < z <= Q(37, 100)
    p = [Q(1), Q(1, 8) if upper else Q(0)] + [Q(0)]*(ORDER-1)
    for _ in range(24):
        if getrusage(RUSAGE_SELF).ru_maxrss > RSS_LIMIT:
            raise MemoryError('two GiB resident memory limit')
        p = [rounded(x, upper) for x in cavity(z, p, upper)]
    # Add a small geometric margin to cover iterations and rounding.
    for j in range(1, len(p)):
        if upper:
            p[j] += Q(2, SCALE)
        else:
            p[j] = max(Q(0), p[j] - Q(2, SCALE))
    image = cavity(z, p, upper)
    assert (all(x <= y for x, y in zip(image, p)) if upper
            else all(x >= y for x, y in zip(image, p)))
    assert sum(p) < Q(9, 8)
    p4 = power(p, 4)
    h = [Q(1)] + [Q(0)]*ORDER
    for _ in range(10):
        image = spine(z, p4, h, upper)
        h = [rounded(x/image[0], upper) for x in image]
    return p, h


def certify(z, upper):
    p, h = test_polynomials(z, upper)
    image = spine(z, power(p, 4), h, upper)
    if upper:
        assert all(c > 0 for c in h)
    # A pointwise bound tighter than taking the worst coefficient ratio:
    # with h >= 1, departure of Kh from (Kh)(0) h costs at most the sum
    # of positive (respectively negative) coefficient residuals.
    base = image[0]
    residuals = [a-base*b for a, b in zip(image, h)]
    if upper:
        return base + sum(max(Q(0), r) for r in residuals)
    return base + sum(min(Q(0), r) for r in residuals)


def endpoint_witness(beta, upper):
    z = beta/2
    p, h = test_polynomials(z, upper)
    for j in range(1, len(h)):
        h[j] += (1 if upper else -1)*Q(100, SCALE)
    image = spine(z, power(p, 4), h, upper)
    assert h[0] == p[0] == 1 and min(p+h) > 0
    assert (all(x < y for x, y in zip(image, h)) if upper
            else all(x > y for x, y in zip(image, h)))
    for name, poly in (('p', p), ('h', h)):
        ints = [x*SCALE for x in poly]
        assert all(x.denominator == 1 for x in ints)
        print(f'{beta} {name}:', *(x.numerator for x in ints))


def enclosure(beta):
    lo = certify(beta/2, False)
    hi = certify(beta/2, True)
    assert lo <= hi
    return lo, hi


def main():
    for beta in (Q(71, 100), Q(5, 7), Q(143, 200), Q(18, 25)):
        lo, hi = enclosure(beta)
        unit = 10**10
        print(f'{beta}: spine multiplier x 1e10 in '
              f'[{lo.numerator*unit//lo.denominator}, {-(-hi.numerator*unit//hi.denominator)}]')
    left, right = 71000000, 72000000
    while right - left > 1:
        mid = (left + right)//2
        lo, hi = enclosure(Q(mid, 10**8))
        if hi < 1:
            left = mid
        elif lo > 1:
            right = mid
        else:
            raise ArithmeticError('increase polynomial order to resolve this test')
    low_check = enclosure(Q(left, 10**8))[1]
    high_check = enclosure(Q(right, 10**8))[0]
    assert low_check < 1 < high_check
    print(f'Tree coupling threshold x 1e8 strictly between {left} and {right}.')
    endpoint_witness(Q(left, 10**8), True)
    endpoint_witness(Q(right, 10**8), False)


if __name__ == '__main__':
    main()
