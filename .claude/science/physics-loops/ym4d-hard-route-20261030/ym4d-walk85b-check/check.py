"""Exact rational cross-check for row 2181. Run with python3 check.py."""

from fractions import Fraction as Q


def check(statement, holds):
    if not holds:
        raise ArithmeticError(statement)
    print("PASS", statement)


def main():
    beta = Q(17, 20)
    low, high = Q(1999, 10000), Q(23, 100)
    price, u0 = Q(1, 200), Q(228, 1000)
    test_x = Q(2063, 10000)
    bessel_lower = 6 * beta / (24 + beta**2)

    # Compare the weighted-geometric-mean tests after dividing by high.
    check("holderExp: (0.2090/z)^25 <= (x0/z)^17",
          (Q(2090, 10000) / high)**25 <= (low / high)**17)
    check("holderExp7: (0.2083/z)^10 <= (x0/z)^7",
          (Q(2083, 10000) / high)**10 <= (low / high)**7)
    cube = 12 * 4 * (beta / 4)**6 * (1 + 12 * price + (12 * price)**2)
    check(f"cubeRoom: remaining room = {price - cube} > 0", cube < price)
    check(f"rLoWindow: 6 beta/(24 + beta^2) = {bessel_lower} in (0.2062,z)",
          bessel_lower == Q(2040, 9889) and Q(2062, 10000) < bessel_lower < high)
    check("pieceDensity: (u0/0.2063)^6 < 4 * 65^2",
          (u0 / test_x)**6 < 4 * 65**2)
    check("pieceDensity1: (u0/0.2063)^13 < 4", (u0 / test_x)**13 < 4)

    charged_floor = Q(2087, 10000)
    charge_witness = bessel_lower * (1 + Q(19, 6) * 48 * bessel_lower**6)
    check(f"rateNeeded: R(1 + 152 R^6) = {charge_witness} > 0.2087",
          charge_witness > charged_floor)
    check("rLoWindow alone: R < 0.2063", bessel_lower < test_x)
    check("fixed u0 obstruction already at R; corner-cap obstruction at 0.2087",
          max(u0 / bessel_lower, high / charged_floor) < Q(10, 9)
          and Q(10, 9)**13 < 4)
    check("at the weaker test 0.2063, u0 = 0.23 passes the relaxed 13th-power test",
          (high / test_x)**13 > 4)

    # Scalar profile with D/K > 1/4096. Use a short Bernoulli certificate
    # to compare the two powers without raising a fraction to power 16000.
    m, excess, strands = 1, 4, 16000
    t0, delta = Q(25, 24), Q(1, 2000)
    eta, x = Q(999, 1000), Q(21, 100)
    base = Q(17, 16)
    check("row 2178 budget can pass beyond 1/4096 (m,D,K) = (1,4,16000)",
          excess * 4096 > strands and 18 * m + 6 * excess < strands
          and 4 * t0 / delta**2 < 2**24
          and eta * u0 / x > base and base**16 > 2
          and strands % 16 == 0 and 2 * m + 24 * excess < strands // 16)


if __name__ == "__main__":
    main()
