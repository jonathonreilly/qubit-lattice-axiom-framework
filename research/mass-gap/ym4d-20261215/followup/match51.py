"""Small deterministic checks for MA51. No data or simulation."""
import cmath
from fractions import Fraction as Q
from math import atan2, exp, log, pi, sqrt


def mv(m, v):
    return tuple(sum(x*y for x, y in zip(row, v)) for row in m)


def pairing(u, v):
    return sum(x*y for x, y in zip(u, v))


def r(n, v):
    return v[0], v[1]*Q(2, 3)**n


def shift(v):
    return v[0], -v[1]


def order_test():
    a = ((Q(1, 3), Q(1, 2)), (Q(1, 2), Q(1, 3)))
    b = ((Q(1, 2), Q(1, 3)), (Q(1, 3), Q(1, 2)))
    # Use noncommuting insertions in the spectral basis.
    b = (b[0], (b[1][0], -b[1][1]))
    d, m = 2, 5
    u0, v0 = (Q(2, 3), Q(1, 4)), (Q(1, 3), -Q(1, 2))
    u, v = r(m, u0), r(m, v0)
    # The exterior ket travels with the second insertion in both orders.
    plus = pairing(u, mv(a, r(d, shift(mv(b, v)))))
    raw_plus = pairing(r(m, u0), mv(a, r(d, shift(mv(b, shift(r(m, shift(v0))))))))
    assert plus == raw_plus
    raw = pairing(r(m-d, u0), shift(mv(b, shift(r(d, mv(a, r(m-d, shift(v0))))))))
    def reverse(right):
        return pairing(u, r(-d, shift(mv(b, r(d, shift(mv(a, right)))))))
    assert reverse(r(-d, shift(v))) == raw
    wrong = reverse(shift(v))
    assert wrong != raw
    print("orders", plus, raw, "missing exterior power", wrong)


def contour(delta):
    angle, j, big = atan2(4, 3), 4.1, 4.2
    margin = float('inf')
    for n in range(201):
        t = n/200
        for x in (complex(0, big*(2*t-1)), complex(pi/2, big*(2*t-1)),
                  complex(pi*t/2, -big), complex(pi*t/2, big)):
            q = 5-delta*(x-angle)**2
            x1, x2 = q*cmath.cos(x), q*cmath.sin(x)
            m = max(x1.real-sqrt(j*j+x2.imag**2),
                    x2.real-sqrt(j*j+x1.imag**2))
            margin = min(margin, m)
    return margin


def entropy_test():
    # Equal fair signs correlated by c. In the independent case the
    # information adds. A repeated pair carries only one copy.
    c, n = .5, 64
    one = sum((1+k*c)*log(1+k*c)/2 for k in (-1, 1))
    lower = n*c*c/32
    assert n*one > lower > one
    print("signs independent %.6f lower %.6f repeated %.6f" % (n*one, lower, one))
    # A full slice can recover a product lost by every one-letter predictor.
    pairs = [(i, o, i*o) for i in (-1, 1) for o in (-1, 1)]
    full = Q(sum(w*w for i, o, w in pairs), len(pairs))
    inside = Q(sum(Q(sum(w for i, o, w in pairs if i == k), 2)**2
                   for k in (-1, 1)), 2)
    assert inside == 0 and full == 1
    print("inside", inside, "full", full)


def hidden_test():
    for length in (8, 32, 128):
        mass = 1/length
        t = log(length)
        rare = exp(-t*exp(-length*length))
        bounded_weight = 4*mass*(1-mass)
        fast, soft = exp(-4*t), exp(-2*pi*t/length)
        assert fast < soft < rare and bounded_weight < 4/length
        print("L %3d fast %.9f soft %.6f slow %.6f bounded weight <= %.6f"
              % (length, fast, soft, rare, bounded_weight))


if __name__ == "__main__":
    order_test()
    good, bad = contour(.4), contour(0)
    assert bad < 0 < good
    print("contour sampled margins %.6f undeformed %.6f" % (good, bad))
    entropy_test()
    hidden_test()
