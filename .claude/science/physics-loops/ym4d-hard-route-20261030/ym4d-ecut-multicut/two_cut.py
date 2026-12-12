"""Enclose one Wilson two-cut conditional on the free spatial cube.

All interval endpoints are integers in units of 2**-BITS. Only aggregate
enclosures are printed. The note proves the tail bounds and gives a short
hand certificate for the decision independent of this fine enclosure.
"""

from dataclasses import dataclass
from fractions import Fraction
from math import factorial


J = 256
FACE_ORDER = 300
CUT_ORDER = 160
BITS = 8192
UNIT = 1 << BITS
Z = Fraction(101, 100)
X = Fraction(9, 50)


def ceil_div(numerator, denominator):
    return -(-numerator // denominator)


@dataclass(frozen=True)
class Interval:
    lo: int
    hi: int

    def times(self, other):
        lo = (self.lo * other.lo) >> BITS
        hi = -((-(self.hi * other.hi)) >> BITS)
        return Interval(lo, hi)

    def power(self, exponent):
        shift = (exponent - 1) * BITS
        return Interval(self.lo**exponent >> shift, -((-self.hi**exponent) >> shift))

    def scaled(self, factor):
        return Interval(factor * self.lo, factor * self.hi)


ZERO = Interval(0, 0)
ONE = Interval(UNIT, UNIT)


def sum_intervals(values):
    lo = hi = 0
    for value in values:
        lo += value.lo
        hi += value.hi
    return Interval(lo, hi)


def upper_units(value):
    return ceil_div(value.numerator * UNIT, value.denominator)


def multiplier_majorant(k):
    return Fraction(2, 5) ** k / factorial(k + 1)


def multipliers(max_k):
    # R_j = 2/(5j+2 R_{j+1}). Reversing the endpoints handles the decrease.
    top_order = max_k + 25
    ratios = [ZERO] * (top_order + 1)
    following = Interval(0, UNIT)
    for j in range(top_order, 1, -1):
        bottom = 5 * j * UNIT
        ratios[j] = Interval(
            (2 * UNIT**2) // (bottom + 2 * following.hi),
            ceil_div(2 * UNIT**2, bottom + 2 * following.lo),
        )
        following = ratios[j]
    result = [ONE]
    for k in range(1, max_k + 1):
        result.append(result[-1].times(ratios[k + 1]))
    return result


def magnetic_moments(r, max_label):
    # m_l is the chi_l coefficient of (w*w*w)^2. Each product chi_p chi_q
    # contributes once at labels |p-q|, |p-q|+2, ..., p+q.
    coefficients = [value.power(3).scaled(k + 1) for k, value in enumerate(r)]
    lower_deltas = [0] * (2 * FACE_ORDER + 3)
    upper_deltas = [0] * len(lower_deltas)
    for p, a in enumerate(coefficients):
        for q in range(p, len(coefficients)):
            b = coefficients[q]
            copies = 1 if p == q else 2
            start, end = q - p, p + q + 2
            lower = copies * a.lo * b.lo
            upper = copies * a.hi * b.hi
            lower_deltas[start] += lower
            lower_deltas[end] -= lower
            upper_deltas[start] += upper
            upper_deltas[end] -= upper
    # The two arrays so far are differences of lower and upper sums in
    # units of UNIT^-2. Accumulate each parity before rounding once.
    omitted = FACE_ORDER + 1
    face_tail = 2 * (omitted + 1) ** 2 * multiplier_majorant(omitted) ** 3
    moment_error = upper_units(4 * face_tail)
    moments = []
    for k in range(max_label + 1):
        if k >= 2:
            lower_deltas[k] += lower_deltas[k - 2]
            upper_deltas[k] += upper_deltas[k - 2]
        lower = lower_deltas[k] >> BITS
        upper = -((-upper_deltas[k]) >> BITS) + moment_error
        moments.append(Interval(lower, upper))
    return moments


def outward_decimal(lower, upper, places=9):
    scale = 10**places

    def show(n):
        integer, digits = divmod(n, scale)
        return f"{integer}.{digits:0{places}d}"

    low = lower.numerator * scale // lower.denominator
    high = ceil_div(upper.numerator * scale, upper.denominator)
    return f"[{show(low)}, {show(high)}]"


def main():
    assert J + CUT_ORDER <= 2 * FACE_ORDER
    r = multipliers(FACE_ORDER)
    m = magnetic_moments(r, J + CUT_ORDER)
    empty = m[0].times(m[J])
    assert empty.lo > 0
    charged_terms = []
    for k in range(1, CUT_ORDER + 1):
        fused = sum_intervals(m[abs(J - k) : J + k + 1 : 2])
        charged_terms.append(r[k].power(6).times(m[k]).times(fused))
    occupied = sum_intervals(charged_terms)
    omitted = CUT_ORDER + 1
    cut_tail = 8 * (J + 1) * (omitted + 1) ** 2 * multiplier_majorant(omitted) ** 6
    occupied = Interval(occupied.lo, occupied.hi + upper_units(cut_tail))

    p_lo = Fraction(occupied.lo, occupied.lo + empty.hi)
    p_hi = Fraction(occupied.hi, occupied.hi + empty.lo)
    first = charged_terms[0]
    odds_lo = Fraction(first.lo, empty.hi)
    odds_hi = Fraction(first.hi, empty.lo)
    threshold = 1 / (1 + Z**6)
    single_walk_budget = 4 * X**6

    # Analytic certificate. The note proves R_1 > 2*(3/16)^9*(125/16)*128^3.
    hand = 2 * Fraction(3, 16) ** 9 * Fraction(125, 16) * 128**3
    assert hand == Fraction(2460375, 262144) and hand > 9
    assert p_lo > threshold and Z**6 * odds_lo > single_walk_budget
    assert odds_lo > hand and p_lo > hand / (1 + hand)
    print(f"beta=4/5  J={J}  spatial cube=1  time cuts=2  loop length=6")
    print(f"face cutoff={FACE_ORDER}  target cutoff={CUT_ORDER}  dyadic bits={BITS}")
    print("P(component | neighbor, component boundary zero) =", outward_decimal(p_lo, p_hi))
    print("threshold 1/(1+z^6) =", outward_decimal(threshold, threshold))
    print("fundamental weight / empty weight =", outward_decimal(odds_lo, odds_hi))
    print("marked fundamental weight / empty weight =", outward_decimal(Z**6 * odds_lo, Z**6 * odds_hi))
    print("4*x^6 =", single_walk_budget)
    print("hand lower bound on fundamental odds =", hand, "> 9")
    print("hand lower bound on conditional component probability > 9/10")


if __name__ == "__main__":
    main()
