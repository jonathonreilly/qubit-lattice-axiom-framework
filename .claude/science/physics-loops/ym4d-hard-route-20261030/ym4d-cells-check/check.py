"""Row 2107. Exact checks of two falsifiers and the local Haar counterexample."""

from fractions import Fraction as Q
from math import factorial, prod


def bessel_interval(n, beta):
    """Sum k < 5. The rest is bounded by twice term 5 for beta <= 3/5."""
    h = beta / 2
    terms = [h ** (n + 2*k) / (factorial(k) * factorial(n + k))
             for k in range(6)]
    return sum(terms[:5]), sum(terms[:5]) + 2 * terms[5]


def spin_ratio(j, beta):
    lo, hi = bessel_interval(j + 1, beta)
    dlo, dhi = bessel_interval(1, beta)
    return lo / dhi, hi / dlo


# Lower bounds on r1, r2, r3, r4 at beta = 3/5.
r, h, j, k = Q(14779, 100000), Q(1467, 100000), Q(1095, 10**6), Q(65, 10**6)
child_slope, ear, chord = Q(81883, 100000), Q(331, 100000), Q(5775, 100000)


def tail_constants():
    for spin, bound in enumerate((r, h, j, k), 1):
        assert bound < spin_ratio(spin, Q(3, 5))[0]
    branch = (1 + 4*j / Q(3, 20))**3
    assert child_slope < branch * (Q(2, 3) + Q(16, 3)*h/(1 - 5*h))
    assert ear < 12*h*h*branch**2/(1 - 5*h)
    assert chord < (3*h + 3*j + 20*k)*branch**2


def short_cycles(t):
    return 48*t**4 + 528*t**6


def radius_falsifier():
    """Necessary inequalities only. Discard positive summands from the majorant."""
    tail_constants()
    alpha = tree = Q(0)
    # Each pair is a lower bound for every possible unscaled KP witness.
    grid = 100000
    for depth in range(30):
        edge = r*(1 + alpha)
        child = child_slope*tree
        dressing = child + ear
        ratio = 5*edge*(1 + dressing)*(1 + chord)**2
        if ratio >= 1:
            print(f"3/5, N=8: depth {depth}, 5*u_tail >= {ratio} > 1; q_* undefined")
            return
        bulk = (192*edge**4*child + 3168*edge**6*dressing
                + 432*edge**6*chord + 9168*edge**8)
        remainder = bulk + Q(240, 3125)*ratio**38/(1 - ratio**2)
        # Capping weakens a lower bound and keeps the final rationals small.
        alpha = Q(min(15000, (grid*(short_cycles(r) + remainder))//1), grid)
        tree = Q(min(15000, (grid*(short_cycles(edge) + remainder))//1), grid)
    raise ArithmeticError("radius obstruction was not reached")


def square_falsifier():
    lo, hi = spin_ratio(1, Q(557, 1000))
    scale = 10**12
    low = (scale * 4*lo**4)//1
    high = -((-scale * 4*hi**4)//1)
    assert (low, high) == (1429124226, 1429124227)
    print(f"557/1000: exact square norm 4*(I2/I1)^4 in ({low}, {high})/{scale}")


def wick_counterexample():
    def diagonal(d):
        pairs = prod(range(1, 2*d, 2))
        return Q(pairs, 2**d * factorial(d + 1))

    assert diagonal(1) == Q(1, 4) > Q(1, 8)
    assert diagonal(5) == Q(21, 512) > Q(1, 2**5)
    print("Wick: second moment 1/4 > 1/8; tenth moment 21/512 > 1/32")


if __name__ == "__main__":
    radius_falsifier()
    square_falsifier()
    wick_counterexample()
