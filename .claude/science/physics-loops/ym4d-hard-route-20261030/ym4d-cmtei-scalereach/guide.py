"""Floating-point diagnostic for the scalar two-loop flow in row 2268.

The coupling coefficients are from eq. (9) of https://arxiv.org/pdf/hep-lat/9411018.
"""

from math import exp, fsum, log, log1p, pi
from sys import stderr


def model_hit(bare, target, slope, correction):
    """Return log height and additive deficit at the specified stiffness."""
    ratio = correction / slope
    deficit = ratio * log1p((bare - target) / (target + ratio))
    log_height = (bare - target - deficit) / slope
    return log_height, deficit


def quadrature_deficit(bare, target, slope, correction):
    """Integrate the deficit per unit log stiffness by panelwise Simpson quadrature."""
    lower = log(target)
    panels = 1024
    width = (log(bare) - lower) / panels

    def integrand(log_stiffness):
        return correction / (slope + correction * exp(-log_stiffness))

    def panel(index):
        left = lower + index * width
        return integrand(left) + 4 * integrand(left + width / 2) + integrand(left + width)

    return width * fsum(panel(index) for index in range(panels)) / 6


def main():
    slope = 11 / (3 * pi**2)
    correction = 17 / (3 * pi**4)
    max_difference = 0.0
    print("bare,target,log_height,deficit,zero_coefficient_deficit")
    for bare in (1000, 100000, 100000000):
        for target in (bare // 2, 100):
            log_height, deficit = model_hit(bare, target, slope, correction)
            _, control = model_hit(bare, target, slope, 0.0)
            integral = quadrature_deficit(bare, target, slope, correction)
            max_difference = max(max_difference, abs(integral - deficit))
            print(f"{bare},{target},{log_height:.9f},{deficit:.9f},{control:.9f}")
    print(f"Maximum guide difference against quadrature: {max_difference:.3g}", file=stderr)
    if max_difference > 1e-10:
        raise ArithmeticError("The two numerical evaluations disagree.")


if __name__ == "__main__":
    main()
