"""Exact rational intervals for the flat-wall SU(2) plane test of row 2072."""

from fractions import Fraction


def plane_test(u: Fraction) -> None:
    n, enlargement, q = 4, 4, 256
    planes = n ** 2
    # u is the single-plane area multiplier at side n.
    h = 2 * planes * u / (1 - u) ** 2
    t = u ** (enlargement ** 2)
    output_planes = (enlargement * n) ** 2
    # L(t)=-log(1-t) lies between t and t/(1-t).
    # Monotonicity gives L(t^(q^2)) <= L(t).
    lower = output_planes * (q ** 4 - q ** 2) * t
    upper = output_planes * q ** 4 * t / (1 - t)
    assert Fraction(1, 2 ** 90) < lower <= upper < Fraction(1, 2 ** 87)
    # All planes individually trivial implies both global wall charges trivial.
    vacuum_fraction_one_plane = (1 - u) ** 3 / (1 + u)
    charged_upper = 1 - vacuum_fraction_one_plane ** planes
    assert charged_upper <= 2 * h
    within = h <= Fraction(1, 8)
    assert within == (u == Fraction(1, 258))
    # A direct character sum cross-checks differentiation of the closed kernel.
    # Beyond label 4, each of the two successive-term ratios is at most 6u.
    mass = Fraction(0)
    moment = Fraction(0)
    for label in range(5):
        weight = (label + 1) ** 2 * u ** label
        mass += weight
        moment += weight * Fraction(label * (label + 2), 3)
    mass_tail = 36 * u ** 5 / (1 - 6 * u)
    moment_tail = mass_tail * Fraction(35, 3)
    h_lower = planes * moment / (2 * (mass + mass_tail))
    h_upper = planes * (moment + moment_tail) / (2 * mass)
    assert h_lower <= h <= h_upper
    if within:
        assert h_upper <= Fraction(1, 8)
    else:
        assert h_lower > Fraction(1, 8)
    print(f"u={u}  H={h}  H<=1/8: {within}  2^-90<Phi<2^-87: True"
          "  charged mass upper bound <= 2H: True")


def boundary_test() -> None:
    # Pin reversal swaps the two probabilities of the endpoint product.
    even = Fraction(1)
    for _ in range(16):
        even = even * Fraction(3, 4) + (1 - even) * Fraction(1, 4)
    variation = abs(2 * even - 1)
    assert variation == Fraction(1, 2 ** 16)
    n, q = 4, 256
    faces = (2 * n) ** 2
    bias = Fraction(1, 2) ** faces
    # log((1+x)/(1-x)) <= 2x/(1-x^2), by its integral.
    price = 2 * bias / ((1 - bias ** 2) * faces)
    budget = Fraction(1, 2 * q ** 4 * (4 * n) ** 4)
    output_area = (4 * n) ** 2
    defect_upper = q ** 4 * output_area * Fraction(1, 2) ** output_area
    assert price < budget and defect_upper == Fraction(1, 2 ** 216)
    print("binary plane: strip TV=2^-16, integrated pin oscillation"
          " < 2^-49, H=0, Phi <= 2^-216")


if __name__ == "__main__":
    plane_test(Fraction(1, 258))
    plane_test(Fraction(1, 257))
    boundary_test()
