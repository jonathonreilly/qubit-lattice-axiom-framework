"""Exact rational checks of the first-harmonic walk-rate bounds in row 2120."""

from fractions import Fraction


def recurrence_bounds(beta):
    """Use 0 < I4/I3 < beta/8 and two steps of the Bessel recurrence."""
    lower = 5 * beta / (4 + beta**2 / 6)
    upper = 5 * beta / (4 + beta**2 / (6 + beta**2 / 8))
    return lower, upper


def haar_mgf_bounds(beta, order=6):
    """Independently enclose the Haar integral of exp(beta*x) and its derivative."""
    moment = Fraction(1)
    term = Fraction(1)
    derivative_term = Fraction(0)
    total = term
    derivative = derivative_term
    for j in range(1, order + 1):
        moment *= Fraction(2 * j - 1, 2 * j + 2)
        term *= beta**2 / (2 * j * (2 * j + 2))
        derivative_term = 2 * j * term / beta
        total += term
        derivative += derivative_term
        if j == 1:
            assert moment == Fraction(1, 4)
        if j == 5:
            assert moment == Fraction(21, 512)

    # Ratios of successive terms in each tail decrease with j.
    tail_ratio = beta**2 / ((2 * order + 2) * (2 * order + 4))
    derivative_ratio = beta**2 / (2 * order * (2 * order + 4))
    upper_total = total + term * tail_ratio / (1 - tail_ratio)
    upper_derivative = derivative + derivative_term * derivative_ratio / (1 - derivative_ratio)
    return 5 * derivative / upper_total, 5 * upper_derivative / total


def main():
    # All inputs are strictly positive and at most one.
    trials = (
        (Fraction(7, 10), True),
        (Fraction(4, 5), True),
        (Fraction(1), False),
        (Fraction(411, 500), True),
        (Fraction(4113, 5000), False),
    )
    for beta, should_pass in trials:
        lower, upper = recurrence_bounds(beta)
        other_lower, other_upper = haar_mgf_bounds(beta)
        assert lower < other_lower <= other_upper < upper
        assert upper < 1 if should_pass else lower > 1
        decision = "pass" if should_pass else "kill"
        print(f"beta {beta}   {lower} < L < {upper}   {decision}")
    print("Exact rational arithmetic. Both Haar moments and all five independent enclosures agree.")


if __name__ == "__main__":
    main()
