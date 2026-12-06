"""Small rectangular counting traces and the two TW thresholds. Diagnostic only."""

from fractions import Fraction
from math import log1p


def thermal_sum(volume):
    """Trace minus the top slot for Z(V) = 1 + 2**(-V / 81)."""
    exponent, remainder = divmod(volume, 3**4)
    if remainder:
        raise ValueError("This diagnostic uses volumes divisible by 3**4")
    return Fraction(1, 2**exponent)


def compare_cube_traces(side):
    volume = side**4
    direct = 16 * log1p(thermal_sum(volume)) - log1p(thermal_sum(16 * volume))
    telescope = 0.0
    for doubled_axes in range(4):
        box_volume = 2**doubled_axes * volume
        loss = 2 * log1p(thermal_sum(box_volume)) - log1p(thermal_sum(2 * box_volume))
        telescope += 2**(3 - doubled_axes) * loss
    print(
        f"D={side}  S(D;(2D)^3)={thermal_sum(8 * volume)}"
        f"  Phi2 direct={direct:.12g}  telescope={telescope:.12g}"
    )


if __name__ == "__main__":
    for side in (3, 6):
        compare_cube_traces(side)
    for doublings in (3, 4):
        upper = Fraction(16, 1050) * Fraction(7, 10) ** (2**doublings)
        print(
            f"D=3  J={doublings}  side={3 * 2**doublings}"
            f"  TW upper={float(upper):.12g}"
        )
    print(f"TW lower 1/5042={1 / 5042:.12g}")
