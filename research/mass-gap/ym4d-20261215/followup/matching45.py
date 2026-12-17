"""Finite algebra for MW45. Uses SymPy for exact matrices. No Wilson sampling."""
from fractions import Fraction as F
from collections import Counter
from itertools import product


def powers(delta):
    p, b = F(13, 12) - delta, F(5, 6) - delta / 4
    ell, z = F(11, 12), delta / 4
    n = p - b
    # (9), (13), (15), in that order
    return [2 * (p - ell) + n + b / 2 - 1 + z,
            2 * n + ell - b + b / 2 - 1 + z,
            4 * n - 1, 3 * n + 3 * b / 2 - 2,
            n + 9 * b / 10 - 1, 2 * n + b / 2 - 1 + z, 3 * n - 1]


def check_powers():
    intercept = powers(F(0))
    slope = [a - b for a, b in zip(powers(F(1)), intercept)]
    assert intercept == [0, 0, 0, 0, 0, F(-1, 12), F(-1, 4)]
    assert slope == [-F(21, 8), -F(9, 8), -3, -F(21, 8),
                     -F(39, 40), -F(11, 8), -F(9, 4)]
    print("powers at zero slack:", *intercept)
    print("coefficients of delta:", *slope)
    old = 3 * (F(13, 12) - F(5, 6)) + F(5, 12) - 1
    assert old == F(1, 6)
    print("thin tree before summing hats:", old)


def check_incidence(M):
    # One endpoint at the far corner allowed by §2. Check parent corner
    # masses and each dyadic scale separately, retaining run multiplicities.
    z = (M, M // 2, 1, 0)
    counts, visits = Counter(), Counter()
    for shift in product(range(M), repeat=4):
        cur = [-j for j in shift]
        s = 2 * M
        while s > 1:
            counts[s, tuple(cur)] += 1
            for axis in range(4):
                if z[axis] - cur[axis] >= s // 2:
                    for _ in range(s // 2):
                        visits[s, tuple(cur), axis] += 1
                        cur[axis] += 1
            s //= 2
        assert tuple(cur) == z
    # At each non-top level every possible corner appears equally often.
    for (s, corner), count in counts.items():
        assert count == max(1, (M // s)**4)
        assert all(0 <= a - b < s for a, b in zip(z, corner))
    for (s, link, axis), count in visits.items():
        # Direction fixes three transverse coordinates of the run.
        assert count * s**3 <= 16 * 16 * M**4
        assert max(abs(a - b) for a, b in zip(z, link)) < s
    print("side", M, "scales and links checked:", len(visits))


def check_strip():
    # Two adjacent horizontal strips with noncommuting edge contractions.
    import sympy as s
    I = s.eye(3)
    A = s.Matrix([[0, -1, 0], [1, 0, 0], [0, 0, 1]])
    B = s.Matrix([[1, 0, 0], [0, 0, -1], [0, 1, 0]])
    P, Q = (I + A) / 2, (I + B) / 2
    assert P * Q != Q * P and P * P.T != I
    lower, upper, up = [P, Q, P], [Q, P, I], [Q, I, P, Q]
    def mul(matrices):
        out = I
        for m in matrices:
            out = out * m
        return out
    # Positive strip telescope. The reverse step also needs K K^t - I.
    x, y = mul(lower), up[0] * mul(upper)
    defect = s.zeros(3)
    for j in range(len(lower)):
        square = lower[j]*up[j+1] - up[j]*upper[j]
        defect += mul(lower[:j])*square*mul(upper[j+1:])
    K = up[-1]
    assert x*K - y == defect
    assert y*K.T - x == x*(K*K.T - I) - defect*K.T
    assert y*K.T - x != -defect*K.T
    assert A*B.T != I
    print("strip telescope and reverse correction verified")


def check_hats():
    # One forward-difference component of (12) with a varying test.
    M, length = 4, 24
    hats = [[max(F(0), 1-F(abs(x-c), M)) for x in range(length+1)]
            for c in range(0, length+1, M)]
    h = [F(1+x*x, 1+length*length) for x in range(length+1)]
    raw = [F(1+(x*11)%7) for x in range(length)]
    def diff(f):
        return [a-b for a, b in zip(f[1:], f)]
    pieces = [diff([x*y for x, y in zip(h, a)]) for a in hats]
    assert [sum(row) for row in zip(*pieces)] == diff(h)
    signed = sum(a*b for row in pieces for a, b in zip(row, raw))
    absolute = sum(abs(a*b) for row in pieces for a, b in zip(row, raw))
    assert signed == sum(a*b for a, b in zip(diff(h), raw))
    assert absolute > signed > 0
    # Changing even one patch's frame spoils cancellation.
    flipped = signed - 2*sum(a*b for a, b in zip(pieces[0], raw))
    assert flipped != signed
    print("signed, absolute, one frame flipped:", signed, absolute, flipped)


if __name__ == "__main__":
    check_powers()
    check_incidence(8)
    check_strip()
    check_hats()
