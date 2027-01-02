"""Exact scalar checks for FINISH row 1951. Run with python3 -I."""

from fractions import Fraction as Q
from math import factorial


def wilson_tail(degree):
    """Absolute one-face tail for 0 <= y <= 1/2."""
    first = Q(1, 2) ** (degree + 1) / factorial(degree + 1)
    ratio = Q(1, 2 * (degree + 2))
    return first / (1 - ratio)


def check(condition, name):
    if not condition:
        raise ArithmeticError(name)


def main():
    wall = Q(11, 25)
    radius = Q(1, 64)
    volume_ratio = 2**4
    min_period = 6
    holder_power = 2 * Q(min_period, min_period - 1)

    first_term = wall**2 / 8
    fine_floor = 3 * first_term / (1 + first_term)
    coarse_cap = 3 * holder_power * wall**2 / 4
    check(holder_power == Q(12, 5), "rectangular cut exponent")
    check(first_term == Q(121, 5000), "spin-zero term")
    check(fine_floor == Q(363, 5121) > Q(17, 240), "fine pressure")
    check(coarse_cap == Q(1089, 3125) < Q(7, 20), "coarse pressure")
    check(Q(17, 240) > 2 * radius, "positive net input pressure")

    pure = (volume_ratio * Q(17, 240) - Q(7, 20)) / 2
    nearby = pure - volume_ratio * radius
    check(pure == Q(47, 120) and nearby == Q(17, 120) > radius, "norm bound")
    check(2 * radius + Q(9, 5) * Q(3, 4) ** 2 < Q(17, 15), "necessary head")

    plaquette_price = 6 * 2**4 * (1 + 4)
    endpoint = wall + radius / plaquette_price
    probe = Q(13201, 30000)
    check(plaquette_price == 480 and endpoint == wall + Q(1, 30720), "bare ray")
    check(endpoint < probe < Q(1, 2), "exterior test input")
    check(plaquette_price * (probe - wall) > radius, "zero-step exclusion")

    tail = wilson_tail(6)
    relative = 2 * tail
    density_error = 6 * volume_ratio * relative / (1 - relative)
    check(tail == Q(1, 604800), "tensor-character tail")
    check(density_error == Q(96, 302399) < Q(1, 3000), "log density error")
    log_error = relative / (1 - relative)
    check(fine_floor - 9 * log_error > Q(17, 240), "degree-six pressure certificate")
    log_error = relative / (1 - relative)
    check(fine_floor - 9 * log_error > Q(17, 240), "degree-six pressure certificate")

    alpha = Q(1, 64)
    series_radius = Q(1, 8)
    bracket = (1 + series_radius) ** 4 - 1
    log_majorant = bracket / (1 - bracket)
    head_cap = 4 * (alpha / series_radius) ** 4 * log_majorant
    check(bracket == Q(2465, 4096) < 1, "four-link bracket")
    check(log_majorant == Q(2465, 1631), "logarithm majorant")
    check(head_cap < Q(1, 512), "projected head")
    check(Q(9, 5) * Q(1, 512) ** 2 < Q(1, 120), "projected pressure")
    projected = (volume_ratio * Q(17, 240) - Q(1, 120)) / 2
    check(projected == Q(9, 16), "projected norm on Wilson")
    check(projected - volume_ratio * radius == Q(5, 16), "projected norm nearby")

    cut_floor = volume_ratio * (1 - Q(2, 20)) * Q(17, 240)
    holder_cap = (6 * wall) ** 2 / 8
    second_bound = (cut_floor - holder_cap) / 2
    check(second_bound == Q(93, 1250) > radius, "independent cut bound")
    signed_floor = cut_floor / volume_ratio
    signed_radius = (cut_floor - Q(7, 20)) / 2
    check(signed_floor == Q(51, 800) > 2 * radius, "signed fine pressure")
    check(signed_radius == Q(67, 200), "signed Wilson bound")
    check(signed_radius - volume_ratio * radius == Q(17, 200) > radius, "signed perturbation")

    peak_normalized_cap = Q(9, 5) * Q(1, 2) ** 2 - 6 * wall
    check(peak_normalized_cap == -Q(219, 100), "peak normalization")
    check(-volume_ratio * peak_normalized_cap / 2 == Q(438, 25), "shifted radius")
    bulk_floor = 2 * (pure - radius)
    check(bulk_floor == Q(361, 480), "necessary bulk scalar")

    print(f"Every exit head gives Wilson r > {pure} and nearby r > {nearby}")
    print(f"Zero-step endpoint {endpoint} and exterior test {probe}")
    print(f"Degree-six log density error per coarse site <= {density_error}")
    print(f"Absolute projected head <= {head_cap} < 1/512")
    print(f"This head gives Wilson r > {projected} and nearby r > 5/16")
    print(f"Separate bare-Wilson comparison gives r > {second_bound}")
    print(f"Common bulk at the exit radius must satisfy c > {bulk_floor}")


if __name__ == "__main__":
    main()
