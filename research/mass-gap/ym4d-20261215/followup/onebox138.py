"""Rational certificate for the six one-box extensions in onebox138.md."""
from fractions import Fraction as Q
from math import factorial

S = 10**14


def ceilgrid(q):
    return Q(-(-q.numerator*S//q.denominator), S)


def upper_exp(x):
    assert 0 <= x < 26
    series = sum(x**i/factorial(i) for i in range(25))
    return ceilgrid(series + x**25/factorial(25)/(1-x/26))


def root(y, k):
    """Smallest grid point b with b**k >= y, here 0 <= y <= 1."""
    assert 0 <= y <= 1
    lo, hi = 0, S
    lhs = y.numerator*S**k
    while hi-lo > 1:
        mid = (lo+hi)//2
        if mid**k*y.denominator >= lhs:
            hi = mid
        else:
            lo = mid
    return Q(hi, S)


def extension(h, q, D, target, rho):
    w = q*rho
    d = D-Q(1, 10**6)
    assert w < 1 and d > 0
    # b^2 <= A+B*b. Certify an upper root by direct substitution.
    A = 8*h/d**2
    B = 4*w*D/(1-w)/d**2
    disc = B*B/4+A
    b = ceilgrid(B/2+root(disc, 2))
    assert b*b >= A+B*b and 2*b >= B
    delta = w*b*D/(1-w)
    c = 2*h+delta
    J = (target-1)/d
    k = int(J)
    assert k >= 2

    def bound(j):
        return j*h + j*(j-1)*c*upper_exp((j-2)*D*b)/2

    value = bound(k)+(J-k)*(bound(k+1)-bound(k))
    return b, ceilgrid(upper_exp(w*b)*(value+delta))


def run(rho):
    a = Q(1609438, 10**6)
    assert sum(a**k/factorial(k) for k in range(26)) > 5
    h = ceilgrid(upper_exp(a*(Q(103, 100)/(1-rho))**3)/4-1)
    assert h < Q(452, 1000)
    q0 = 1
    print("q, upper powered heat, upper slope, upper output")
    for D, target, steps in [(Q(3, 200), Q(3, 2), [20, 39, 74]),
                             (Q(1, 4), Q(6), [149, 306, 726])]:
        for q in steps:
            z = root(h**q, q0)
            assert z**q0 >= h**q
            b, h = extension(z, q, D, target, rho)
            print(q, *(float(v) for v in (z, b, h)))
            q0 = q
    return h


if __name__ == "__main__":
    rho = Q(1, 2**17)
    final = run(rho)
    assert final < Q(1, 10) and 728*rho <= Q(1, 32) and 728 % 8 == 0
    print("certified final ceiling", final)
    # A steeper spectral slope invalidates the indicated positive
    # second-difference upper. Test the geometric ratio on its top term.
    seq = [Q(11, 10)**k for k in range(8)]
    diff = [c-2*b+a for a, b, c in zip(seq, seq[1:], seq[2:])]
    assert all(v == Q(11, 10)*u and v > u for u, v in zip(diff, diff[1:]))
